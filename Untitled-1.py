import streamlit as st

st.title("📝 Registration Form")

# Form
with st.form("registration_form"):
    st.subheader("Create an Account")

    first_name = st.text_input("First Name")
    last_name = st.text_input("Last Name")
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")
    confirm_password = st.text_input("Confirm Password", type="password")

    submit = st.form_submit_button("Submit")

    if submit:
        # Validation
        if not first_name or not last_name or not email or not password or not confirm_password:
            st.error("⚠️ All fields are required!")
        
        elif password != confirm_password:
            st.error("❌ Passwords do not match!")
        
        elif "@" not in email or "." not in email:
            st.error("📧 Invalid email format!")
        
        else:
            st.success("✅ Registration Successful!")
            st.write("### User Details:")
            st.write(f"First Name: {first_name}")
            st.write(f"Last Name: {last_name}")
            st.write(f"Email: {email}")