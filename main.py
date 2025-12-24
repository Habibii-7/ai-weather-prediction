import streamlit as st
import requests

# ------------------ PAGE CONFIG ------------------
st.set_page_config(
    page_title="Weather Prediction System",
    layout="centered"
)

# ------------------ HEADER ------------------
st.markdown(
    """
    <h1 style='text-align:center;color:#FFD700;'>
    🌦 WEATHER PREDICTION SYSTEM
    </h1>
    <h4 style='text-align:center;'>
    Real-Time Weather Forecast using Artificial Intelligence
    </h4>
    """,
    unsafe_allow_html=True
)

# ------------------ DEVELOPER INFO ------------------
st.markdown(
    """
    <p style='text-align:center;'>
    <b>Developed By:</b><br>
    Habib Ullah Khan<br>
    Obaid Ullah Khan<br><br>
    <b>Submitted To:</b><br>
    Ma'am Zainab Noor
    </p>
    """,
    unsafe_allow_html=True
)

st.markdown("---")

# ------------------ SIDEBAR (LIKE BUTTONS PAGE) ------------------
st.sidebar.title("Navigation")
page = st.sidebar.radio(
    "Select Option",
    ["🏠 Welcome", "🌍 Predict Weather", "ℹ About Project"]
)

# ------------------ API KEY ------------------
API_KEY = "3ac36845d524bdbd283c8104667fee83"

# ------------------ WELCOME PAGE ------------------
if page == "🏠 Hello & Welcome":
    st.success("Welcome To Weather Prediction System")
   
# ------------------ WEATHER PREDICTION PAGE ------------------
elif page == "🌍 Predict Weather":
    city = st.text_input("Enter City Name", placeholder="e.g. Haripur")

    if st.button("🔮 Predict Weather"):
        if city == "":
            st.error("Please enter a city name")
        else:
            url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
            response = requests.get(url)

            if response.status_code == 200:
                data = response.json()

                temp = data["main"]["temp"]
                humidity = data["main"]["humidity"]
                weather_desc = data["weather"][0]["description"]

                # AI-style decision
                if temp > 30 and humidity < 60:
                    prediction = "☀ Sunny & Hot"
                elif humidity > 70:
                    prediction = "🌧 Rainy"
                elif temp < 15:
                    prediction = "❄ Cold"
                else:
                    prediction = "🌤 Moderate"

                st.success(f"📍 City: {city}")
                st.write(f"🌡 Temperature: {temp} °C")
                st.write(f"💧 Humidity: {humidity}%")
                st.write(f"🌥 Description: {weather_desc}")
                st.markdown(f"### Prediction: *{prediction}*")

            else:
                st.error("City not found or API error")
