# fintech-campaign-analytics
# The Campaign That Spent Too Much
### Paid Media Performance Analysis for a Fictional Canadian Fintech

I noticed something while scrolling through my Instagram feed last week. Every second ad was a fintech app. Koho. Neo. Wealthsimple. All fighting for the same person. I started wondering which one of those ads was actually making money and which one was just burning budget. So I built the analysis.

---

## What this is

A paid media performance analytics system for a fictional Canadian digital bank called NorthPoint Financial. Six months of daily campaign spend data across four channels. The analysis separates the channels that are actually profitable from the ones that look good on paper but are losing money in practice.

---

## Live app

[Launch the Campaign Analytics Dashboard](https://fintech-campaign-analytics-2026.streamlit.app/)

---

## The core finding

LinkedIn has a 0.68x ROAS. For every dollar spent on LinkedIn the company earns back 68 cents. It is the highest CPA channel at $142.87 per conversion and the only channel in this dataset returning less than it costs.

Google Search is the opposite story. 10.87x ROAS. $6.67 CPA. The lowest cost per acquisition and the highest return. The channel that gets the least attention in social media conversations about marketing is the one doing the most work.

| Channel | Total Spend | Total Revenue | ROAS | CPA | Profitable |
|---------|------------|--------------|------|-----|------------|
| Google Search | $187K | $2.04M | 10.87x | $6.67 | Yes |
| Instagram | $155K | $654K | 4.21x | $11.47 | Yes |
| TikTok | $87K | $230K | 2.65x | $12.11 | Yes |
| LinkedIn | $99K | $67K | 0.68x | $142.87 | No |

TikTok had the highest click-through rate. Instagram had the most impressions. Neither of those metrics tells you whether the channel is making money. ROAS does.

---

## What the four tabs cover

The campaign overview tab shows six months of daily spend versus revenue by channel and a monthly trend breakdown.

The channel performance tab shows ROAS, CPA, CTR, and conversion rate for each channel with a break-even line at 1.0x so it is immediately clear which channels are above and below profitable.

The audience breakdown tab shows a heatmap of ROAS by channel and audience segment. The 25 to 34 segment is the strongest performer across Instagram and Google Search. The 45 plus segment underperforms on every channel.

The ROAS deep dive tab shows the monthly ROAS trend for each channel, the total profit and loss by channel over six months, and weekend versus weekday performance by channel.

---

## Files in this repo

| File | What it is |
|------|-----------|
| app.py | The Streamlit analytics app with four interactive tabs |
| campaign-data.csv | 2,912 daily campaign records across 4 channels, 4 audiences, and 6 months |
| channel-summary.csv | Aggregated channel performance with ROAS, CPA, CTR, and profit |
| generate-data.py | The Python script that built the synthetic dataset |
| requirements.txt | Package dependencies for Streamlit Cloud |

---

## How to run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

---

## Skills this project demonstrates

Paid media performance analysis. ROAS and CPA calculation. Audience segmentation analysis. Channel attribution. Funnel analysis from impression to conversion. Data visualisation with Plotly. Streamlit app development and deployment. Marketing analytics reporting in a fintech context.

---

## About this project

This is part of a portfolio series built while job searching in Canada after graduating from the University of Waterloo.

Prepared by Simran Saran. Targeting roles in marketing analytics, growth, and business analysis at financial services and fintech companies across Canada.

All data is synthetic. NorthPoint Financial is fictional. Channel performance benchmarks are modelled on publicly available fintech digital advertising data.
