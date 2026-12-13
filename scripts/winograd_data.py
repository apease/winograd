"""Winograd schemas (WSC285) and their SUMO formalizations.

Each problem is a dict:
  n       the schema's number in WSC285 (data/wsc285.json); the sentence, the
          candidate answers and the correct answer come from there
  slug    short name used in the test file name
  pron    the constant that stands for the pronoun (It1, He1, She1, They1)
  cands   the constants for candidate A and candidate B, in WSC285's order
  other   if True, the generator also introduces Other1, the candidate the
          pronoun does not refer to (for 'another one', 'the other')
  facts   SUO-KIF assertions: the main clause and the pronoun's clause
  rules   the background.kif rules (WBnn) the expected proof uses

The generator adds, for every problem:
  (or (equal PRON A) (equal PRON B))     the pronoun refers to a candidate
  (not (equal A B))                      the candidates are distinct
and asks the query (equal PRON ANSWER), where ANSWER is the constant of
WSC285's correct candidate.

Twin sentences share their main-clause facts; only the pronoun's clause (or,
for some pairs, the main verb) differs.
"""

# --------------------------------------------------------------- shared facts
COUNCIL = ["(instance Councilmen1 GroupOfPeople)", "(instance Demonstrators1 GroupOfPeople)",
           "(instance Request1 Requesting)", "(agent Request1 Demonstrators1)",
           "(destination Request1 Councilmen1)", "(instance Permit1 License)",
           "(instance Refusal1 Refusing)", "(agent Refusal1 Councilmen1)",
           "(destination Refusal1 Demonstrators1)", "(patient Refusal1 Permit1)",
           "(refers Refusal1 Request1)"]

TROPHY = ["(instance Trophy1 Trophy)", "(instance Suitcase1 Suitcase)",
          ";; 'doesn't fit into': putting the trophy into the suitcase fails.",
          "(instance Insert1 Inserting)", "(patient Insert1 Trophy1)",
          "(destination Insert1 Suitcase1)", "(manner Insert1 ProcessFailure)"]

THANK = ["(instance Joan Woman)", "(instance Susan Woman)",
         "(instance Thank1 Thanking)", "(agent Thank1 Joan)", "(destination Thank1 Susan)",
         "(instance Help1 Helping)", "(refers Thank1 Help1)"]

CALL = ["(instance Paul Man)", "(instance George Man)",
        "(instance Call1 Telephoning)", "(agent Call1 Paul)", "(destination Call1 George)",
        ";; 'tried to call ..., but': the call did not succeed.",
        "(manner Call1 ProcessFailure)"]

LAWYER = ["(instance Lawyer1 Human)", "(attribute Lawyer1 Lawyer)", "(instance Witness1 Human)",
          "(instance Trial1 LegalAction)", "(witness Trial1 Witness1)",
          "(instance Question1 Questioning)", "(agent Question1 Lawyer1)",
          "(destination Question1 Witness1)"]

TRUCK = ["(instance Truck1 Truck)", "(instance Bus1 Bus)",
         ";; 'zoomed by': the truck overtook the bus.",
         "(instance Pass1 Overtaking)", "(patient Pass1 Truck1)", "(overtaken Pass1 Bus1)"]

RIVAL = ["(instance Frank Man)", "(instance Bill Man)",
         "(instance Competition1 Contest)", "(contestParticipant Competition1 Frank)",
         "(contestParticipant Competition1 Bill)",
         "(instance Reveal1 Disseminating)", "(agent Reveal1 Bill)", "(refers Reveal1 Competition1)"]

LIFT = ["(instance Man1 Man)", "(instance Son1 Human)", "(son Son1 Man1)",
        "(instance Lift1 Lifting)", "(agent Lift1 Man1)", "(patient Lift1 Son1)",
        "(manner Lift1 ProcessFailure)"]

BALL = ["(instance Ball1 Ball)", "(attribute Ball1 Large)", "(instance Table1 Table)",
        ";; 'crashed right through': the ball's motion broke the table.",
        "(instance Roll1 Motion)", "(patient Roll1 Ball1)",
        "(instance Break1 Breaking)", "(patient Break1 Table1)", "(causes Roll1 Break1)"]

STAGE = ["(instance John Man)", "(instance Billy Man)", "(instance Stage1 Stage)",
         ";; 'with Billy in front of him': Billy is between John and the stage.",
         "(between John Billy Stage1)",
         "(instance See1 Seeing)", "(agent See1 John)", "(patient See1 Stage1)",
         "(manner See1 ProcessFailure)"]

