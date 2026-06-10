import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.ensemble import RandomForestRegressor

# -----------------------------
# LOAD DATA
# -----------------------------
generation = pd.read_csv("Plant_1_Generation_Data.csv")
weather = pd.read_csv("Plant_1_Weather_Sensor_Data.csv")
generation['DATE_TIME'] = pd.to_datetime(generation['DATE_TIME'])
weather['DATE_TIME'] = pd.to_datetime(weather['DATE_TIME'])

df = pd.merge(
    generation,
    weather,
    on=['DATE_TIME', 'PLANT_ID'],
    how='inner'
)

df = df[[
    'DATE_TIME',
    'AMBIENT_TEMPERATURE',
    'MODULE_TEMPERATURE',
    'IRRADIATION',
    'AC_POWER'
]]

df['DATE_TIME'] = pd.to_datetime(df['DATE_TIME'])

st.set_page_config(page_title="Solar Energy Dashboard", layout="wide")

st.title("☀️ Solar Energy Dashboard")

# -----------------------------
# SIDEBAR FILTERS
# -----------------------------
st.sidebar.header("Filters")

min_irr = st.sidebar.slider(
    "Minimum Irradiation",
    float(df['IRRADIATION'].min()),
    float(df['IRRADIATION'].max()),
    float(df['IRRADIATION'].min())
)

filtered_df = df[df['IRRADIATION'] >= min_irr]

# -----------------------------
# KPIs
# -----------------------------
col1, col2, col3, col4 = st.columns(4)

col1.markdown(
    f"""
    <div style="background-color:#1f77b4;padding:15px;border-radius:10px;color:white;text-align:center">
        <h4>⚡ Avg Power</h4>
        <h3>{df['AC_POWER'].mean():.2f}</h3>
    </div>
    """,
    unsafe_allow_html=True
)

col2.markdown(
    f"""
    <div style="background-color:#ff7f0e;padding:15px;border-radius:10px;color:white;text-align:center">
        <h4>🔆 Max Power</h4>
        <h3>{df['AC_POWER'].max():.2f}</h3>
    </div>
    """,
    unsafe_allow_html=True
)

col3.markdown(
    f"""
    <div style="background-color:#2ca02c;padding:15px;border-radius:10px;color:white;text-align:center">
        <h4>🌡 Avg Temp</h4>
        <h3>{df['AMBIENT_TEMPERATURE'].mean():.2f}</h3>
    </div>
    """,
    unsafe_allow_html=True
)

col4.markdown(
    f"""
    <div style="background-color:#d62728;padding:15px;border-radius:10px;color:white;text-align:center">
        <h4>☀ Avg Irradiation</h4>
        <h3>{df['IRRADIATION'].mean():.2f}</h3>
    </div>
    """,
    unsafe_allow_html=True
)

style = """
<style>
div[data-testid="column"] {
    box-shadow: 2px 2px 10px rgba(0,0,0,0.1);
    border-radius: 10px;
}
</style>
"""
st.markdown(style, unsafe_allow_html=True)

# -----------------------------
# DATA PREVIEW
# -----------------------------
st.subheader("📊 Key Performance Indicators")
st.subheader("📁 Dataset Preview")
st.dataframe(filtered_df.head())

# -----------------------------
# HISTOGRAM
# -----------------------------
st.subheader("📊 Distribution of AC Power")

fig, ax = plt.subplots()
sns.histplot(filtered_df['AC_POWER'], bins=30, kde=True, ax=ax)
st.pyplot(fig)

# -----------------------------
# BOX PLOT
# -----------------------------
st.subheader("📦 Outlier Detection (AC Power)")

fig, ax = plt.subplots()
sns.boxplot(x=filtered_df['AC_POWER'], ax=ax)
st.pyplot(fig)

# -----------------------------
# SCATTER PLOT
# -----------------------------
st.subheader("☀ Irradiation vs Power")

fig, ax = plt.subplots()
sns.scatterplot(
    x=filtered_df['IRRADIATION'],
    y=filtered_df['AC_POWER'],
    ax=ax
)
st.pyplot(fig)

# -----------------------------
# TIME SERIES
# -----------------------------
st.subheader("📈 Power Over Time")

fig, ax = plt.subplots(figsize=(10,4))
ax.plot(filtered_df['DATE_TIME'], filtered_df['AC_POWER'])
ax.set_xlabel("Time")
ax.set_ylabel("Power")
plt.xticks(rotation=45)
st.pyplot(fig)

# -----------------------------
# SIMPLE ML PREDICTION
# -----------------------------
st.subheader("🤖 Predict Solar Power")

X = filtered_df[['AMBIENT_TEMPERATURE','MODULE_TEMPERATURE','IRRADIATION']]
y = filtered_df['AC_POWER']

model = RandomForestRegressor()
model.fit(X, y)

temp = st.number_input("Ambient Temperature")
module = st.number_input("Module Temperature")
irr = st.number_input("Irradiation")
