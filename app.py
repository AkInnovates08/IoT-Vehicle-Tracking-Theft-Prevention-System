from simulator.gps_simulator import (
    normal_movement,
    theft_movement
)

from core.geofence import (
    is_inside_geofence
)

from core.theft_detector import (
    detect_theft
)

from core.logger import (
    save_log
)

from core.report_generator import (
    create_pdf
)

import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np

from datetime import datetime
import os

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title="IoT Vehicle Tracking",
    layout="wide"
)

st.title("IoT Vehicle Tracking & Theft Prevention System")

st.markdown("---")

# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

st.sidebar.header("Simulation Controls")

mode = st.sidebar.selectbox(
    "Select Simulation Mode",
    [
        "Normal Movement",
        "Vehicle Theft"
    ]
)

# --------------------------------------------------
# GENERATE LOCATION
# --------------------------------------------------

if st.sidebar.button("Generate Location"):

    if mode == "Normal Movement":
        lat, lon = normal_movement()
    else:
        lat, lon = theft_movement()

    inside = is_inside_geofence(
        lat,
        lon
    )

    status = detect_theft(
        inside
    )

    maps_url = (
        f"https://maps.google.com/?q={lat},{lon}"
    )

    record = {

        "Timestamp":
        datetime.now(),

        "Latitude":
        lat,

        "Longitude":
        lon,

        "Status":
        status,

        "Maps":
        maps_url
    }

    save_log(record)

    st.sidebar.success(
        f"Location Generated : {status}"
    )

# --------------------------------------------------
# PDF REPORT
# --------------------------------------------------

if st.sidebar.button(
    "Generate PDF Report"
):

    create_pdf()

    st.sidebar.success(
        "PDF Report Generated"
    )

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

csv_file = "data/vehicle_logs.csv"

if os.path.exists(csv_file):

    try:

        df = pd.read_csv(csv_file)

        required_columns = [
            "Timestamp",
            "Latitude",
            "Longitude",
            "Status",
            "Maps"
        ]

        if not all(
            col in df.columns
            for col in required_columns
        ):

            df = pd.read_csv(
                csv_file,
                header=None,
                names=required_columns
            )

    except Exception as e:

        st.error(
            f"Error reading CSV: {e}"
        )

        st.stop()

    # ----------------------------------------------
    # DATA CLEANING
    # ----------------------------------------------

    df["Timestamp"] = pd.to_datetime(
        df["Timestamp"]
    )

    df["Latitude"] = pd.to_numeric(
        df["Latitude"]
    )

    df["Longitude"] = pd.to_numeric(
        df["Longitude"]
    )

    # Simulated speed values

    np.random.seed(42)

    df["Speed"] = np.random.randint(
        20,
        80,
        size=len(df)
    )

    # ----------------------------------------------
    # KPI CARDS
    # ----------------------------------------------

    total_records = len(df)

    safe_count = len(
        df[
            df["Status"] == "SAFE"
        ]
    )

    alert_count = len(
        df[
            df["Status"] != "SAFE"
        ]
    )

    theft_count = len(
        df[
            df["Status"] == "THEFT ALERT"
        ]
    )

    latest_status = df.iloc[-1]["Status"]

    col1, col2, col3, col4, col5 = st.columns(5)

    col1.metric(
        "Total Records",
        total_records
    )

    col2.metric(
        "Safe Events",
        safe_count
    )

    col3.metric(
        "Alerts",
        alert_count
    )

    col4.metric(
        "Theft Alerts",
        theft_count
    )

    col5.metric(
        "Current Status",
        latest_status
    )

    st.markdown("---")

    # ----------------------------------------------
    # CURRENT LOCATION
    # ----------------------------------------------

    latest = df.iloc[-1]

    st.subheader(
        "Current Vehicle Location"
    )

    col1, col2 = st.columns(2)

    with col1:

        st.write(
            f"Latitude : {latest['Latitude']}"
        )

        st.write(
            f"Longitude : {latest['Longitude']}"
        )

        st.write(
            f"Status : {latest['Status']}"
        )

    with col2:

        st.markdown(
            f"[Open Current Location in Google Maps]({latest['Maps']})"
        )

    st.markdown("---")

    # ----------------------------------------------
    # MAP VIEW
    # ----------------------------------------------

    st.subheader(
        "Vehicle Route Map"
    )

    map_df = df.rename(
    columns={
        "Latitude": "lat",
        "Longitude": "lon"
    }
)

    st.map(
    map_df[
        [
            "lat",
            "lon"
        ]
    ]
)

    st.markdown("---")

    # ----------------------------------------------
    # LATITUDE CHART
    # ----------------------------------------------

    st.subheader(
        "Vehicle Movement Analytics"
    )

    chart1, chart2 = st.columns(2)

    with chart1:

        latitude_chart = px.line(
            df,
            x="Timestamp",
            y="Latitude",
            title="Latitude Movement Trend"
        )

        st.plotly_chart(
            latitude_chart,
            use_container_width=True
        )

    with chart2:

        longitude_chart = px.line(
            df,
            x="Timestamp",
            y="Longitude",
            title="Longitude Movement Trend"
        )

        st.plotly_chart(
            longitude_chart,
            use_container_width=True
        )

    # ----------------------------------------------
    # SPEED CHART
    # ----------------------------------------------

    speed_chart = px.line(
        df,
        x="Timestamp",
        y="Speed",
        title="Vehicle Speed Trend"
    )

    st.plotly_chart(
        speed_chart,
        use_container_width=True
    )

    st.markdown("---")

    # ----------------------------------------------
    # ALERT DISTRIBUTION
    # ----------------------------------------------

    st.subheader(
        "Alert Distribution"
    )

    status_counts = (
        df["Status"]
        .value_counts()
        .reset_index()
    )

    status_counts.columns = [
        "Status",
        "Count"
    ]

    pie_chart = px.pie(
        status_counts,
        names="Status",
        values="Count",
        title="Safe vs Theft Alerts"
    )

    st.plotly_chart(
        pie_chart,
        use_container_width=True
    )

    st.markdown("---")

    # ----------------------------------------------
    # LOG TABLE
    # ----------------------------------------------

    st.subheader(
        "Recent Vehicle Logs"
    )

    st.dataframe(
        df.sort_values(
            "Timestamp",
            ascending=False
        ),
        use_container_width=True
    )

else:

    st.warning(
        "No tracking data available.\n\nGenerate a location first."
    )