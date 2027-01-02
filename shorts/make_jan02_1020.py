import json, os
BASE=os.path.expanduser("~/workspace/projects/money-agents/shorts")
C="https://cdn.coverr.co/videos/coverr-%s/720p.mp4"
def seg(n,call,clip,start=2): return {"narration":n,"callout":call,"clip":C%clip,"clip_start":start,"crop":"center"}
def spec(slug,channel,handle,tagline,bg,accent,accent2,title,caption,pin,segs):
    d=os.path.join(BASE,slug); os.makedirs(d,exist_ok=True)
    s={"slug":slug,"channel":channel,"handle":handle,"tagline":tagline,"bg":bg,"accent":accent,"accent2":accent2,"title":title,"caption":caption,"pin_comment":pin,"segments":segs}
    json.dump(s,open(os.path.join(d,"spec.json"),"w"),indent=1)
    open(os.path.join(d,"SOURCES.md"),"w").write("# Sources\n"+"\n".join("- "+x["clip"] for x in segs)+"\nCoverr License, illustrative stock.\n")
    print(slug)

data_clips=["a-busy-worker-working-on-a-modern-laptop-2893","typing-on-a-laptop-keyboard-8013","colleagues-discussing-work-at-the-office-914","a-male-worker-conducts-a-meeting-by-showing-statistics-9981","a-young-man-showing-results-in-a-meeting-726","a-team-prepares-for-a-business-meeting-169","a-busy-worker-working-on-a-modern-laptop-2893"]
spec("2027-01-02-sumthing-data-618b-ai","SumThing Data","@SumThingData","daily data tips",[11,42,74],[46,204,113],[56,189,248],
"AI Took 80% of $618 BILLION?!",
"US startups raised a record $618.5 billion in 2026, nearly double 2025's $321.8 billion, and AI companies took about 80 percent, four of every five dollars (PitchBook early estimates via AIToolMaps, Jan 2, 2027). Footage is illustrative stock.\nFollow / subscribe / like @SumThingData for daily data tips\n#Shorts #AI #DataAnalysis #Startups #Business",
"Is AI eating all the startup money?",
[seg("AI just took eighty percent of six hundred eighteen billion dollars.",["80% OF","$618 BILLION?!"],data_clips[0],3),
seg("That is what US startups raised in twenty twenty six.",["RECORD","$618.5B"],data_clips[1],2),
seg("Nearly double the year before.",["NEARLY","DOUBLE"],data_clips[2],2),
seg("Four of every five dollars went to AI companies.",["4 OF 5","DOLLARS"],data_clips[3],2),
seg("Ten years earlier the total was eighty four billion.",["2016: ONLY","$84 BILLION"],data_clips[4],2),
seg("Even the fourth quarter alone hit ninety seven billion.",["Q4 ALONE","$96.9 BILLION"],data_clips[5],2),
seg("That is how AI took eighty percent of everything.",["80% TO AI","ONE YEAR"],data_clips[6],6)])

coupler_clips=["a-train-surrounded-by-snow-enters-a-tunnel-5227","a-moving-train-6272","hoboken-station-946","train-in-the-woods-2841","sunset-from-a-train-3777","slow-motion-of-snow-falling-on-a-bench-3906","a-train-surrounded-by-snow-enters-a-tunnel-5227"]
spec("2027-01-02-coupler-386-trains","Coupler & Cockpit","@CouplerAndCockpit","daily planes & trains",[11,42,74],[56,189,248],[245,158,11],
"386 Trains Cancelled in ONE Day?!",
"JR Hokkaido cancelled 386 trains on Jan 2, 2027, including 52 limited express and 60 airport trains, affecting about 60,000 passengers in a New Year blizzard (Meridian, Jan 2, 2027). Footage is illustrative stock.\n🚂✈️ Coupler & Cockpit merch (logo tees, CLEAR TO CROSS, PLANE vs TRAIN): https://app.amazecommerce.com/shop/couplerandcockpit\nSubscribe @CouplerAndCockpit for daily plane & train stories!\n#Shorts #Trains #Japan #Snow #Railways",
"386 trains gone — could your city cope? Merch: https://app.amazecommerce.com/shop/couplerandcockpit",
[seg("Three hundred eighty six trains were cancelled in one day.",["386 TRAINS","CANCELLED?!"],coupler_clips[0],2),
seg("A New Year blizzard slammed Hokkaido in Japan.",["HOKKAIDO","BLIZZARD"],coupler_clips[1],3),
seg("Fifty two were limited express services.",["52 LIMITED","EXPRESS"],coupler_clips[2],2),
seg("Sixty more were airport trains.",["60 AIRPORT","TRAINS"],coupler_clips[3],2),
seg("About sixty thousand passengers were affected.",["60,000 PEOPLE","AFFECTED"],coupler_clips[4],2),
seg("Two whole lines shut down all day.",["2 LINES","SHUT ALL DAY"],coupler_clips[5],2),
seg("That is how three hundred eighty six trains vanished.",["386 TRAINS","ONE DAY"],coupler_clips[6],8)])

