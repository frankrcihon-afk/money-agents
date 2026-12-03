# Money Agents

A fleet of small agents that build income paths for Frank Cihon. Each agent
does everything up to the step that needs Frank himself — his accounts, his
approval, his payment rails.

| Agent | What it does | Revenue path | Frank's step |
|---|---|---|---|
| `agents/gig_finder.py` | Scans RemoteOK + Remotive for freelance data gigs matching his skills; ranked report + draft proposals | Freelance income | Pick a gig, send the proposal |
| `agents/product_studio.py` | Generates digital products (resume template, SQL cheat sheet, tracker sheet) into `products/` | Gumroad/Etsy sales | List them on his Gumroad |
| `agents/content_agent.py` | Writes destination guides with booking links for the Flight Agent | Affiliate commissions | Add his Kiwi/Travelpayouts affiliate ID |
| Premium funnel | Already wired into the Job Agent site (Stripe checkout + Supabase premium flag) | $9/mo subscriptions | Stripe account + Supabase setup |

Run any agent with `python3 agents/<name>.py`. Reports land in `reports/`,
products in `products/`, guides in `docs/guides/`.

Live dashboard: https://frankrcihon-afk.github.io/money-agents/
