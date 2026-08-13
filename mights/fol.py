import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

def create_streamlit_dashboard(
    page_title="SmartFan",
    page_icon="⚡",
    layout="wide",
    title="SmartFan AI",
    subtitle="Real-time Energy Conservation System",
    df=None,
    saved_value="12.05 kWh",
    saved_delta="↑ 18% vs last period",
    efficiency_value="38.48%",
    efficiency_delta="↑ 6.2%",
    used_value="19.55 kWh",
    used_delta="↓ 12%",
    score_value="96 / 100",
    score_label="Excellent",
    insights=None,
    progress=0.96,
    score_percent=96,
    summary=None,
    show_details=True,
    details_expanded=False,
):
    """
    Create a modern, dark‑theme Streamlit dashboard for energy conservation.

    Parameters
    ----------
    page_title : str
        Browser tab title.
    page_icon : str
        Browser tab icon (emoji).
    layout : str
        Streamlit page layout ('wide' or 'centered').
    title : str
        Main headline of the dashboard.
    subtitle : str
        Subtitle below the title.
    df : pd.DataFrame, optional
        Must contain columns: Day, Consumption, Saved, Conservation.
        If None, a default 10‑day dataset is used.
    saved_value, saved_delta : str
        Value and delta for the "Saved" metric.
    efficiency_value, efficiency_delta : str
        Value and delta for the "Efficiency" metric.
    used_value, used_delta : str
        Value and delta for the "Used" metric.
    score_value, score_label : str
        Value and label for the "AI Score" metric.
    insights : list of dict, optional
        Each dict: {'icon': str, 'title': str, 'description': str, 'type': 'success'|'info'|'warning'}
        If None, insights are computed automatically from df.
    progress : float
        Progress bar value (0–1) for system health.
    score_percent : int
        Numeric percentage displayed next to the progress bar.
    summary : str, optional
        Text to display in the success box. If None, auto‑generated from df.
    show_details : bool
        Whether to show the expandable details section.
    details_expanded : bool
        Whether the expander is initially expanded.
    """
    # ── PAGE CONFIG ──
    st.set_page_config(
        page_title=page_title,
        page_icon=page_icon,
        layout=layout,
    )

    # ── DEFAULT DATA ──
    if df is None:
        df = pd.DataFrame({
            "Day": [1,2,3,4,5,6,7,8,9,10],
            "Consumption": [2.40,2.15,1.95,2.70,1.80,1.65,2.05,1.55,1.70,1.60],
            "Saved": [0.80,1.05,1.25,0.80,1.40,1.35,1.15,1.45,1.40,1.40],
            "Conservation": [25,32.81,39.06,22.86,43.75,45,35.94,48.33,45.16,46.67]
        })

    # ── COMPUTE INSIGHTS & SUMMARY IF NOT PROVIDED ──
    if insights is None:
        peak_idx = df["Saved"].idxmax()
        peak_day = df.loc[peak_idx, "Day"]
        peak_val = df.loc[peak_idx, "Saved"]
        low_idx = df["Consumption"].idxmin()
        low_day = df.loc[low_idx, "Day"]
        low_val = df.loc[low_idx, "Consumption"]
        high_idx = df["Consumption"].idxmax()
        high_day = df.loc[high_idx, "Day"]
        high_val = df.loc[high_idx, "Consumption"]

        insights = [
            {"icon": "🔥", "title": "Peak Saving", "description": f"Day {peak_day}  \nSaved: **{peak_val:.2f} kWh**", "type": "success"},
            {"icon": "📉", "title": "Lowest Usage", "description": f"Day {low_day}  \nUsage: **{low_val:.2f} kWh**", "type": "info"},
            {"icon": "⚠", "title": "Highest Usage", "description": f"Day {high_day}  \nUsage: **{high_val:.2f} kWh**", "type": "warning"},
        ]

    if summary is None:
        total_saved = df["Saved"].sum()
        avg_conservation = df["Conservation"].mean()
        summary = (
            "SmartFan+Fan reduced power consumption by automatically "
            "adjusting fan speed based on environmental conditions.\n\n"
            f"**Total Saving:** {total_saved:.2f} kWh · "
            f"**Average Conservation:** {avg_conservation:.2f}%"
        )

    # ── CUSTOM CSS (Minimal Dark Theme) ──
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap');

    * { font-family: 'Inter', sans-serif; }

    .stApp {
        background: #0b0f1a;
    }

    h1 {
        background: linear-gradient(135deg, #00e5ff, #7c4dff);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 800 !important;
    }

    .stMetric {
        background: rgba(255,255,255,0.03);
        border: 1px solid rgba(255,255,255,0.06);
        border-radius: 12px;
        padding: 16px 12px;
    }

    .stProgress > div > div > div {
        background: linear-gradient(90deg, #00e5ff, #7c4dff) !important;
    }

    #MainMenu, footer, header { visibility: hidden; }

    div[data-testid="stExpander"] {
        border: 1px solid rgba(255,255,255,0.06) !important;
        border-radius: 12px !important;
    }
    </style>
    """, unsafe_allow_html=True)

    # ── HEADER ──
    st.title(title)
    st.caption(subtitle)

    # ── METRICS ROW ──
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("🔋 Saved", saved_value, delta=saved_delta)
    c2.metric("🌱 Efficiency", efficiency_value, delta=efficiency_delta)
    c3.metric("⚡ Used", used_value, delta=used_delta)
    c4.metric("🎯 AI Score", score_value, delta=score_label)

    # ── MAIN CHART (Consumption + Saved) ──
    fig_main = go.Figure()

    fig_main.add_trace(go.Scatter(
        x=df["Day"], y=df["Consumption"],
        mode="lines+markers",
        name="Consumption",
        line=dict(color="#00e5ff", width=3, shape="spline"),
        marker=dict(size=9, color="#00e5ff", line=dict(width=2, color="#0b0f1a")),
        fill="tozeroy",
        fillcolor="rgba(0,229,255,0.07)",
        hovertemplate="<b>Day %{x}</b><br>Consumption: %{y} kWh<extra></extra>",
    ))

    fig_main.add_trace(go.Scatter(
        x=df["Day"], y=df["Saved"],
        mode="lines+markers",
        name="Saved",
        line=dict(color="#7c4dff", width=3, shape="spline"),
        marker=dict(size=9, color="#7c4dff", line=dict(width=2, color="#0b0f1a"), symbol="diamond"),
        fill="tozeroy",
        fillcolor="rgba(124,77,255,0.07)",
        hovertemplate="<b>Day %{x}</b><br>Saved: %{y} kWh<extra></extra>",
    ))

    fig_main.update_layout(
        title=dict(text="Energy Usage Trend", font=dict(size=16, color="#ccc")),
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        xaxis=dict(gridcolor="rgba(255,255,255,0.04)", tickfont=dict(color="#666"), title_font=dict(color="#888")),
        yaxis=dict(gridcolor="rgba(255,255,255,0.04)", tickfont=dict(color="#666"), title_font=dict(color="#888")),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, bgcolor="rgba(0,0,0,0)", font=dict(color="#888")),
        margin=dict(l=40, r=20, t=50, b=30),
        hovermode="x unified",
        hoverlabel=dict(bgcolor="#1a1f2e", bordercolor="#00e5ff", font=dict(color="#eee")),
        height= 131,
       
    )

    st.plotly_chart(fig_main, use_container_width=True)

    # ── AI INSIGHTS ──
    st.subheader("🤖 SmartFan Insights")
    cols = st.columns(len(insights))
    for col, insight in zip(cols, insights):
        icon = insight.get("icon", "")
        title = insight.get("title", "")
        desc = insight.get("description", "")
        typ = insight.get("type", "info")
        if typ == "success":
            col.success(f"### {icon} {title}\n\n{desc}")
        elif typ == "warning":
            col.warning(f"### {icon} {title}\n\n{desc}")
        else:
            col.info(f"### {icon} {title}\n\n{desc}")

    # ── SYSTEM HEALTH ──
    st.subheader("🖥 System Health")
    progress_col, score_col = st.columns([3, 1])
    with progress_col:
        st.progress(progress)
    with score_col:
        st.markdown(f"<h3 style='text-align:right; color:#00e5ff; margin:0;'>{score_percent}%</h3>", unsafe_allow_html=True)
        st.markdown("<p style='text-align:right; color:#666; font-size:0.8rem; margin:0;'>AI Optimization Score</p>", unsafe_allow_html=True)

    # ── SUMMARY ──
    st.success(summary)

    # ── DETAILS EXPANDER ──
    if show_details:
        with st.expander("📊 Details", expanded=details_expanded):
            col1, col2 = st.columns(2)

            with col1:
                st.subheader("Energy Saved Per Day")
                fig2 = go.Figure(go.Bar(
                    x=df["Day"], y=df["Saved"],
                    marker=dict(
                        color=df["Saved"],
                        colorscale=["#1a1f2e", "#7c4dff"],
                        line=dict(width=0),
                        cornerradius=4,
                    ),
                    text=df["Saved"].round(2),
                    textposition="inside",
                    textfont=dict(color="#ddd", size=10),
                    hovertemplate="<b>Day %{x}</b><br>Saved: %{y} kWh<extra></extra>",
                ))
                fig2.update_layout(
                    template="plotly_dark",
                    paper_bgcolor="rgba(0,0,0,0)",
                    plot_bgcolor="rgba(0,0,0,0)",
                    xaxis=dict(gridcolor="rgba(255,255,255,0.04)", tickfont=dict(color="#666")),
                    yaxis=dict(gridcolor="rgba(255,255,255,0.04)", tickfont=dict(color="#666")),
                    margin=dict(l=30, r=10, t=10, b=30),
                    height=280,
                    hoverlabel=dict(bgcolor="#1a1f2e", bordercolor="#7c4dff", font=dict(color="#eee")),
                )
                st.plotly_chart(fig2, use_container_width=True)

            with col2:
                st.subheader("Conservation Trend")
                fig3 = go.Figure(go.Scatter(
                    x=df["Day"], y=df["Conservation"],
                    fill="tozeroy",
                    fillcolor="rgba(0,229,255,0.1)",
                    line=dict(color="#00e5ff", width=2.5, shape="spline"),
                    marker=dict(size=7, color="#00e5ff"),
                    hovertemplate="<b>Day %{x}</b><br>Conservation: %{y:.1f}%<extra></extra>",
                ))
                avg_cons = df["Conservation"].mean()
                fig3.add_hline(
                    y=avg_cons,
                    line_dash="dot",
                    line_color="#7c4dff",
                    annotation=dict(text=f"Avg {avg_cons:.2f}%", font=dict(color="#7c4dff", size=10)),
                )
                fig3.update_layout(
                    template="plotly_dark",
                    paper_bgcolor="rgba(0,0,0,0)",
                    plot_bgcolor="rgba(0,0,0,0)",
                    xaxis=dict(gridcolor="rgba(255,255,255,0.04)", tickfont=dict(color="#666")),
                    yaxis=dict(gridcolor="rgba(255,255,255,0.04)", tickfont=dict(color="#666")),
                    margin=dict(l=30, r=10, t=10, b=30),
                    height=280,
                    hoverlabel=dict(bgcolor="#1a1f2e", bordercolor="#00e5ff", font=dict(color="#eee")),
                )
                st.plotly_chart(fig3, use_container_width=True)

            # System insights (dynamic)
            st.subheader("System Insights")
            total_saved = df["Saved"].sum()
            avg_cons = df["Conservation"].mean()
            max_cons = df["Conservation"].max()
            min_usage = df["Consumption"].min()
            st.info(f"""
            • Total Energy Saved: **{total_saved:.2f} kWh**
            • Average Conservation: **{avg_cons:.2f}%**
            • Highest Conservation: **{max_cons:.2f}%**
            • Lowest Consumption: **{min_usage:.2f} kWh**
            • SmartFan automatically optimizes fan speed to reduce energy wastage.
            """)

            st.subheader("Raw Dataset")
            st.dataframe(
                df.style.background_gradient(subset=["Conservation"], cmap="cool"),
                use_container_width=True,
                height=250,
            )