STAIRS = ["(instance Tom Man)", "(instance Ray Man)", "(instance Stairs1 Stairway)",
          "(instance Top1 Object)", "(top Top1 Stairs1)",
          "(instance Bottom1 Object)", "(bottom Bottom1 Stairs1)",
          ";; Both are on the stairway.",
          "(located Tom Stairs1)", "(located Ray Stairs1)",
          "(instance Schoolbag1 Bag)", "(possesses Tom Schoolbag1)",
          "(instance Throw1 Throwing)", "(agent Throw1 Tom)", "(patient Throw1 Schoolbag1)",
          "(destination Throw1 Ray)",
          ";; 'threw ... down to Ray': Tom is above Ray.",
          "(orientation Tom Ray Above)",
          "(instance Reach1 Arriving)", "(agent Reach1 He1)",
          "(earlier (WhenFn Reach1) (WhenFn Throw1))"]

RACE = ["(instance Sue Woman)", "(instance Sally Woman)",
        "(instance Race1 Racing)", "(contestParticipant Race1 Sue)",
        "(contestParticipant Race1 Sally)",
        ";; 'Sue beat Sally'.",
        "(attribute Sue Won)", "(attribute Sally Lost)"]

SCULPTURE = ["(instance Sculpture1 Sculpture)", "(instance Shelf1 Shelf)",
             "(orientation Sculpture1 Shelf1 On)",
             ";; 'rolled off the shelf'.",
             "(instance Roll1 Translocation)", "(patient Roll1 Sculpture1)",
             "(origin Roll1 Shelf1)"]

DRAWING = ["(instance Sam Man)", "(instance Tina Woman)",
           "(instance Drawing1 ArtWork)", "(instance Drawing2 ArtWork)",
           "(possesses Sam Drawing1)", "(possesses Tina Drawing2)",
           ";; 'hung just above Tina's'.",
           "(orientation Drawing1 Drawing2 Above)"]

TEST = ["(instance Anna Woman)", "(instance Lucy Woman)",
        "(instance Test1 EducationalProcess)", "(experiencer Test1 Anna)",
        "(experiencer Test1 Lucy)"]

ARRIVE = ["(instance Firemen1 GroupOfPeople)", "(instance Police1 GroupOfPeople)",
          "(instance ArriveF Arriving)", "(agent ArriveF Firemen1)",
          "(instance ArriveP Arriving)", "(agent ArriveP Police1)"]

TOASTER = ["(instance Frank Man)", "(instance Tom Man)", "(instance Toaster1 Toaster)",
           ";; 'Frank was upset with Tom'.",
           "(instance Upset1 ExpressingDisapproval)", "(agent Upset1 Frank)",
           "(patient Upset1 Tom)",
           ";; 'because the toaster ... didn't work'.",
           "(reasonAttribute Upset1 Toaster1 Malfunctioning)",
           ";; 'him' is the other of Frank and Tom.",
           "(or (equal Him1 Frank) (equal Him1 Tom))", "(not (equal He1 Him1))"]

YELL = ["(instance Jim Man)", "(instance Kevin Man)"]

SACK = ["(instance Sack1 Bag)", "(instance Potatoes1 PotatoTuber)", "(contains Sack1 Potatoes1)",
        "(instance Bag1 Bag)", "(instance Flour1 Flour)", "(contains Bag1 Flour1)"]

ENVY = ["(instance Pete Man)", "(instance Martin Man)",
        "(instance Envy1 Envying)", "(agent Envy1 Pete)", "(patient Envy1 Martin)"]

BULLY = ["(instance OlderStudents1 GroupOfPeople)", "(instance YoungerStudents1 GroupOfPeople)",
         "(attribute OlderStudents1 Student)", "(attribute YoungerStudents1 Student)",
         "(older OlderStudents1 YoungerStudents1)",
         "(instance Bully1 Bullying)", "(agent Bully1 OlderStudents1)",
         "(patient Bully1 YoungerStudents1)", "(instance We1 GroupOfPeople)"]

POUR = ["(instance Speaker1 Human)", "(instance Bottle1 Bottle)", "(instance Cup1 DrinkingCup)",
        "(instance Water1 DrinkingWater)",
        "(instance Pour1 Pouring)", "(agent Pour1 Speaker1)", "(patient Pour1 Water1)",
        "(origin Pour1 Bottle1)", "(destination Pour1 Cup1)"]

NOSY = ["(instance Susan Woman)", "(instance Ann Woman)",
        "(instance Problems1 Proposition)", "(refers Problems1 Ann)",
        ";; 'Susan knows all about Ann's personal problems': she learned them.",
        "(instance Learn1 Learning)", "(agent Learn1 Susan)", "(patient Learn1 Problems1)"]

