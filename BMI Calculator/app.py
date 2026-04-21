import streamlit as st

# Page config
st.set_page_config(page_title="BMI Calculator 💪", page_icon="💪", layout="centered")

# Title
st.markdown("<h1 style='text-align: center; color: #4CAF50;'>💪 BMI Calculator</h1>", unsafe_allow_html=True)
st.write("### Check your Body Mass Index easily!")

# Sidebar
st.sidebar.header("User Info")
name = st.sidebar.text_input("Enter your name")
age = st.sidebar.number_input("Enter your age", min_value=1, max_value=120, value=18)
gender = st.sidebar.selectbox("Select your gender", ["Male", "Female", "Other"])

# Inputs
st.subheader("Enter Your Details")
col1, col2 = st.columns(2)

with col1:
    weight = st.number_input("Weight (kg)", min_value=1.0, format="%.2f")

with col2:
    height = st.number_input("Height (meters)", min_value=0.5, format="%.2f")

# Button
if st.button("Calculate BMI 🚀"):
    if height > 0:
        bmi = weight / (height ** 2)

        st.markdown(f"## 🧮 Your BMI: **{round(bmi, 2)}**")

        # Category + Progress bar
        if bmi < 18.5:
            st.info("🔵 Underweight")
            st.progress(25)
            tip = "Try to eat more nutritious food 🍎"
        elif bmi < 25:
            st.success("🟢 Normal weight")
            st.progress(60)
            tip = "Great job! Keep maintaining your lifestyle 💪"
        elif bmi < 30:
            st.warning("🟠 Overweight")
            st.progress(80)
            tip = "Consider regular exercise 🏃‍♂️"
        else:
            st.error("🔴 Obese")
            st.progress(100)
            tip = "Consult a doctor and follow a healthy plan 🩺"

        # Personalized message
        if name:
            st.write(f"👋 Hey **{name}**, {tip}")
        else:
            st.write(f"👋 {tip}")

        # BMI Chart
        st.subheader("📊 BMI Range Chart")
        chart_data = {
            "Category": ["Underweight", "Normal", "Overweight", "Obese"],
            "BMI": [18.5, 24.9, 29.9, 35]
        }
        st.bar_chart(chart_data)

    else:
        st.error("❌ Please enter a valid height")

# Footer
st.markdown("---")
st.caption("Made with ❤️ using Streamlit")