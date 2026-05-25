import csv
import random
from datetime import date, timedelta
import math

random.seed(42)

CHANNELS = ["Instagram", "Google Search", "LinkedIn", "TikTok"]
AUDIENCES = ["18 to 24", "25 to 34", "35 to 44", "45 plus"]
CAMPAIGNS = {
    "Instagram": ["Brand Awareness Q1", "Cashback Offer Spring", "Referral Push May"],
    "Google Search": ["Keyword No Fee Account", "Keyword Digital Bank", "Keyword Best Savings Rate"],
    "LinkedIn": ["Young Professionals", "New Grads Targeting", "Side Income Audience"],
    "TikTok": ["Gen Z Awareness", "Viral Cashback Challenge", "Creator Partnership"],
}

CHANNEL_PROFILES = {
    "Instagram": {
        "daily_budget": 850,
        "cpc": (1.20, 0.40),
        "ctr": (0.038, 0.008),
        "conversion_rate": (0.031, 0.009),
        "avg_revenue_per_conversion": (48, 18),
        "cpm": (12.50, 2.50),
    },
    "Google Search": {
        "daily_budget": 1100,
        "cpc": (2.80, 0.70),
        "ctr": (0.062, 0.012),
        "conversion_rate": (0.071, 0.014),
        "avg_revenue_per_conversion": (72, 22),
        "cpm": (28.00, 5.00),
    },
    "LinkedIn": {
        "daily_budget": 600,
        "cpc": (6.20, 1.20),
        "ctr": (0.018, 0.005),
        "conversion_rate": (0.028, 0.010),
        "avg_revenue_per_conversion": (95, 30),
        "cpm": (38.00, 8.00),
    },
    "TikTok": {
        "daily_budget": 520,
        "cpc": (0.85, 0.25),
        "ctr": (0.052, 0.018),
        "conversion_rate": (0.019, 0.008),
        "avg_revenue_per_conversion": (32, 12),
        "cpm": (8.50, 1.80),
    },
}

start_date = date(2024, 10, 1)
end_date = date(2025, 3, 31)
total_days = (end_date - start_date).days + 1

rows = []
record_id = 1

for day_offset in range(total_days):
    current_date = start_date + timedelta(days=day_offset)
    month = current_date.strftime("%Y-%m")
    week = current_date.isocalendar()[1]
    is_weekend = current_date.weekday() >= 5
    day_of_week = current_date.strftime("%A")

    for channel in CHANNELS:
        profile = CHANNEL_PROFILES[channel]
        campaigns_list = CAMPAIGNS[channel]
        campaign = campaigns_list[day_offset % len(campaigns_list)]

        for audience in AUDIENCES:
            audience_multiplier = {
                "18 to 24": 1.0 if channel in ["Instagram","TikTok"] else 0.7,
                "25 to 34": 1.2 if channel in ["Instagram","Google Search"] else 0.9,
                "35 to 44": 1.1 if channel in ["Google Search","LinkedIn"] else 0.8,
                "45 plus": 0.7 if channel == "LinkedIn" else 0.5,
            }[audience]

            weekend_mult = 1.15 if channel in ["Instagram","TikTok"] and is_weekend else 0.90 if channel in ["Google Search","LinkedIn"] and is_weekend else 1.0

            budget_share = random.uniform(0.20, 0.35)
            spend = round(profile["daily_budget"] * budget_share * audience_multiplier * weekend_mult * random.uniform(0.88, 1.12), 2)

            impressions = int(spend / profile["cpm"][0] * 1000 * random.uniform(0.85, 1.15))
            clicks = int(impressions * random.gauss(profile["ctr"][0], profile["ctr"][1]) * audience_multiplier)
            clicks = max(0, clicks)
            cpc = round(spend / clicks, 2) if clicks > 0 else 0

            conv_rate = max(0.005, random.gauss(profile["conversion_rate"][0], profile["conversion_rate"][1]) * audience_multiplier)
            conversions = int(clicks * conv_rate)
            conversions = max(0, conversions)

            rev_per_conv = max(5, random.gauss(profile["avg_revenue_per_conversion"][0], profile["avg_revenue_per_conversion"][1]))
            revenue = round(conversions * rev_per_conv, 2)

            roas = round(revenue / spend, 2) if spend > 0 else 0
            cpa = round(spend / conversions, 2) if conversions > 0 else 0
            ctr = round(clicks / impressions * 100, 2) if impressions > 0 else 0
            conv_rate_pct = round(conversions / clicks * 100, 2) if clicks > 0 else 0
            profit = round(revenue - spend, 2)

            rows.append({
                "Record ID": f"REC{str(record_id).zfill(5)}",
                "Date": current_date.strftime("%Y-%m-%d"),
                "Month": month,
                "Week": week,
                "Day of Week": day_of_week,
                "Is Weekend": "Yes" if is_weekend else "No",
                "Channel": channel,
                "Campaign": campaign,
                "Audience Segment": audience,
                "Spend CAD": spend,
                "Impressions": impressions,
                "Clicks": clicks,
                "CTR %": ctr,
                "CPC CAD": cpc,
                "Conversions": conversions,
                "Conversion Rate %": conv_rate_pct,
                "Revenue CAD": revenue,
                "ROAS": roas,
                "CPA CAD": cpa,
                "Profit CAD": profit,
                "Profitable": "Yes" if profit > 0 else "No",
            })
            record_id += 1

