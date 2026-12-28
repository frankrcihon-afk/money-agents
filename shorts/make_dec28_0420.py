import json, os, copy
BASE=os.path.dirname(os.path.abspath(__file__))
def load(slug):
    with open(os.path.join(BASE,slug,"spec.json")) as f: return json.load(f)
# (prior slug, new slug, title, caption, pin, [(narration,callout1,callout2),...])
JOBS=[
("2026-12-28-sumthing-data-cognition-78b","2026-12-28-sumthing-data-bay-area-16t",
 "One Region's AI Companies Hit $16 TRILLION?!",
 "The Bay Area's top 50 AI-era companies passed $16 trillion for the first time, reaching $16.02 trillion after gaining $302 billion since Dec 18, 2026 (AI Gold Rush Tracker, Dec 27, 2026). Anthropic alone closed at a record $2.10 trillion. Footage is illustrative stock.\nFollow / subscribe / like @SumThingData for daily data tips\n#Shorts #AI #DataAnalysis #TechNews #SiliconValley",
 "$16 trillion in one region — genius or bubble?",
 [("One region's top companies just passed sixteen trillion dollars.","$16 TRILLION","ONE REGION?!"),
  ("The Bay Area top fifty hit sixteen point zero two trillion.","BAY AREA","TOP 50"),
  ("That is a three hundred two billion dollar jump.","+$302 BILLION","SINCE DEC 18"),
  ("San Francisco alone reached four point one three trillion.","$4.13 TRILLION","SAN FRANCISCO"),
  ("Anthropic closed at a record two point one trillion.","ANTHROPIC","$2.10 TRILLION"),
  ("Alphabet and Nvidia added trillions more combined.","ALPHABET + NVIDIA","$7 TRILLION"),
  ("That is how one region passed sixteen trillion dollars.","$16 TRILLION","FIRST TIME")]),
("2026-12-28-coupler-5701-delays","2026-12-28-coupler-sfo-5h7m-hold",
 "5 HOURS 7 MINUTES Held for San Francisco?!",
 "The FAA ground delay program for San Francisco International on Dec 27, 2026 averaged 147 minutes with a maximum hold of 5 hours 7 minutes, blamed on Northern California approach-control staffing (FAA advisory 176 via Daily Way News, Dec 27, 2026). Footage is illustrative stock.\n\U0001F682\u2708\ufe0f Coupler & Cockpit merch (logo tees, CLEAR TO CROSS, PLANE vs TRAIN): https://app.amazecommerce.com/shop/couplerandcockpit\nSubscribe @CouplerAndCockpit for daily plane & train stories!\n#Shorts #Aviation #Flights #SanFrancisco #Airports",
 "Would you wait 5 hours, or rebook? Merch: https://app.amazecommerce.com/shop/couplerandcockpit",
 [("Some flights to San Francisco were held over five hours.","5H 7M HOLD","SAN FRANCISCO?!"),
  ("The longest wait hit five hours, seven minutes.","5 HOURS","7 MINUTES"),
  ("The average delay was one hundred forty-seven minutes.","147 MINUTES","AVERAGE"),
  ("The FAA blamed air traffic staffing, not weather.","STAFFING","NOT WEATHER"),
  ("Arrivals were cut to twenty-eight planes an hour.","28 / HOUR","ARRIVALS CUT"),
  ("The program ran until nearly midnight Pacific.","UNTIL 11:59 PM","PACIFIC"),
  ("That is how one airport held flights five hours.","5H 7M","HELD")]),
("2026-12-28-inksprocket-hoppers-88m","2026-12-28-inksprocket-toy-story5-115b",
 "Toy Story 5 Made $1.15 BILLION?!",
 "Pixar's Toy Story 5 passed $1 billion worldwide and reached about $1.15 billion, after the second-biggest domestic opening ever for an animated film (Deadline/TheWrap via LaughingPlace, Dec 27, 2026). Footage is illustrative stock.\nFollow / subscribe / like @InkSprocket for daily cartoons & stories\n#Shorts #Animation #Pixar #ToyStory #BoxOffice",
 "Which Toy Story is still the best one?",
 [("Toy Story Five just made one point one five billion dollars.","$1.15 BILLION","TOY STORY 5?!"),
  ("Pixar's sequel passed one billion worldwide.","$1 BILLION+","WORLDWIDE"),
  ("It had animation's second-biggest domestic opening ever.","#2 OPENING","ANIMATION EVER"),
  ("Only one animated film ever opened bigger at home.","ONE FILM","OPENED BIGGER"),
  ("Disney passed six billion total this year.","DISNEY","$6 BILLION"),
  ("Toy Story Five was a huge piece of that.","HUGE PIECE","OF $6 BILLION"),
  ("That is how Toy Story Five made one point one five billion.","$1.15 BILLION","TOY STORY 5")]),
("2026-12-28-sumthing-math-256m-lines","2026-12-28-sumthing-math-384gb-proof",
 "This Math Proof Nearly Crashed a 384GB Machine?!",
 "Two programs checking OpenAI's claimed full Birch and Swinnerton-Dyer proof side by side nearly ran a 384 GB machine out of memory; the eight manuscripts total 2,478 pages and are not peer-reviewed (Maccus/RingkasNow, Dec 27, 2026). Footage is illustrative stock.\nFollow / subscribe / like @SumThingMath for daily math tricks\n#Shorts #Math #AI #MillenniumPrize #Proof",
 "Should a computer-checked proof count before humans read it?",
 [("This math proof nearly crashed a three hundred eighty-four gigabyte machine.","384GB MACHINE","NEARLY CRASHED?!"),
  ("Two checker programs ran side by side.","2 CHECKERS","SIDE BY SIDE"),
  ("Together they nearly exhausted all the memory.","MEMORY","ALMOST GONE"),
  ("One had to be shut off so the other finished.","ONE STOPPED","ONE FINISHED"),
  ("The proof runs two thousand four hundred seventy-eight pages.","2,478 PAGES","8 PAPERS"),
  ("It appeared in just six days, unreviewed.","6 DAYS","NOT PEER-REVIEWED"),
  ("That is how one proof nearly crashed a giant machine.","384GB","NEARLY CRASHED")]),
("2026-12-28-sumthing-travel-denver-521","2026-12-28-sumthing-travel-557-cancelled",
 "557 Flights Cancelled BEFORE the Storm Hit?!",
 "Airlines had already cancelled 557 flights scheduled for Monday, Dec 28, 2026 by late Dec 27, including 17% of LaGuardia departures and 15% at Boston Logan, ahead of a nor'easter (FlightAware via NewsVot, Dec 27-28, 2026). Footage is illustrative stock.\nFollow / subscribe / like @SumThingTravel for daily travel hacks\n#Shorts #Travel #Flights #NorEaster #Airports",
 "Would you fly Monday or rebook now?",
 [("Five hundred fifty-seven flights were cancelled before the storm hit.","557 FLIGHTS","CANCELLED EARLY?!"),
  ("Airlines scrapped Monday flights on Sunday night.","MONDAY FLIGHTS","GONE SUNDAY"),
  ("LaGuardia lost seventeen percent of departures.","LAGUARDIA","17% CANCELLED"),
  ("Boston Logan lost fifteen percent of its schedule.","BOSTON","15% CANCELLED"),
  ("Five major airlines issued travel waivers.","5 AIRLINES","WAIVERS ISSUED"),
  ("Gusts up to sixty miles per hour were forecast.","60 MPH","GUSTS"),
  ("That is how five hundred fifty-seven flights vanished early.","557 FLIGHTS","BEFORE THE STORM")]),
("2026-12-28-sumthing-sports-shanahan-0-6","2026-12-28-sumthing-sports-reaves-40",
 "Austin Reaves Dropped 40 With Luka OUT?!",
 "Austin Reaves scored 40 points with nine assists on 14-of-22 shooting, 17 in the third quarter, as the Lakers beat Memphis 110-98 on Dec 27, 2026 with Luka Doncic out (HoopMetrics, Dec 27-28, 2026). Footage is illustrative stock.\nFollow / subscribe / like @SumThingSports for daily athlete stories\n#Shorts #Sports #NBA #Lakers #AustinReaves",
 "Is Reaves a true second star now?",
 [("Austin Reaves dropped forty points with Luka out.","40 POINTS","LUKA OUT?!"),
  ("He added nine assists for the Lakers.","9 ASSISTS","LAKERS"),
  ("Seventeen points came in one quarter.","17 POINTS","ONE QUARTER"),
  ("He shot fourteen of twenty-two from the field.","14 OF 22","SHOOTING"),
  ("Los Angeles beat Memphis one ten to ninety-eight.","110-98","LAKERS WIN"),
  ("No Doncic, no problem for one night.","NO LUKA","NO PROBLEM"),
  ("That is how Reaves dropped forty with Luka out.","40 POINTS","REAVES")]),
]
for prior,slug,title,caption,pin,segs in JOBS:
    spec=load(prior)
    clips=[(s["clip"],s.get("crop","center")) for s in spec["segments"]]
    spec["slug"]=slug; spec["title"]=title; spec["caption"]=caption; spec["pin_comment"]=pin
    spec["segments"]=[]
    for i,(narr,c1,c2) in enumerate(segs):
        clip,crop=clips[i%len(clips)]
        spec["segments"].append({"narration":narr,"callout":[c1,c2],"clip":clip,"clip_start":1+i,"crop":crop})
    os.makedirs(os.path.join(BASE,slug),exist_ok=True)
    with open(os.path.join(BASE,slug,"spec.json"),"w") as f: json.dump(spec,f,indent=1)
    print(slug)
