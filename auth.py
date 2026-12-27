
import streamlit as st
from database import register_user, verify_user


def auth_screen():

    st.title("🚗 Used Car Price Prediction")
    st.subheader("Welcome! Please Login or Signup")

    login_tab, signup_tab = st.tabs(["Login", "Signup"])

    # LOGIN SECTION
    with login_tab:
        with st.form("login_form"):
            st.subheader("User Login")

            email = st.text_input("Email Address")
            password = st.text_input(
                "Password",
                type="password"
            )

            login_button = st.form_submit_button("Login")

            if login_button:
                if not email or not password:
                    st.error("Please fill all fields.")

                elif verify_user(email, password):
                    st.session_state.logged_in = True
                    st.session_state.user_email = email
                    st.success("Login successful!")
                    st.rerun()

                else:
                    st.error("Invalid email or password.")

    # SIGNUP SECTION
    with signup_tab:
        with st.form("signup_form"):
            st.subheader("Create New Account")

            username = st.text_input("Username")
            email = st.text_input("Email Address")
            password = st.text_input(
                "Create Password",
                type="password"
            )
            confirm_password = st.text_input(
                "Confirm Password",
                type="password"
            )

            signup_button = st.form_submit_button("Signup")

            if signup_button:

                if not username or not email or not password:
                    st.error("Please fill all fields.")

                elif "@" not in email or "." not in email:
                    st.error("Please enter a valid email.")

                elif len(password) < 8:
                    st.error("Password must be at least 8 characters.")

                elif password != confirm_password:
                    st.error("Passwords do not match.")

                else:
                    success = register_user(
                        username,
                        email,
                        password
                    )

                    if success:
                        st.success(
                            "Account created successfully! "
                            "Please login."
                        )
                    else:
                        st.error(
                            "This email is already registered."
                        )

    return st.session_state.get("logged_in", False)