rows.sort(key=lambda x: x["Date"])

with open('/home/claude/fintech-campaign/campaign-data.csv','w',newline='') as f:
    writer = csv.DictWriter(f, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)

print(f"Campaign dataset: {len(rows)} records")
print(f"Date range: {rows[0]['Date']} to {rows[-1]['Date']}")

from collections import defaultdict
channel_summary = defaultdict(lambda: {"spend":0,"revenue":0,"conversions":0,"clicks":0,"impressions":0})
for r in rows:
    ch = r["Channel"]
    channel_summary[ch]["spend"] += r["Spend CAD"]
    channel_summary[ch]["revenue"] += r["Revenue CAD"]
    channel_summary[ch]["conversions"] += r["Conversions"]
    channel_summary[ch]["clicks"] += r["Clicks"]
    channel_summary[ch]["impressions"] += r["Impressions"]

print("\nChannel performance summary:")
summary_rows = []
for ch, d in channel_summary.items():
    roas = round(d["revenue"]/d["spend"],2) if d["spend"]>0 else 0
    cpa = round(d["spend"]/d["conversions"],2) if d["conversions"]>0 else 0
    ctr = round(d["clicks"]/d["impressions"]*100,2) if d["impressions"]>0 else 0
    conv_rate = round(d["conversions"]/d["clicks"]*100,2) if d["clicks"]>0 else 0
    profit = round(d["revenue"]-d["spend"],2)
    print(f"  {ch}: spend ${round(d['spend'],0):,}, revenue ${round(d['revenue'],0):,}, ROAS {roas}x, CPA ${cpa}, profitable: {'Yes' if profit>0 else 'No'}")
    summary_rows.append({
        "Channel": ch,
        "Total Spend CAD": round(d["spend"],2),
        "Total Revenue CAD": round(d["revenue"],2),
        "Total Profit CAD": round(profit,2),
        "ROAS": roas,
        "CPA CAD": cpa,
        "CTR %": ctr,
        "Conversion Rate %": conv_rate,
        "Total Conversions": d["conversions"],
        "Total Clicks": d["clicks"],
        "Total Impressions": d["impressions"],
        "Profitable": "Yes" if profit>0 else "No",
    })

with open('/home/claude/fintech-campaign/channel-summary.csv','w',newline='') as f:
    writer = csv.DictWriter(f, fieldnames=summary_rows[0].keys())
    writer.writeheader()
    writer.writerows(summary_rows)

print("\nAll data written.")
