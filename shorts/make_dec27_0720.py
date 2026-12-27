import json, os
BASE=os.path.dirname(os.path.abspath(__file__))
def spec(slug,channel,handle,tagline,accent,accent2,title,caption,pin,segs):
    d=os.path.join(BASE,slug); os.makedirs(d,exist_ok=True)
    s={"slug":slug,"channel":channel,"handle":handle,"tagline":tagline,"bg":[11,42,74],
       "accent":accent,"accent2":accent2,"title":title,"caption":caption,"pin_comment":pin,
       "segments":[{"narration":n,"callout":c,"clip":cl,"clip_start":2+i,"crop":"center"} for i,(n,c,cl) in enumerate(segs)]}
    json.dump(s,open(os.path.join(d,"spec.json"),"w"),indent=1)
    print(slug, sum(len(n.split()) for n,_,_ in segs),"words")

D=["https://cdn.coverr.co/videos/coverr-a-busy-worker-working-on-a-modern-laptop-2893/720p.mp4",
"https://cdn.coverr.co/videos/coverr-typing-on-a-laptop-keyboard-8013/720p.mp4",
"https://cdn.coverr.co/videos/coverr-colleagues-discussing-work-at-the-office-914/720p.mp4",
"https://cdn.coverr.co/videos/coverr-a-male-worker-conducts-a-meeting-by-showing-statistics-9981/720p.mp4",
"https://cdn.coverr.co/videos/coverr-a-young-man-showing-results-in-a-meeting-726/720p.mp4",
"https://cdn.coverr.co/videos/coverr-a-team-prepares-for-a-business-meeting-169/720p.mp4"]
spec("2026-12-27-sumthing-data-claude-excel","SumThing Data","@SumThingData","daily data tips",[46,204,113],[56,189,248],
"Claude Just Moved INSIDE Excel?!",
"Microsoft began rolling out Anthropic's Claude Opus 5.6 and Claude Sonnet 5.6 in Microsoft Copilot on Dec 22, 2026 — in Word, Excel and PowerPoint, plus Copilot Chat, Cowork and Studio, connected to your files and meetings through Work IQ (Microsoft Copilot Blog Dec 22, 2026, reported Dec 25-26). Availability varies by region and organization. Footage is illustrative stock.\nFollow / subscribe / like @SumThingData for daily data tips\n#Shorts #Excel #Claude #AI #DataAnalysis",
"Claude inside Excel — would you pick it over GPT for your spreadsheet?",
[("Claude just moved inside Excel.",["CLAUDE","INSIDE EXCEL"],D[0]),
 ("Microsoft is rolling out two new Claude models in Copilot.",["TWO CLAUDE","MODELS"],D[1]),
 ("Opus five point six and Sonnet five point six.",["OPUS + SONNET","5.6"],D[2]),
 ("They work in Excel, Word, and PowerPoint.",["EXCEL, WORD","POWERPOINT"],D[3]),
 ("Work IQ connects them to your files and meetings.",["YOUR FILES","CONNECTED"],D[4]),
 ("Budgets and month-end reports are the pitch.",["BUDGETS","MONTH-END"],D[5]),
 ("And that's how Claude moved inside Excel.",["CLAUDE","INSIDE EXCEL"],D[0])])

C=["https://cdn.coverr.co/videos/coverr-airplane-in-the-sky-187/720p.mp4",
"https://cdn.coverr.co/videos/coverr-plane-engine-in-the-air-2809/720p.mp4",
"https://cdn.coverr.co/videos/coverr-planes-heading-to-the-runway-8804/720p.mp4",
"https://cdn.coverr.co/videos/coverr-airplane-flying-through-clouds-415/720p.mp4",
"https://cdn.coverr.co/videos/coverr-plane-over-manhattan-7270/720p.mp4",
"https://cdn.coverr.co/videos/coverr-nature-through-airplane-window-1639/720p.mp4"]
spec("2026-12-27-coupler-ryanair-86-flights","Coupler & Cockpit","@CouplerAndCockpit","daily planes & trains",[56,189,248],[245,158,11],
"48-Hour Strike — 86 Flights MUST Fly?!",
"Ryanair ground-handling staff in Portugal began a 48-hour strike at midnight Sunday Dec 27, 2026, running through Monday Dec 28. Portugal's government ordered minimum services: 43 round trips — 86 flights — must still operate at Lisbon, Porto, Faro and Funchal, over 30% of Ryanair's flying those days, while Ryanair cancelled a small number of flights (AeroCorner / 9to5Aviation, Dec 26-27, 2026). Footage is illustrative stock.\n🚂✈️ Coupler & Cockpit merch (logo tees, CLEAR TO CROSS, PLANE vs TRAIN): https://app.amazecommerce.com/shop/couplerandcockpit\nSubscribe @CouplerAndCockpit for daily plane & train stories!\n#Shorts #Aviation #Ryanair #Airplanes #Portugal",
"86 flights ordered to fly during a strike — fair, or too many? Merch: https://app.amazecommerce.com/shop/couplerandcockpit",
[("A forty-eight hour strike just grounded Ryanair crews.",["48-HOUR","STRIKE"],C[0]),
 ("Ground staff in Portugal walked out Sunday at midnight.",["PORTUGAL","WALKOUT"],C[1]),
 ("It runs through all of Monday, December twenty-eighth.",["THROUGH","MONDAY"],C[2]),
 ("But the government ordered eighty-six flights to fly anyway.",["86 FLIGHTS","MUST FLY"],C[3]),
 ("That's forty-three round trips across four airports.",["43 ROUND","TRIPS"],C[4]),
 ("Over thirty percent of Ryanair's flying those days.",["30%+","STILL FLYING"],C[5]),
 ("And that's the forty-eight hour strike with eighty-six must-fly flights.",["86 FLIGHTS","MUST FLY"],C[0])])

