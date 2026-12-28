import json, os
base=os.path.expanduser("~/workspace/projects/money-agents/shorts")
office=["https://cdn.coverr.co/videos/coverr-a-busy-worker-working-on-a-modern-laptop-2893/720p.mp4","https://cdn.coverr.co/videos/coverr-typing-on-a-laptop-keyboard-8013/720p.mp4","https://cdn.coverr.co/videos/coverr-colleagues-discussing-work-at-the-office-914/720p.mp4","https://cdn.coverr.co/videos/coverr-a-male-worker-conducts-a-meeting-by-showing-statistics-9981/720p.mp4","https://cdn.coverr.co/videos/coverr-a-young-man-showing-results-in-a-meeting-726/720p.mp4","https://cdn.coverr.co/videos/coverr-a-team-prepares-for-a-business-meeting-169/720p.mp4"]
airport=["https://cdn.coverr.co/videos/coverr-airport-departure-board-3419/720p.mp4","https://cdn.coverr.co/videos/coverr-men-waiting-for-a-flight-1204/720p.mp4","https://cdn.coverr.co/videos/coverr-man-using-phone-at-airport-2719/720p.mp4","https://cdn.coverr.co/videos/coverr-airport-check-in-6995/720p.mp4","https://cdn.coverr.co/videos/coverr-boarding-a-plane-5868/720p.mp4","https://cdn.coverr.co/videos/coverr-city-buildings-on-a-rainy-day-1854/720p.mp4"]
ball=["https://cdn.coverr.co/videos/coverr-basketball-hoop-9848/720p.mp4","https://cdn.coverr.co/videos/coverr-slow-mo-basketball-hoop-5187/720p.mp4","https://cdn.coverr.co/videos/coverr-empty-basketball-court-3935/720p.mp4","https://cdn.coverr.co/videos/coverr-basketball-court-in-auckland-new-zealand-7996/720p.mp4","https://cdn.coverr.co/videos/coverr-basketball-courts-in-mexico-city-8850/720p.mp4","https://cdn.coverr.co/videos/coverr-basketball-hoop-9848/720p.mp4"]
def spec(slug,channel,handle,tagline,bg,accent,accent2,title,caption,pin,clips,lines):
    segs=[]
    for i,(narr,call) in enumerate(lines):
        segs.append({"narration":narr,"callout":call,"clip":clips[i%len(clips)],"clip_start":1+i,"crop":"center"})
    s={"slug":slug,"channel":channel,"handle":handle,"tagline":tagline,"bg":bg,"accent":accent,"accent2":accent2,"title":title,"caption":caption,"pin_comment":pin,"segments":segs}
    os.makedirs(f"{base}/{slug}",exist_ok=True)
    json.dump(s,open(f"{base}/{slug}/spec.json","w"),indent=1)
    open(f"{base}/{slug}/SOURCES.md","w").write(caption+"\n\nClips: Coverr (license-safe), URLs in spec.json. Footage illustrative stock.\n")
    print(slug)

spec("2026-12-28-sumthing-data-excel-20-features","SumThing Data","@SumThingData","daily data tips",[11,42,74],[46,204,113],[56,189,248],
"Excel Got MORE AI Than Any Microsoft App?!",
"Microsoft rolled out 20 don't-miss Microsoft 365 features in 2026 and Excel received the most AI additions of any app, including Copilot querying local workbooks, @clean-data, multi-value cells and IMPORTTEXT/IMPORTCSV (Computerworld via EVOVX, Dec 28, 2026). Footage is illustrative stock.\nFollow / subscribe / like @SumThingData for daily data tips\n#Shorts #Excel #Microsoft365 #AI #DataAnalysis",
"Which Excel AI feature would you actually use?",office,[
("Excel got more AI than any Microsoft app this year.",["MORE AI","THAN ANY APP?!"]),
("Microsoft shipped twenty big Microsoft 365 features.",["20 FEATURES","IN 2026"]),
("Copilot can now query files on your own PC.",["COPILOT","LOCAL FILES"]),
("Before, those files had to live on OneDrive.",["NO MORE","ONEDRIVE ONLY"]),
("One command even cleans messy imported data.",["@CLEAN-DATA","ONE COMMAND"]),
("And one cell can now hold whole lists.",["LISTS","IN ONE CELL"]),
("That is how Excel got more AI than any app.",["EXCEL","AI KING?!"])])

