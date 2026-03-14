import streamlit as st
# --- APP CONFIGURATION ---
st.set_page_config(page_title="HealthGuard AI", page_icon="🛡️")

# --- USER PROFILE (Fixed based on your data) ---
USER_AGE = 21
USER_HEIGHT_CM = 177.8  # 5'10" in cm
TARGET_WEIGHT = 70.0    # Your ideal weight target

def calculate_bmi(weight, height_cm):
    height_m = height_cm / 100
    return round(weight / (height_m ** 2), 1)

def get_sugar_status(sugar):
    if sugar < 100:
        return "Normal ✅", "Great job! Your levels are stable."
    elif 100 <= sugar <= 125:
        return "Prediabetic ⚠️", "Warning: High risk. Focus on diet and exercise today."
    else:
        return "Diabetic Range 🚨", "Urgent: Please consult a doctor immediately."

# --- UI LAYOUT ---
st.title("🛡️ HealthGuard AI: Diabetes Reversal Coach")
st.markdown(f"Profile: Age {USER_AGE} | Height 5'10\" | Target Weight: {TARGET_WEIGHT}kg")

# Sidebar for Daily Inputs
st.sidebar.header("📥 Daily Log")
date = st.sidebar.date_input("Select Date")
sugar_input = st.sidebar.number_input("Fasting Sugar (mg/dL)", min_value=40, max_value=400, value=118)
weight_input = st.sidebar.number_input("Current Weight (kg)", min_value=40.0, max_value=150.0, value=79.0)
steps_input = st.sidebar.number_input("Steps Walked Today", min_value=0, value=5000)
smoking_check = st.sidebar.checkbox("Did you smoke today?")

# --- ANALYSIS SECTION ---
st.header("📊 Today's Analysis")

col1, col2, col3 = st.columns(3)

# 1. Sugar Status
status, advice = get_sugar_status(sugar_input)
col1.metric("Sugar Level", f"{sugar_input} mg/dL")
st.info(f"Status: {status}\n\n{advice}")

# 2. BMI & Weight
bmi = calculate_bmi(weight_input, USER_HEIGHT_CM)
col2.metric("Current BMI", bmi)
weight_diff = round(weight_input - TARGET_WEIGHT, 1)
if weight_diff > 0:
    st.warning(f"You are {weight_diff}kg away from your target weight.")
else:
    st.success("Target weight achieved!")

# 3. Steps Goal
col3.metric("Steps", steps_input)
if steps_input < 10000:
    st.progress(steps_input / 10000)
    st.write("🏃 *Coach AI:* Move more! Aim for 10,000 steps to lower your sugar.")
else:
    st.balloons()
    st.write("🔥 *Coach AI:* Excellent activity level!")

# --- SMOKING ALERT ---
if smoking_check:
    st.error("🚭 Health Risk: Smoking spikes blood pressure and reduces insulin sensitivity. Try to stay clean for 24 hours!")
else:
    st.success("🚭 Clean Streak: Zero smoking today. Your lungs and heart thank you!")

# --- ACTION PLAN ---
st.divider()
st.header("📋 AI Action Plan for Today")
st.write(f"""
1. Diet: Zero sugar, zero white flour (Maida). High protein + high fiber.
2. Exercise: Since your sugar is {sugar_input}, perform 45 mins of Brisk Walking.
3. Hydration: Drink at least 3.5 Liters of water.
""")
