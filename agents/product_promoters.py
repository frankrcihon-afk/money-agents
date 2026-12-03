"""Product Promoter Bots — one promoter bot per listing.
Each bot generates a ready-to-post promo pack for its product: 3 X posts,
1 LinkedIn post, 1 community (Reddit/forum) value-first post, target
communities, and hashtags. Nothing is posted automatically — Frank
approves and posts (platforms ban automated promo posting anyway).
Output: promo/<slug>.md per listing. Run: python3 agents/product_promoters.py
"""
import os

LISTINGS = [
    # slug, name, price, audience, pain, hook
    ("ats-resume-template", "ATS Resume Template — Data Analyst Edition", 19, "data analyst job seekers", "resumes rejected by ATS filters before a human sees them", "the exact section order and skills layout ATS filters search for"),
    ("sql-cheat-sheet", "SQL Interview Cheat Sheet", 12, "analysts prepping for interviews", "blanking on window functions mid-interview", "20 patterns with worked answers you can study in one evening"),
    ("internship-tracker", "Internship Application Tracker Spreadsheet", 9, "students applying to internships", "losing track of deadlines and statuses across 50+ applications", "a pipeline view from Applied to Offer with every deadline in one place"),
    ("pandas-pattern-pack", "Python pandas Pattern Pack", 15, "analysts moving from Excel to Python", "knowing syntax but not the workflow real analysis needs", "the 15 patterns behind 90% of day-to-day analysis, with sanity checks"),
    ("excel-power-query-guide", "Excel Power Query & PivotTables Field Guide", 15, "Excel analysts leveling up", "manual copy-paste cleaning that eats hours every week", "Power Query steps that automate the cleanup, including unpivot"),
    ("interview-prep-pack", "Data Analyst Interview Prep Pack", 19, "analysts with interviews coming up", "not knowing what a strong answer actually sounds like", "25 questions with model answers plus a 7-day study plan"),
    ("freelance-starter-kit", "Freelance Data Analyst Starter Kit", 24, "analysts starting freelance work", "underpricing and scope creep on a first client", "a 2026 pricing guide, proposal templates, and a scope checklist"),
    ("github-portfolio-templates", "GitHub Portfolio README Templates", 9, "analysts building a portfolio", "a GitHub profile recruiters can't scan or understand", "3 README styles with the Question-Data-Method-Result formula"),
    ("excel-formulas-guide", "Excel Formulas Field Guide", 12, "Excel users at every level", "Googling the same formula syntax every single week", "the 30 formulas analysts actually use, each with its common error and fix"),
    ("python-viz-pack", "Data Visualization With Python Starter Pack", 15, "analysts who present data", "charts that look amateur in reports and slides", "6 chart recipes plus styling rules that look professional"),
    ("statistics-workbook", "Statistics for Analysts Workbook", 14, "analysts shaky on statistics", "p-values and confidence intervals explained in jargon", "plain-English stats with worked examples and stakeholder-ready sentences"),
    ("cyber-small-business", "Cybersecurity Basics for Small Business", 19, "small business owners", "knowing they should 'do security' with no idea where to start", "the 12 controls that stop most incidents, each with a done-when test"),
    ("linkedin-optimization", "LinkedIn Profile Optimization for Data Analysts", 11, "job-hunting analysts and students", "a LinkedIn profile recruiters scroll past", "headline formulas and bullet rewrites that quantify your work"),
    ("career-bundle", "Data Analyst Career Bundle", 49, "analysts who want the whole toolkit", "buying job-search help piecemeal", "all 8 core products in one download"),
    ("complete-library", "Complete Data Analyst Library", 99, "serious analysts building a reference shelf", "a scattered pile of half-finished guides", "all 13 products at half the combined price"),
    ("pro-bundle", "Analyst Pro Bundle", 199, "analysts with a messy dataset right now", "a spreadsheet too broken to analyze", "the full library plus a done-for-you cleanup of your file in 48 hours"),
    ("business-bundle", "Business Bundle", 499, "small business owners", "flying blind on sales and customer numbers", "the full library plus a one-page KPI dashboard built from your data"),
    ("service-data-cleanup", "Data Cleanup & Spreadsheet Rescue (Service)", 150, "anyone with a messy spreadsheet", "hours lost fighting duplicates and broken formats", "send the file, get a clean analysis-ready version in 48 hours"),
    ("service-dashboard-build", "Small Business KPI Dashboard Build (Service)", 750, "small business owners", "no single view of how the business is doing", "up to 8 KPIs on one page, with a walkthrough and the clean data behind it"),
    ("service-monthly-report", "Monthly Data Report Service", 199, "small business owners", "wanting analyst insight without hiring an analyst", "a one-page report every month: what changed and what it means"),
]

COMMUNITIES = {
    "data": ["r/dataanalysis", "r/SQL", "r/excel", "r/learnpython", "DataTalks.Club", "LinkedIn data groups"],
    "career": ["r/careerguidance", "r/resumes", "r/internships", "LinkedIn job-search groups"],
    "biz": ["r/smallbusiness", "r/Entrepreneur", "local business Facebook groups"],
}

def communities_for(slug):
    if slug.startswith("service") or slug in ("cyber-small-business", "business-bundle"):
        return COMMUNITIES["biz"] + COMMUNITIES["data"][:2]
    if slug in ("ats-resume-template", "internship-tracker", "linkedin-optimization", "interview-prep-pack"):
        return COMMUNITIES["career"] + COMMUNITIES["data"][:2]
    return COMMUNITIES["data"]

def pack(slug, name, price, audience, pain, hook):
    tags = "#DataAnalytics #DataAnalyst" + (" #SmallBusiness" if "biz" in str(communities_for(slug)) else " #CareerTips")
    return f"""# Promo pack — {name} (${price})
Audience: {audience}

## X / Twitter posts
1. If you're dealing with {pain}, I put together {name} — {hook}. ${price}, instant download. [STORE LINK]
2. Most {audience} don't fail on skill. They fail on {pain}. This fixes that: {hook}. [STORE LINK]
3. New in the store: {name} (${price}). Built for {audience}: {hook}. [STORE LINK]

## LinkedIn post
For {audience}, the recurring blocker isn't talent — it's {pain}.

So I built {name}: {hook}. It's ${price} in my store, and it distills what actually works in day-to-day data work (no theory padding).

Link in comments. If you grab it, tell me what you'd add to the next edition.

## Community post (value-first — teach, then mention)
Title: What I learned fixing {pain}
Body: Share the 3 biggest lessons from the product's topic, genuinely useful on their own.
End with: "I turned the full system into {name} (${price}) if anyone wants the complete version — happy to answer questions here either way."

## Target communities
{', '.join(communities_for(slug))}

## Hashtags
{tags} #Python #SQL #Excel

## Rules for the human posting this
- One promo post per community per week max; be a member first, poster second.
- Replace [STORE LINK] with the live Gumroad link once the listing is published.
- Answer every comment/question the same day — that is where sales come from.
"""

os.makedirs("promo", exist_ok=True)
for row in LISTINGS:
    slug = row[0]
    open(f"promo/{slug}.md", "w").write(pack(*row))
print(f"promo packs written: {len(LISTINGS)}")
