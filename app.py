import streamlit as st
import requests

API_KEY = "a226424e8bf224d60dae1aa5026da5d0"

st.title("🌦️ Simple Weather App")

city = st.text_input("Enter City Name")

if st.button("Get Weather"):
    if city:
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
        response = requests.get(url)
        data = response.json()

        if response.status_code == 200:
            temp = data["main"]["temp"]
            humidity = data["main"]["humidity"]
            description = data["weather"][0]["description"]

            st.success(f"Temperature: {temp}°C")
            st.info(f"Humidity: {humidity}%")
            st.write(f"Condition: {description}")
        else:
            st.error("City not found!")