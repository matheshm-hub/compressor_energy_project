import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import IsolationForest

# ======================
# PAGE CONFIG (IMPORTANT)
# ======================
st.set_page_config(page_title="AI Compressor Dashboard", layout="wide")

# ======================
# LOAD DATA
# ======================
data = pd.read_csv("compressor_data.csv")

# ======================
# CUSTOM DARK STYLE
# ======================
st.markdown("""
    <style>
    body {
        background-color: #0e1117;
        color: white;
    }
    .metric {
        background-color: #1c1f26;
        padding: 10px;
        border-radius: 10px;
    }
    </style>
""", unsafe_allow_html=True)

st.title("⚡ AI Industrial Compressor Monitoring System")

# ======================
# KPI CARDS
# ======================
col1, col2, col3, col4 = st.columns(4)

col1.metric("Compressors", data["Compressor_ID"].nunique())
col2.metric("Avg Power", f"{round(data['Power_kW'].mean(),2)} kW")
col3.metric("Avg Temp", f"{round(data['Temperature_C'].mean(),1)} °C")
col4.metric("Avg Load", f"{round(data['Load_Percentage'].mean(),1)} %")

st.write("---")

# ======================
# AI MODEL
# ======================
X = data[["Air_Pressure_bar","Temperature_C","Load_Percentage"]]
y = data["Power_kW"]

model = LinearRegression()
model.fit(X,y)

# ======================
# SIDEBAR CONTROLS
# ======================
st.sidebar.header("⚙ Control Panel")

pressure = st.sidebar.slider("Pressure", 6.5, 7.5, 7.1)
temperature = st.sidebar.slider("Temperature", 30, 60, 40)
load = st.sidebar.slider("Load %", 0, 100, 80)

input_data = pd.DataFrame([[pressure,temperature,load]],
columns=["Air_Pressure_bar","Temperature_C","Load_Percentage"])

prediction = model.predict(input_data)[0]

st.sidebar.success(f"Predicted Power: {round(prediction,2)} kW")

# ======================
# EFFICIENCY SCORE
# ======================
actual_power = data["Power_kW"].mean()
efficiency = actual_power / prediction

st.subheader("⚡ System Efficiency")

colA, colB = st.columns(2)

colA.metric("Efficiency Score", round(efficiency,2))

if efficiency < 0.8:
    colB.error("Low Efficiency ⚠")
else:
    colB.success("Optimal Performance ✅")

st.write("---")

# ======================
# GRAPHS SECTION
# ======================
col1, col2 = st.columns(2)

# Power Trend
with col1:
    st.subheader("📈 Power Trend")
    fig1, ax1 = plt.subplots()
    ax1.plot(data["Power_kW"])
    ax1.set_xlabel("Time")
    ax1.set_ylabel("Power")
    st.pyplot(fig1)

# Pressure vs Temp
with col2:
    st.subheader("📊 Pressure vs Temperature")
    fig2, ax2 = plt.subplots()
    ax2.scatter(data["Air_Pressure_bar"], data["Temperature_C"])
    ax2.set_xlabel("Pressure")
    ax2.set_ylabel("Temperature")
    st.pyplot(fig2)

st.write("---")

# ======================
# ANOMALY DETECTION
# ======================
st.subheader("🚨 Anomaly Detection")

features = data[["Air_Pressure_bar","Temperature_C","Power_kW"]]

iso = IsolationForest(contamination=0.05)
data["Anomaly"] = iso.fit_predict(features)

anomalies = data[data["Anomaly"] == -1]

st.dataframe(anomalies)

st.write("---")

# ======================
# SMART ALERTS PANEL
# ======================
st.subheader("⚠ System Alerts")

alerts = []

for index,row in data.iterrows():
    if row["Load_Percentage"] < 30:
        alerts.append("Idle Compressor Detected")
    if row["Temperature_C"] > 45:
        alerts.append("High Temperature Alert")
    if row["Air_Pressure_bar"] > 7.2:
        alerts.append("High Pressure")

# Remove duplicates
alerts = list(set(alerts))

for alert in alerts:
    st.warning(alert)