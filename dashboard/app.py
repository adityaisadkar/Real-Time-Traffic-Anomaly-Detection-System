import streamlit as st
import sqlite3
import pandas as pd
import os
import time

st.set_page_config(page_title="Traffic Intelligence", layout="wide")

st.title("🚦 Real-Time Traffic Intelligence & Failure Detection")

# Check if database exists
db_path = "/app/traffic.db" if os.path.exists("/app/traffic.db") else "traffic.db"

def get_data():
    if not os.path.exists(db_path):
        return pd.DataFrame()
    try:
        conn = sqlite3.connect(db_path)
        # Get last 100 records for the dashboard
        df = pd.read_sql_query("SELECT * FROM traffic ORDER BY timestamp DESC LIMIT 100", conn)
        conn.close()
        return df
    except (pd.errors.DatabaseError, sqlite3.OperationalError):
        # This happens during the first few seconds of a fresh start
        return pd.DataFrame()

# Main Dashboard Loop
placeholder = st.empty()

while True:
    df = get_data()
    
    with placeholder.container():
        if df.empty:
            st.info("Waiting for data from Spark pipeline...")
        else:
            # Stats Cards
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Total Vehicles (Last 100)", df["vehicle_count"].sum())
            with col2:
                st.metric("Avg Speed", f"{round(df['avg_speed'].mean(), 2)} km/h")
            with col3:
                # Anomaly checks (Safety check for column)
                if "status" in df.columns:
                    anomalies = df[df["status"] != "HEALTHY"]
                    st.metric("Active Alerts", len(anomalies), delta_color="inverse")
                else:
                    anomalies = pd.DataFrame()
                    st.metric("Active Alerts", "N/A")

            # Alert Section
            if not anomalies.empty:
                st.error("⚠️ SYSTEM ANOMALIES DETECTED")
                for _, row in anomalies.head(5).iterrows():
                    st.warning(f"Signal {row['signal_id']}: {row['status']}")

            # Main Data Split
            left_col, right_col = st.columns(2)
            
            with left_col:
                st.subheader("Live Traffic Stream")
                cols_to_show = ["signal_id", "vehicle_count", "avg_speed", "congestion"]
                if "status" in df.columns:
                    cols_to_show.append("status")
                st.dataframe(df[cols_to_show].head(10))

            with right_col:
                st.subheader("Congestion Distribution")
                st.bar_chart(df["congestion"].value_counts())

    time.sleep(2)
