import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

st.set_page_config(
    page_title="NorthPoint Fintech — Campaign Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown("""
<style>
    .block-container{padding:1.5rem 2rem}
    .kpi{background:white;border-radius:12px;padding:16px 20px;border:1px solid #E8E8E8;box-shadow:0 1px 4px rgba(0,0,0,0.05)}
    .kpi-label{font-size:12px;color:#888;margin-bottom:4px;font-weight:500;letter-spacing:.03em}
    .kpi-value{font-size:26px;font-weight:700;color:#111;line-height:1.1}
    .kpi-note{font-size:11px;color:#888;margin-top:3px}
    .kpi-green .kpi-value{color:#0A7540}
    .kpi-red .kpi-value{color:#C0392B}
    .kpi-amber .kpi-value{color:#B7791F}
    .kpi-blue .kpi-value{color:#1A56DB}
    .finding{background:#F0FBF6;border-left:3px solid #27AE60;border-radius:0 8px 8px 0;padding:11px 15px;font-size:13px;color:#1A5C35;margin:10px 0;line-height:1.6}
    .warning{background:#FEF9EC;border-left:3px solid #F39C12;border-radius:0 8px 8px 0;padding:11px 15px;font-size:13px;color:#7D5A00;margin:10px 0;line-height:1.6}
    .alert{background:#FDF2F2;border-left:3px solid #C0392B;border-radius:0 8px 8px 0;padding:11px 15px;font-size:13px;color:#7B1818;margin:10px 0;line-height:1.6}
    .section-title{font-size:15px;font-weight:600;color:#111;margin:18px 0 10px 0;padding-bottom:6px;border-bottom:1.5px solid #EBEBEB}
    footer{visibility:hidden}
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load():
    base = Path(__file__).parent
    df = pd.read_csv(base / "campaign-data.csv")
    summary = pd.read_csv(base / "channel-summary.csv")
    return df, summary

df, summary = load()

COLORS = {
    "Instagram": "#E1306C",
    "Google Search": "#4285F4",
    "LinkedIn": "#0077B5",
    "TikTok": "#111",
}

st.markdown("## NorthPoint Financial — Paid Media Campaign Analytics")
st.markdown("**October 2024 to March 2025** &nbsp;|&nbsp; 4 channels &nbsp;|&nbsp; 4 audience segments &nbsp;|&nbsp; 6 months of daily spend data")
st.divider()

tab1, tab2, tab3, tab4 = st.tabs([
    "  Campaign Overview  ",
    "  Channel Performance  ",
    "  Audience Breakdown  ",
    "  ROAS Deep Dive  ",
])

with tab1:
    st.markdown('<div class="section-title">Six-month campaign summary</div>', unsafe_allow_html=True)

    total_spend = summary["Total Spend CAD"].sum()
    total_revenue = summary["Total Revenue CAD"].sum()
    total_conversions = summary["Total Conversions"].sum()
    overall_roas = round(total_revenue / total_spend, 2)
    overall_cpa = round(total_spend / total_conversions, 2)
    total_profit = round(total_revenue - total_spend, 2)
    losing_channels = summary[summary["Profitable"]=="No"]["Channel"].tolist()

    col1, col2, col3, col4, col5 = st.columns(5)
    with col1:
        st.markdown(f"""<div class="kpi kpi-blue">
            <div class="kpi-label">Total spend</div>
            <div class="kpi-value">${total_spend/1000:.0f}K</div>
            <div class="kpi-note">Oct 2024 to Mar 2025</div>
        </div>""", unsafe_allow_html=True)
    with col2:
        st.markdown(f"""<div class="kpi kpi-green">
            <div class="kpi-label">Total revenue</div>
            <div class="kpi-value">${total_revenue/1000:.0f}K</div>
            <div class="kpi-note">Across all channels</div>
        </div>""", unsafe_allow_html=True)
    with col3:
        roas_class = "kpi-green" if overall_roas >= 3 else "kpi-amber" if overall_roas >= 1 else "kpi-red"
        st.markdown(f"""<div class="kpi {roas_class}">
            <div class="kpi-label">Overall ROAS</div>
            <div class="kpi-value">{overall_roas}x</div>
            <div class="kpi-note">Revenue per dollar spent</div>
        </div>""", unsafe_allow_html=True)
    with col4:
        st.markdown(f"""<div class="kpi">
            <div class="kpi-label">Total conversions</div>
            <div class="kpi-value">{total_conversions:,}</div>
            <div class="kpi-note">New customers acquired</div>
        </div>""", unsafe_allow_html=True)
    with col5:
        st.markdown(f"""<div class="kpi kpi-red">
            <div class="kpi-label">Channels losing money</div>
            <div class="kpi-value">{len(losing_channels)} of 4</div>
            <div class="kpi-note">{', '.join(losing_channels)}</div>
        </div>""", unsafe_allow_html=True)

    st.markdown("")
    if losing_channels:
        st.markdown(f'<div class="alert"><strong>Attention:</strong> {", ".join(losing_channels)} {"is" if len(losing_channels)==1 else "are"} spending more than they are returning. LinkedIn has a 0.68x ROAS — for every dollar spent it returns 68 cents. At this scale that is a meaningful loss.</div>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown('<div class="section-title">Monthly spend vs revenue</div>', unsafe_allow_html=True)
        monthly = df.groupby("Month").agg({"Spend CAD":"sum","Revenue CAD":"sum"}).reset_index()
        fig_monthly = go.Figure()
        fig_monthly.add_trace(go.Bar(name="Spend", x=monthly["Month"], y=monthly["Spend CAD"], marker_color="#94A3B8"))
        fig_monthly.add_trace(go.Bar(name="Revenue", x=monthly["Month"], y=monthly["Revenue CAD"], marker_color="#27AE60"))
        fig_monthly.update_layout(
            barmode="group", height=300, plot_bgcolor="white",
            yaxis=dict(title="CAD", gridcolor="#F1F1F1", tickformat="$,.0f"),
            xaxis=dict(title=""),
            legend=dict(orientation="h", y=1.1),
            margin=dict(t=10, b=20),
        )
        st.plotly_chart(fig_monthly, use_container_width=True)

    with col2:
        st.markdown('<div class="section-title">Channel share of total spend</div>', unsafe_allow_html=True)
        fig_pie = px.pie(
            summary, values="Total Spend CAD", names="Channel",
            color="Channel", color_discrete_map=COLORS, hole=0.45,
        )
        fig_pie.update_layout(height=300, margin=dict(t=10, b=20))
        st.plotly_chart(fig_pie, use_container_width=True)

    st.markdown('<div class="section-title">Daily spend trend by channel</div>', unsafe_allow_html=True)
    daily = df.groupby(["Date","Channel"])["Spend CAD"].sum().reset_index()
    fig_trend = px.line(
        daily, x="Date", y="Spend CAD", color="Channel",
        color_discrete_map=COLORS,
    )
    fig_trend.update_layout(
        height=260, plot_bgcolor="white",
        yaxis=dict(title="Daily Spend (CAD)", gridcolor="#F1F1F1", tickformat="$,.0f"),
        xaxis=dict(title=""),
        legend=dict(orientation="h", y=1.1),
        margin=dict(t=10, b=20),
    )
    st.plotly_chart(fig_trend, use_container_width=True)

with tab2:
    st.markdown('<div class="section-title">Channel performance comparison</div>', unsafe_allow_html=True)
    st.markdown('<div class="alert"><strong>Key finding:</strong> LinkedIn has a 0.68x ROAS. It is the highest CPA channel at $142.87 per conversion and the only channel returning less than it costs. Google Search is the strongest performer at 10.87x ROAS with the lowest CPA at $6.67.</div>', unsafe_allow_html=True)

    selected = st.multiselect("Filter channels", COLORS.keys(), default=list(COLORS.keys()), key="ch_filter")
    filtered_summary = summary[summary["Channel"].isin(selected)]

    col1, col2 = st.columns(2)
    with col1:
        st.markdown('<div class="section-title">ROAS by channel</div>', unsafe_allow_html=True)
        fig_roas = go.Figure(go.Bar(
            x=filtered_summary["Channel"],
            y=filtered_summary["ROAS"],
            marker_color=[COLORS.get(c,"#888") for c in filtered_summary["Channel"]],
            text=[f"{v}x" for v in filtered_summary["ROAS"]],
            textposition="outside",
        ))
        fig_roas.add_hline(y=1.0, line_dash="dash", line_color="#C0392B", annotation_text="Break-even (1.0x)")
        fig_roas.add_hline(y=3.0, line_dash="dot", line_color="#27AE60", annotation_text="Target (3.0x)")
        fig_roas.update_layout(
            height=320, plot_bgcolor="white",
            yaxis=dict(title="ROAS", gridcolor="#F1F1F1"),
            xaxis=dict(title=""),
            margin=dict(t=10, b=20),
        )
        st.plotly_chart(fig_roas, use_container_width=True)

    with col2:
        st.markdown('<div class="section-title">CPA by channel</div>', unsafe_allow_html=True)
        fig_cpa = go.Figure(go.Bar(
            x=filtered_summary["Channel"],
            y=filtered_summary["CPA CAD"],
            marker_color=[COLORS.get(c,"#888") for c in filtered_summary["Channel"]],
            text=[f"${v:.0f}" for v in filtered_summary["CPA CAD"]],
            textposition="outside",
        ))
        fig_cpa.update_layout(
            height=320, plot_bgcolor="white",
            yaxis=dict(title="Cost per Acquisition (CAD)", gridcolor="#F1F1F1", tickformat="$,.0f"),
            xaxis=dict(title=""),
            margin=dict(t=10, b=20),
        )
        st.plotly_chart(fig_cpa, use_container_width=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown('<div class="section-title">Spend vs revenue by channel</div>', unsafe_allow_html=True)
        fig_sv = go.Figure()
        for _, row in filtered_summary.iterrows():
            fig_sv.add_trace(go.Bar(
                name=row["Channel"],
                x=["Spend","Revenue"],
                y=[row["Total Spend CAD"], row["Total Revenue CAD"]],
                marker_color=COLORS.get(row["Channel"],"#888"),
            ))
        fig_sv.update_layout(
            barmode="group", height=300, plot_bgcolor="white",
            yaxis=dict(title="CAD", gridcolor="#F1F1F1", tickformat="$,.0f"),
            xaxis=dict(title=""),
            legend=dict(orientation="h", y=1.1),
            margin=dict(t=10, b=20),
        )
        st.plotly_chart(fig_sv, use_container_width=True)

    with col2:
        st.markdown('<div class="section-title">CTR vs conversion rate</div>', unsafe_allow_html=True)
        fig_scatter = px.scatter(
            filtered_summary,
            x="CTR %", y="Conversion Rate %",
            size="Total Spend CAD",
            color="Channel",
            color_discrete_map=COLORS,
            text="Channel",
            size_max=60,
        )
        fig_scatter.update_traces(textposition="top center", textfont_size=10)
        fig_scatter.update_layout(
            height=300, plot_bgcolor="white",
            xaxis=dict(title="CTR %", gridcolor="#F1F1F1"),
            yaxis=dict(title="Conversion Rate %", gridcolor="#F1F1F1"),
            showlegend=False,
            margin=dict(t=10, b=20),
        )
        st.plotly_chart(fig_scatter, use_container_width=True)

    st.markdown('<div class="section-title">Full channel table</div>', unsafe_allow_html=True)
    display = filtered_summary[[
        "Channel","Total Spend CAD","Total Revenue CAD","Total Profit CAD",
        "ROAS","CPA CAD","CTR %","Conversion Rate %","Total Conversions","Profitable"
    ]].copy()
    for col in ["Total Spend CAD","Total Revenue CAD","Total Profit CAD","CPA CAD"]:
        display[col] = display[col].apply(lambda x: f"${x:,.2f}")
    st.dataframe(display, use_container_width=True, hide_index=True)

with tab3:
    st.markdown('<div class="section-title">Performance by audience segment</div>', unsafe_allow_html=True)
    st.markdown('<div class="finding">The 25 to 34 segment produces the highest ROAS across Instagram and Google Search. The 45 plus segment underperforms on every channel except LinkedIn where it still does not cover its CPA.</div>', unsafe_allow_html=True)

    channel_filter = st.selectbox("Select channel", ["All"] + list(COLORS.keys()), key="audience_channel")
    if channel_filter == "All":
        aud_data = df
    else:
        aud_data = df[df["Channel"]==channel_filter]

    aud_summary = aud_data.groupby("Audience Segment").agg(
        Spend=("Spend CAD","sum"),
        Revenue=("Revenue CAD","sum"),
        Conversions=("Conversions","sum"),
        Clicks=("Clicks","sum"),
    ).reset_index()
    aud_summary["ROAS"] = (aud_summary["Revenue"] / aud_summary["Spend"]).round(2)
    aud_summary["CPA"] = (aud_summary["Spend"] / aud_summary["Conversions"]).round(2)

    col1, col2 = st.columns(2)
    with col1:
        fig_aud_roas = px.bar(
            aud_summary, x="Audience Segment", y="ROAS",
            color="ROAS", color_continuous_scale=["#C0392B","#F39C12","#27AE60"],
            text="ROAS",
        )
        fig_aud_roas.add_hline(y=1.0, line_dash="dash", line_color="#C0392B")
        fig_aud_roas.update_layout(
            height=300, plot_bgcolor="white", title="ROAS by audience",
            yaxis=dict(gridcolor="#F1F1F1"), coloraxis_showscale=False,
            margin=dict(t=30, b=20),
        )
        st.plotly_chart(fig_aud_roas, use_container_width=True)

    with col2:
        fig_aud_cpa = px.bar(
            aud_summary, x="Audience Segment", y="CPA",
            color="CPA", color_continuous_scale=["#27AE60","#F39C12","#C0392B"],
            text=aud_summary["CPA"].apply(lambda x: f"${x:.0f}"),
        )
        fig_aud_cpa.update_layout(
            height=300, plot_bgcolor="white", title="CPA by audience (CAD)",
            yaxis=dict(gridcolor="#F1F1F1", tickformat="$,.0f"), coloraxis_showscale=False,
            margin=dict(t=30, b=20),
        )
        st.plotly_chart(fig_aud_cpa, use_container_width=True)

    st.markdown('<div class="section-title">Channel and audience heatmap — ROAS</div>', unsafe_allow_html=True)
    heat = df.groupby(["Channel","Audience Segment"]).apply(
        lambda x: round(x["Revenue CAD"].sum() / x["Spend CAD"].sum(), 2) if x["Spend CAD"].sum() > 0 else 0
    ).reset_index(name="ROAS")
    pivot = heat.pivot(index="Channel", columns="Audience Segment", values="ROAS")

    fig_heat = go.Figure(data=go.Heatmap(
        z=pivot.values,
        x=pivot.columns.tolist(),
        y=pivot.index.tolist(),
        colorscale=[[0,"#FDF2F2"],[0.3,"#F39C12"],[0.6,"#27AE60"],[1,"#0A5C30"]],
        text=[[f"{v:.2f}x" for v in row] for row in pivot.values],
        texttemplate="%{text}",
        textfont=dict(size=12),
        zmin=0, zmax=15,
        colorbar=dict(title="ROAS", ticksuffix="x"),
    ))
    fig_heat.update_layout(
        height=280,
        xaxis=dict(title="Audience segment"),
        yaxis=dict(title=""),
        margin=dict(t=10, b=20),
    )
    st.plotly_chart(fig_heat, use_container_width=True)

with tab4:
    st.markdown('<div class="section-title">ROAS deep dive — where is the money actually being made</div>', unsafe_allow_html=True)
    st.markdown('<div class="warning"><strong>The vanity metric problem:</strong> TikTok has the highest CTR at 5.2%. Instagram has the most impressions. But CTR and impressions do not pay the bills. When you look at ROAS Google Search is 16x more efficient than LinkedIn on the same budget.</div>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown('<div class="section-title">Monthly ROAS trend by channel</div>', unsafe_allow_html=True)
        monthly_roas = df.groupby(["Month","Channel"]).apply(
            lambda x: round(x["Revenue CAD"].sum() / x["Spend CAD"].sum(), 2) if x["Spend CAD"].sum() > 0 else 0
        ).reset_index(name="ROAS")
        fig_roas_trend = px.line(
            monthly_roas, x="Month", y="ROAS",
            color="Channel", color_discrete_map=COLORS,
            markers=True,
        )
        fig_roas_trend.add_hline(y=1.0, line_dash="dash", line_color="#C0392B", annotation_text="Break-even")
        fig_roas_trend.update_layout(
            height=320, plot_bgcolor="white",
            yaxis=dict(title="ROAS", gridcolor="#F1F1F1"),
            xaxis=dict(title=""),
            legend=dict(orientation="h", y=1.1),
            margin=dict(t=10, b=20),
        )
        st.plotly_chart(fig_roas_trend, use_container_width=True)

    with col2:
        st.markdown('<div class="section-title">Profit by channel over 6 months</div>', unsafe_allow_html=True)
        profit_data = summary[summary["Channel"].isin(list(COLORS.keys()))].copy()
        profit_data["Color"] = profit_data["Total Profit CAD"].apply(lambda x: "#27AE60" if x > 0 else "#C0392B")
        fig_profit = go.Figure(go.Bar(
            x=profit_data["Channel"],
            y=profit_data["Total Profit CAD"],
            marker_color=profit_data["Color"].tolist(),
            text=[f"${v:,.0f}" for v in profit_data["Total Profit CAD"]],
            textposition="outside",
        ))
        fig_profit.add_hline(y=0, line_dash="dot", line_color="#888")
        fig_profit.update_layout(
            height=320, plot_bgcolor="white",
            yaxis=dict(title="Profit (CAD)", gridcolor="#F1F1F1", tickformat="$,.0f"),
            xaxis=dict(title=""),
            margin=dict(t=10, b=20),
        )
        st.plotly_chart(fig_profit, use_container_width=True)

    st.markdown('<div class="section-title">Weekend vs weekday performance</div>', unsafe_allow_html=True)
    wknd = df.groupby(["Channel","Is Weekend"]).agg(
        Spend=("Spend CAD","sum"), Revenue=("Revenue CAD","sum")
    ).reset_index()
    wknd["ROAS"] = (wknd["Revenue"] / wknd["Spend"]).round(2)
    fig_wknd = px.bar(
        wknd, x="Channel", y="ROAS", color="Is Weekend",
        barmode="group",
        color_discrete_map={"Yes":"#8B5CF6","No":"#94A3B8"},
        text="ROAS",
    )
    fig_wknd.add_hline(y=1.0, line_dash="dash", line_color="#C0392B")
    fig_wknd.update_layout(
        height=280, plot_bgcolor="white",
        yaxis=dict(title="ROAS", gridcolor="#F1F1F1"),
        xaxis=dict(title=""),
        legend=dict(title="Weekend"),
        margin=dict(t=10, b=20),
    )
    st.plotly_chart(fig_wknd, use_container_width=True)

st.divider()
st.markdown(
    "**Data note:** All campaign data is synthetic and generated for portfolio purposes. "
    "NorthPoint Financial is a fictional company. Channel performance characteristics are modelled "
    "on publicly available digital advertising benchmarks for the fintech sector. "
    "Prepared by Simran Saran as part of The Case Files portfolio series."
)
