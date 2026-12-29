import json, os
base=os.path.expanduser("~/workspace/projects/money-agents/shorts")
office=["https://cdn.coverr.co/videos/coverr-a-busy-worker-working-on-a-modern-laptop-2893/720p.mp4","https://cdn.coverr.co/videos/coverr-typing-on-a-laptop-keyboard-8013/720p.mp4","https://cdn.coverr.co/videos/coverr-colleagues-discussing-work-at-the-office-914/720p.mp4","https://cdn.coverr.co/videos/coverr-a-male-worker-conducts-a-meeting-by-showing-statistics-9981/720p.mp4","https://cdn.coverr.co/videos/coverr-a-young-man-showing-results-in-a-meeting-726/720p.mp4","https://cdn.coverr.co/videos/coverr-a-team-prepares-for-a-business-meeting-169/720p.mp4"]
airport=["https://cdn.coverr.co/videos/coverr-airport-departure-board-3419/720p.mp4","https://cdn.coverr.co/videos/coverr-men-waiting-for-a-flight-1204/720p.mp4","https://cdn.coverr.co/videos/coverr-man-using-phone-at-airport-2719/720p.mp4","https://cdn.coverr.co/videos/coverr-airport-check-in-6995/720p.mp4","https://cdn.coverr.co/videos/coverr-boarding-a-plane-5868/720p.mp4","https://cdn.coverr.co/videos/coverr-city-buildings-on-a-rainy-day-1854/720p.mp4"]
ball=["https://cdn.coverr.co/videos/coverr-basketball-hoop-9848/720p.mp4","https://cdn.coverr.co/videos/coverr-slow-mo-basketball-hoop-5187/720p.mp4","https://cdn.coverr.co/videos/coverr-empty-basketball-court-3935/720p.mp4","https://cdn.coverr.co/videos/coverr-basketball-court-in-auckland-new-zealand-7996/720p.mp4","https://cdn.coverr.co/videos/coverr-basketball-courts-in-mexico-city-8850/720p.mp4","https://cdn.coverr.co/videos/coverr-basketball-hoop-9848/720p.mp4"]
pop=["https://cdn.coverr.co/videos/coverr-popcorn-maker-9220/720p.mp4","https://cdn.coverr.co/videos/coverr-popcorn-flying-from-a-box-with-a-red-background-9217/720p.mp4","https://cdn.coverr.co/videos/coverr-a-man-watches-an-animated-video-1415/720p.mp4"]
code=["https://cdn.coverr.co/videos/coverr-coding-sequences-9906/720p.mp4","https://cdn.coverr.co/videos/coverr-a-guy-is-typing-something-on-the-whiteboard-426/720p.mp4","https://cdn.coverr.co/videos/coverr-a-girl-using-a-calculator-while-sitting-at-her-desk-553/720p.mp4","https://cdn.coverr.co/videos/coverr-coding-developer-7198/720p.mp4","https://cdn.coverr.co/videos/coverr-coding-on-a-laptop-2116/720p.mp4","https://cdn.coverr.co/videos/coverr-programming-on-a-macbook-6399/720p.mp4"]
cat=["https://cdn.coverr.co/videos/coverr-a-red-cat-in-a-fabric-pet-house-6867/720p.mp4","https://cdn.coverr.co/videos/coverr-cat-at-the-breakfast-table-7958/720p.mp4","https://cdn.coverr.co/videos/coverr-a-cat-eats-food-from-the-bowl-695/720p.mp4","https://cdn.coverr.co/videos/coverr-a-beautiful-domestic-cat-with-green-eyes-4785/720p.mp4","https://cdn.coverr.co/videos/coverr-cat-standing-on-a-table-7835/720p.mp4","https://cdn.coverr.co/videos/coverr-a-kitten-yawning-6535/720p.mp4"]
def spec(slug,channel,handle,tagline,bg,accent,accent2,title,caption,pin,clips,lines):
    segs=[{"narration":n,"callout":c,"clip":clips[i%len(clips)],"clip_start":1+i,"crop":"center"} for i,(n,c) in enumerate(lines)]
    s={"slug":slug,"channel":channel,"handle":handle,"tagline":tagline,"bg":bg,"accent":accent,"accent2":accent2,"title":title,"caption":caption,"pin_comment":pin,"segments":segs}
    os.makedirs(f"{base}/{slug}",exist_ok=True)
    json.dump(s,open(f"{base}/{slug}/spec.json","w"),indent=1)
    open(f"{base}/{slug}/SOURCES.md","w").write(caption+"\n\nClips: Coverr (license-safe), URLs in spec.json. Footage illustrative stock.\n")
    print(slug)

