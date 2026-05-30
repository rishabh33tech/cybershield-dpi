import streamlit as st
import pandas as pd
from sqlalchemy import create_engine

st.set_page_config(
    page_title="CyberShield DPI",
    layout="wide"
)

st.title("CyberShield DPI Dashboard")

engine = create_engine(
    "sqlite:///database/traffic.db"
)

df = pd.read_sql(
    "SELECT * FROM packet_logs",
    engine
)

st.metric(
    "Total Packets Captured",
    len(df)
)

st.subheader("Recent Traffic")
st.dataframe(
    df.tail(20),
    use_container_width=True
)

if not df.empty:

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Top Source IPs")

        src_counts = (
            df["source_ip"]
            .value_counts()
            .head(10)
        )

        st.bar_chart(src_counts)

    with col2:
        st.subheader("Top Destination IPs")

        dst_counts = (
            df["destination_ip"]
            .value_counts()
            .head(10)
        )

        st.bar_chart(dst_counts)

    st.subheader("Protocol Distribution")

    protocol_counts = (
        df["protocol"]
        .value_counts()
    )

    st.bar_chart(protocol_counts)