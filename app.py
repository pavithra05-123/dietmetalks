import streamlit as st
import pandas as pd
import os
from datetime import datetime
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from PIL import Image

load_dotenv()

llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0.7)

st.set_page_config(page_title="Dietmetalks", page_icon="🥗", layout="wide")

BOOKINGS_FILE = "bookings.csv"

if not os.path.exists(BOOKINGS_FILE):
    pd.DataFrame(columns=["Name", "Age", "Phone", "Email", "Date", "Time", "Concern"]).to_csv(BOOKINGS_FILE, index=False)

def crop_to_square(image_path):
    img = Image.open(image_path)
    width, height = img.size
    min_dim = min(width, height)
    left = (width - min_dim) / 2
    top = (height - min_dim) / 3
    right = left + min_dim
    bottom = top + min_dim
    if bottom > height:
        bottom = height
        top = bottom - min_dim
    return img.crop((left, top, right, bottom))

# Check for secret admin access via URL
query_params = st.query_params
is_admin_link = query_params.get("admin", "") == "anupama2026secret"

if is_admin_link:
    nav_options = [
        "🏠 Home",
        "📅 Book Consultation",
        "🤖 AI Diet Assistant",
        "📋 Services",
        "📞 Contact",
        "🔒 Dietician Dashboard"
    ]
else:
    nav_options = [
        "🏠 Home",
        "📅 Book Consultation",
        "🤖 AI Diet Assistant",
        "📋 Services",
        "📞 Contact"
    ]

page = st.sidebar.selectbox("Navigate", nav_options)

# ─── HOME PAGE ───
if page == "🏠 Home":
    col1, col2 = st.columns([1, 2.5])

    with col1:
        cropped_img = crop_to_square("images/sister.jpg")
        st.image(cropped_img, width=220)

    with col2:
        st.title("Dietmetalks 🥗")
        st.subheader("Anupama C Anil")
        st.write("**B.Sc & M.Sc in Nutrition and Dietetics**")
        st.write("📍 Currently Working in Bangalore")
        st.write("""
        Welcome to Dietmetalks! I help people achieve their health goals 
        through personalised, science-based nutrition plans. Whether you're 
        looking to lose weight, manage diabetes, or simply eat healthier — 
        I'm here to guide you every step of the way.
        """)
        if st.button("📅 Book a Consultation"):
            st.info("Use the sidebar to navigate to 'Book Consultation'")

    st.divider()
    st.subheader("Why choose Dietmetalks?")
    c1, c2, c3 = st.columns(3)
    c1.metric("Years of Experience", "3+")
    c2.metric("Happy Clients", "100+")
    c3.metric("Success Rate", "95%")

# ─── BOOKING PAGE ───
elif page == "📅 Book Consultation":
    st.title("Book Your Consultation")
    st.caption("Fill in your details and Anupama will get back to you")

    with st.form("booking_form"):
        name = st.text_input("Full Name")
        age = st.number_input("Age", min_value=1, max_value=100, step=1)
        phone = st.text_input("Phone Number")
        email = st.text_input("Email")
        date = st.date_input("Preferred Date")
        time = st.time_input("Preferred Time")
        concern = st.selectbox("Health Concern", [
            "Weight Loss", "Weight Gain", "Diabetes Management",
            "PCOS Diet", "Sports Nutrition", "General Wellness", "Other"
        ])

        submitted = st.form_submit_button("Submit Booking")

        if submitted:
            if name and phone:
                new_booking = pd.DataFrame([{
                    "Name": name, "Age": age, "Phone": phone, "Email": email,
                    "Date": str(date), "Time": str(time), "Concern": concern
                }])
                new_booking.to_csv(BOOKINGS_FILE, mode="a", header=False, index=False)
                st.success(f"Thank you {name}! Your consultation is booked for {date} at {time}.")
            else:
                st.error("Please fill in at least your Name and Phone Number")

