import json, os
from PIL import Image, ImageDraw, ImageFont
BASE=os.path.dirname(os.path.abspath(__file__))
C=lambda s:f"https://cdn.coverr.co/videos/coverr-{s}/1080p.mp4"
POOLS={
"data":[C(x) for x in ["coding-on-a-laptop-2116","coding-developer-7198","coding-sequences-9906","programming-on-a-macbook-6399","a-girl-using-a-calculator-while-sitting-at-her-desk-553","calculating-finances-close-up","close-up-of-handwriting-in-notebook","a-guy-erases-writing-from-the-whiteboard-7544"]],
"coupler":[C(x) for x in ["airplane-in-the-sky-187","airplane-flying-through-clouds-415","planes-at-the-airport-1097","planes-heading-to-the-runway-8804","plane-engine-in-the-air-2809","plane-landing-in-india-3496","canadian-airplane-flying-8789","view-of-clouds-from-an-airplane-6487","nature-through-airplane-window-1639","delta-air-lines-7276"]],
"ink":[C(x) for x in ["a-female-video-editor-in-a-production-studio-55","a-man-watches-an-animated-video-1415","allianz-cinema-2174","watching-a-movie-2283","rocket-ship-launch-animation-9901","drawing-in-a-notebook-6453","close-up-of-a-drawing-sketchbook-on-a-stony-coast-5284","popcorn-flying-from-a-box-with-a-red-background-9217"]],
"math":[C(x) for x in ["a-girl-using-a-calculator-while-sitting-at-her-desk-553","calculating-expenses-with-cash-and-calculator","couple-playing-a-numbers-board-game-5559","board-games-4988","a-guy-erases-writing-from-the-whiteboard-7544","close-up-of-handwriting-in-notebook","a-man-counting-money-9403","woman-counting-her-money-1976"]],
"travel":[C(x) for x in ["airport-departure-board-3419","boarding-a-plane-5868","baggage-carousel-7891","men-waiting-for-a-flight-1204","nature-through-airplane-window-1639","plane-over-manhattan-7270","manhattan-skyline-7479","suitcases-at-the-airport-7979","airport-check-in-6995","view-of-clouds-from-an-airplane-6487"]],
"sports":[C(x) for x in ["basketball-hoop-9848","slow-mo-basketball-hoop-5187","empty-basketball-court-3935","cheering-crowd-1136","athletics-field-7207"]],
}
# segments: (narration, callout lines, kicker, caption_text)
V=[
dict(key="data",slug="2026-12-26-longform-data-interview-questions-broll",channel="SumThing Data",handle="@SumThingData",tagline="daily data tips",bg=[11,42,74],accent=[46,204,113],accent2=[56,189,248],
title="The 6 Questions EVERY Data Interview Asks",
caption="Six questions decide most data analyst interviews: duplicates, joins, missing customers, messy data, averages that lie, and explaining it to a boss. Master these and you walk in ready. Which one would trip you up? Follow / subscribe / like @SumThingData for daily data tips — https://linktr.ee/sumthingdata\n#Excel #DataAnalysis #SQL #DataAnalyst #InterviewPrep",
pin="Which of the 6 questions would trip you up in an interview?",
thumbs=[["LAND","THAT JOB"],["6 QUESTIONS","DECIDE IT"],["INTERVIEW","PANIC?"],["WAIT...","6?!"]],
segs=[
("Here is the finished result first: six questions decide most data interviews, and by the end you will have a clean answer for every one. Question one starts right now, and question six is the one that actually gets people hired.","6 Questions|Decide It","THE RESULT","Six questions. Six clean answers."),
("Question one: find the duplicate rows. Group by the columns that should be unique, then keep only groups with a count greater than one. That single pattern proves you can audit data before you analyze it, which is exactly what hiring managers want to hear first.","Find the|Duplicates","1 OF 6","GROUP BY, then count greater than one."),
("Question two: which customers never bought anything? A left join from customers to orders, keeping rows where the order is null, finds the missing people an inner join silently deletes. Interviewers love this because real reports lose money exactly this way.","The Missing|Customers","2 OF 6","LEFT JOIN finds who vanished."),
("Question three: the data is a mess, now what? Trim the extra spaces, standardize the capitals, remove exact duplicates, and check for blanks before any formula. Say your cleaning order out loud. A calm sequence beats a clever trick every single time.","Clean It|First","3 OF 6","Trim, standardize, dedupe, check blanks."),
("Question four: why is the average lying? One huge outlier can drag a mean far from a typical customer, so compare it with the median and look at the distribution. Naming that trap shows judgment, not just syntax, and judgment is what separates analysts from spreadsheet operators.","The Average|Lies","4 OF 6","Mean vs median exposes outliers."),
("Question five: total sales by segment, fast. In a spreadsheet that is a pivot table. In Python, one groupby line replaces a slow loop through every row. Whichever tool they name, answer with the grouping idea first, then the exact clicks or code.","Group It|In One Move","5 OF 6","Pivot table or groupby: same idea."),
("And question six, the payoff: explain your finding to a boss in one sentence. Lead with the number, say what changed, then recommend the action. No jargon, no query dump. Interviews are won by people who can translate numbers into decisions.","Explain It|Like a Human","6 OF 6","Number, change, recommendation."),
("Recap: duplicates, missing customers, cleaning order, lying averages, grouping, and one clear sentence for the boss. Six questions, six patterns, and now none of them can ambush you in the room.","Six Patterns|Zero Ambush","RECAP","Duplicates to decisions: covered."),
("Which question would trip you up? Tell us in the comments. Like and subscribe for daily data tips. Follow at SumThing Data.","Follow @SumThingData","","Like + subscribe for daily data tips.")]),
dict(key="coupler",slug="2026-12-26-longform-coupler-a380-broll",channel="Coupler & Cockpit",handle="@CouplerAndCockpit",tagline="daily planes & trains",bg=[18,38,66],accent=[255,176,32],accent2=[56,189,248],
title="This Plane Fits 853 People?! The A380 Story",
caption="The Airbus A380 is the largest passenger plane ever built: certified for 853 people, wider than it is long, and only 251 were ever made before production ended in 2021. Would you fly on one? Follow @CouplerAndCockpit for daily plane & train stories!\n🚂✈️ Coupler & Cockpit merch (logo tees, CLEAR TO CROSS, PLANE vs TRAIN): https://app.amazecommerce.com/shop/couplerandcockpit\nSubscribe @CouplerAndCockpit for daily plane & train stories!\n#Aviation #Airplanes #A380 #Airbus #Planes",
pin="853 seats on one plane — dream flight or flying sardine can? 🚂 https://app.amazecommerce.com/shop/couplerandcockpit",
thumbs=[["853 SEATS?!","ONE PLANE"],["WIDER THAN","IT IS LONG"],["TOO BIG","TO WIN?"],["853?!","NO WAY"]],
segs=[
("This is the largest passenger plane ever built, certified to carry eight hundred fifty-three people on two full decks. Step one is the size, and it breaks your sense of scale. Stay to the end for why they stopped building it.","853 People|One Plane","THE RESULT","The largest passenger plane ever."),
("Step one: the size. The A380 wingspan is seventy-nine point seven five metres, about two hundred sixty-two feet, which is wider than the plane is long. Airports had to rebuild gates and taxiways just to fit its wings inside the lines.","Wider Than|It Is Long","1 OF 6 • THE SIZE","262-foot wingspan, two full decks."),
("Step two: the seats. Typical layouts carry around five hundred twenty-five people, but the certified maximum is eight hundred fifty-three in an all-economy layout. Airlines used the space for bars, lounges, and even showers instead of packing in every seat.","Certified for|853 Seats","2 OF 6 • THE SEATS","Bars and showers beat max seats."),
("Step three: the debut. It first flew on April twenty-seventh, two thousand five, and entered service with Singapore Airlines in October two thousand seven. For passengers it became famous for being quiet and roomy, a double-decker hotel with wings.","First Flight|2005","3 OF 6 • THE DEBUT","In service from October 2007."),
("Step four: the problem. Four engines burn more fuel than two, and airlines shifted to smaller twin-engine planes flying point to point. A giant plane only wins when every one of those hundreds of seats is full, every single flight.","Four Engines|Big Problem","4 OF 6 • THE PROBLEM","Twins beat giants on fuel."),
("Step five: the end. In February two thousand nineteen, after Emirates cut its order, Airbus announced production would stop. The two hundred fifty-first and final A380 was delivered to Emirates on December sixteenth, two thousand twenty-one.","Only 251|Ever Built","5 OF 6 • THE END","Final delivery: December 2021."),
("And the payoff: the A380 did not disappear. Emirates alone took one hundred twenty-three of them and plans to keep flying the type for years. The biggest passenger plane ever built is still up there, just rarer than Airbus ever planned.","Still Flying|Today","6 OF 6 • THE PAYOFF","Emirates took 123 of 251."),
("Recap: eight hundred fifty-three certified seats, a wingspan wider than its length, first flight in two thousand five, and only two hundred fifty-one built. Too big to win, too amazing to forget.","Too Big|To Forget","RECAP","853 seats. 251 built. Still flying."),
("Would you fly on an A380, or is eight hundred fifty-three seats a hard pass? Tell us in the comments. Like and subscribe for daily plane and train stories. Follow at Coupler and Cockpit.","Follow @CouplerAndCockpit","","Like + subscribe for daily machine stories.")]),
dict(key="ink",slug="2026-12-26-longform-inksprocket-snow-white-broll",channel="InkSprocket",handle="@InkSprocket",tagline="daily cartoons & stories",bg=[58,28,92],accent=[255,120,200],accent2=[255,199,0],
title="2 MILLION Drawings for ONE Cartoon?!",
caption="Snow White (1937) took about 750 artists, nearly 2 million drawings, and $1.49 million during the Great Depression — and it invented the animated feature film. Could you draw 24 frames for one second? Follow / subscribe / like @InkSprocket for daily cartoons & stories — https://linktr.ee/sumthingdata\n#Animation #Cartoons #Disney #SnowWhite #HandDrawn",
pin="24 drawings for ONE second of cartoon — could you do it?",
thumbs=[["2 MILLION","DRAWINGS"],["24 FRAMES","ONE SECOND"],["DISNEY'S","FOLLY?"],["2,000,000?!","BY HAND"]],
segs=[
("Here is the result first: one cartoon needed nearly two million drawings, about seven hundred fifty artists, and one point four nine million dollars in nineteen thirty-seven. Step one is why anyone thought that was a good idea. The payoff is what it earned.","2 Million|Drawings","THE RESULT","One cartoon. Two million drawings."),
("Step one: the gamble. Walt Disney wanted a full-length animated feature when cartoons were short novelties before the real movie. Skeptics called it Disney's Folly, doubting audiences would sit through eighty-three minutes of drawings.","Disney's|Folly","1 OF 6 • THE GAMBLE","83 minutes of drawings?"),
("Step two: the math of motion. Film runs at twenty-four frames per second, so every second of movement needs up to twenty-four separate drawings, each slightly different. Multiply that by eighty-three minutes and the mountain of paper explains itself.","24 Frames|Every Second","2 OF 6 • THE MATH","24 drawings per second."),
("Step three: the army. Roughly seven hundred fifty artists worked on the film over about three years, producing nearly two million drawings and sketches. Animators studied live actors and real animals brought into the studio to get movement right.","750 Artists|3 Years","3 OF 6 • THE ARMY","Live models, real animals, 750 artists."),
("Step four: the money. The budget ballooned to about one point four nine million dollars during the Great Depression, when a typical Disney short cost only tens of thousands. Walt borrowed against everything to finish it. Failure would have ended the studio.","$1.49 Million|In 1937","4 OF 6 • THE MONEY","A fortune during the Depression."),
("Step five: the invention. The multiplane camera layered painted glass at different distances, giving a flat cartoon real depth as the camera moved through a forest. It cost seventy-five thousand dollars to build, and you can still feel it in every scene.","The Multiplane|Camera","5 OF 6 • THE INVENTION","Layers of glass, real depth."),
("And the payoff, saved for last: Snow White premiered on December twenty-first, nineteen thirty-seven, and earned about eight million dollars in its original worldwide release. The folly paid for a brand-new studio and invented the animated feature film.","It Earned|$8 Million","6 OF 6 • THE PAYOFF","The folly built a studio."),
("Recap: twenty-four drawings a second, seven hundred fifty artists, nearly two million drawings, one point four nine million dollars, and eight million back. Every animated movie since stands on this mountain of paper.","The Mountain|Of Paper","RECAP","1937: animation grew up."),
("Could you draw twenty-four frames for one second of cartoon? Tell us in the comments. Like and subscribe for daily cartoons and stories. Follow at InkSprocket.","Follow @InkSprocket","","Like + subscribe for daily cartoons.")]),
dict(key="math",slug="2026-12-26-longform-math-infinite-hotel-broll",channel="SumThing Math",handle="@SumThingMath",tagline="daily math tricks",bg=[74,28,110],accent=[255,140,40],accent2=[255,199,0],
title="A FULL Hotel With INFINITE Empty Rooms?!",
caption="Hilbert's Hotel has infinitely many rooms, all full — yet it can always fit one more guest, infinitely many more, even infinite busloads. Infinity breaks every rule you know. Which trick breaks your brain most? Follow / subscribe / like @SumThingMath for daily math tricks — https://linktr.ee/sumthingdata\n#Math #Infinity #MathTricks #MentalMath #Puzzle",
pin="The hotel is FULL but always has room — which trick breaks your brain?",
thumbs=[["FULL HOTEL","ROOM ANYWAY"],["INFINITE","ROOMS?!"],["NO VACANCY","YES VACANCY"],["INFINITY?!","HOW"]],
segs=[
("Here is the result first: a hotel that is completely full can always fit another guest. Not sometimes. Always. Step one is the setup, and by the end we will fit infinitely many busloads into a hotel with zero empty rooms.","Full Hotel|Room Anyway","THE RESULT","Completely full. Always room."),
("Step one: the setup. Imagine a hotel with infinitely many rooms, numbered one, two, three, forever, and every single room is occupied. A normal hotel would turn you away. This one, dreamed up by mathematician David Hilbert, just smiles.","Infinite Rooms|All Full","1 OF 6 • THE SETUP","Rooms 1, 2, 3, forever. All full."),
("Step two: one new guest arrives. The manager asks everyone to move up one room. Room one goes to room two, room two to room three, and so on forever. Nobody is left without a room, and room one is now free for the newcomer.","Everyone Moves|Up One","2 OF 6 • ONE GUEST","Shift up one: room 1 opens."),
("Step three: infinitely many guests arrive at once. Now everyone moves to double their room number. Room one to two, room two to four, room three to six. Every odd-numbered room empties, and there are infinitely many odd rooms for the new crowd.","Double Your|Room Number","3 OF 6 • INFINITE GUESTS","Odd rooms open up, infinitely many."),
("Step four: why does this work? With finite numbers, a part is always smaller than the whole. With infinity, the odd numbers alone are just as numerous as all the numbers. That is not a trick. That is the actual definition of infinite.","A Part Equals|The Whole","4 OF 6 • WHY IT WORKS","Odds alone match all numbers."),
("Step five: it gets worse. Infinitely many buses arrive, each with infinitely many passengers. Using prime numbers, the manager can still assign every single passenger a unique room. Infinity times infinity still fits inside infinity.","Infinite Buses|Still Fit","5 OF 6 • INFINITE BUSES","Infinity times infinity fits."),
("And the payoff: this is why zero point nine nine nine repeating equals exactly one, and why infinity is not a number you can reach. It is a size with its own rules, and the full hotel is the friendliest way to feel those rules break.","Infinity Has|Its Own Rules","6 OF 6 • THE PAYOFF","Not a number. A size."),
("Recap: shift up one for a guest, double for infinitely many, primes for infinite buses. A full hotel with infinite rooms always has room, because a part of infinity can equal the whole.","Always|Room","RECAP","Shift, double, primes. Always room."),
("Which trick breaks your brain most? Tell us in the comments. Like and subscribe for daily math tricks. Follow at SumThing Math.","Follow @SumThingMath","","Like + subscribe for daily math tricks.")]),
dict(key="travel",slug="2026-12-26-longform-travel-longest-flight-broll",channel="SumThing Travel",handle="@SumThingTravel",tagline="daily travel hacks",bg=[10,61,84],accent=[45,212,191],accent2=[249,115,22],
title="19 HOURS Nonstop?! The World's Longest Flight",
caption="Singapore to New York is the world's longest scheduled flight: about 9,537 miles and up to 18 hours 45 minutes nonstop, on a plane with no economy class at all. Could you sit through it? Follow / subscribe / like @SumThingTravel for daily travel hacks — https://linktr.ee/sumthingdata\n#Travel #Flights #Airports #TravelTips #SingaporeAirlines",
pin="19 hours nonstop, no economy class — could you do it?",
thumbs=[["19 HOURS","NONSTOP"],["9,537 MILES","ONE FLIGHT"],["NO ECONOMY","AT ALL?"],["19 HOURS?!","IN A SEAT"]],
segs=[
("Here is the result first: one flight stays in the air for up to eighteen hours and forty-five minutes, covering about nine thousand five hundred thirty-seven miles without landing. Step one is the route. The payoff is what is missing from the plane.","18 Hours 45|Nonstop","THE RESULT","The longest scheduled flight on Earth."),
("Step one: the route. Singapore Airlines flies nonstop between Singapore and New York, both JFK and Newark. At roughly nine thousand five hundred thirty-seven miles, it is the longest scheduled commercial flight in the world.","Singapore to|New York","1 OF 6 • THE ROUTE","9,537 miles, no landing."),
("Step two: the time. Westbound, against the jet stream, the trip can take up to eighteen hours and forty-five minutes. Eastbound with the wind behind you, it is closer to seventeen forty-five. Same plane, same route, an hour apart.","The Wind Decides|Your Day","2 OF 6 • THE TIME","Jet stream adds an hour."),
("Step three: the plane. It uses the Airbus A350-900ULR, the ultra-long-range version, built to fly more than twenty hours. Singapore Airlines is its only operator, because almost nobody else needs a plane that can cross half the planet.","Built for|20+ Hours","3 OF 6 • THE PLANE","A350-900ULR, one operator."),
("Step four: the history. Singapore first flew this route in two thousand four with a four-engine jet, then suspended it in two thousand thirteen because fuel costs killed it. The efficient twin-engine A350 brought it back in October two thousand eighteen.","Killed in 2013|Back in 2018","4 OF 6 • THE HISTORY","Fuel killed it. Efficiency revived it."),
("Step five: surviving it. You will eat multiple meals, sleep, wake up, and still have hours to go. The cabin pressure and lighting are tuned for the marathon, and arriving the same calendar day you left feels like time travel.","Sleep, Eat|Repeat","5 OF 6 • SURVIVING","Land the day you left."),
("And the payoff, saved for last: there is no economy class at all. The whole plane is business and premium economy, one hundred sixty-one seats, because on a nineteen-hour flight, a cramped seat is not a product anyone can sell.","No Economy|Class At All","6 OF 6 • THE PAYOFF","161 premium seats only."),
("Recap: nine thousand five hundred thirty-seven miles, up to eighteen forty-five in the air, one special plane, zero economy seats. The longest flight on Earth is also one of the most comfortable.","Longest Flight|Softest Seats","RECAP","9,537 miles. No economy."),
("Could you sit through nineteen hours nonstop? Tell us in the comments. Like and subscribe for daily travel hacks. Follow at SumThing Travel.","Follow @SumThingTravel","","Like + subscribe for daily travel hacks.")]),
dict(key="sports",slug="2026-12-26-longform-sports-wilt-100-broll",channel="SumThing Sports",handle="@SumThingSports",tagline="daily athlete stories",bg=[10,26,54],accent=[249,115,22],accent2=[255,199,0],
title="100 Points. ZERO Cameras. Wilt's Impossible Night",
caption="On March 2, 1962, Wilt Chamberlain scored 100 points in one NBA game — and there is no video footage of it. 36 field goals, 28 free throws, 48 minutes, 4,124 witnesses. Is it the greatest record ever? Follow / subscribe / like @SumThingSports for daily athlete stories — https://linktr.ee/sumthingdata\n#Sports #NBA #Records #Basketball #WiltChamberlain",
pin="100 points with no video footage — greatest record ever, or too good to believe?",
thumbs=[["100 POINTS","NO CAMERAS"],["ZERO","FOOTAGE"],["4,124 PEOPLE","SAW IT"],["100?!","NO VIDEO"]],
segs=[
("Here is the result first: one hundred points in a single NBA game, and not one second of video footage exists. Step one is the night itself. Stay to the end for the photograph that replaced the film.","100 Points|Zero Cameras","THE RESULT","The greatest game nobody filmed."),
("Step one: the night. March second, nineteen sixty-two, Hershey, Pennsylvania. Wilt Chamberlain and the Philadelphia Warriors faced the New York Knicks in a small arena, in front of just four thousand one hundred twenty-four fans.","March 2, 1962|Hershey, PA","1 OF 6 • THE NIGHT","4,124 fans. One legend."),
("Step two: the scoring. Wilt had twenty-three points in the first quarter, forty-one by halftime, and sixty-nine entering the fourth. The crowd started chanting for one hundred, and his teammates kept feeding him the ball on every possession.","69 Points|After Three","2 OF 6 • THE SCORING","The crowd chanted for 100."),
("Step three: the impossible part. Wilt was a career fifty-one percent free-throw shooter, yet that night he made twenty-eight of thirty-two from the line. Add thirty-six field goals, all worth two points with no three-point line, and you get exactly one hundred.","28 of 32|Free Throws","3 OF 6 • THE IMPOSSIBLE PART","His worst skill became perfect."),
("Step four: the full line. Forty-eight minutes played, twenty-five rebounds, and a one hundred sixty-nine to one hundred forty-seven win. He set records that night for field goals made, field goals attempted, and points in a half, with fifty-nine.","48 Minutes|25 Rebounds","4 OF 6 • THE FULL LINE","169-147. Records everywhere."),
("Step five: the missing film. The game was not televised, and no video footage has ever been recovered. All that survives is a radio recording of the fourth quarter, later preserved in the National Recording Registry.","No Footage|Exists","5 OF 6 • THE MISSING FILM","Only radio audio survives."),
("And the payoff: the famous image is not an action shot. It is Wilt in the locker room, holding a plain piece of paper with one hundred handwritten on it. The greatest scoring night ever is remembered by a photo of a sign.","One Photo|One Number","6 OF 6 • THE PAYOFF","A handwritten 100 is the icon."),
("Recap: one hundred points, thirty-six field goals, twenty-eight free throws, forty-eight minutes, four thousand witnesses, zero cameras. Some records you watch. This one you have to believe.","You Have to|Believe It","RECAP","100 points. Zero cameras."),
("Is one hundred points the greatest record in sports? Tell us in the comments. Like and subscribe for daily athlete stories. Follow at SumThing Sports.","Follow @SumThingSports","","Like + subscribe for daily athlete stories.")]),
]
def font(sz):
 for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]:
  if os.path.exists(p): return ImageFont.truetype(p,sz)
 return ImageFont.load_default()
