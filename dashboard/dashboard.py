import pandas as pd
import plotly.express as px
import streamlit as st

def show_dashboard():

    st.title(
        "Vehicle Tracking Dashboard"
    )

    try:

        df = pd.read_csv(
            "data/vehicle_logs.csv"
        )

        st.dataframe(df)

        fig = px.scatter_mapbox(
            df,
            lat="Latitude",
            lon="Longitude",
            zoom=10,
            height=500
        )

        fig.update_layout(
            mapbox_style="open-street-map"
        )

        st.plotly_chart(fig)

    except:
        st.warning(
            "No tracking data found"
        )