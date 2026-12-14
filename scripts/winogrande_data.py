"""WinoGrande sample (data/winogrande_sample.json) and its SUMO formalizations.

The format is that of winograd_data.py: n is the sentence's number in the
sample (WGnnn), and pron is the constant that stands for the blank (_).

Many WinoGrande sentences contrast two people or things and give a reason in
terms of a quality one of them has more of ("Cynthia had to pee but Betty did
not, as _ had a very small bladder").  These are stated with SUMO's
greaterThanByQuality: the main clause says which candidate has more of one
quality, the blank's clause that the blank has more (or less) of another than
Other1, the candidate the blank does not refer to.  Rule WB160 connects the two
qualities through a qualityCorrelation or qualityAnticorrelation fact of
background.kif.
"""


def P(n, slug, pron, cands, facts, rules, other=False, relabel=None):
    """relabel: why WinoGrande's answer is judged wrong; the test then asks for
    the other candidate."""
    return dict(n=n, slug=slug, pron=pron, cands=cands, facts=facts, rules=rules, other=other,
                relabel=relabel)


# --------------------------------------------------------------- shared facts
BLADDER = ["(instance Cynthia Woman)", "(instance Betty Woman)",
           ";; Each drank one large coffee.",
           "(instance Coffee1 Coffee)", "(instance Drink1 Drinking)", "(agent Drink1 Cynthia)",
           "(patient Drink1 Coffee1)",
           "(instance Coffee2 Coffee)", "(instance Drink2 Drinking)", "(agent Drink2 Betty)",
           "(patient Drink2 Coffee2)",
           ";; 'Cynthia had to pee ... but Betty did not'.",
           "(greaterThanByQuality Cynthia Betty UrinaryUrgency)"]

LIQUOR = ["(instance Monica Woman)", "(instance Felicia Woman)",
          ";; 'Monica really enjoys a vodka drink, but Felicia prefers whiskey'.",
          "(greaterThanByQuality Monica Felicia LikingForVodka)",
          "(greaterThanByQuality Felicia Monica LikingForWhiskey)"]

DRYWALL = ["(instance Kenneth Man)", "(instance Jeffrey Man)",
           "(instance House1 House)", "(possesses Jeffrey House1)",
           ";; 'Kenneth is accused of destroying drywall in Jeffrey's house': the",
           ";; accusation is taken as true.",
           "(instance Wall1 Wall)", "(part Wall1 House1)",
           "(instance Damage1 Damaging)", "(agent Damage1 Kenneth)", "(patient Damage1 Wall1)"]

GUN = ["(instance Gun1 Gun)", "(instance Cloth1 Fabric)",
       ";; 'My gun was inspected with a cloth'.",
       "(instance Inspect1 Investigating)", "(patient Inspect1 Gun1)",
       "(instrument Inspect1 Cloth1)"]

SKIN = ["(instance Kenneth Man)", "(instance Craig Man)"]

PUBLISH = ["(instance Craig Man)", "(instance Lawrence Man)",
           ";; 'Craig was all about self-publishing his first album, but a PRO rep",
           ";; Lawrence advised against it'.",
           "(greaterThanByQuality Craig Lawrence SupportForSelfPublishing)"]

GUIDEDOG = ["(instance Jennifer Woman)", "(instance Mary Woman)",
            ";; 'Jennifer got about with a seeing-eye dog but Mary did not'.",
            "(greaterThanByQuality Jennifer Mary RelianceOnGuideDog)"]

SHIRT = ["(instance Felicia Woman)", "(instance Mary Woman)",
         "(instance Shirt1 Shirt)", "(possesses Mary Shirt1)",
         ";; 'Felicia burned Mary's shirt while ironing it'.",
         "(instance Iron1 Ironing)", "(agent Iron1 Felicia)", "(patient Iron1 Shirt1)",
         "(instance Burn1 Damaging)", "(agent Burn1 Felicia)", "(patient Burn1 Shirt1)",
         "(instance Manager1 Human)"]

CERVIX = ["(instance Tool1 Device)", "(instance Cervix1 BodyPart)",
          ";; 'the scanning tool could not get through the cervix'.",
          "(instance Move1 Translocation)", "(patient Move1 Tool1)", "(path Move1 Cervix1)",
          "(manner Move1 ProcessFailure)"]

ROOMS = ["(instance LivingRoom1 Room)", "(instance Kitchen1 Kitchen)",
         ";; 'The living room was cleaner than the kitchen'.",
         "(greaterThanByQuality LivingRoom1 Kitchen1 Cleanliness)"]

PAN = ["(instance Jennifer Woman)", "(instance Sarah Woman)", "(instance Pan1 PotOrPan)",
       ";; 'Jennifer returned the pan to Sarah'.",
       "(instance Return1 Giving)", "(agent Return1 Jennifer)", "(destination Return1 Sarah)",
       "(patient Return1 Pan1)"]

