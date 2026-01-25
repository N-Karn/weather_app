import streamlit as st
import plotly.express as px

st.title("Weather Forcast for the Next Days.")
place = st.text_input("Location (i.e. Vancouver): ")
days = st.slider("Forcast Days", min_value=1, max_value=5,
                 help="Select the number of forcasted days")
option = st.selectbox("Select data to view",
                      ("Temperature", "Sky"))
st.subheader(f"{option} for the next {days} days in {place}.")

def get_data(days):
    dates = []
    temperatures = []
    return dates, temperatures

d, t = get_data()

figure = px.line(x=d, y=t, labels={"x": "Date", "y": "Temperature"})
st.plotly_chart(figure)