# ─── AI DIET ASSISTANT ───
elif page == "🤖 AI Diet Assistant":
    st.title("AI Diet Assistant")
    st.caption("Get a sample diet suggestion instantly (book a full consultation for a personalised plan)")

    col1, col2, col3 = st.columns(3)
    age = col1.number_input("Age", min_value=1, max_value=100, value=25)
    weight = col2.number_input("Weight (kg)", min_value=1, max_value=300, value=60)
    height = col3.number_input("Height (cm)", min_value=50, max_value=250, value=165)

    goal = st.selectbox("Your Goal", [
        "Weight Loss", "Weight Gain", "Muscle Building",
        "Diabetes Management", "General Healthy Eating"
    ])

    diet_type = st.selectbox("Diet Preference", ["Vegetarian", "Non-Vegetarian", "Vegan", "Eggetarian"])

    if st.button("Get Sample Diet Plan"):
        with st.spinner("Generating your personalised suggestion..."):
            prompt = f"""You are a professional nutritionist. Create a SAMPLE one-day diet plan for:
Age: {age}, Weight: {weight}kg, Height: {height}cm
Goal: {goal}
Diet preference: {diet_type}

Format with Breakfast, Mid-morning snack, Lunch, Evening snack, Dinner.
Keep it realistic and Indian-friendly.
At the end, add a note recommending they book a full consultation with Anupama for a personalised plan."""

            response = llm.invoke(prompt)
            st.subheader("Your Sample Diet Plan")
            st.markdown(response.content)
            st.info("💡 This is a general sample. Book a consultation for a plan tailored exactly to you!")

# ─── SERVICES PAGE ───
elif page == "📋 Services":
    st.title("Our Services")

    services = [
        ("⚖️ Weight Loss Program", "Customised calorie-controlled diet plans with regular tracking"),
        ("💪 Weight Gain Program", "Healthy weight gain through balanced nutrition"),
        ("🩺 Diabetes Diet Management", "Blood-sugar-friendly meal plans"),
        ("🌸 PCOS/PCOD Diet Plans", "Hormone-balancing nutrition guidance"),
        ("🏃 Sports Nutrition", "Performance-focused diet plans for athletes"),
        ("👨‍👩‍👧 Family Diet Planning", "Healthy meal plans for the whole family"),
    ]

    for title, desc in services:
        with st.container():
            st.subheader(title)
            st.write(desc)
            st.divider()

# ─── CONTACT PAGE ───
elif page == "📞 Contact":
    st.title("Get In Touch")

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Contact Details")
        st.write("📱 **Phone:** +91 7306104030")
        st.write("📧 **Email:** dietmetalks@gmail.com")
        st.write("📍 **Location:** Bangalore, India")

    with col2:
        st.subheader("Reach Out")
        st.write("💬 **WhatsApp:** +91 7306104030")
        st.markdown("📸 **Instagram:** @dietmetalks")

    st.divider()
    st.caption("Dietmetalks © 2026 | Built with care")

# ─── DIETICIAN DASHBOARD (HIDDEN PAGE) ───
elif page == "🔒 Dietician Dashboard":
    st.title("Dietician Dashboard")
    st.success("Welcome back, Anupama! 👩‍⚕️")

    bookings = pd.read_csv(BOOKINGS_FILE)

    if len(bookings) == 0:
        st.info("No bookings yet.")
    else:
        st.subheader(f"Total Bookings: {len(bookings)}")
        st.dataframe(bookings, use_container_width=True)

        st.divider()
        st.subheader("Booking Details")
        for idx, row in bookings.iterrows():
            with st.expander(f"{row['Name']} — {row['Date']} at {row['Time']}"):
                st.write(f"**Age:** {row['Age']}")
                st.write(f"**Phone:** {row['Phone']}")
                st.write(f"**Email:** {row['Email']}")
                st.write(f"**Concern:** {row['Concern']}")
                st.markdown(f"[📱 Call/WhatsApp](https://wa.me/91{row['Phone']})")

        st.divider()
        csv = bookings.to_csv(index=False)
        st.download_button("📥 Download All Bookings (Excel/CSV)", csv, "bookings.csv", "text/csv")