BREAKFAST = ["(instance Speaker1 Human)", "(instance Omelet1 Omelette)",
             "(instance HashBrown1 CookedDish)",
             ";; 'We didn't get the biscuits this morning, so I ordered an omelet instead",
             ";; of a hash brown'.",
             "(greaterThanByQuality Omelet1 HashBrown1 ChoiceWhenHungry)"]

TREASURE = ["(instance Seekers1 GroupOfPeople)", "(instance Chest1 ContainerChest)",
            "(instance Path1 Trail)", "(located Chest1 Path1)",
            ";; 'the treasure chest was found easily on the path'.",
            "(instance Find1 Discovering)", "(agent Find1 Seekers1)", "(patient Find1 Chest1)"]

PIERCING = ["(instance Piercer1 Woman)", "(instance Customer1 Man)",
            "(instance Tongue1 Tongue)", "(part Tongue1 Customer1)",
            "(instance Nose1 Nose)", "(part Nose1 Customer1)",
            ";; 'pierced the customer's tongue with a needle before piercing his nose'.",
            "(greaterThanByQuality Tongue1 Nose1 EarlinessOfTreatment)"]

EATING_OUT = ["(instance Patricia Woman)", "(instance Carrie Woman)",
              ";; 'Patricia goes to a restaurant very often but Carrie rarely goes to one'.",
              "(greaterThanByQuality Patricia Carrie FrequencyOfEatingOut)"]

INTRODUCTION = ["(instance Neil Man)", "(instance William Man)",
                "(instance Friends1 GroupOfPeople)",
                ";; 'Neil introduced William, who is very shy, to his friends'.",
                "(instance Introduce1 Communication)", "(agent Introduce1 Neil)",
                "(refers Introduce1 William)", "(destination Introduce1 Friends1)",
                "(greaterThanByQuality William Neil Shyness)"]

LAUGH = ["(instance Steven Man)", "(instance Robert Man)",
         "(instance Shirt1 Shirt)", "(possesses Steven Shirt1)",
         ";; 'When Steven found that their T-shirt had shrunk in the laundry'.",
         "(instance Find1 Discovering)", "(agent Find1 Steven)", "(patient Find1 Shirt1)",
         ";; 'Robert's first reaction was to laugh'.",
         "(instance Laugh1 Laughing)", "(agent Laugh1 Robert)", "(refers Laugh1 Find1)"]

ALLERGY = ["(instance Aaron Man)", "(instance Dennis Man)",
           ";; 'Aaron didn't know Dennis had a peanut allergy': an allergy to the",
           ";; protein in peanuts ((allergic Dennis Groundnut) contradicts SUMO: allergic",
           ";; takes a class of Substance, and a groundnut is a CorpuscularObject).",
           "(allergic Dennis PeanutProtein)",
           ";; 'peanut chicken': a dish of chicken with peanuts.",
           "(instance Dish1 CookedDish)", "(instance Chicken1 ChickenMeat)", "(part Chicken1 Dish1)",
           "(instance Peanut1 Groundnut)", "(part Peanut1 Dish1)",
           ";; 'an ambulance was called'.",
           "(instance Ambulance1 Ambulance)", "(instance Call1 Telephoning)",
           "(refers Call1 Ambulance1)"]

VIRUS = ["(instance Clothes1 Clothing)", "(instance Walls1 Wall)",
         ";; 'The virus stuck to the clothes better than it stuck to the walls'.",
         "(greaterThanByQuality Clothes1 Walls1 VirusAdhesion)"]

HEARTBREAK = ["(instance Girl1 Girl)", "(instance Leslie Man)", "(instance Kenneth Man)",
              ";; 'The girl broke Leslie's heart but not Kenneth's'.",
              "(greaterThanByQuality Leslie Kenneth Heartbreak)"]

TREE = ["(instance Ian Man)", "(instance Ryan Man)", "(instance Tree1 Plant)",
        ";; 'Ian laughs at Ryan because of the small Christmas tree they picked out'.",
        "(instance Laugh2 Laughing)", "(agent Laugh2 Ian)", "(patient Laugh2 Ryan)",
        "(refers Laugh2 Tree1)",
        "(greaterThanByQuality Ryan Ian ApprovalOfSmallTree)"]

PAINT = ["(instance Chairs1 Chair)", "(instance Tables1 Table)",
         ";; 'Paint was applied to the chairs but not the tables'.",
         "(instance Paint1 Painting)", "(patient Paint1 Chairs1)",
         "(greaterThanByQuality Chairs1 Tables1 Repainting)"]

TRAUMA = ["(instance Nick Man)", "(instance Ian Man)",
          ";; 'Nick struggled with unresolved trauma that Ian couldn't understand'.",
          "(greaterThanByQuality Nick Ian PsychologicalTrauma)"]

