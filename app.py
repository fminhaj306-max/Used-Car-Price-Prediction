
import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

from database import create_database
from auth import auth_screen


# PAGE CONFIGURATION
st.set_page_config(
    page_title="Used Car Price Prediction",
    page_icon="🚗",
    layout="wide"
)


# CREATE DATABASE
create_database()


# SESSION STATE
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False


# AUTHENTICATION
if not st.session_state.logged_in:

    auth_screen()

else:

    # MAIN DASHBOARD
    st.title("🚗 Used Car Price Prediction Dashboard")

    st.success(
        f"Welcome! {st.session_state.user_email}"
    )

    # LOGOUT
    if st.button("Logout"):
        st.session_state.logged_in = False
        st.session_state.user_email = ""
        st.rerun()

    st.divider()

    # CAR DETAILS
    st.header("🚘 Enter Car Details")

    col1, col2 = st.columns(2)

    with col1:

        brand = st.selectbox(
            "Car Brand",
            [
                "Toyota",
                "Honda",
                "Suzuki",
                "Kia",
                "Hyundai",
                "Nissan",
                "MG",
                "Changan",
                "Daihatsu",
                "Mitsubishi",
                "Mercedes-Benz",
                "BMW",
                "Audi"
            ]
        )

        year = st.number_input(
            "Manufacturing Year",
            min_value=2000,
            max_value=2026,
            value=2020
        )

    with col2:

        mileage = st.number_input(
            "Mileage (KM)",
            min_value=0,
            value=45000
        )

        fuel = st.selectbox(
            "Fuel Type",
            ["Petrol", "Diesel", "Hybrid"]
        )

    # PRICE PREDICTION
    if st.button("Predict Car Price"):

        estimated_price = (
            2000000 + (year - 2000) * 100000
        )

        if brand == "Toyota":
            estimated_price += 500000

        elif brand == "Honda":
            estimated_price += 300000

        if fuel == "Hybrid":
            estimated_price += 200000

        if mileage > 100000:
            estimated_price -= 300000

        st.subheader("Estimated Car Price")

        st.success(
            f"PKR {estimated_price:,.0f}"
        )

        st.caption(
            "This is a simulated estimate, not a trained "
            "machine learning prediction."
        )

    # ANALYTICS DASHBOARD
    st.divider()

    st.header("📊 Car Market Analytics")

    # SAMPLE DATA
    data = {
        "Brand": [
            "Toyota", "Honda", "Suzuki", "Kia",
            "Hyundai", "Toyota", "Honda", "Suzuki"
        ],

        "Price": [
            4500000, 3200000, 1800000, 3800000,
            3500000, 5200000, 2900000, 1600000
        ],

        "Fuel": [
            "Petrol", "Petrol", "Petrol", "Hybrid",
            "Diesel", "Hybrid", "Petrol", "Petrol"
        ]
    }

    df = pd.DataFrame(data)

    # DASHBOARD METRICS
    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Total Cars",
        len(df)
    )

    c2.metric(
        "Average Price",
        f"PKR {df['Price'].mean():,.0f}"
    )

    c3.metric(
        "Highest Price",
        f"PKR {df['Price'].max():,.0f}"
    )

    st.divider()

    # TWO CHARTS SIDE BY SIDE
    left, right = st.columns(2)

    with left:

        st.subheader("🚘 Brand Price Comparison")

        brand_prices = df.groupby("Brand")["Price"].mean()

        st.bar_chart(brand_prices)

    with right:

        st.subheader("⛽ Fuel Type Distribution")

        fuel_counts = df["Fuel"].value_counts()

        fig, ax = plt.subplots(figsize=(5, 4))

        ax.pie(
            fuel_counts,
            labels=fuel_counts.index,
            autopct="%1.1f%%",
            startangle=90
        )

        ax.set_title("Cars by Fuel Type")

        st.pyplot(fig)

        plt.close(fig)

    st.divider()

    # SAMPLE DATA TABLE
    st.subheader("📋 Sample Car Records")

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Note: Analytics use dummy sample data. "
        "Predictions are simulated and not based on "
        "a trained machine learning model."
    )