spec("2026-12-28-sumthing-data-excel-1048576-rows","SumThing Data","@SumThingData","daily data tips",[11,42,74],[46,204,113],[56,189,248],
"Excel Stops at 1,048,576 Rows?!",
"Excel's worksheet limit is exactly 1,048,576 rows — that's 2 to the power of 20, a hidden binary number baked into every spreadsheet (Microsoft Excel specifications). Footage is illustrative stock.\nFollow / subscribe / like @SumThingData for daily data tips\n#Shorts #Excel #DataAnalysis #Spreadsheets #ExcelTips",
"Have you ever hit Excel's row limit?",office,[
("Excel stops at exactly one million forty-eight thousand rows.",["1,048,576","ROWS?!"]),
("That weird number is two to the power of twenty.",["2 TO THE 20","HIDDEN MATH"]),
("Every single worksheet has that same hard ceiling.",["HARD CEILING","EVERY SHEET"]),
("Paste one row too many and Excel just refuses.",["ONE ROW TOO MANY","REFUSED"]),
("The columns hide binary math too, sixteen thousand plus.",["16,384","COLUMNS"]),
("That is two to the power of fourteen.",["2 TO THE 14","COLUMNS"]),
("That is why Excel stops at that exact row count.",["1,048,576","THE LIMIT"])])

spec("2026-12-28-coupler-miami-73min-stop","Coupler & Cockpit","@CouplerAndCockpit","daily planes & trains",[11,42,74],[56,189,248],[245,158,11],
"Miami Flights STOPPED for 73 Minutes?!",
"FAA advisory 113 stopped Miami-bound flights from 12 control center areas for 73 minutes on Dec 28, 2026 (4:45-5:58 p.m. ET) after Runway 27 was lost to a security event; maximum delay 62 minutes, average 41 (FAA via Daily Way News, Dec 28, 2026). Footage is illustrative stock.\n🚂✈️ Coupler & Cockpit merch (logo tees, CLEAR TO CROSS, PLANE vs TRAIN): https://app.amazecommerce.com/shop/couplerandcockpit\nSubscribe @CouplerAndCockpit for daily plane & train stories!\n#Shorts #Aviation #Miami #Flights #Airplanes",
"73 minutes stuck — annoying or trip-ruining? Merch: https://app.amazecommerce.com/shop/couplerandcockpit",airport,[
("Miami flights were stopped for seventy-three minutes today.",["STOPPED","73 MINUTES?!"]),
("The FAA lost Runway twenty-seven to a security event.",["RUNWAY 27","SECURITY EVENT"]),
("Twelve control center areas held Miami flights on the ground.",["12 AREAS","GROUND HOLD"]),
("The stop ran from four forty-five to five fifty-eight.",["4:45 TO 5:58","PM ET"]),
("The unluckiest flight waited sixty-two minutes.",["62 MINUTES","MAX DELAY"]),
("The average delay was forty-one minutes.",["41 MINUTES","AVERAGE"]),
("That is how Miami flights stopped for seventy-three minutes.",["73 MINUTES","STOPPED"])])

spec("2026-12-28-inksprocket-animation-39pct","InkSprocket","@InkSprocket","daily animation facts",[20,16,48],[255,107,107],[255,199,0],
"Animation Got Just 3.9% of Christmas?!",
"Animated features took just 3.9% of an estimated $275 million Christmas weekend — their lowest holiday share in a decade excluding 2020. Angry Birds Movie 3 ($9.7M opening) and Hexed combined for $10.7M, down roughly 75% from last year (Cartoon Brew / Box Office Mojo estimates, Dec 28, 2026). Footage is illustrative stock.\nFollow / subscribe / like @InkSprocket for daily animation facts\n#Shorts #Animation #Cartoons #BoxOffice #AngryBirds",
"Why did animation vanish this Christmas?",pop,[
("Animation got just three point nine percent of Christmas.",["JUST 3.9%","OF CHRISTMAS?!"]),
("The weekend itself was huge, two hundred seventy-five million.",["$275 MILLION","WEEKEND"]),
("That is animation's lowest holiday share in a decade.",["DECADE LOW","SHARE"]),
("Angry Birds three opened at nine point seven million.",["ANGRY BIRDS 3","$9.7M"]),
("Hexed added barely one million more.",["HEXED","$1.06M"]),
("Together they were down about seventy-five percent.",["DOWN 75%","FROM LAST YEAR"]),
("That is how animation got just three point nine percent.",["3.9%","THAT'S IT"])])

spec("2026-12-28-sumthing-math-998-works","SumThing Math","@SumThingMath","daily math wonders",[11,42,74],[255,199,0],[56,189,248],
"998 Math Papers in ONE Day?!",
"998 AI-assisted maths works were posted on Hexagon in the 24 hours to noon on Dec 28, 2026 — more than on any day before in Post-Cutoff's lists; only 133 are labeled fully understood by a human (Post-Cutoff, Dec 28, 2026). Footage is illustrative stock.\nFollow / subscribe / like @SumThingMath for daily math wonders\n#Shorts #Math #AI #MathFacts #Science",
"Could you even read 998 papers?",code,[
("Nine hundred ninety-eight math papers dropped in one day.",["998 PAPERS","ONE DAY?!"]),
("They were AI-assisted works posted on Hexagon.",["AI MATH","HEXAGON"]),
("That is more than any day before on record.",["RECORD DAY","EVER"]),
("The count covers just twenty-four hours to noon.",["24 HOURS","TO NOON"]),
("One claims to disprove a nineteen sixty-six conjecture.",["1966 CONJECTURE","DISPROVED?"]),
("But only one hundred thirty-three are fully understood by humans.",["ONLY 133","UNDERSTOOD"]),
("That is how nine ninety-eight papers landed in a day.",["998","IN ONE DAY"])])