THEORY = ["(instance Sid Man)", "(instance Mark Man)", "(instance Theory1 Proposition)",
          "(instance Explain1 Explaining)", "(agent Explain1 Sid)", "(destination Explain1 Mark)",
          "(patient Explain1 Theory1)",
          ";; 'him' is the other of Sid and Mark.",
          "(or (equal Him1 Sid) (equal Him1 Mark))", "(not (equal He1 Him1))"]

ACCIDENT = ["(instance Susan Woman)", "(instance Ann Woman)", "(instance Son1 Human)",
            "(son Son1 Ann)", "(instance Accident1 TrafficAccident)", "(patient Accident1 Son1)",
            ";; 'Susan knew': she learned of the accident.",
            "(instance Learn1 Learning)", "(agent Learn1 Susan)", "(patient Learn1 Accident1)",
            "(instance Tell1 Stating)", "(agent Tell1 She1)", "(destination Tell1 Her1)",
            "(refers Tell1 Accident1)",
            ";; 'her' is the other of Susan and Ann.",
            "(or (equal Her1 Susan) (equal Her1 Ann))", "(not (equal She1 Her1))"]

TENNIS = ["(instance Joe Man)", "(instance Uncle1 Man)", "(uncle Uncle1 Joe)",
          "(instance Game1 Tennis)", "(contestParticipant Game1 Joe)",
          "(contestParticipant Game1 Uncle1)", "(attribute Uncle1 Won)"]

PAINTING = ["(instance Mark Man)", "(instance Room1 LivingRoom)", "(possesses Mark Room1)",
            "(instance Painting1 PaintedPicture)", "(located Painting1 Room1)",
            "(instance Oak1 BotanicalTree)", "(represents Painting1 Oak1)"]

GAP = ["(instance Wall1 Wall)", "(instance Gap1 HoleRegion)", "(hole Gap1 Wall1)",
       "(instance Garden1 Garden)", "(instance Viewer1 Human)",
       "(instance See1 Seeing)", "(agent See1 Viewer1)", "(patient See1 Garden1)"]

DRAIN = ["(instance Drain1 Drain)", "(instance Hair1 Hair)", "(clogs Hair1 Drain1)"]

MEETING = ["(instance Speaker1 Human)", "(instance Meeting1 Meeting)", "(agent Meeting1 Speaker1)",
           "(instance Train1 Train)",
           "(instance Board1 Boarding)", "(agent Board1 Speaker1)", "(destination Board1 Train1)",
           "(earlier (WhenFn Meeting1) (WhenFn Board1))"]

PILLAR = ["(instance Speaker1 Human)", "(instance Pillar1 Pillar)", "(instance Stage1 Stage)",
          "(between Speaker1 Pillar1 Stage1)",
          "(instance See1 Seeing)", "(agent See1 Speaker1)", "(manner See1 ProcessFailure)"]

SUBWAY = ["(instance Speaker1 Human)", "(instance Station1 TrainStation)",
          "(located Speaker1 Station1)",
          "(instance Announcement1 Broadcasting)",
          "(instance Subway1 Train)", "(instance Arrive1 Arriving)", "(patient Arrive1 Subway1)",
          "(destination Arrive1 Station1)",
          "(instance Hear1 Hearing)", "(agent Hear1 Speaker1)", "(manner Hear1 ProcessFailure)"]

CONCERT = ["(instance Concert1 MusicalPerformance)", "(instance Outside1 Outdoors)",
           "(eventLocated Concert1 Outside1)", "(instance Rain1 Raining)",
           ";; 'In the middle of the concert, the rain started falling'.",
           "(before (BeginFn (WhenFn Concert1)) (BeginFn (WhenFn Rain1)))",
           "(before (BeginFn (WhenFn Rain1)) (EndFn (WhenFn Concert1)))",
           ";; 'it continued until 10'.",
           "(instance Ten1 TimePoint)", "(equal (EndFn (WhenFn It1)) Ten1)"]

RAG = ["(instance Speaker1 Human)", "(instance Rag1 Rag)", "(instance Knife1 Knife)",
       "(instance Clean1 Cleaning)", "(agent Clean1 Speaker1)", "(patient Clean1 Knife1)",
       "(instrument Clean1 Rag1)",
       ";; 'to clean the knife': the knife ends up clean.",
       "(resultAttribute Clean1 Knife1 Clean)",
       "(instance Put1 Putting)", "(agent Put1 Speaker1)", "(patient Put1 It1)",
       "(earlier (WhenFn Clean1) (WhenFn Put1))"]

