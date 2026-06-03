import streamlit as st
import requests

# Your WeatherAPI key
API_KEY = "c90921ece658492d8e6172955260306"

st.set_page_config(
    page_title="Weather App",
    page_icon="🌤️",
    layout="centered"
)

st.title("🌤️ Weather App")
st.write("Enter a city name to get the current weather.")

city = st.text_input("City Name")

if st.button("Get Weather"):
    if city:
        url = f"http://api.weatherapi.com/v1/current.json?key={API_KEY}&q={city}&aqi=yes"

        try:
            response = requests.get(url)
            data = response.json()

            if "error" in data:
                st.error(data["error"]["message"])
            else:
                st.success(f"Weather in {data['location']['name']}, {data['location']['country']}")

                st.metric(
                    label="🌡️ Temperature",
                    value=f"{data['current']['temp_c']} °C"
                )

                st.write(f"☁️ **Condition:** {data['current']['condition']['text']}")
                st.write(f"💧 **Humidity:** {data['current']['humidity']}%")
                st.write(f"🌬️ **Wind Speed:** {data['current']['wind_kph']} km/h")
                st.write(f"🕒 **Local Time:** {data['location']['localtime']}")

        except Exception as e:
            st.error(f"Error: {e}")
    else:
        st.warning("Please enter a city name.")