spec("2026-12-28-coupler-cuba-airspace","Coupler & Cockpit","@CouplerAndCockpit","daily planes & trains",[11,42,74],[56,189,248],[245,158,11],
"Cuba's Airspace Is EMPTY Today?!",
"The FAA temporarily banned US airlines and certain US-registered aircraft from Cuban airspace until 9 a.m. local time Tuesday, Dec 29, 2026; American cancelled all Cuba flights Dec 28 and United's Lima to Newark flight diverted to Houston for extra fuel after rerouting (USA Today, Dec 28, 2026). Footage is illustrative stock.\n🚂✈️ Coupler & Cockpit merch (logo tees, CLEAR TO CROSS, PLANE vs TRAIN): https://app.amazecommerce.com/shop/couplerandcockpit\nSubscribe @CouplerAndCockpit for daily plane & train stories!\n#Shorts #Aviation #Flights #Airplanes #AviationNews",
"Would a reroute like this ruin your trip? Merch: https://app.amazecommerce.com/shop/couplerandcockpit",airport,[
("Cuba's airspace is basically empty today.",["EMPTY AIRSPACE","CUBA?!"]),
("The FAA banned US airlines from flying through it.",["FAA BAN","US AIRLINES"]),
("The ban runs until Tuesday morning at nine.",["UNTIL TUESDAY","9 AM"]),
("American cancelled every Cuba flight today.",["AMERICAN","ALL CANCELLED"]),
("Other Caribbean flights had to reroute around it.",["REROUTED","AROUND CUBA"]),
("One Lima to Newark flight diverted to Houston for fuel.",["DIVERTED","HOUSTON"]),
("That is why Cuba's airspace is empty today.",["EMPTY","AIRSPACE"])])

spec("2026-12-28-sumthing-travel-916-cancelled","SumThing Travel","@SumThingTravel","daily travel hacks",[11,42,74],[45,212,191],[249,115,22],
"916 Flights Cancelled by 10 AM?!",
"By 10:05 a.m. ET on Dec 28, 2026 FlightAware counted 916 US cancellations and 1,935 delays as a nor'easter hit the East Coast; LaGuardia had 188 cancellations and Boston Logan 183 (FlightAware via AeroCorner, Dec 28, 2026). Footage is illustrative stock.\nFollow / subscribe / like @SumThingTravel for daily travel hacks\n#Shorts #Travel #Flights #NorEaster #FlightDelays",
"Would you fly today or rebook?",airport,[
("Nine hundred sixteen flights were cancelled by ten AM.",["916 CANCELLED","BY 10 AM?!"]),
("Another one thousand nine hundred thirty-five were delayed.",["1,935","DELAYED"]),
("LaGuardia alone lost one hundred eighty-eight flights.",["LAGUARDIA","188 GONE"]),
("Boston Logan was right behind at one eighty-three.",["BOSTON","183 GONE"]),
("That is about one in five LaGuardia departures.",["1 IN 5","DEPARTURES"]),
("Wind gusts topped fifty-nine miles per hour.",["59 MPH","GUSTS"]),
("That is how nine sixteen flights vanished by ten.",["916","CANCELLED"])])

spec("2026-12-28-sumthing-sports-spurs-36-no-wemby","SumThing Sports","@SumThingSports","daily athlete stories",[11,42,74],[249,115,22],[255,199,0],
"Spurs Won by 36 WITHOUT Wemby?!",
"San Antonio beat Atlanta 132-96 on Dec 27, 2026 without Victor Wembanyama, who sat out with a sprained ankle, improving to 28-6; Dylan Harper scored 26 and Stephon Castle 24 (Huffman Sports Wire / State and Nation, Dec 28, 2026). Footage is illustrative stock.\nFollow / subscribe / like @SumThingSports for daily athlete stories\n#Shorts #Sports #NBA #Spurs #Wembanyama",
"How good are these Spurs really?",ball,[
("The Spurs won by thirty-six without Wembanyama.",["WON BY 36","NO WEMBY?!"]),
("San Antonio crushed Atlanta one thirty-two to ninety-six.",["132-96","SPURS"]),
("Wemby sat out with a sprained ankle.",["WEMBY OUT","ANKLE"]),
("Dylan Harper still dropped twenty-six points.",["HARPER","26 POINTS"]),
("Stephon Castle added twenty-four more.",["CASTLE","24 POINTS"]),
("Now San Antonio sits at twenty-eight and six.",["28-6","RECORD"]),
("That is how they won by thirty-six without Wemby.",["NO WEMBY","NO PROBLEM"])])
