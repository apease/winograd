#!/bin/bash
# run_tests.sh -- run the Winograd tests (KBDIR/tests/WinogradSchema and
# KBDIR/tests/WinoGrande) through Sigma-rs
# with its embedded Vampire, the E prover and the native SUPr prover.
#
#   scripts/run_tests.sh OUT.csv [TEST.kif.tq ...]
#
# With no tests named, runs every KBDIR/tests/WinogradSchema/WSC*.kif.tq test
# (not the controls).  Writes one CSV row per test
# and prover: test,backend,status,seconds.  status is the SZS status Sigma-rs
# reports, Hang when the run had to be killed (the prover ignored its time
# limit), or Error.
#
# Environment:
#   SUMO      the sumo executable (default: sumo)
#   KBDIR     the directory holding SUMO's .kif files (default: ~/workspace/sumo)
#   EPROVER   the E executable (default: eprover)
#   DB        the LMDB database to build and use (default: a temporary directory)
#   LIMIT     the prover time limit in seconds (default: 60)
#   JOBS      tests run at the same time (default: 4)
#   BACKENDS  the provers to run (default: "embedded e native"):
#             embedded (Vampire linked into Sigma-rs), e (E), native (SUPr)
#   LANG_TPTP the TPTP dialect (default: fof; the problems need no arithmetic)
#   LOGDIR    if set, each run's output is written to LOGDIR/TEST.BACKEND.log
#   FULLKB    if 1, pass --full-kb: no SInE selection, the whole knowledge base
#             goes to the prover (a diagnostic for selection failures)
#   TQFILES   if 1, run each test against a knowledge base of exactly the files
#             its (file F) meta-predicates name, instead of the whole set below:
#             a check that those files are enough for the test's answer
#
# Every test names the files it needs with (file F).  Before running, each
# name is checked against the files loaded, all from KBDIR.  A test that names
# a file that is not loaded stops the run.
#
# The knowledge base is the SUMO files of LOADED below plus WinogradTerms.kif
# and WinogradBackground.kif.
#
# SIGMA_PINNED_OWNERSHIP_DISABLE=1 is set: without it Sigma-rs's SInE leaves out
# background rules that share no rare symbol with the query.
#
# Each run gets its own copy of the database, so a run killed for ignoring its
# time limit cannot exhaust the LMDB reader table.
set -u
out=${1:?usage: run_tests.sh OUT.csv [TEST.kif.tq ...]}
shift
SUMO=${SUMO:-sumo}
KBDIR=${KBDIR:-$HOME/workspace/sumo}
EPROVER=${EPROVER:-eprover}
LIMIT=${LIMIT:-60}
JOBS=${JOBS:-4}
BACKENDS=${BACKENDS:-"embedded e native"}
LANG_TPTP=${LANG_TPTP:-fof}
FULLKB=${FULLKB:-0}
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
DB=${DB:-$work/winograd.lmdb}


LOADED="Merge.kif Mid-level-ontology.kif emotion.kif QoSontology.kif Objects.kif Food.kif Sports.kif Law.kif MilitaryProcesses.kif Transportation.kif HouseholdAppliances.kif FinancialOntology.kif Weather.kif ComputingBrands.kif Economy.kif MilitaryPersons.kif Dining.kif GymEquipment.kif Geography.kif Media.kif ArabicCulture.kif Cars.kif Hotel.kif Communications.kif TransnationalIssues.kif WMD.kif ElectricalEngineering.kif VirusProteinAndCellPart.kif Medicine.kif MedicalConditions.kif"
LOCAL="WinogradTerms.kif WinogradBackground.kif"
resolve() {
  case "$1" in
    *) echo "$KBDIR/$1" ;;
  esac
}
files_of() { grep -oE '^\(file [^)]+\)' "$1" | sed 's/^(file //; s/)$//'; }

[ $# -eq 0 ] && set -- $(ls "$KBDIR"/tests/WinogradSchema/WSC*.kif.tq | grep -v _control)

TQFILES=${TQFILES:-0}
bad=0
for f in "$@"; do
  for x in $(files_of "$f"); do
    if [ "$TQFILES" = 1 ]; then
      [ -f "$(resolve "$x")" ] || { echo "run_tests.sh: $f: (file $x) not found" >&2; bad=1; }
    else
      case " $LOADED $LOCAL " in
        *" $x "*) ;;
        *) echo "run_tests.sh: $f: (file $x) is not loaded" >&2; bad=1 ;;
      esac
    fi
  done
done
[ $bad = 0 ] || exit 1

load() {
  local db=$1; shift
  local args=()
  for x in "$@"; do args+=(-f "$(resolve "$x")"); done
  "$SUMO" -q --db "$db" load "${args[@]}" </dev/null >/dev/null 2>&1 \
    || { echo "run_tests.sh: loading $* failed" >&2; exit 1; }
}

: > "$work/dbmap"
if [ "$TQFILES" = 1 ]; then
  for f in "$@"; do
    key=$(files_of "$f" | tr '\n' ' ')
    db="$work/tq-$(printf "%s" "$key" | md5sum | cut -c1-12).lmdb"
    [ -d "$db" ] || load "$db" $key
    printf "%s %s\n" "$f" "$db" >> "$work/dbmap"
  done
else
  [ -d "$DB" ] || load "$DB" $LOADED $LOCAL
  for f in "$@"; do printf "%s %s\n" "$f" "$DB" >> "$work/dbmap"; done
fi

export SUMO LIMIT LOGDIR EPROVER LANG_TPTP FULLKB SIGMA_PINNED_OWNERSHIP_DISABLE=1
echo "test,backend,status,seconds" > "$out"
while read -r f kbdb; do for b in $BACKENDS; do echo "$b $f $kbdb"; done; done < "$work/dbmap" |
  xargs -P "$JOBS" -L 1 bash -c '
  b=$0 f=$1 kbdb=$2
  n=$(basename "$f" .kif.tq)
  db=$(mktemp -d); cp "$kbdb/data.mdb" "$db/"
  full=""; [ "$FULLKB" = 1 ] && full=--full-kb
  s=$(date +%s.%N)
  r=$(timeout -k 10 $((LIMIT + 30)) "$SUMO" -q --ugly --db "$db" test --backend "$b" \
      --eprover "$EPROVER" --lang "$LANG_TPTP" --timeout "$LIMIT" $full "$f" </dev/null 2>&1)
  rc=$?
  e=$(date +%s.%N)
  rm -rf "$db"
  [ -n "${LOGDIR:-}" ] && printf "%s\n" "$r" > "$LOGDIR/$n.$b.log"
  st=$(printf "%s\n" "$r" | grep -oE "SZS status [A-Za-z]+" | head -1 | cut -d" " -f3)
  [ $rc -eq 124 ] && st=Hang
  printf "%s,%s,%s,%.1f\n" "${n%%_*}" "$b" "${st:-Error}" "$(echo "$e - $s" | bc)"' >> "$out"
{ head -n 1 "$out"; tail -n +2 "$out" | sort; } > "$work/sorted.csv" && cp "$work/sorted.csv" "$out"