GREETING = ["(instance Derrick Man)", "(instance Craig Man)",
            ";; 'Derrick greeted Craig at the event but he did not respond to him'.",
            "(instance Greet1 Greeting)", "(agent Greet1 Derrick)", "(destination Greet1 Craig)",
            "(greaterThanByQuality Craig Derrick Aloofness)"]

READING = ["(instance Speaker1 Human)", "(instance Story1 NarrativeText)",
           "(instance Class1 EducationalProcess)",
           ";; 'I had to read an entire story for class tomorrow'.",
           "(instance Read1 Reading)", "(agent Read1 Speaker1)", "(patient Read1 Story1)",
           "(earlier (WhenFn Read1) (WhenFn Class1))"]

CLEANING = ["(instance Maria Woman)", "(instance Katrina Woman)",
            ";; 'Maria planned to spring clean this weekend and told Katrina they should",
            ";; help too'.",
            "(instance Clean1 Cleaning)", "(agent Clean1 Maria)",
            "(instance Help1 Helping)", "(destination Help1 Maria)", "(refers Help1 Clean1)",
            "(instance Ask1 Requesting)", "(agent Ask1 Maria)", "(destination Ask1 Katrina)",
            "(refers Ask1 Help1)",
            "(greaterThanByQuality Maria Katrina EagernessToClean)"]

CHESS = ["(instance Angela Woman)", "(instance Rebecca Woman)",
         ";; 'The game of chess was easy to play for Angela but not Rebecca'.",
         "(greaterThanByQuality Angela Rebecca EaseAtChess)"]

PHO = ["(instance Pho1 Soup)", "(instance Cilantro1 Cilantro)", "(instance Beef1 Beef)",
       ";; 'Pho needs cilantro and beef to be tasty'.",
       "(part Cilantro1 Pho1)", "(part Beef1 Pho1)"]

CANDLES = ["(instance Candles1 Candle)", "(instance Oranges1 OrangeFruit)",
           ";; 'bought candles to put in the oranges, the candles did not fit'.",
           "(instance Insert2 Inserting)", "(patient Insert2 Candles1)",
           "(destination Insert2 Oranges1)", "(manner Insert2 ProcessFailure)"]

TOOLS = ["(instance John Man)", "(instance Hammer1 Hammer)", "(instance Screwdriver1 Screwdriver)",
         ";; 'At the estate sale, John saw the hammer was more affordable than the",
         ";; screwdriver'.",
         "(greaterThanByQuality Hammer1 Screwdriver1 Affordability)"]

COURT = ["(instance Christine Woman)", "(instance Samantha Woman)",
         "(instance License1 DriversLicense)", "(instance Hearing1 JudicialProcess)",
         ";; 'Christine told Samantha at court their reasons for their expired license'.",
         "(instance Tell1 Stating)", "(agent Tell1 Christine)", "(destination Tell1 Samantha)",
         "(refers Tell1 License1)", "(subProcess Tell1 Hearing1)",
         "(greaterThanByQuality Christine Samantha AccountabilityInCourt)"]

WEDDING = ["(instance Jeffrey Man)", "(instance Hunter Man)", "(instance Wedding1 Wedding)",
           ";; 'Jeffrey asked Hunter when was the date set for the wedding'.",
           "(instance Ask2 Questioning)", "(agent Ask2 Jeffrey)", "(destination Ask2 Hunter)",
           "(refers Ask2 Wedding1)"]

LIQUOR2 = ["(instance Host1 Man)", "(instance Boss1 Human)",
           "(instance Brandy1 Brandy)", "(instance Scotch1 Whiskey)",
           ";; 'Wanting to impress his boss, the man put the brandy away and served",
           ";; scotch instead'.",
           "(greaterThanByQuality Scotch1 Brandy1 ChoiceToImpress)"]

PHONES = ["(instance Craig Man)", "(instance Logan Man)"]

IRONING = ["(instance Speaker1 Human)", "(instance Iron1 FabricIron)", "(instance Shirt2 Shirt)",
           "(possesses Speaker1 Shirt2)",
           ";; 'I don't want to use that iron on my new shirt'.",
           "(instance Use1 Ironing)", "(instrument Use1 Iron1)", "(patient Use1 Shirt2)",
           "(instance Refuse1 Refusing)", "(agent Refuse1 Speaker1)", "(patient Refuse1 Use1)"]

INTERVIEW = ["(instance Patricia Woman)", "(instance Victoria Woman)",
             ";; 'Patricia was called back for a second interview but not Victoria'.",
             "(greaterThanByQuality Patricia Victoria SuccessInJobApplication)"]