spec("2026-12-28-sumthing-travel-1197-cancelled","SumThing Travel","@SumThingTravel","daily travel hacks",[11,42,74],[45,212,191],[249,115,22],
"1,197 Flights Cancelled, 7,575 Delayed?!",
"By 9:02 p.m. ET on Dec 28, 2026, FlightAware counted 1,197 cancellations and 7,575 delays on US domestic and US-linked routes as a nor'easter hit after Christmas; worldwide cancellations reached 1,770 (FlightAware via Singulys, Dec 28, 2026). Footage is illustrative stock.\nFollow / subscribe / like @SumThingTravel for daily travel hacks\n#Shorts #Travel #Flights #FlightDelays #NorEaster",
"Were you stuck in this mess today?",airport,[
("One thousand one hundred ninety-seven flights were cancelled today.",["1,197","CANCELLED?!"]),
("Another seven thousand five hundred seventy-five were delayed.",["7,575","DELAYED"]),
("That count was taken at nine oh two tonight.",["9:02 PM","ET COUNT"]),
("A nor'easter slammed the East Coast after Christmas.",["NOR'EASTER","AFTER CHRISTMAS"]),
("JetBlue waived fees at thirteen airports.",["13 AIRPORTS","FEES WAIVED"]),
("Worldwide, cancellations hit one thousand seven seventy.",["1,770","WORLDWIDE"]),
("That is how today hit eleven ninety-seven cancellations.",["1,197","CANCELLED"])])

spec("2026-12-28-sumthing-sports-curry-knee","SumThing Sports","@SumThingSports","daily athlete stories",[11,42,74],[249,115,22],[255,199,0],
"Curry Hurt His Knee in a 1-Point Win?!",
"Golden State rallied past Minnesota 105-104 on Dec 27, 2026 behind Yaxel Lendeborg's 28 points and go-ahead free throws with 26 seconds left, but Stephen Curry (23 points) hyperextended his right knee, faces an MRI and will miss Monday at Phoenix (Morning Sports Rundown, Dec 28, 2026). Footage is illustrative stock.\nFollow / subscribe / like @SumThingSports for daily athlete stories\n#Shorts #Sports #NBA #Warriors #StephenCurry",
"How worried should Warriors fans be?",ball,[
("Curry hurt his knee in a one-point Warriors win.",["CURRY HURT","1-POINT WIN?!"]),
("Golden State beat Minnesota one oh five to one oh four.",["105-104","WARRIORS"]),
("Lendeborg scored twenty-eight and hit the winning free throws.",["LENDEBORG","28 POINTS"]),
("They came with just twenty-six seconds left.",["26 SECONDS","LEFT"]),
("Curry had twenty-three before hyperextending his right knee.",["CURRY 23","KNEE HYPEREXTENDED"]),
("Now he needs an MRI and misses Monday at Phoenix.",["MRI NEXT","OUT MONDAY"]),
("That is how a one-point win turned scary for Curry.",["WIN","BUT AT WHAT COST"])])

spec("2026-12-28-sumthing-pets-me-no-fat-fluffy","SumThing Pets","@SumThingPets","daily funny pet videos",[14,20,32],[74,222,128],[255,199,0],
"\"Me No Fat, Me Fluffy\" — 61.7M Views",
"The 'me no fat, me fluffy' pet sound hit about 61.7 million views across 196 creator posts in seven days, up from nothing the week before; one orange tabby version passed 12 million views (HussHuss / Virlo tracker, Dec 28, 2026). Footage is illustrative stock.\nFollow / subscribe / like @SumThingPets for daily funny pet videos\n#Shorts #Pets #FunnyPets #Cats #ViralPets",
"Is your pet fat or just fluffy?",cat,[
("This round cat insists, me no fat, me fluffy.",["ME NO FAT","ME FLUFFY"]),
("That sound just hit sixty-one point seven million views.",["61.7 MILLION","VIEWS"]),
("One hundred ninety-six creators used it in seven days.",["196 CREATORS","7 DAYS"]),
("The week before, it had basically nothing.",["FROM ZERO","TO VIRAL"]),
("One orange tabby version passed twelve million views.",["12 MILLION","ONE CAT"]),
("Owners film round pets and let them file the complaint.",["ROUND PETS","COMPLAINING"]),
("That is how me no fat, me fluffy took over.",["ME FLUFFY","61.7M VIEWS"])])