ink_clips=["popcorn-maker-9220","popcorn-flying-from-a-box-with-a-red-background-9217","a-striped-colored-black-box-slowly-falls-and-popcorn-falls-out-3024","artist-rinsing-a-paintbrush-7377","drawing-a-portrait-1909","man-painting-a-self-portrait-2659","popcorn-maker-9220"]
spec("2027-01-02-inksprocket-chiikawa-howl","InkSprocket","@InkSprocket","daily animation facts",[20,16,48],[255,107,107],[255,199,0],
"A Cute Cat Just BEAT Howl's Castle?!",
"Chiikawa the Movie reached 19.85 billion yen and 13.6 million admissions in 157 days, passing Howl's Moving Castle at 19.6 billion yen to rank 11th all-time in Japan (Oricon via MonoScoops, Jan 2, 2027). Footage is illustrative stock.\nFollow / subscribe / like @InkSprocket for daily animation facts\n#Shorts #Animation #Anime #Chiikawa #BoxOffice",
"Did you expect Chiikawa to beat Howl?",
[seg("A cute little cat just beat Howl's Moving Castle.",["BEAT HOWL'S","CASTLE?!"],ink_clips[0],2),
seg("Chiikawa the Movie hit nineteen point eight five billion yen.",["19.85 BILLION","YEN"],ink_clips[1],2),
seg("That is thirteen point six million tickets sold.",["13.6 MILLION","TICKETS"],ink_clips[2],2),
seg("Howl finished at nineteen point six billion.",["HOWL: 19.6B","NOW BEHIND"],ink_clips[3],2),
seg("Chiikawa is now eleventh all time in Japan.",["11TH ALL-TIME","IN JAPAN"],ink_clips[4],2),
seg("It needs only about one hundred fifty million more for twenty billion.",["20 BILLION","SO CLOSE"],ink_clips[5],2),
seg("That is how a cute cat beat a Ghibli legend.",["CHIIKAWA WINS","HOWL FALLS"],ink_clips[6],5)])

math_clips=["coding-sequences-9906","a-guy-is-typing-something-on-the-whiteboard-426","a-girl-using-a-calculator-while-sitting-at-her-desk-553","coding-developer-7198","coding-on-a-laptop-2116","programming-on-a-macbook-6399","coding-sequences-9906"]
spec("2027-01-02-sumthing-math-19125-pages","SumThing Math","@SumThingMath","daily math wonders",[11,42,74],[255,199,0],[56,189,248],
"AI Wrote 19,125 Pages of Math?!",
"OpenAI released 55 AI-written math papers on Jan 1, 2027, with 19,125 pages for 39 number theory papers alone, claiming results on famous hard problems; none is independently verified yet (Echo Harbor, Jan 2, 2027). Footage is illustrative stock.\nFollow / subscribe / like @SumThingMath for daily math wonders\n#Shorts #Math #AI #OpenAI #Science",
"Would you trust 19,125 pages no human checked?",
[seg("An AI just wrote nineteen thousand pages of math.",["19,125 PAGES","OF MATH?!"],math_clips[0],2),
seg("OpenAI dropped fifty five papers on New Year's Day.",["55 PAPERS","ONE DROP"],math_clips[1],2),
seg("They claim cracks at famous unsolved problems.",["CLAIMED","BREAKTHROUGHS"],math_clips[2],2),
seg("But nobody has independently verified them yet.",["NOT VERIFIED","YET"],math_clips[3],2),
seg("Mathematicians warn it might prove too much.",["PROVES","TOO MUCH?"],math_clips[4],2),
seg("A real proof must survive two years of scrutiny.",["2 YEARS","OF SCRUTINY"],math_clips[5],2),
seg("That is why nineteen thousand pages still prove nothing.",["19,125 PAGES","ZERO PROOF"],math_clips[6],5)])