LIBRARY = ["(instance Ann Woman)", "(instance Mary Woman)", "(instance Library1 Library)",
           "(instance Question1 Questioning)", "(agent Question1 Ann)",
           "(destination Question1 Mary)", "(refers Question1 Library1)",
           "(instance Forget1 Forgetting)", "(agent Forget1 She1)"]

BACKPACK = ["(instance Speaker1 Human)", "(instance Bottle1 Bottle)", "(instance Backpack1 Backpack)",
            "(instance Remove1 Removing)", "(agent Remove1 Speaker1)", "(patient Remove1 Bottle1)",
            "(origin Remove1 Backpack1)"]

POT = ["(instance Speaker1 Human)", "(instance Pot1 PotOrPan)", "(instance Shelf1 Shelf)",
       "(instance Put1 Putting)", "(agent Put1 Speaker1)", "(patient Put1 Pot1)",
       "(destination Put1 Shelf1)", "(manner Put1 ProcessFailure)"]

MAP = ["(instance Speaker1 Human)", "(instance Map1 Map)", "(possesses Speaker1 Map1)",
       "(instance Building1 Building)",
       ";; 'I'm sure that my map will show this building'.",
       "(instance Expect1 Reasoning)", "(agent Expect1 Speaker1)", "(refers Expect1 Map1)",
       "(refers Expect1 Building1)"]

PAY = ["(instance Bob Man)", "(instance Charlie Man)",
       "(instance Education1 EducationalProcess)", "(experiencer Education1 Charlie)",
       "(instance Pay1 Payment)", "(agent Pay1 Bob)", "(refers Pay1 Education1)"]

PAY_IGNORE = PAY + [";; 'Charlie acts as though it never happened'.",
                    "(instance Ignore1 IgnoringAFavor)", "(agent Ignore1 Charlie)",
                    "(refers Ignore1 Pay1)"]


def P(n, slug, pron, cands, facts, rules, other=False):
    return dict(n=n, slug=slug, pron=pron, cands=cands, facts=facts, rules=rules, other=other)


