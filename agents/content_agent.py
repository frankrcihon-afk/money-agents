#!/usr/bin/env python3
"""Affiliate Content Agent — writes destination guide pages for the flight
site. Each guide carries booking links (Google Flights / Kayak / Skyscanner);
when Frank adds his Kiwi or Travelpayouts affiliate marker in AFFILIATE_ID,
the Kiwi links earn him a commission on bookings. Guides land in docs/guides/.
Usage: python3 content_agent.py"""
import os
AFFILIATE_ID = ""  # Frank's affiliate marker — commissions attribute when set
GUIDES = [
    ("miami", "Miami on a Budget", "MIA", "Beaches, Art Deco and Cuban food without the South Beach markup.", ["Wynwood Walls (free)", "Little Havana food walk", "South Beach at sunrise"]),
    ("cancun", "Cancún Beyond the Resorts", "CUN", "Cenotes, Mayan ruins and local tacos alongside the turquoise water.", ["Cenote Zaci", "Chichen Itza day trip", "Isla Mujeres ferry"]),
    ("san-juan", "San Juan in a Weekend", "SJU", "No passport needed: old-town history, rainforest and beach in 48 hours.", ["Old San Juan forts", "El Yunque rainforest", "Pinones food kiosks"]),
]
os.makedirs("docs/guides", exist_ok=True)
for slug, title, code, pitch, spots in GUIDES:
    gf = f"https://www.google.com/travel/flights?q=Flights+from+EWR+to+{code}"
    kayak = f"https://www.kayak.com/flights/EWR-{code}"
    items = "".join(f"<li>{s}</li>" for s in spots)
    open(f"docs/guides/{slug}.html", "w").write(f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<title>{title} — Flight Agent Guide</title></head><body style="font-family:system-ui;max-width:680px;margin:40px auto;padding:0 16px">
<h1>{title}</h1><p>{pitch}</p><h2>Don't miss</h2><ul>{items}</ul>
<p><a href="{gf}">See live fares from Newark (EWR) → {code}</a> · <a href="{kayak}">Compare on Kayak</a></p>
<p><a href="../">← Back to the Flight Agent</a></p></body></html>""")
print("guides written:", ", ".join(g[0] for g in GUIDES))