VEST = ["(instance Rachel Woman)", "(instance Kayla Woman)",
        "(instance Vest1 Clothing)", "(possesses Kayla Vest1)",
        ";; 'Rachel touches the cool looking bulletproof vest of Kayla'.",
        "(instance Touch1 Touching)", "(agent Touch1 Rachel)", "(patient Touch1 Vest1)",
        "(greaterThanByQuality Kayla Rachel BodyArmorUse)"]

POSTURE = ["(instance Megan Woman)", "(instance Lindsey Woman)"]

DEODORANT = ["(instance Megan Woman)", "(instance Jessica Woman)",
             "(instance Deodorant1 Artifact)", "(possesses Jessica Deodorant1)",
             ";; 'Megan forgot to buy deodorant at the store so they borrowed Jessica's",
             ";; deodorant'.",
             "(instance Borrow3 Borrowing)", "(agent Borrow3 Megan)", "(patient Borrow3 Deodorant1)"]

PATCHES = ["(instance Elena Woman)", "(instance Jessica Woman)",
           "(instance Pants1 Trousers)", "(possesses Jessica Pants1)",
           ";; 'Elena was asked by Jessica to put patches in the holes in her pants'.",
           "(instance Mend1 Repairing)", "(patient Mend1 Pants1)",
           "(instance Ask3 Requesting)", "(agent Ask3 Jessica)", "(destination Ask3 Elena)",
           "(refers Ask3 Mend1)", "(agent Mend1 Elena)",
           "(instance Patches1 Fabric)", "(instrument Mend1 Patches1)"]

SWAP = ("WinoGrande's labels for WG045 and WG046 appear swapped: Ian, who cannot "
        "understand Nick's trauma, is the one who never experienced childhood abuse.")