PROBLEMS = [
    P(1, "councilmen_feared_violence", "They1", ["Councilmen1", "Demonstrators1"],
      COUNCIL + [";; 'because they feared violence'.",
                 "(reasonAttribute Refusal1 They1 Fear)"], ["WB01"]),
    P(2, "councilmen_advocated_violence", "They1", ["Councilmen1", "Demonstrators1"],
      COUNCIL + [";; 'because they advocated violence'.",
                 "(instance Advocate1 Advocating)", "(agent Advocate1 They1)",
                 "(instance Violence1 ViolentContest)", "(refers Advocate1 Violence1)",
                 "(causes Advocate1 Refusal1)"], ["WB02"]),
    P(3, "trophy_too_large", "It1", ["Trophy1", "Suitcase1"],
      TROPHY + [";; 'because it is too large'.",
                "(reasonAttribute Insert1 It1 Large)"], ["WB03", "WB05"]),
    P(4, "suitcase_too_small", "It1", ["Trophy1", "Suitcase1"],
      TROPHY + [";; 'because it is too small'.",
                "(reasonAttribute Insert1 It1 Small)"], ["WB04", "WB05"]),
    P(5, "joan_received_help", "She1", ["Joan", "Susan"],
      THANK + [";; 'the help she had received'.", "(destination Help1 She1)"], ["WB06", "WB07"]),
    P(6, "susan_gave_help", "She1", ["Joan", "Susan"],
      THANK + [";; 'the help she had given'.", "(agent Help1 She1)"], ["WB06", "WB07"]),
    P(7, "paul_not_successful", "He1", ["Paul", "George"],
      CALL + [";; 'he wasn't successful'.", "(reasonAttribute Call1 He1 Unsuccessful)"], ["WB08"]),
    P(8, "george_not_available", "He1", ["Paul", "George"],
      CALL + [";; 'he wasn't available'.", "(reasonAttribute Call1 He1 Unavailable)"], ["WB09"]),
    P(9, "lawyer_reluctant_to_repeat", "He1", ["Lawyer1", "Witness1"],
      LAWYER + [";; 'he was reluctant to repeat it'.",
                "(instance Repeat1 Questioning)", "(refers Repeat1 Question1)",
                "(agent Repeat1 He1)", "(not (wants He1 Repeat1))"], ["WB11"]),
    P(10, "witness_reluctant_to_answer", "He1", ["Lawyer1", "Witness1"],
      LAWYER + [";; 'he was reluctant to answer it'.",
                "(instance Answer1 Answering)", "(refers Answer1 Question1)",
                "(agent Answer1 He1)", "(not (wants He1 Answer1))"], ["WB10"]),
    P(11, "truck_going_fast", "It1", ["Truck1", "Bus1"],
      TRUCK + [";; 'because it was going so fast'.",
               "(reasonAttribute Pass1 It1 FastMoving)"], ["WB12"]),
    P(12, "bus_going_slow", "It1", ["Truck1", "Bus1"],
      TRUCK + [";; 'because it was going so slow'.",
               "(reasonAttribute Pass1 It1 SlowMoving)"], ["WB12"]),
    P(13, "frank_vindicated_winner", "He1", ["Frank", "Bill"],
      RIVAL + [";; 'Frank felt vindicated when ... Bill revealed'.",
               "(resultAttribute Reveal1 Frank Pride)",
               ";; 'that he was the winner of the competition'.",
               "(attribute He1 Won)"], ["WB13", "WB15", "WB16"]),
    P(14, "frank_crushed_bill_winner", "He1", ["Frank", "Bill"],
      RIVAL + [";; 'Frank felt crushed when ... Bill revealed'.",
               "(resultAttribute Reveal1 Frank Disappointment)",
               ";; 'that he was the winner of the competition'.",
               "(attribute He1 Won)"], ["WB14", "WB16"]),
    P(15, "man_so_weak", "He1", ["Man1", "Son1"],
      LIFT + [";; 'because he was so weak'.", "(reasonAttribute Lift1 He1 Weak)"], ["WB17"]),
    P(16, "son_so_heavy", "He1", ["Man1", "Son1"],
      LIFT + [";; 'because he was so heavy'.", "(reasonAttribute Lift1 He1 Heavy)"], ["WB17"]),
    P(17, "ball_made_of_steel", "It1", ["Ball1", "Table1"],
      BALL + [";; 'because it was made of steel'.", "(material Steel It1)",
              "(reasonAttribute Break1 It1 Hard)"], ["WB18", "WB19"]),
    P(18, "table_made_of_styrofoam", "It1", ["Ball1", "Table1"],
      BALL + [";; 'because it was made of styrofoam'.", "(material Polystyrene It1)",
              "(reasonAttribute Break1 It1 Fragile)"], ["WB18", "WB19"]),
    P(19, "john_so_short", "He1", ["John", "Billy"],
      STAGE + [";; 'because he is so short'.", "(reasonAttribute See1 He1 Short)"], ["WB20"]),
    P(20, "billy_so_tall", "He1", ["John", "Billy"],
      STAGE + [";; 'because he is so tall'.", "(reasonAttribute See1 He1 Tall)"], ["WB20"]),
    P(21, "tom_reached_top", "He1", ["Tom", "Ray"],
      STAIRS + [";; 'after he reached the top of the stairs'.",
                "(destination Reach1 Top1)"], ["WB21", "WB22"]),
    P(22, "ray_reached_bottom", "He1", ["Tom", "Ray"],
      STAIRS + [";; 'after he reached the bottom of the stairs'.",
                "(destination Reach1 Bottom1)"], ["WB21", "WB22"]),
    P(23, "sue_good_start", "She1", ["Sue", "Sally"],
      RACE + [";; 'because she had such a good start'.",
              "(reasonAttribute Race1 She1 GoodStart)"], ["WB23", "WB16"]),
    P(24, "sally_bad_start", "She1", ["Sue", "Sally"],
      RACE + [";; 'because she had such a bad start'.",
              "(reasonAttribute Race1 She1 BadStart)"], ["WB23", "WB16"]),
    P(25, "sculpture_not_anchored", "It1", ["Sculpture1", "Shelf1"],
      SCULPTURE + [";; 'because it wasn't anchored'.",
                   "(reasonAttribute Roll1 It1 Unanchored)"], ["WB24"]),
    P(26, "shelf_not_level", "It1", ["Sculpture1", "Shelf1"],
      SCULPTURE + [";; 'because it wasn't level'.",
                   "(reasonAttribute Roll1 It1 Unlevel)"], ["WB24"]),
    P(27, "drawing_another_below", "It1", ["Drawing1", "Drawing2"],
      DRAWING + [";; 'it did look much better with another one below it'.",
                 "(orientation Other1 It1 Below)"], [], other=True),
    P(28, "drawing_another_above", "It1", ["Drawing1", "Drawing2"],
      DRAWING + [";; 'it did look much better with another one above it'.",
                 "(orientation Other1 It1 Above)"], [], other=True),
    P(29, "anna_did_better_studied", "She1", ["Anna", "Lucy"],
      TEST + [";; 'Anna did a lot better than ... Lucy on the test'.",
              "(outperforms Anna Lucy Test1)",
              ";; 'because she had studied so hard'.",
              "(reasonAttribute Test1 She1 WellPrepared)"], ["WB26"]),
    P(30, "anna_did_worse_lucy_studied", "She1", ["Anna", "Lucy"],
      TEST + [";; 'Anna did a lot worse than ... Lucy on the test'.",
              "(outperforms Lucy Anna Test1)",
              ";; 'because she had studied so hard'.",
              "(reasonAttribute Test1 She1 WellPrepared)"], ["WB26"]),
    P(31, "firemen_arrived_after", "They1", ["Firemen1", "Police1"],
      ARRIVE + [";; 'The firemen arrived after the police'.",
                "(earlier (WhenFn ArriveP) (WhenFn ArriveF))",
                ";; 'because they were coming from so far away'.",
                "(reasonAttribute ArriveF They1 FarAway)"], ["WB27"]),
    P(32, "firemen_arrived_before", "They1", ["Firemen1", "Police1"],
      ARRIVE + [";; 'The firemen arrived before the police'.",
                "(earlier (WhenFn ArriveF) (WhenFn ArriveP))",
                ";; 'because they were coming from so far away'.",
                "(reasonAttribute ArriveF They1 FarAway)"], ["WB27"]),
    P(33, "frank_bought_toaster", "He1", ["Frank", "Tom"],
      TOASTER + [";; 'the toaster he had bought from him'.",
                 "(instance Trade1 Buying)", "(agent Trade1 He1)", "(origin Trade1 Him1)",
                 "(patient Trade1 Toaster1)"], ["WB28", "WB29"]),
    P(34, "tom_sold_toaster", "He1", ["Frank", "Tom"],
      TOASTER + [";; 'the toaster he had sold him'.",
                 "(instance Trade1 Selling)", "(agent Trade1 He1)", "(origin Trade1 He1)",
                 "(destination Trade1 Him1)", "(patient Trade1 Toaster1)"], ["WB28", "WB29"]),
    P(35, "jim_yelled_upset", "He1", ["Jim", "Kevin"],
      YELL + [";; 'Jim yelled at Kevin'.", "(instance Yell1 Yelling)", "(agent Yell1 Jim)",
              "(destination Yell1 Kevin)",
              ";; 'because he was so upset'.", "(reasonAttribute Yell1 He1 EmotionalStress)"],
      ["WB30"]),
    P(36, "jim_comforted_upset", "He1", ["Jim", "Kevin"],
      YELL + [";; 'Jim comforted Kevin'.", "(instance Comfort1 Comforting)",
              "(agent Comfort1 Jim)", "(patient Comfort1 Kevin)",
              ";; 'because he was so upset'.", "(reasonAttribute Comfort1 He1 EmotionalStress)"],
      ["WB30"]),
    P(37, "sack_above_moved_first", "It1", ["Sack1", "Bag1"],
      SACK + [";; 'had been placed above the bag of flour'.",
              "(orientation Sack1 Bag1 Above)",
              ";; 'so it had to be moved first'.", "(mustBeMovedBefore It1 Other1)"],
      ["WB25"], other=True),
    P(38, "sack_below_bag_moved_first", "It1", ["Sack1", "Bag1"],
      SACK + [";; 'had been placed below the bag of flour'.",
              "(orientation Sack1 Bag1 Below)",
              ";; 'so it had to be moved first'.", "(mustBeMovedBefore It1 Other1)"],
      ["WB25"], other=True),
    P(39, "pete_envies_although_successful", "He1", ["Pete", "Martin"],
      ENVY + [";; 'although he is very successful'.",
              "(concessiveAttribute Envy1 He1 Successful)"], ["WB60"]),
    P(40, "pete_envies_because_successful", "He1", ["Pete", "Martin"],
      ENVY + [";; 'because he is very successful'.",
              "(reasonAttribute Envy1 He1 Successful)"], ["WB60"]),
    P(41, "bullies_punished", "Them1", ["OlderStudents1", "YoungerStudents1"],
      BULLY + [";; 'so we punished them'.", "(instance Punish1 Punishing)",
               "(agent Punish1 We1)", "(patient Punish1 Them1)", "(causes Bully1 Punish1)"],
      ["WB31"]),
    P(42, "victims_rescued", "Them1", ["OlderStudents1", "YoungerStudents1"],
      BULLY + [";; 'so we rescued them'.", "(instance Rescue1 Rescuing)",
               "(agent Rescue1 We1)", "(patient Rescue1 Them1)", "(causes Bully1 Rescue1)"],
      ["WB31"]),
    P(43, "bottle_empty", "It1", ["Bottle1", "Cup1"],
      POUR + [";; 'until it was empty'.", "(reasonAttribute Pour1 It1 ContainerEmpty)"],
      ["WB32"]),
    P(44, "cup_full", "It1", ["Bottle1", "Cup1"],
      POUR + [";; 'until it was full'.", "(reasonAttribute Pour1 It1 ContainerFull)"],
      ["WB32"]),
    P(45, "susan_nosy", "She1", ["Susan", "Ann"],
      NOSY + [";; 'because she is nosy'.", "(reasonAttribute Learn1 She1 Nosy)"], ["WB33"]),
    P(46, "ann_indiscreet", "She1", ["Susan", "Ann"],
      NOSY + [";; 'because she is indiscreet'.", "(reasonAttribute Learn1 She1 Indiscreet)"],
      ["WB33"]),
    P(47, "sid_couldnt_convince", "He1", ["Sid", "Mark"],
      THEORY + [";; 'but he couldn't convince him'.", "(instance Convince1 Persuading)",
                "(subProcess Convince1 Explain1)", "(agent Convince1 He1)",
                "(destination Convince1 Him1)", "(manner Convince1 ProcessFailure)"],
      ["WB34"]),
    P(48, "mark_couldnt_understand", "He1", ["Sid", "Mark"],
      THEORY + [";; 'but he couldn't understand him'.", "(instance Understand1 Interpreting)",
                "(agent Understand1 He1)", "(patient Understand1 Explain1)",
                "(manner Understand1 ProcessFailure)"], ["WB34"]),
    P(49, "susan_knew_so_told", "She1", ["Susan", "Ann"],
      ACCIDENT + [";; 'so she told her about it'.", "(causes Learn1 Tell1)"], ["WB35"]),
    P(50, "susan_knew_because_told", "She1", ["Susan", "Ann"],
      ACCIDENT + [";; 'because she told her about it'.", "(causes Tell1 Learn1)"], ["WB35"]),
    P(51, "joe_30_years_younger", "He1", ["Joe", "Uncle1"],
      TENNIS + [";; 'even though he is 30 years younger'.", "(older Other1 He1)"],
      ["WB36", "WB37"], other=True),
    P(52, "uncle_30_years_older", "He1", ["Joe", "Uncle1"],
      TENNIS + [";; 'even though he is 30 years older'.", "(older He1 Other1)"],
      ["WB36", "WB37"], other=True),
    P(53, "painting_right_of_bookcase", "It1", ["Painting1", "Oak1"],
      PAINTING + ["(instance Bookcase1 Bookcase)", "(located Bookcase1 Room1)",
                  ";; 'It is to the right of the bookcase'.",
                  "(orientation It1 Bookcase1 Right)"], ["WB38", "WB39"]),
    P(54, "oak_right_of_house", "It1", ["Painting1", "Oak1"],
      PAINTING + ["(instance House1 House)",
                  ";; 'It is to the right of a house'.",
                  "(orientation It1 House1 Right)"], ["WB39", "WB40"]),
    P(55, "see_garden_through_gap", "It1", ["Gap1", "Wall1"],
      GAP + [";; An ordinary wall: not transparent (SUMO allows transparent walls,",
             ";; e.g. a Solarium's, so this is a fact of the scene, not a rule).",
             "(not (attribute Wall1 Transparent))",
             ";; 'You can see the garden through it'.", "(seenThrough See1 It1)"],
      ["WB41", "WB43"]),
    P(56, "see_garden_behind_wall", "It1", ["Gap1", "Wall1"],
      GAP + [";; 'You can see the garden behind it'.", "(orientation Garden1 It1 Behind)"],
      ["WB44"]),
    P(57, "drain_cleaned", "It1", ["Drain1", "Hair1"],
      DRAIN + [";; 'It has to be cleaned'.", "(instance Clean1 Cleaning)",
               "(patient Clean1 It1)"], ["WB61"]),
    P(58, "hair_removed", "It1", ["Drain1", "Hair1"],
      DRAIN + [";; 'It has to be removed'.", "(instance Remove1 Removing)",
               "(patient Remove1 It1)", "(origin Remove1 Drain1)"], ["WB61"]),
    P(59, "meeting_was_short", "It1", ["Meeting1", "Train1"],
      MEETING + [";; 'Luckily, it was short, so it worked out'.",
                 "(reasonAttribute Board1 It1 Brief)"], ["WB59"]),
    P(60, "train_was_delayed", "It1", ["Meeting1", "Train1"],
      MEETING + [";; 'Luckily, it was delayed, so it worked out'.",
                 "(reasonAttribute Board1 It1 Delayed)"], ["WB59"]),
    P(61, "cant_see_around_pillar", "It1", ["Pillar1", "Stage1"],
      PILLAR + ["(patient See1 Stage1)", ";; 'I can't see around it'.",
                "(seenAround See1 It1)"], ["WB45", "WB46"]),
    P(62, "cant_see_stage", "It1", ["Pillar1", "Stage1"],
      PILLAR + [";; 'I can't see it'.", "(patient See1 It1)"], ["WB47"]),
    P(63, "cant_hear_announcement", "It1", ["Announcement1", "Subway1"],
      SUBWAY + [";; 'I couldn't hear it'.", "(patient Hear1 It1)"], ["WB49"]),
    P(64, "cant_hear_over_subway", "It1", ["Announcement1", "Subway1"],
      SUBWAY + [";; 'I couldn't hear over it'.", "(patient Hear1 Announcement1)",
                "(heardOver Hear1 It1)"], ["WB48"]),
    P(65, "concert_continued_but", "It1", ["Concert1", "Rain1"],
      CONCERT + [";; 'but it continued': it went on in spite of the rain.",
                 "(inSpiteOf It1 Rain1)"], ["WB50"]),
    P(66, "rain_continued_and", "It1", ["Concert1", "Rain1"],
      CONCERT + [";; 'and it continued': no contrast with the rain's starting.",
                 "(not (inSpiteOf It1 Rain1))"], ["WB51"]),
    P(67, "rag_in_trash", "It1", ["Rag1", "Knife1"],
      RAG + [";; 'then I put it in the trash'.", "(instance Trash1 WasteContainer)",
             "(destination Put1 Trash1)"], ["WB53"]),
    P(68, "knife_in_drawer", "It1", ["Rag1", "Knife1"],
      RAG + [";; 'then I put it in the drawer'.", "(instance Drawer1 Compartment)",
             "(destination Put1 Drawer1)"], ["WB52", "WB53"]),
    P(69, "ann_asked_because_forgot", "She1", ["Ann", "Mary"],
      LIBRARY + [";; 'because she had forgotten'.", "(causes Forget1 Question1)"], ["WB54"]),
    P(70, "ann_asked_but_mary_forgot", "She1", ["Ann", "Mary"],
      LIBRARY + [";; 'but she had forgotten': the forgetting stood in the way of an answer.",
                 "(hinders Forget1 Answering)"], ["WB54"]),
    P(71, "bottle_handy", "It1", ["Bottle1", "Backpack1"],
      BACKPACK + [";; 'so that it would be handy'.",
                  "(reasonAttribute Remove1 It1 Accessible)"], ["WB55"]),
    P(72, "backpack_lighter", "It1", ["Bottle1", "Backpack1"],
      BACKPACK + [";; 'so that it would be lighter'.",
                  "(reasonAttribute Remove1 It1 Lightened)"], ["WB55"]),
    P(73, "pot_too_tall", "It1", ["Pot1", "Shelf1"],
      POT + [";; 'because it was too tall'.", "(reasonAttribute Put1 It1 Tall)"],
      ["WB03", "WB05"]),
    P(74, "shelf_too_high", "It1", ["Pot1", "Shelf1"],
      POT + [";; 'because it was too high'.", "(reasonAttribute Put1 It1 HighlyPlaced)"],
      ["WB04", "WB05"]),
    P(75, "map_very_good", "It1", ["Map1", "Building1"],
      MAP + [";; 'it is very good'.", "(reasonAttribute Expect1 It1 HighQuality)"], ["WB56"]),
    P(76, "building_very_famous", "It1", ["Map1", "Building1"],
      MAP + [";; 'it is very famous'.", "(reasonAttribute Expect1 It1 Famous)"], ["WB56"]),
    P(77, "bob_generous", "He1", ["Bob", "Charlie"],
      PAY + [";; 'He is very generous': his generosity explains the payment.",
             "(reasonAttribute Pay1 He1 Generous)"], ["WB57"]),
    P(78, "charlie_grateful", "He1", ["Bob", "Charlie"],
      PAY + [";; 'He is very grateful': the payment made him grateful.",
             "(resultAttribute Pay1 He1 Gratitude)"], ["WB57"]),
    P(79, "bob_hurt", "He1", ["Bob", "Charlie"],
      PAY_IGNORE + [";; 'He is very hurt': Charlie's behavior hurt him.",
                    "(resultAttribute Ignore1 He1 Sadness)"], ["WB58"]),
    P(80, "charlie_ungrateful", "He1", ["Bob", "Charlie"],
      PAY_IGNORE + [";; 'He is very ungrateful': ingratitude explains the behavior.",
                    "(reasonAttribute Ignore1 He1 Ungrateful)"], ["WB58"]),
]
