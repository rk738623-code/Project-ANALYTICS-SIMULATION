"""
Siemens Mobility – Light Rail Extension
Project Analytics Simulation | KPI Tracking, EAC Forecasting & Stakeholder Reporting
Self Project (Feb'26 – Apr'26)
"""

from pathlib import Path
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import streamlit as st

from src.evm import compute_evm_metrics, eac_forecast_table, health_status
from src.risk_analytics import risk_summary, risk_by_category
from src.penalty_incentive import analyse_commercial_exposure
from src.report_generator import generate_stakeholder_report

# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="Siemens Light Rail – Project Analytics",
    page_icon="🚆",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
.main-title {font-size: 1.9rem; font-weight: 700; color: #0B3D5C; margin-bottom: 0.1rem;}
.sub-title {font-size: 0.95rem; color: #5A6A7A; margin-bottom: 1rem;}
.flag-box {
    background: #FDEDEC; border-left: 5px solid #C0392B;
    padding: 0.8rem 1rem; border-radius: 6px; margin: 0.5rem 0;
}
.good-box {
    background: #E8F6F3; border-left: 5px solid #1ABC9C;
    padding: 0.8rem 1rem; border-radius: 6px; margin: 0.5rem 0;
}
</style>
""", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# Data loading
# -----------------------------------------------------------------------------
@st.cache_data
def load_all():
    actuals = pd.read_csv("data/cost_schedule_actuals.csv")
    wbs = pd.read_csv("data/wbs_structure.csv")
    risks = pd.read_csv("data/risk_register.csv")
    phases = pd.read_csv("data/phase_progress.csv")
    contract = pd.read_csv("data/contract_terms.csv").iloc[0].to_dict()
    return actuals, wbs, risks, phases, contract


actuals, wbs, risks, phases, contract = load_all()

# Current status = last row
status = actuals.iloc[-1]
metrics = compute_evm_metrics(status["PV"], status["EV"], status["AC"], bac=105_000_000)
rsum = risk_summary(risks)
commercial = analyse_commercial_exposure(
    contract,
    current_eac=metrics["EAC_CPI"],
    forecast_completion=contract["Current_Forecast_Completion"],
    target_completion=contract["Target_Completion_Date"],
)

# -----------------------------------------------------------------------------
# Sidebar
# -----------------------------------------------------------------------------
with st.sidebar:
    st.markdown("### 🚆 Siemens Mobility")
    st.markdown("**Light Rail Extension**")
    st.caption("Project Analytics Simulation")
    st.markdown("---")
    st.markdown(f"**Contract Value**  \n$105 M")
    st.markdown(f"**Scope**  \n15-mile, 4-phase WBS")
    st.markdown(f"**Status Date**  \nOctober 2025 (Month 22)")
    st.markdown("---")
    st.markdown("**Key Flags**")
    st.markdown(f"- CPI **{metrics['CPI']}** (target ≥ 1.00)")
    st.markdown(f"- SPI **{metrics['SPI']}** (ahead of plan)")
    st.markdown(f"- EAC Overrun **${metrics['Budget_Overrun']/1e6:.1f} M**")
    st.markdown(f"- Risk Gap **{rsum['closure_gap']} pts**")
    st.markdown("---")
    st.caption("Self Project • Feb'26 – Apr'26  \nSiemens Mobility / Forage style")

# -----------------------------------------------------------------------------
# Header
# -----------------------------------------------------------------------------
st.markdown('<p class="main-title">🚆 Siemens Mobility – Light Rail Extension</p>', unsafe_allow_html=True)
st.markdown(
    '<p class="sub-title">KPI Analytics • EAC Forecasting • Risk Closure • Penalty vs Incentive • Stakeholder Report</p>',
    unsafe_allow_html=True,
)

# Top KPI row
c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("CPI", f"{metrics['CPI']}", delta="-0.08 vs target", delta_color="inverse")
c2.metric("SPI", f"{metrics['SPI']}", delta="+0.05 vs target")
c3.metric("EAC (CPI)", f"${metrics['EAC_CPI']/1e6:.2f} M", delta=f"+${metrics['Budget_Overrun']/1e6:.1f} M overrun", delta_color="inverse")
c4.metric("Risk Closure Gap", f"{rsum['closure_gap']} pts", delta="vs target", delta_color="inverse")
c5.metric("Health", health_status(metrics["CPI"], metrics["SPI"]))

# Flags
col_f1, col_f2 = st.columns(2)
with col_f1:
    st.markdown(
        f'<div class="flag-box"><b>⚠️ Budget Flag:</b> CPI-based EAC indicates a '
        f'<b>${metrics["Budget_Overrun"]/1e6:.1f} M</b> overrun against the $105 M BAC. '
        f'TCPI required to recover = <b>{metrics["TCPI"]}</b>.</div>',
        unsafe_allow_html=True,
    )
with col_f2:
    st.markdown(
        f'<div class="flag-box"><b>⚠️ Risk Flag:</b> Average closure score '
        f'{rsum["current_closure_avg"]} vs target {rsum["target_closure_avg"]} → '
        f'<b>{rsum["closure_gap"]}-point gap</b>. Open EMV = ${rsum["open_emv_m"]:.1f} M.</div>',
        unsafe_allow_html=True,
    )

# -----------------------------------------------------------------------------
# Tabs
# -----------------------------------------------------------------------------
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "📈 EVM & EAC Forecast",
    "🏗️ 4-Phase WBS",
    "⚠️ Risk Register",
    "⚖️ Penalty vs Incentive",
    "📄 Stakeholder Report",
])

# =============================================================================
# TAB 1 – EVM & EAC
# =============================================================================
with tab1:
    st.subheader("Earned Value Trends & EAC Forecast")

    eac_df = eac_forecast_table(actuals)

    fig = make_subplots(rows=2, cols=1, shared_xaxes=True,
                        subplot_titles=("Cumulative PV / EV / AC", "CPI & SPI Trend"),
                        vertical_spacing=0.12, row_heights=[0.6, 0.4])

    fig.add_trace(go.Scatter(x=actuals["Period"], y=actuals["PV"]/1e6, name="PV", line=dict(color="#3498DB")), row=1, col=1)
    fig.add_trace(go.Scatter(x=actuals["Period"], y=actuals["EV"]/1e6, name="EV", line=dict(color="#27AE60", width=2.5)), row=1, col=1)
    fig.add_trace(go.Scatter(x=actuals["Period"], y=actuals["AC"]/1e6, name="AC", line=dict(color="#E74C3C", width=2.5)), row=1, col=1)

    fig.add_trace(go.Scatter(x=actuals["Period"], y=actuals["CPI"], name="CPI", line=dict(color="#E67E22")), row=2, col=1)
    fig.add_trace(go.Scatter(x=actuals["Period"], y=actuals["SPI"], name="SPI", line=dict(color="#9B59B6")), row=2, col=1)
    fig.add_hline(y=1.0, line_dash="dot", line_color="gray", row=2, col=1)

    fig.update_layout(height=620, template="plotly_white", legend=dict(orientation="h", y=1.08),
                      yaxis_title="Value ($ M)", yaxis2_title="Index")
    fig.update_xaxes(tickangle=45)
    st.plotly_chart(fig, use_container_width=True)

    # EAC evolution
    st.subheader("EAC Evolution (CPI Method)")
    fig2 = go.Figure()
    fig2.add_trace(go.Scatter(x=eac_df["Period"], y=eac_df["EAC_CPI"]/1e6, name="EAC", line=dict(color="#C0392B", width=2.5)))
    fig2.add_hline(y=105, line_dash="dash", line_color="#27AE60", annotation_text="BAC $105 M")
    fig2.update_layout(height=360, template="plotly_white", yaxis_title="EAC ($ M)",
                       title="Projected Estimate at Completion vs Budget at Completion")
    st.plotly_chart(fig2, use_container_width=True)

    st.markdown("#### Current EVM Summary")
    summary_df = pd.DataFrame({
        "Metric": ["PV", "EV", "AC", "CPI", "SPI", "CV", "SV", "EAC (CPI)", "EAC (Composite)", "VAC", "TCPI", "Budget Overrun"],
        "Value": [
            f"${metrics['PV']/1e6:.2f} M", f"${metrics['EV']/1e6:.2f} M", f"${metrics['AC']/1e6:.2f} M",
            metrics["CPI"], metrics["SPI"],
            f"${metrics['CV']/1e6:.2f} M", f"${metrics['SV']/1e6:.2f} M",
            f"${metrics['EAC_CPI']/1e6:.2f} M", f"${metrics['EAC_Composite']/1e6:.2f} M",
            f"${metrics['VAC']/1e6:.2f} M", metrics["TCPI"],
            f"${metrics['Budget_Overrun']/1e6:.2f} M",
        ],
    })
    st.dataframe(summary_df, use_container_width=True, hide_index=True)

# =============================================================================
# TAB 2 – WBS / Phases
# =============================================================================
with tab2:
    st.subheader("4-Phase Work Breakdown Structure ($105 M / 15 miles)")

    # Phase level
    st.markdown("#### Phase Progress Snapshot")
    phase_display = phases.copy()
    phase_display["BAC ($M)"] = (phase_display["BAC"] / 1e6).round(1)
    phase_display["PV ($M)"] = (phase_display["PV"] / 1e6).round(1)
    phase_display["EV ($M)"] = (phase_display["EV"] / 1e6).round(1)
    phase_display["AC ($M)"] = (phase_display["AC"] / 1e6).round(1)
    phase_display["CPI"] = (phase_display["EV"] / phase_display["AC"]).round(2)
    st.dataframe(
        phase_display[["Phase", "BAC ($M)", "PV ($M)", "EV ($M)", "AC ($M)", "Pct_Complete", "CPI", "Status"]],
        use_container_width=True, hide_index=True,
    )

    # Progress bars via plotly
    fig_p = go.Figure()
    fig_p.add_trace(go.Bar(name="% Complete", x=phases["Phase"], y=phases["Pct_Complete"], marker_color="#1A5F7A"))
    fig_p.update_layout(title="Phase % Complete", yaxis_title="%", height=360, template="plotly_white")
    st.plotly_chart(fig_p, use_container_width=True)

    st.markdown("#### Detailed WBS (Activity Level)")
    wbs_leaf = wbs[~wbs["WBS"].str.endswith(".0")].copy()
    wbs_leaf["BAC ($M)"] = (wbs_leaf["BAC"] / 1e6).round(2)
    st.dataframe(
        wbs_leaf[["WBS", "Phase", "Activity", "BAC ($M)", "Planned_Duration_Months"]],
        use_container_width=True, hide_index=True,
    )

# =============================================================================
# TAB 3 – Risk
# =============================================================================
with tab3:
    st.subheader("Risk Register & Closure Gap Analysis")

    st.markdown(
        f'<div class="flag-box"><b>15-Point Risk Closure Gap:</b> Current average closure score = '
        f'<b>{rsum["current_closure_avg"]}</b> &nbsp;|&nbsp; Target = <b>{rsum["target_closure_avg"]}</b> '
        f'&nbsp;|&nbsp; Gap = <b>{rsum["closure_gap"]} points</b></div>',
        unsafe_allow_html=True,
    )

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Total Risks", rsum["total_risks"])
    m2.metric("Open / Mitigating", rsum["open_risks"])
    m3.metric("Closed", rsum["closed_risks"])
    m4.metric("Open EMV", f"${rsum['open_emv_m']:.1f} M")

    # Closure gap visual
    fig_r = go.Figure()
    fig_r.add_trace(go.Bar(
        x=risks["Risk_ID"], y=risks["Closure_Score"], name="Current Closure",
        marker_color=["#27AE60" if s == "Closed" else "#E67E22" for s in risks["Status"]],
    ))
    fig_r.add_trace(go.Scatter(
        x=risks["Risk_ID"], y=risks["Target_Closure"], name="Target Closure",
        mode="markers+lines", line=dict(dash="dot", color="#C0392B"),
    ))
    fig_r.update_layout(title="Risk Closure Score vs Target", yaxis_title="Score", height=400, template="plotly_white")
    st.plotly_chart(fig_r, use_container_width=True)

    st.markdown("#### Full Risk Register")
    st.dataframe(risks, use_container_width=True, hide_index=True)

    st.markdown("#### EMV by Category")
    cat = risk_by_category(risks)
    fig_c = px.bar(cat, x="Category", y="Total_EMV_M", color="Total_EMV_M",
                   color_continuous_scale="Reds", title="Expected Monetary Value by Risk Category")
    fig_c.update_layout(height=360, template="plotly_white")
    st.plotly_chart(fig_c, use_container_width=True)

# =============================================================================
# TAB 4 – Penalty vs Incentive
# =============================================================================
with tab4:
    st.subheader("Penalty vs Incentive Commercial Analysis")
    st.caption("Aligned with Siemens-style Financial Reporting / contract commercial principles")

    st.markdown(
        f'<div class="{"good-box" if commercial["net_commercial_position"] >= 0 else "flag-box"}">'
        f'<b>Net Commercial Position (Contractor):</b> '
        f'${commercial["net_commercial_position"]/1e6:.2f} M<br/>'
        f'{commercial["interpretation"]}</div>',
        unsafe_allow_html=True,
    )

    col_a, col_b = st.columns(2)
    with col_a:
        st.markdown("#### Schedule Side")
        st.write(f"**Forecast vs Target:** {commercial['delta_weeks']:+.1f} weeks")
        st.write(f"**Type:** {commercial['schedule_type']}")
        st.write(f"**Exposure / Opportunity:** ${commercial['schedule_exposure']/1e6:.2f} M")
        st.write(f"**Max Penalty Cap:** ${commercial['max_penalty_cap']/1e6:.1f} M")
        st.write(f"**Max Incentive Cap:** ${commercial['max_incentive_cap']/1e6:.1f} M")

    with col_b:
        st.markdown("#### Cost Side (Pain Share)")
        st.write(f"**Projected Overrun:** ${commercial['cost_overrun_total']/1e6:.2f} M")
        st.write(f"**Contractor Share (40%):** ${commercial['contractor_cost_share']/1e6:.2f} M")
        st.write(f"**Client Share (60%):** ${commercial['client_cost_share']/1e6:.2f} M")

    # Simple waterfall style numbers
    st.markdown("#### Waterfall Summary")
    wf = pd.DataFrame({
        "Component": ["Early Completion Bonus / LD", "Contractor Cost Share", "Net Position"],
        "Value ($M)": [
            commercial["schedule_exposure"] / 1e6,
            -commercial["contractor_cost_share"] / 1e6,
            commercial["net_commercial_position"] / 1e6,
        ],
    })
    fig_w = go.Figure(go.Waterfall(
        name="Commercial", orientation="v",
        measure=["relative", "relative", "total"],
        x=wf["Component"], y=wf["Value ($M)"],
        connector={"line": {"color": "rgb(63, 63, 63)"}},
        decreasing={"marker": {"color": "#E74C3C"}},
        increasing={"marker": {"color": "#27AE60"}},
        totals={"marker": {"color": "#0B3D5C"}},
    ))
    fig_w.update_layout(title="Penalty / Incentive vs Cost Overrun Share", height=380, template="plotly_white")
    st.plotly_chart(fig_w, use_container_width=True)

    st.markdown("#### Contract Terms (Reference)")
    st.json({k: (float(v) if isinstance(v, (int, float)) else v) for k, v in contract.items()})

# =============================================================================
# TAB 5 – Stakeholder Report
# =============================================================================
with tab5:
    st.subheader("Stakeholder Report Generator")
    st.markdown(
        "Generate a formal PDF status report structured according to "
        "**Siemens Financial Reporting Guidelines**, covering EVM health, "
        "the $5 M overrun flag, the 15-point risk closure gap, and the "
        "penalty-versus-incentive commercial position."
    )

    if st.button("📄 Generate Stakeholder Report (PDF)", type="primary"):
        with st.spinner("Building report..."):
            path = generate_stakeholder_report(
                metrics=metrics,
                risk_summary=rsum,
                commercial=commercial,
                phase_df=phases,
                output_path="reports/Siemens_LightRail_Stakeholder_Report.pdf",
            )
            st.success(f"Report generated: `{path}`")
            with open(path, "rb") as f:
                st.download_button(
                    "⬇️ Download PDF Report",
                    f,
                    file_name="Siemens_LightRail_Stakeholder_Report.pdf",
                    mime="application/pdf",
                )

    st.markdown("---")
    st.markdown("#### Report Contents (preview of sections)")
    st.markdown("""
    1. **Executive Summary** – CPI 0.92 / SPI 1.05 / ~$5 M overrun / 15-pt risk gap  
    2. **Cost & Schedule Health (EVM)** – Full metric set + leadership flag  
    3. **Four-Phase WBS Snapshot** – Progress and CPI by phase  
    4. **Risk Closure Gap** – Explicit 15-point gap call-out  
    5. **Penalty vs Incentive Commercial Position** – Net exposure calculation  
    6. **Recommendations for Leadership** – Actionable recovery items  
    """)

# Footer
st.markdown("---")
st.caption(
    "Siemens Mobility – Light Rail Extension Project Analytics Simulation  |  "
    "CPI 0.92 • SPI 1.05 • EAC Overrun Flag • 15-pt Risk Gap • Siemens Financial Reporting Guidelines  |  "
    "Self Project (Feb'26 – Apr'26)"
)