PROBLEMS = [
    P(1, "small_bladder", "She1", ["Cynthia", "Betty"],
      BLADDER + [";; 'as she had a very small bladder': Other1's bladder is larger.",
                 "(greaterThanByQuality Other1 She1 BladderCapacity)"], ["WB160", "WB161"], other=True),
    P(2, "big_bladder", "She1", ["Cynthia", "Betty"],
      BLADDER + [";; 'as she had a very big bladder'.",
                 "(greaterThanByQuality She1 Other1 BladderCapacity)"], ["WB160", "WB161"], other=True),
    P(3, "likes_clear_liquors", "She1", ["Monica", "Felicia"],
      LIQUOR + [";; 'because she likes clear liquors' (more than Other1 does).",
                "(greaterThanByQuality She1 Other1 LikingForClearLiquor)"], ["WB160", "WB162"],
      other=True),
    P(4, "likes_dark_liquors", "She1", ["Monica", "Felicia"],
      LIQUOR + [";; 'because she likes dark liquors'.",
                "(greaterThanByQuality She1 Other1 LikingForDarkLiquor)"], ["WB160", "WB162"],
      other=True),
    P(5, "renting_the_house", "He1", ["Kenneth", "Jeffrey"],
      DRYWALL + [";; 'he is renting the house'.",
                 "(instance Rent1 Renting)", "(agent Rent1 He1)", "(patient Rent1 House1)"],
      ["WB163"]),
    P(6, "leasing_out_the_house", "He1", ["Kenneth", "Jeffrey"],
      DRYWALL + [";; 'he is leasing out the house'.",
                 "(instance Lease1 Lending)", "(agent Lease1 He1)", "(patient Lease1 House1)"],
      ["WB163"]),
    P(7, "cloth_was_soft", "It1", ["Cloth1", "Gun1"],
      GUN + [";; 'The cloth was soft'.", "(attribute It1 Pliable)"], ["WB164"]),
    P(8, "gun_was_hard", "It1", ["Cloth1", "Gun1"],
      GUN + [";; 'The gun was hard'.", "(attribute It1 Rigid)"], ["WB164"]),
    P(9, "worse_skin_more_moisturizer", "He1", ["Kenneth", "Craig"],
      SKIN + [";; 'Kenneth had worse skin than Craig'.",
              "(greaterThanByQuality Craig Kenneth SkinHealth)",
              ";; 'so he had to use more of the moisturizer'.",
              "(greaterThanByQuality He1 Other1 MoisturizerUse)"], ["WB160", "WB165"], other=True),
    P(10, "better_skin_more_moisturizer", "He1", ["Kenneth", "Craig"],
      SKIN + [";; 'Kenneth had better skin than Craig'.",
              "(greaterThanByQuality Kenneth Craig SkinHealth)",
              ";; 'so he had to use more of the moisturizer'.",
              "(greaterThanByQuality He1 Other1 MoisturizerUse)"], ["WB160", "WB165"], other=True),
    P(11, "hands_on_publishing", "He1", ["Craig", "Lawrence"],
      PUBLISH + [";; 'He advocated for a very hands-on approach to publishing'.",
                 "(greaterThanByQuality He1 Other1 SupportForHandsOnPublishing)"],
      ["WB160", "WB166"], other=True),
    P(12, "hands_off_publishing", "He1", ["Craig", "Lawrence"],
      PUBLISH + [";; 'He advocated for a very hands-off approach to publishing'.",
                 "(greaterThanByQuality Other1 He1 SupportForHandsOnPublishing)"],
      ["WB160", "WB166"], other=True),
    P(13, "she_was_blind", "She1", ["Jennifer", "Mary"],
      GUIDEDOG + [";; 'because she was blind' (and the other was not).",
                  "(greaterThanByQuality She1 Other1 VisualImpairment)"], ["WB160", "WB167"],
      other=True),
    P(14, "she_was_sighted", "She1", ["Jennifer", "Mary"],
      GUIDEDOG + [";; 'because she was sighted'.",
                  "(greaterThanByQuality Other1 She1 VisualImpairment)"], ["WB160", "WB167"],
      other=True),
    P(15, "manager_wrote_her_up", "She1", ["Felicia", "Mary"],
      SHIRT + [";; 'so the manager wrote her up'.",
               "(instance WriteUp1 Punishing)", "(agent WriteUp1 Manager1)",
               "(destination WriteUp1 She1)", "(causes Burn1 WriteUp1)"], ["WB168"]),
    P(16, "manager_gave_her_a_refund", "She1", ["Felicia", "Mary"],
      SHIRT + [";; 'so the manager gave her a refund'.",
               "(instance Refund1 Giving)", "(agent Refund1 Manager1)",
               "(destination Refund1 She1)", "(causes Burn1 Refund1)"], ["WB168"]),
    P(17, "cervix_too_small", "It1", ["Cervix1", "Tool1"],
      CERVIX + [";; 'because the cervix was too small' (for the tool to pass: narrow).",
                "(reasonAttribute Move1 It1 Narrow)"], ["WB119"]),
    P(18, "tool_too_big", "It1", ["Cervix1", "Tool1"],
      CERVIX + [";; 'because the tool was too big' (to pass: wide).",
                "(reasonAttribute Move1 It1 Wide)"], ["WB119"]),
    P(19, "less_time_in_living_room", "It1", ["LivingRoom1", "Kitchen1"],
      ROOMS + [";; 'because we spend less time in it'.",
               "(greaterThanByQuality Other1 It1 TimeSpentIn)"], ["WB160", "WB169"], other=True),
    P(20, "more_time_in_kitchen", "It1", ["LivingRoom1", "Kitchen1"],
      ROOMS + [";; 'because we spend more time in it'.",
               "(greaterThanByQuality It1 Other1 TimeSpentIn)"], ["WB160", "WB169"], other=True),
    P(21, "borrowed_the_pan", "She1", ["Jennifer", "Sarah"],
      PAN + [";; 'because she had borrowed it from her for the potluck party'.",
             "(instance Borrow1 Borrowing)", "(agent Borrow1 She1)", "(patient Borrow1 Pan1)",
             "(causes Borrow1 Return1)"], ["WB170"]),
    P(22, "loaned_the_pan", "She1", ["Jennifer", "Sarah"],
      PAN + [";; 'because she had loaned it to her for the potluck party'.",
             "(instance Loan1 Lending)", "(agent Loan1 She1)", "(patient Loan1 Pan1)",
             "(causes Loan1 Return1)"], ["WB170"]),
    P(23, "omelet_makes_me_full", "It1", ["Omelet1", "HashBrown1"],
      BREAKFAST + [";; 'as it would make me full' (more than Other1 would).",
                   "(greaterThanByQuality It1 Other1 Satiety)"], ["WB160", "WB171"], other=True),
    P(24, "hash_brown_makes_me_hungry", "It1", ["Omelet1", "HashBrown1"],
      BREAKFAST + [";; 'as it would make me hungry' (it is less filling).",
                   "(greaterThanByQuality Other1 It1 Satiety)"], ["WB160", "WB171"], other=True),
    P(25, "chest_was_big", "It1", ["Chest1", "Path1"],
      TREASURE + [";; 'because the chest was big'.", "(reasonAttribute Find1 It1 Large)"],
      ["WB172"]),
    P(26, "path_was_short", "It1", ["Chest1", "Path1"],
      TREASURE + [";; 'because the path was short'.", "(reasonAttribute Find1 It1 Short)"],
      ["WB172"]),
    P(27, "tongue_was_numb", "It1", ["Tongue1", "Nose1"],
      PIERCING + [";; 'because the tongue was numb'.",
                  "(greaterThanByQuality It1 Other1 Numbness)"], ["WB160", "WB173"], other=True),
    P(28, "nose_still_sensitive", "It1", ["Tongue1", "Nose1"],
      PIERCING + [";; 'because the nose was still sensitive'.",
                  "(greaterThanByQuality It1 Other1 Sensitivity)"], ["WB160", "WB173"],
      other=True),
    P(29, "bad_cook_eats_out", "She1", ["Patricia", "Carrie"],
      EATING_OUT + [";; 'because she is a very bad cook'.",
                    "(greaterThanByQuality Other1 She1 CookingSkill)"], ["WB160", "WB174"],
      other=True),
    P(30, "good_cook_stays_in", "She1", ["Patricia", "Carrie"],
      EATING_OUT + [";; 'because she is a very good cook'.",
                    "(greaterThanByQuality She1 Other1 CookingSkill)"], ["WB160", "WB174"],
      other=True),
    P(31, "neil_embarrassing", "He1", ["Neil", "William"],
      INTRODUCTION + [";; 'but he was being very embarrassing'.",
                      "(greaterThanByQuality He1 Other1 EmbarrassingBehavior)"],
      ["WB160", "WB175"], other=True),
    P(32, "william_quiet", "He1", ["Neil", "William"],
      INTRODUCTION + [";; 'but he was being very quiet'.",
                      "(greaterThanByQuality He1 Other1 Quietness)"], ["WB160", "WB175"],
      other=True),
    P(33, "steven_became_angry", "He1", ["Steven", "Robert"],
      LAUGH + [";; 'and he then became angry'.", "(resultAttribute Laugh1 He1 Anger)"],
      ["WB176"]),
    P(34, "robert_became_apologetic", "He1", ["Steven", "Robert"],
      LAUGH + [";; 'and he became apologetic'.",
               "(instance Apology1 Apologizing)", "(agent Apology1 He1)",
               "(refers Apology1 Laugh1)"], ["WB154"]),
    P(35, "aaron_made_peanut_chicken", "He1", ["Aaron", "Dennis"],
      ALLERGY + [";; 'when he made peanut chicken'.",
                 "(instance Cook1 Cooking)", "(agent Cook1 He1)", "(result Cook1 Dish1)",
                 "(causes Cook1 Call1)"], ["WB177"]),
    P(36, "dennis_ate_peanut_chicken", "He1", ["Aaron", "Dennis"],
      ALLERGY + [";; 'when he ate peanut chicken'.",
                 "(instance Eat1 Eating)", "(agent Eat1 He1)", "(patient Eat1 Dish1)",
                 "(causes Eat1 Call1)"], ["WB177"]),
    P(37, "walls_more_deterrents", "They1", ["Walls1", "Clothes1"],
      VIRUS + [";; 'because the walls had more deterrents on them'.",
               "(greaterThanByQuality They1 Other1 AntiviralDeterrence)"], ["WB160", "WB178"],
      other=True),
    P(38, "clothes_less_deterrents", "They1", ["Walls1", "Clothes1"],
      VIRUS + [";; 'because the clothes had less deterrents on them'.",
               "(greaterThanByQuality Other1 They1 AntiviralDeterrence)"], ["WB160", "WB178"],
      other=True),
    P(39, "leslie_was_in_love", "He1", ["Leslie", "Kenneth"],
      HEARTBREAK + [";; 'because he used to be in love with her'.",
                    "(greaterThanByQuality He1 Other1 RomanticLove)"], ["WB160", "WB179"],
      other=True),
    P(40, "kenneth_never_in_love", "He1", ["Leslie", "Kenneth"],
      HEARTBREAK + [";; 'because he was never in love with her'.",
                    "(greaterThanByQuality Other1 He1 RomanticLove)"], ["WB160", "WB179"],
      other=True),
    P(41, "ian_wants_six_foot_tree", "He1", ["Ian", "Ryan"],
      TREE + [";; 'He wants a six foot tree'.",
              "(greaterThanByQuality He1 Other1 PreferredTreeSize)"], ["WB160", "WB180"],
      other=True),
    P(42, "ryan_wants_table_top_tree", "He1", ["Ian", "Ryan"],
      TREE + [";; 'He wants a table top tree'.",
              "(greaterThanByQuality Other1 He1 PreferredTreeSize)"], ["WB160", "WB180"],
      other=True),
    P(43, "chairs_were_old", "They1", ["Chairs1", "Tables1"],
      PAINT + [";; 'since the chairs were old'.",
               "(greaterThanByQuality They1 Other1 Oldness)"], ["WB160", "WB181"], other=True),
    P(44, "tables_were_new", "They1", ["Chairs1", "Tables1"],
      PAINT + [";; 'since the tables were new'.",
               "(greaterThanByQuality Other1 They1 Oldness)"], ["WB160", "WB181"], other=True),
    P(45, "ian_never_abused", "He1", ["Nick", "Ian"],
      TRAUMA + [";; 'since he had never experienced childhood abuse'.",
                "(greaterThanByQuality Other1 He1 ChildhoodAbuse)"], ["WB160", "WB182"],
      other=True, relabel=SWAP),
    P(46, "nick_frequently_abused", "He1", ["Nick", "Ian"],
      TRAUMA + [";; 'since he had frequently experienced childhood abuse'.",
                "(greaterThanByQuality He1 Other1 ChildhoodAbuse)"], ["WB160", "WB182"],
      other=True, relabel=SWAP),
    P(47, "derrick_is_humble", "He1", ["Derrick", "Craig"],
      GREETING + [";; 'because he is humble'.",
                  "(greaterThanByQuality He1 Other1 Humility)"], ["WB160", "WB183"], other=True),
    P(48, "craig_is_arrogant", "He1", ["Derrick", "Craig"],
      GREETING + [";; 'because he is arrogant'.",
                  "(greaterThanByQuality He1 Other1 Arrogance)"], ["WB160", "WB183"], other=True),
    P(49, "story_was_short", "It1", ["Story1", "Class1"],
      READING + [";; 'Luckily, the story was short'.", "(attribute It1 Short)"], ["WB188"]),
    P(50, "class_was_canceled", "It1", ["Story1", "Class1"],
      READING + [";; 'Luckily, the class was canceled'.", "(manner It1 Canceled)"], ["WB188"]),
    P(51, "maria_expected_help", "She1", ["Maria", "Katrina"],
      CLEANING + [";; 'She expected her help'.",
                  "(greaterThanByQuality She1 Other1 ExpectationOfHelp)"], ["WB160", "WB184"],
      other=True),
    P(52, "katrina_left_early", "She1", ["Maria", "Katrina"],
      CLEANING + [";; 'She purposely left home very early' (to avoid the cleaning).",
                  "(greaterThanByQuality She1 Other1 AvoidanceOfChores)"], ["WB160", "WB184"],
      other=True),
    P(53, "angela_analytical", "She1", ["Angela", "Rebecca"],
      CHESS + [";; 'because she had an analytical mind'.",
               "(greaterThanByQuality She1 Other1 AnalyticalAbility)"], ["WB160", "WB185"],
      other=True),
    P(54, "rebecca_not_analytical", "She1", ["Angela", "Rebecca"],
      CHESS + [";; 'because she did not have an analytical mind'.",
               "(greaterThanByQuality Other1 She1 AnalyticalAbility)"], ["WB160", "WB185"],
      other=True),
    P(55, "cilantro_too_bitter", "It1", ["Cilantro1", "Beef1"],
      PHO + [";; 'However, the cilantro can be too bitter' (more bitter than Other1).",
             "(greaterThanByQuality It1 Other1 Bitterness)"], ["WB186"], other=True),
    P(56, "beef_too_savory", "It1", ["Cilantro1", "Beef1"],
      PHO + [";; 'However, the beef can be too savory'.",
             "(greaterThanByQuality It1 Other1 UmamiTaste)"], ["WB186"], other=True),
    P(57, "candles_too_big", "They1", ["Candles1", "Oranges1"],
      CANDLES + [";; 'The candles were too big'.", "(reasonAttribute Insert2 They1 Large)"],
      ["WB03", "WB05"]),
    P(58, "oranges_too_small", "They1", ["Candles1", "Oranges1"],
      CANDLES + [";; 'The oranges were too small'.", "(reasonAttribute Insert2 They1 Small)"],
      ["WB04", "WB05"]),
    P(59, "hammer_was_used", "It1", ["Hammer1", "Screwdriver1"],
      TOOLS + [";; 'because the hammer was used'.",
               "(greaterThanByQuality It1 Other1 PriorUse)"], ["WB160", "WB187"], other=True),
    P(60, "screwdriver_brand_new", "It1", ["Hammer1", "Screwdriver1"],
      TOOLS + [";; 'because the screwdriver was brand new'.",
               "(greaterThanByQuality Other1 It1 PriorUse)"], ["WB160", "WB187"], other=True),
    P(61, "christine_must_attend", "She1", ["Christine", "Samantha"],
      COURT + [";; 'since she had the responsibility to attend'.",
               "(greaterThanByQuality She1 Other1 DutyToAppearInCourt)"], ["WB160", "WB189"],
      other=True),
    P(62, "samantha_must_judge", "She1", ["Christine", "Samantha"],
      COURT + [";; 'since she had the responsibility to judge'.",
               "(greaterThanByQuality She1 Other1 JudicialAuthority)"], ["WB160", "WB189"],
      other=True),
    P(63, "jeffrey_best_man", "He1", ["Jeffrey", "Hunter"],
      WEDDING + [";; 'because he was his best man'.", "(reasonAttribute Ask2 He1 BestMan)"],
      ["WB190"]),
    P(64, "hunter_getting_married", "He1", ["Jeffrey", "Hunter"],
      WEDDING + [";; 'because he was getting married'.", "(reasonAttribute Ask2 He1 Engaged)"],
      ["WB190"]),
    P(65, "brandy_was_cheap", "It1", ["Brandy1", "Scotch1"],
      LIQUOR2 + [";; 'because the brandy was cheap'.",
                 "(greaterThanByQuality Other1 It1 Price)"], ["WB160", "WB191"], other=True),
    P(66, "scotch_was_expensive", "It1", ["Brandy1", "Scotch1"],
      LIQUOR2 + [";; 'because the scotch was expensive'.",
                 "(greaterThanByQuality It1 Other1 Price)"], ["WB160", "WB191"], other=True),
    P(67, "craig_slower_more_apps", "He1", ["Craig", "Logan"],
      PHONES + [";; 'Craig had a slower running phone than Logan'.",
                "(greaterThanByQuality Logan Craig PhoneSpeed)",
                ";; 'because he had more apps running on theirs'.",
                "(greaterThanByQuality He1 Other1 AppsRunning)"], ["WB160", "WB192"], other=True),
    P(68, "logan_slower_more_apps", "He1", ["Craig", "Logan"],
      PHONES + [";; 'Craig had a faster running phone than Logan'.",
                "(greaterThanByQuality Craig Logan PhoneSpeed)",
                ";; 'because he had more apps running on theirs'.",
                "(greaterThanByQuality He1 Other1 AppsRunning)"], ["WB160", "WB192"], other=True),
    P(69, "iron_too_cheap", "It1", ["Iron1", "Shirt2"],
      IRONING + [";; 'because the iron is too cheap'.", "(reasonAttribute Refuse1 It1 Cheap)"],
      ["WB193"]),
    P(70, "shirt_too_expensive", "It1", ["Iron1", "Shirt2"],
      IRONING + [";; 'because the shirt is too expensive'.",
                 "(reasonAttribute Refuse1 It1 Expensive)"], ["WB193"]),
    P(71, "patricia_passed_check", "She1", ["Patricia", "Victoria"],
      INTERVIEW + [";; 'as she had passed the background check'.",
                   "(greaterThanByQuality She1 Other1 BackgroundCheckSuccess)"],
      ["WB160", "WB194"], other=True),
    P(72, "victoria_failed_check", "She1", ["Patricia", "Victoria"],
      INTERVIEW + [";; 'as she had failed the background check'.",
                   "(greaterThanByQuality Other1 She1 BackgroundCheckSuccess)"],
      ["WB160", "WB194"], other=True),
    P(73, "rachel_on_ride_along", "She1", ["Rachel", "Kayla"],
      VEST + [";; 'due to her being on a ride along' (a civilian accompanying police).",
              "(greaterThanByQuality Other1 She1 PoliceRole)"], ["WB160", "WB195"], other=True),
    P(74, "kayla_on_investigation", "She1", ["Rachel", "Kayla"],
      VEST + [";; 'due to her being on an investigation'.",
              "(greaterThanByQuality She1 Other1 PoliceRole)"], ["WB160", "WB195"], other=True),
    P(75, "megan_more_posture_model", "She1", ["Megan", "Lindsey"],
      POSTURE + [";; 'Megan focused more on proper posture than Lindsey'.",
                 "(greaterThanByQuality Megan Lindsey FocusOnPosture)",
                 ";; 'because she wanted to become a model'.",
                 "(greaterThanByQuality She1 Other1 ModelingAmbition)"], ["WB160", "WB196"],
      other=True),
    P(76, "megan_less_posture_model", "She1", ["Megan", "Lindsey"],
      POSTURE + [";; 'Megan focused less on proper posture than Lindsey'.",
                 "(greaterThanByQuality Lindsey Megan FocusOnPosture)",
                 ";; 'because she wanted to become a model'.",
                 "(greaterThanByQuality She1 Other1 ModelingAmbition)"], ["WB160", "WB196"],
      other=True),
    P(77, "megan_hoped_not_found_out", "She1", ["Megan", "Jessica"],
      DEODORANT + [";; 'and she hoped they never found out'.",
                   "(greaterThanByQuality She1 Other1 ConcernAboutDiscovery)"], ["WB197"],
      other=True),
    P(78, "jessica_never_found_out", "She1", ["Megan", "Jessica"],
      DEODORANT + [";; 'and she never found out'.",
                   "(greaterThanByQuality She1 Other1 UnawarenessOfBorrowing)"], ["WB197"],
      other=True),
    P(79, "elena_used_her_own", "She1", ["Elena", "Jessica"],
      PATCHES + [";; 'she used some she already had at home'.",
                 "(possesses She1 Patches1)", "(agent Mend1 She1)"], ["WB198"]),
    P(80, "jessica_gave_her_some", "She1", ["Elena", "Jessica"],
      PATCHES + [";; 'she gave her some she bought at the store'.",
                 "(instance Give2 Giving)", "(agent Give2 She1)", "(destination Give2 Other1)",
                 "(patient Give2 Patches1)"], ["WB198"], other=True),
]