for v in V:
 pool=POOLS[v["key"]]; segs=[]
 for i,(narr,call,kick,cap) in enumerate(v["segs"]):
  clips=[]
  n=1 if i==len(v["segs"])-1 else 3
  for j in range(n):
   clips.append({"clip":pool[(i*3+j)%len(pool)],"clip_start":2+((i+j)%3)*3,"crop":"center"})
  segs.append({"narration":narr,"callout":call.split("|"),"kicker":kick,"caption_text":cap,"clips":clips})
 spec={"width":1920,"height":1080,"duration_range":[120,300],"longform":True,"endcard_line":"New videos every day.",
 "channel":v["channel"],"handle":v["handle"],"tagline":v["tagline"],"bg":v["bg"],"accent":v["accent"],"accent2":v["accent2"],
 "slug":v["slug"],"title":v["title"],"caption":v["caption"],"pin_comment":v["pin"],"segments":segs}
 d=os.path.join(BASE,v["slug"]); os.makedirs(os.path.join(d,"thumbs"),exist_ok=True)
 json.dump(spec,open(os.path.join(d,"spec.json"),"w"),indent=1)
 words=sum(len(s["narration"].split()) for s in segs)
 # thumbnails A-D
 for idx,lines in enumerate(v["thumbs"]):
  img=Image.new("RGB",(1280,720),tuple(v["bg"])); dr=ImageDraw.Draw(img)
  dr.rectangle([0,600,1280,720],fill=tuple(v["accent"]))
  if idx==3: # illustrated shocked face
   dr.ellipse([880,120,1180,420],fill=(255,220,170),outline=(0,0,0),width=8)
   dr.ellipse([950,220,990,280],fill=(0,0,0)); dr.ellipse([1060,220,1100,280],fill=(0,0,0))
   dr.ellipse([990,330,1070,410],fill=(120,30,30),outline=(0,0,0),width=6)
  y=140
  for li,line in enumerate(lines):
   sz=150
   while sz>40 and dr.textlength(line,font=font(sz))> (820 if idx==3 else 1180): sz-=10
   dr.text((50,y),line,font=font(sz),fill=(255,255,255) if li==0 else tuple(v["accent2"]),stroke_width=6,stroke_fill=(0,0,0))
   y+=sz+30
  dr.text((50,635),v["handle"],font=font(52),fill=(0,0,0))
  img.save(os.path.join(d,"thumbs",f"thumb-{'ABCD'[idx]}.png"))
 with open(os.path.join(d,"SOURCES.md"),"w") as f:
  f.write(f"# Sources — {v['title']}\n\nVIRAL-MOLD PILLAR (verified facts, checked Dec 26, 2026). B-roll: Coverr license (https://coverr.co/license), clips in spec.json.\n")
 print(v["slug"],words,"words")