travel_clips=["airport-departure-board-3419","men-waiting-for-a-flight-1204","man-using-phone-at-airport-2719","airport-check-in-6995","boarding-a-plane-5868","nature-through-airplane-window-1639","airport-departure-board-3419"]
spec("2027-01-02-sumthing-travel-131-flights","SumThing Travel","@SumThingTravel","daily travel hacks",[11,42,74],[45,212,191],[249,115,22],
"131 Flights Cancelled in ONE Day?!",
"ANA cancelled 49 flights and Japan Airlines 82 on Jan 2, 2027, a combined 131, affecting about 13,000 passengers as heavy snow hit northern Japan (Business Today, Jan 2, 2027). Footage is illustrative stock.\nFollow / subscribe / like @SumThingTravel for daily travel hacks\n#Shorts #Travel #Flights #Japan #Snow",
"Would snow cancel your whole trip?",
[seg("One hundred thirty one flights were cancelled in one day.",["131 FLIGHTS","CANCELLED?!"],travel_clips[0],2),
seg("Heavy snow slammed northern Japan today.",["JAPAN","SNOW SLAM"],travel_clips[1],2),
seg("Japan Airlines alone cancelled eighty two.",["JAL: 82","CANCELLED"],travel_clips[2],2),
seg("ANA cancelled forty nine more.",["ANA: 49","MORE GONE"],travel_clips[3],2),
seg("About thirteen thousand passengers were affected.",["13,000 PEOPLE","AFFECTED"],travel_clips[4],2),
seg("One town got thirty nine centimeters in six hours.",["39 CM","IN 6 HOURS"],travel_clips[5],2),
seg("That is how one hundred thirty one flights vanished.",["131 FLIGHTS","ONE DAY"],travel_clips[6],5)])

sports_clips=["basketball-hoop-9848","slow-mo-basketball-hoop-5187","basketball-court-in-auckland-new-zealand-7996","empty-basketball-court-3935","basketball-courts-in-mexico-city-8850","playground-in-mexico-city-1485","basketball-hoop-9848"]
spec("2027-01-02-sumthing-sports-lebron-42","SumThing Sports","@SumThingSports","daily athlete stories",[11,42,74],[249,115,22],[255,199,0],
"LeBron at 42 Just Did the IMPOSSIBLE?!",
"LeBron James became the first 42-year-old with an NBA triple-double, posting 17 points, 11 rebounds and 11 assists in Philadelphia's 113-101 win over Milwaukee on Jan 1, 2027 (ClutchPoints, Jan 2, 2027). Footage is illustrative stock.\nFollow / subscribe / like @SumThingSports for daily athlete stories\n#Shorts #Sports #LeBron #NBA #Basketball",
"Is LeBron ever going to slow down?",
[seg("LeBron just did something no forty two year old ever has.",["AGE 42","FIRST EVER?!"],sports_clips[0],2),
seg("A triple double in his first game at forty two.",["TRIPLE-DOUBLE","AT 42"],sports_clips[1],2),
seg("Seventeen points, eleven rebounds, eleven assists.",["17 / 11 / 11","STAT LINE"],sports_clips[2],2),
seg("Philadelphia beat Milwaukee one thirteen to one oh one.",["113-101","SIXERS WIN"],sports_clips[3],2),
seg("He broke his own record from just three days earlier.",["BROKE HIS OWN","RECORD"],sports_clips[4],2),
seg("This is season twenty four of his career.",["SEASON 24","STILL GOING"],sports_clips[5],2),
seg("That is how LeBron keeps rewriting age itself.",["AGE 42","STILL KING"],sports_clips[6],5)])

pet_clips=["a-beautiful-domestic-cat-with-green-eyes-4785","a-kitten-yawning-6535","a-gorgeous-black-cat-sitting-on-a-carpet-3575","a-man-plays-with-his-cat-3547","a-red-cat-in-a-fabric-pet-house-6867","black-kitten-cleaning-its-paws-6810","a-beautiful-domestic-cat-with-green-eyes-4785"]
spec("2027-01-02-sumthing-pets-cat-abc-178m","SumThing Pets","@SumThingPets","daily funny pet videos",[14,20,32],[74,222,128],[255,199,0],
"This Cat's ABC Tantrum Got 17.8M Views?!",
"A cat learning the alphabet tantrum video reached 17.8 million views and 1.3 million shares by Jan 1, 2027, with a dog version at 2.8 million views (FavsLab, Jan 1, 2027). Footage is illustrative stock, not the viral clip.\nFollow / subscribe / like @SumThingPets for daily funny pet videos\n#Shorts #Pets #FunnyPets #Cats #Viral",
"Would your cat survive ABC school?",
[seg("This cat threw an ABC tantrum and got seventeen million views.",["17.8M VIEWS","ABC TANTRUM?!"],pet_clips[0],2),
seg("Tiny pink backpack. Total meltdown.",["PINK BACKPACK","MELTDOWN"],pet_clips[1],2),
seg("It kicked and crumpled the alphabet chart.",["CHART","DESTROYED"],pet_clips[2],2),
seg("One point three million people shared it.",["1.3M SHARES","IN A DAY"],pet_clips[3],2),
seg("Then a dog version got two point eight million more.",["DOG VERSION","2.8M VIEWS"],pet_clips[4],2),
seg("Yes, the cat is AI. The tantrum energy is real.",["AI CAT","REAL ENERGY"],pet_clips[5],2),
seg("That is how homework made a cat famous.",["17.8M VIEWS","ONE TANTRUM"],pet_clips[6],5)])
print("done")
