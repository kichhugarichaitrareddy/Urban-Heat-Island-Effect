import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

st.set_page_config(page_title="Urban Heat Island | Climate Analytics", page_icon="🌆", layout="wide")

st.markdown("""
<style>
.main {background:#f5f7fb;}
.block-container {padding-top:1.5rem; padding-bottom:2rem;}
.hero {background:linear-gradient(120deg,#10243a,#1b4965);padding:28px 32px;border-radius:18px;color:white;margin-bottom:22px;}
.hero h1 {color:white;font-size:2.1rem;margin:0 0 8px 0;}
.hero p {color:#d9e7f1;margin:0;font-size:1rem;}
.metric-note {color:#64748b;font-size:0.82rem;}
[data-testid="stMetric"] {background:white;padding:17px;border:1px solid #e5eaf1;border-radius:13px;}
section[data-testid="stSidebar"] {background:#eef3f8;}
</style>
<div class="hero"><h1>🌆 Urban Heat Island Analytics</h1><p>Explore urban–rural temperature differences, vegetation patterns and Urban Heat Island Intensity.</p></div>
""", unsafe_allow_html=True)

SAMPLE = pd.DataFrame([
    ["2024-05-01", "Hyderabad Urban", "Urban", 42.5, 0.20],
    ["2024-05-01", "Hyderabad Rural", "Rural", 36.2, 0.75],
    ["2024-05-02", "Hyderabad Urban", "Urban", 43.1, 0.18],
    ["2024-05-02", "Hyderabad Rural", "Rural", 35.8, 0.80],
    ["2024-05-03", "Hyderabad Urban", "Urban", 41.8, 0.25],
    ["2024-05-03", "Hyderabad Rural", "Rural", 36.5, 0.72],
    ["2024-05-04", "Hyderabad Urban", "Urban", 44.0, 0.15],
    ["2024-05-04", "Hyderabad Rural", "Rural", 37.0, 0.70],
], columns=["Date", "Location", "Area_Type", "Temperature_C", "Vegetation_Index"])

REQUIRED = ["Date", "Location", "Area_Type", "Temperature_C", "Vegetation_Index"]

with st.sidebar:
    st.header("📂 Dataset")
    uploaded = st.file_uploader("Upload a CSV file", type=["csv"])
    st.caption("Required columns: Date, Location, Area_Type, Temperature_C, Vegetation_Index")
    st.divider()
    st.header("About this project")
    st.write("A Python-based data visualization prototype for studying the Urban Heat Island Effect.")
    st.caption("Sample values are illustrative and are not live sensor readings.")

if uploaded:
    try:
        df = pd.read_csv(uploaded)
        source_label = uploaded.name
    except Exception as e:
        st.error(f"Could not read the CSV file: {e}")
        st.stop()
else:
    df = SAMPLE.copy()
    source_label = "Built-in sample dataset"

missing = [c for c in REQUIRED if c not in df.columns]
if missing:
    st.error("The uploaded CSV is missing these required columns: " + ", ".join(missing))
    st.info("Please use the column names shown in the sidebar.")
    st.stop()

try:
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df["Temperature_C"] = pd.to_numeric(df["Temperature_C"], errors="coerce")
    df["Vegetation_Index"] = pd.to_numeric(df["Vegetation_Index"], errors="coerce")
    df = df.dropna(subset=REQUIRED).copy()
except Exception:
    st.error("Please check that dates and numeric columns contain valid values.")
    st.stop()

if df.empty:
    st.warning("No valid records were found in this dataset.")
    st.stop()

# Normalize area labels for reliable filtering while preserving the uploaded data.
df["Area_Type"] = df["Area_Type"].astype(str).str.strip().str.title()
valid_areas = sorted(df["Area_Type"].unique())

st.caption(f"Data source: **{source_label}** · {len(df)} valid records")
with st.expander("View dataset", expanded=False):
    st.dataframe(df, use_container_width=True, hide_index=True)
    st.download_button("Download processed CSV", df.to_csv(index=False).encode("utf-8"), "processed_urban_heat_data.csv", "text/csv")

urban = df.loc[df.Area_Type == "Urban", "Temperature_C"]
rural = df.loc[df.Area_Type == "Rural", "Temperature_C"]
urban_avg = urban.mean() if not urban.empty else np.nan
rural_avg = rural.mean() if not rural.empty else np.nan
uhii = urban_avg - rural_avg if pd.notna(urban_avg) and pd.notna(rural_avg) else np.nan

st.subheader("Climate overview")
c1,c2,c3,c4 = st.columns(4)
c1.metric("Average urban temperature", f"{urban_avg:.2f} °C" if pd.notna(urban_avg) else "N/A")
c2.metric("Average rural temperature", f"{rural_avg:.2f} °C" if pd.notna(rural_avg) else "N/A")
c3.metric("UHI intensity (UHII)", f"{uhii:.2f} °C" if pd.notna(uhii) else "N/A")
c4.metric("Valid observations", f"{len(df):,}")

