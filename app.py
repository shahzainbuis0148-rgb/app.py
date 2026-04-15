import streamlit as st
import random

criteria = ['length','uppercase','lowercase','special','number']

def check_strength(password):
    score = 0
    suggestions = []

    for i in criteria:
        if i == "length":
            if len(password) >= 15:
                score += 1
            else:
                suggestions.append("Use at least 15 characters")

        elif i == 'uppercase':
            if any(char.isupper() for char in password):
                score += 1
            else:
                suggestions.append("Include uppercase letters")

        elif i == 'lowercase':
            if any(char.islower() for char in password):
                score += 1
            else:
                suggestions.append("Include lowercase letters")

        elif i == 'special':
            if any(char in '!@#$%^&*.' for char in password):
                score += 1
            else:
                suggestions.append("Add special characters")

        elif i == 'number':
            if any(char.isdigit() for char in password):
                score += 1
            else:
                suggestions.append("Add a number")

    if score == 5:
        strength = "Strong"
    elif score >= 3:
        strength = "Moderate"
    else:
        strength = "Weak"

    return strength, suggestions


def generate_password(length):
    characters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*."
    password = ""

    for i in range(length):
        password += random.choice(characters)

    return password


st.title("🔐 Password Strength Analyzer")

option = st.selectbox(
    "Choose an option",
    ["Check Password Strength", "Generate Password"]
)

if option == "Check Password Strength":
    password = st.text_input("Enter your password", type="password")

    if st.button("Check"):
        strength, suggestions = check_strength(password)
        st.write("Strength:", strength)

        if suggestions:
            st.write("Suggestions:")
            for s in suggestions:
                st.write("-", s)
        else:
            st.success("Your password is strong!")

if option == "Generate Password":
    length = st.slider("Password Length", 8, 25)

    if st.button("Generate"):
        st.write("Generated Password:", generate_password(length))
