# smart_plant_app.py
import streamlit as st
import random

# ---- Helper Functions ----
def get_sensor_data():
    """Generate random sensor data for the plant."""
    return {
        "soil_temp": round(random.uniform(20, 25), 1),
        "soil_moisture": random.randint(10, 80),
        "soil_ph": round(random.uniform(5.5, 7.5), 2),
        "soil_ec": round(random.uniform(0.2, 1.2), 2),
        "salinity": random.randint(1, 10),
        "npk": {
            "nitrogen": random.randint(100, 200),
            "phosphorus": random.randint(30, 100),
            "potassium": random.randint(50, 200)
        },
        "light_hours": random.randint(4, 12)
    }

def watering_advice(moisture):
    if moisture < 30:
        return "Soil is too dry. Water the plant!"
    elif moisture > 70:
        return "Soil is too wet. Avoid watering."
    else:
        days = round((70 - moisture) / 10)
        return f"Moisture levels are healthy. In ~{days} days"

def light_advice(light):
    if light < 6:
        return "Light is low. Increase lighting hours."
    elif light > 10:
        return "Too much light. Reduce lighting exposure."
    else:
        return "Light exposure is optimal."

def random_tip():
    tips = [
        "Rotate your plant every week for even growth.",
        "Loosen the top layer of soil monthly.",
        "Avoid placing plants near AC vents.",
        "Use fertilizer once a month for better growth."
    ]
    return random.choice(tips)

# ---- Streamlit UI ----
st.set_page_config(page_title="Smart Indoor Plant Care", layout="wide")
st.title("🌱 Smart Indoor Plant Care System")

# Generate random sensor data
data = get_sensor_data()
moisture = data["soil_moisture"]
light = data["light_hours"]
npk = data["npk"]

# Tip of the Moment
st.info(f"💡 Tip of the Moment: {random_tip()}")

# Sensor Readings
st.subheader("📊 Sensor Readings")
st.json(data)

# Watering Advice
st.subheader("💧 Watering Advice")
st.write(watering_advice(moisture))
st.progress(min(moisture / 100, 1.0))  # soil moisture % as progress bar

# Light Recommendation
st.subheader("☀️ Light Recommendation")
st.write(light_advice(light))
st.progress(min(light / 12, 1.0))  # light hours % as progress bar

# Fertilizer Levels
st.subheader("🌿 Fertilizer Levels")
st.write(f"N: {npk['nitrogen']} | P: {npk['phosphorus']} | K: {npk['potassium']}")
st.progress(min(npk["nitrogen"] / 200, 1.0))
st.progress(min(npk["phosphorus"] / 100, 1.0))
st.progress(min(npk["potassium"] / 200, 1.0))
st.success("Nutrients are at a good level.")