if pd.notna(uhii):
    st.info(f"**Urban Heat Island Intensity = {urban_avg:.2f} − {rural_avg:.2f} = {uhii:.2f} °C.** A positive value means the average urban temperature is higher in this dataset.")
else:
    st.warning("UHII needs both Urban and Rural observations. Add records for both area types to calculate it.")

st.divider()
st.subheader("Explore the visualizations")
tab1,tab2,tab3,tab4,tab5 = st.tabs(["🌡️ Comparison", "📈 Trend", "🌿 Vegetation", "📦 Distribution", "🗺️ Heatmap"])

with tab1:
    st.markdown("**Average temperature: Urban vs Rural**")
    avg = df.groupby("Area_Type", as_index=False)["Temperature_C"].mean()
    fig = px.bar(avg, x="Area_Type", y="Temperature_C", color="Area_Type", text_auto=".2f", labels={"Area_Type":"Area type", "Temperature_C":"Average temperature (°C)"}, color_discrete_map={"Urban":"#e76f51","Rural":"#4c9fba"})
    fig.update_layout(showlegend=False, height=410, template="plotly_white")
    st.plotly_chart(fig, use_container_width=True)
    st.caption("Compares the mean temperature recorded for each area type.")

with tab2:
    st.markdown("**Temperature variation over time**")
    trend = df.groupby(["Date", "Area_Type"], as_index=False)["Temperature_C"].mean().sort_values("Date")
    fig = px.line(trend, x="Date", y="Temperature_C", color="Area_Type", markers=True, labels={"Temperature_C":"Temperature (°C)","Date":"Date"}, color_discrete_map={"Urban":"#e76f51","Rural":"#4c9fba"})
    fig.update_layout(height=410, template="plotly_white", hovermode="x unified")
    st.plotly_chart(fig, use_container_width=True)
    st.caption("Shows how average recorded temperatures change across dates.")

with tab3:
    st.markdown("**Temperature vs vegetation index**")
    fig = px.scatter(df, x="Vegetation_Index", y="Temperature_C", color="Area_Type", hover_data=["Location", "Date"], labels={"Vegetation_Index":"Vegetation index", "Temperature_C":"Temperature (°C)"}, color_discrete_map={"Urban":"#e76f51","Rural":"#4c9fba"})
    fig.update_traces(marker=dict(size=12, opacity=.8))
    fig.update_layout(height=410, template="plotly_white")
    st.plotly_chart(fig, use_container_width=True)
    st.caption("Helps explore the relationship between vegetation index and temperature.")

with tab4:
    st.markdown("**Temperature distribution by area type**")
    fig = px.box(df, x="Area_Type", y="Temperature_C", color="Area_Type", points="all", labels={"Area_Type":"Area type", "Temperature_C":"Temperature (°C)"}, color_discrete_map={"Urban":"#e76f51","Rural":"#4c9fba"})
    fig.update_layout(showlegend=False, height=410, template="plotly_white")
    st.plotly_chart(fig, use_container_width=True)
    st.caption("Displays the median, spread and variation of temperature observations.")

with tab5:
    st.markdown("**Temperature patterns across locations and dates**")
    heat = df.pivot_table(index="Location", columns="Date", values="Temperature_C", aggfunc="mean")
    fig = px.imshow(heat, aspect="auto", color_continuous_scale="RdYlBu_r", labels=dict(x="Date", y="Location", color="Temperature (°C)"), text_auto=".1f")
    fig.update_layout(height=max(360, 70 * len(heat.index)), template="plotly_white")
    st.plotly_chart(fig, use_container_width=True)
    st.caption("Color intensity represents temperature differences across locations and dates.")

st.divider()
st.subheader("Key interpretation")
if pd.notna(uhii):
    if uhii > 0:
        st.write(f"The sample indicates that urban areas are warmer than rural areas by an average of **{uhii:.2f} °C**.")
    elif uhii < 0:
        st.write(f"In this dataset, the average rural temperature is higher than the urban average by **{abs(uhii):.2f} °C**.")
    else:
        st.write("The average urban and rural temperatures are equal in this dataset.")
else:
    st.write("Upload a dataset containing both Urban and Rural records to generate the UHI comparison.")

if len(df) >= 2 and df["Vegetation_Index"].nunique() > 1:
    corr = df["Vegetation_Index"].corr(df["Temperature_C"])
    st.write(f"The correlation between vegetation index and temperature in the current dataset is **{corr:.2f}**. This describes an association and does not establish causation.")

st.caption("Academic prototype · Python · Pandas · NumPy · Plotly · Streamlit | Sample dataset is illustrative; replace it with verified observations for real-world conclusions.")