T=["https://cdn.coverr.co/videos/coverr-airport-departure-board-3419/720p.mp4",
"https://cdn.coverr.co/videos/coverr-city-buildings-on-a-rainy-day-1854/720p.mp4",
"https://cdn.coverr.co/videos/coverr-men-waiting-for-a-flight-1204/720p.mp4",
"https://cdn.coverr.co/videos/coverr-airport-check-in-6995/720p.mp4",
"https://cdn.coverr.co/videos/coverr-man-using-phone-at-airport-2719/720p.mp4",
"https://cdn.coverr.co/videos/coverr-boarding-a-plane-5868/720p.mp4"]
spec("2026-12-27-sumthing-travel-endeavor-150","SumThing Travel","@SumThingTravel","daily travel hacks",[45,212,191],[249,115,22],
"ONE Airline Cancelled 150 Flights Sunday?!",
"By early Sunday Dec 27, 2026, Endeavor Air had already cancelled 150 flights — the most of any US airline — with Atlanta Hartsfield-Jackson leading US hubs at 89 cancellations. US totals stood at 247 cancellations and 658 delays at 6:30 AM ET, with a nor'easter still ahead (TheTravel / FlightAware, Dec 27, 2026, 6:31 AM ET). Footage is illustrative stock.\nFollow / subscribe / like @SumThingTravel for daily travel hacks\n#Shorts #Travel #Flights #Airports #TravelTips",
"150 cancellations from one airline by morning — would you rebook or wait?",
[("One airline cancelled one hundred fifty flights Sunday.",["150 FLIGHTS","CANCELLED"],T[0]),
 ("And that was just by early Sunday morning.",["BY SUNDAY","MORNING"],T[1]),
 ("Endeavor Air topped every U.S. airline's cancellation list.",["ENDEAVOR AIR","#1 WORST"],T[2]),
 ("Atlanta's airport led all hubs with eighty-nine cancellations.",["ATLANTA","89 GONE"],T[3]),
 ("Nationwide: two hundred forty-seven cancellations by six thirty.",["247 TOTAL","6:30 AM"],T[4]),
 ("With a nor'easter still coming Sunday night.",["NOR'EASTER","STILL COMING"],T[5]),
 ("And that's how one airline cancelled one hundred fifty flights.",["150 FLIGHTS","CANCELLED"],T[0])])

S=["https://cdn.coverr.co/videos/coverr-basketball-hoop-9848/720p.mp4",
"https://cdn.coverr.co/videos/coverr-slow-mo-basketball-hoop-5187/720p.mp4",
"https://cdn.coverr.co/videos/coverr-basketball-court-in-auckland-new-zealand-7996/720p.mp4",
"https://cdn.coverr.co/videos/coverr-empty-basketball-court-3935/720p.mp4",
"https://cdn.coverr.co/videos/coverr-basketball-courts-in-mexico-city-8850/720p.mp4"]
spec("2026-12-27-sumthing-sports-jokic-205","SumThing Sports","@SumThingSports","daily athlete stories",[249,115,22],[255,199,0],
"205 Triple-Doubles — Only ONE Man Ahead?!",
"Nikola Jokic recorded the 205th triple-double of his career on Christmas Day — 22 points, 14 rebounds, 14 assists in Denver's 116-108 win over Golden State. It was his third Christmas triple-double, passing Russell Westbrook; only Oscar Robertson, with four, has more. Jokic is five triple-doubles from Westbrook's all-time record of 209 (AP / ClutchPoints, Dec 26, 2026). Footage is illustrative stock.\nFollow / subscribe / like @SumThingSports for daily athlete stories\n#Shorts #Sports #NBA #Records #Basketball",
"205 triple-doubles — does Jokic catch Westbrook's 209 this season?",
[("Two hundred five triple-doubles. One man ahead.",["205 TRIPLE-","DOUBLES"],S[0]),
 ("Jokic did it again on Christmas Day.",["CHRISTMAS","AGAIN"],S[1]),
 ("Twenty-two points, fourteen rebounds, fourteen assists.",["22 / 14 / 14","JOKIC"],S[2]),
 ("Denver beat Golden State, one sixteen to one oh eight.",["116-108","DENVER"],S[3]),
 ("That's his third Christmas triple-double, passing Westbrook.",["3RD CHRISTMAS","TRIPLE-DOUBLE"],S[4]),
 ("Only Oscar Robertson, with four, has more.",["ONLY OSCAR","AHEAD"],S[0]),
 ("And that's two hundred five triple-doubles, with one man ahead.",["205","ONE AHEAD"],S[1])])
