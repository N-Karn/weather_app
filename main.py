import streamlit as st
import plotly.express as px
from backend import get_data


st.title("Weather Forcast for the Next Days.")
place = st.text_input("Location (i.e. Vancouver): ")
days = st.slider("Forcast Days", min_value=1, max_value=5,
                 help="Select the number of forcasted days")
option = st.selectbox("Select data to view",
                      ("Temperature", "Sky"))
st.subheader(f"{option} for the next {days} days in {place}.")
if place:
    try:
        filtered_data = get_data(place, days, option)

        if option == "Temperature":
           temperatures = [dict["main"]["temp"] / 10 for dict in filtered_data]
           dates = [dict["dt_txt"] for dict in filtered_data]
           figure = px.line(x=dates, y=temperatures, labels={"x": "Date", "y": "Temperature (C)"})
           st.plotly_chart(figure)
        if option == "Sky":
           images = {"Clear": "images/clear.png",
                     "Clouds": "images/cloud.png",
                     "Rain": "images/rain.png",
                     "Snow": "images/snow.png"}
           sky_conditions = [dict["weather"][0]["main"] for dict in filtered_data]
           image_path = [images[condition] for condition in sky_conditions]
           st.image(image_path, width=115)
    except KeyError:
        st.popover("This city was not found or does not exist.")