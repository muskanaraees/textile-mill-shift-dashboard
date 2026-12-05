import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Textile Mill Production Dashboard",
    page_icon="🏭",
    layout="wide"
)

st.title("🏭 Textile Mill Shift Production Dashboard")
st.write("Daily production analysis of a textile mill")

st.sidebar.header("Upload Production Data")

uploaded_file = st.sidebar.file_uploader(
    "Upload CSV File",
    type=["csv"]
)

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
else:
    df = pd.read_csv("production_data.csv")

required_columns = ["Date", "Shift", "Production_kg"]

if all(col in df.columns for col in required_columns):

    df["Date"] = pd.to_datetime(df["Date"])
    df["Production_kg"] = pd.to_numeric(
        df["Production_kg"], errors="coerce"
    )
    df = df.dropna(subset=required_columns)

    if df.empty or (df["Production_kg"] < 0).any():
        st.error("Please upload valid production data.")
    else:
        total = df["Production_kg"].sum()

        shift_data = df.groupby(
            "Shift"
        )["Production_kg"].sum()

        best_shift = shift_data.idxmax()

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Production", f"{total:,.0f} kg")
        col2.metric("Best Performing Shift", best_shift)
        col3.metric("Total Records", len(df))

        st.divider()

        st.subheader("📊 Shift-wise Production")
        st.bar_chart(shift_data)

        st.subheader("📈 Daily Production Trend")

        daily_data = df.groupby("Date")[
            "Production_kg"
        ].sum()

        st.line_chart(daily_data)

        st.subheader("📋 Production Data")
        st.dataframe(df, use_container_width=True)

        st.subheader("Shift Production Summary")
        st.dataframe(
            shift_data.reset_index(),
            use_container_width=True
        )

else:
    st.error(
        "CSV must contain Date, Shift and Production_kg columns."
    )

st.divider()

st.subheader("Limitations & Responsible Use")
st.write(
    "This dashboard uses sample production data for analysis. "
    "Results depend on the accuracy of uploaded data. "
    "It does not replace actual factory records or expert decisions."
)

st.caption("Developed for AI234 | Textile Engineering | MUET")
