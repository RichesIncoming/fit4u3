import streamlit as st
import random
import datetime

st.set_page_config(page_title="FitAI Pro", layout="wide")

# ---------------- THEME / STYLE ----------------
st.markdown("""
    <style>
    .main {background-color: #0f172a; color: white;}
    .stButton>button {
        background: linear-gradient(90deg,#6366f1,#22c55e);
        color: white;
        border-radius: 10px;
        height: 3em;
        width: 100%;
        font-size: 16px;
    }
    </style>
""", unsafe_allow_html=True)

# ---------------- AUTH (SIMULATED PROD READY STRUCTURE) ----------------
if "user" not in st.session_state:
    st.session_state.user = None

if st.session_state.user is None:
    st.title("🔥 FitAI Pro")
    st.subheader("Smart Fitness. Real Results.")

    col1, col2 = st.columns(2)

    with col1:
        username = st.text_input("Email")
        password = st.text_input("Password", type="password")
        if st.button("Login"):
            st.session_state.user = username
            st.success("Logged in successfully")
            st.rerun()

    with col2:
        st.info("💡 Production Note:\nIntegrate Firebase/Auth0 here for real users")

    st.stop()

# ---------------- SIDEBAR ----------------
st.sidebar.title("⚡ FitAI Pro")
st.sidebar.write(f"Logged in as: {st.session_state.user}")

if "subscribed" not in st.session_state:
    st.session_state.subscribed = False

if not st.session_state.subscribed:
    st.sidebar.warning("Upgrade to Pro to unlock full plans")
    if st.sidebar.button("Upgrade ($9.99/mo)"):
        st.session_state.subscribed = True
        st.sidebar.success("Pro Activated")

# ---------------- DASHBOARD ----------------
st.title("🏋️ Fitness Dashboard")

col1, col2, col3 = st.columns(3)

with col1:
    goal = st.selectbox("Goal", ["lose", "gain", "maintain"])
with col2:
    weight = st.number_input("Weight (kg)", 30.0, 200.0)
with col3:
    height = st.number_input("Height (cm)", 100.0, 250.0)

col4, col5, col6 = st.columns(3)

with col4:
    age = st.number_input("Age", 10, 100)
with col5:
    activity = st.selectbox("Activity", ["low", "moderate", "high"])
with col6:
    diet = st.selectbox("Diet", ["vegetarian", "non-vegetarian"])

# ---------------- CALCULATIONS ----------------
def calculate_calories():
    bmr = 10 * weight + 6.25 * height - 5 * age + 5
    multipliers = {"low": 1.2, "moderate": 1.55, "high": 1.9}
    calories = bmr * multipliers[activity]

    if goal == "lose":
        calories -= 500
    elif goal == "gain":
        calories += 500

    return int(calories)

# ---------------- WORKOUT ----------------
def generate_workout():
    return {
        "Mon": "Push: Bench 4x8, Shoulder Press 3x10, Dips",
        "Tue": "Pull: Deadlift 4x6, Rows 3x10, Curls",
        "Wed": "Legs: Squat 4x8, Lunges, Calves",
        "Thu": "HIIT + Core",
        "Fri": "Upper Hypertrophy",
        "Sat": "Lower + Abs",
        "Sun": "Rest"
    }

# ---------------- MEALS ----------------
def generate_meals(calories):
    base = ["Chicken & Rice", "Salmon Bowl", "Eggs & Toast", "Steak + Veg"] if diet == "non-vegetarian" else ["Tofu Bowl", "Lentils", "Oats", "Veg Wrap"]

    return {
        f"Day {i}": {
            "Breakfast": random.choice(base),
            "Lunch": random.choice(base),
            "Dinner": random.choice(base),
            "Calories": calories
        }
        for i in range(1, 15)
    }

# ---------------- HISTORY (SIMULATED DB) ----------------
if "history" not in st.session_state:
    st.session_state.history = []

# ---------------- MAIN ACTION ----------------
if st.button("🚀 Generate My Plan"):
    calories = calculate_calories()
    workout = generate_workout()
    meals = generate_meals(calories)

    st.session_state.history.append({
        "date": str(datetime.date.today()),
        "calories": calories
    })

    st.markdown("### 🔥 Calories Target")
    st.metric(label="Daily Calories", value=calories)

    colA, colB = st.columns(2)

    with colA:
        st.markdown("### 🏋️ Weekly Workout")
        for d, w in workout.items():
            st.write(f"**{d}:** {w}")

    with colB:
        st.markdown("### 🍽️ 14-Day Meal Plan")
        for d, m in meals.items():
            st.write(f"**{d}**")
            st.write(m)

# ---------------- ANALYTICS ----------------
st.markdown("---")
st.subheader("📈 Progress")

if st.session_state.history:
    st.line_chart([x["calories"] for x in st.session_state.history])

# ---------------- PRO ROADMAP ----------------
st.markdown("---")
st.subheader("🚀 Coming Next")
st.write("✔ Stripe payments integration")
st.write("✔ Real database (PostgreSQL)")
st.write("✔ AI-generated personalization")
st.write("✔ Mobile app version")
