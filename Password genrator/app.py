import streamlit as st
import random
import string
import re
import pandas as pd
import pyperclip
import os

# Page config
st.set_page_config(page_title="Password Security Tool", page_icon="🔐")

# Title
st.title("🔐 Password Security Tool")
st.write("Generate, Check, and Save Secure Passwords")

# Sidebar Menu
option = st.sidebar.radio("Choose Option", ["Generate Password", "Check Password"])

# -------------------------------
# PASSWORD GENERATOR
# -------------------------------
if option == "Generate Password":

    st.header("🔑 Generate Password")

    length = st.slider("Password Length", 4, 50, 12)

    use_letters = st.checkbox("Letters", True)
    use_numbers = st.checkbox("Numbers", True)
    use_symbols = st.checkbox("Symbols", True)

    if st.button("Generate"):

        characters = ""
        if use_letters:
            characters += string.ascii_letters
        if use_numbers:
            characters += string.digits
        if use_symbols:
            characters += string.punctuation

        if characters == "":
            st.error("⚠️ Select at least one option!")
        else:
            password = ''.join(random.choice(characters) for _ in range(length))

            st.success("✅ Password Generated")
            st.code(password)

            # Copy
            if st.button("📋 Copy"):
                pyperclip.copy(password)
                st.success("Copied!")

            # Save
            if st.button("💾 Save Password"):
                df = pd.DataFrame([[password]], columns=["Password"])
                if os.path.exists("passwords.csv"):
                    df.to_csv("passwords.csv", mode='a', header=False, index=False)
                else:
                    df.to_csv("passwords.csv", index=False)

                st.success("Saved to passwords.csv")

# -------------------------------
# PASSWORD CHECKER
# -------------------------------
else:

    st.header("🔍 Check Password Strength")

    password = st.text_input("Enter Password", type="password")

    if st.button("Check"):

        if password == "":
            st.error("⚠️ Enter a password")
        else:
            score = 0

            if len(password) >= 8:
                score += 1
            if re.search("[a-z]", password) and re.search("[A-Z]", password):
                score += 1
            if re.search("[0-9]", password):
                score += 1
            if re.search("[!@#$%^&*(),.?\":{}|<>]", password):
                score += 1

            # Progress bar
            st.write("### 📊 Strength Meter")
            st.progress(score / 4)

            # Result
            if score <= 1:
                st.error("Weak ❌")
            elif score == 2:
                st.warning("Medium ⚠️")
            else:
                st.success("Strong 💪")

            # Suggestions
            st.write("### 💡 Suggestions")
            if len(password) < 8:
                st.write("- Use at least 8 characters")
            if not re.search("[A-Z]", password):
                st.write("- Add uppercase letter")
            if not re.search("[0-9]", password):
                st.write("- Include numbers")
            if not re.search("[!@#$%^&*(),.?\":{}|<>]", password):
                st.write("- Add symbols")