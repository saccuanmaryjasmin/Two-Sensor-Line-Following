
import streamlit as st

# PAGE CONFIGURATION
st.set_page_config(
    page_title="Two-Sensor Line-Following System",
    page_icon="🤖",
    layout="centered"
)

# TITLE
st.title("🤖 Two-Sensor Line-Following System")
st.subheader("Arduino Uno Sensor Monitoring Dashboard")

st.divider()

# SENSOR READINGS
st.header("📡 Sensor Readings")

left_value = st.slider(
    "Left Photoresistor Sensor (A0)",
    min_value=0,
    max_value=1023,
    value=915
)

right_value = st.slider(
    "Right Photoresistor Sensor (A1)",
    min_value=0,
    max_value=1023,
    value=961
)

# THRESHOLD
DARK_THRESHOLD = 700

# SENSOR DETECTION
left_detects = left_value > DARK_THRESHOLD
right_detects = right_value > DARK_THRESHOLD

st.divider()

# LED INDICATORS
st.header("🚦 LED Indicators")

if left_detects and right_detects:
    left_led = False
    forward_led = True
    right_led = False
    direction = "⬆️ FORWARD"
    message = "Both sensors detect the line."

elif left_detects and not right_detects:
    left_led = True
    forward_led = False
    right_led = False
    direction = "⬅️ STEER LEFT"
    message = "The left sensor detects the line."

elif not left_detects and right_detects:
    left_led = False
    forward_led = False
    right_led = True
    direction = "➡️ STEER RIGHT"
    message = "The right sensor detects the line."

else:
    left_led = False
    forward_led = False
    right_led = False
    direction = "🔍 SEARCH / STOP"
    message = "Neither sensor detects the line."

# DISPLAY LED STATUS
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Left LED", "🟢 ON" if left_led else "⚫ OFF")

with col2:
    st.metric("Forward LED", "🟢 ON" if forward_led else "⚫ OFF")

with col3:
    st.metric("Right LED", "🟢 ON" if right_led else "⚫ OFF")

st.divider()

# ROBOT DIRECTION
st.header("🧭 Robot Direction")

if direction == "⬆️ FORWARD":
    st.success(direction)
elif direction == "⬅️ STEER LEFT":
    st.info(direction)
elif direction == "➡️ STEER RIGHT":
    st.warning(direction)
else:
    st.error(direction)

st.write(message)

st.divider()

# SENSOR INFORMATION
st.subheader("📊 Sensor Information")

st.write(f"Left Sensor Reading: **{left_value}**")
st.write(f"Right Sensor Reading: **{right_value}**")
st.write(f"Detection Threshold: **{DARK_THRESHOLD}**")

st.caption("Sensor Range: 0–1023")
st.caption("Project: Two-Sensor Line-Following Logic")
  
