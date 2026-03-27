# FitAI Pro - Advanced Fitness Platform

**Smart Fitness. Real Results.**

A production-ready Streamlit fitness planning application with authentication, subscription management, personalized workouts, and AI-driven meal planning.

## Quick Start

### Basic App
```bash
pip install -r requirements.txt
python -m streamlit run app.py
```

### Premium (FitAI Pro)
```bash
python -m streamlit run app_premium.py
```

The app will open at `http://localhost:8501`

## FitAI Pro Features

### 🔐 Authentication
- Email/password login system
- Session state management
- Production-ready integration points for Firebase/Auth0

### 💳 Subscription Management
- Freemium model with upgrade prompt
- Sidebar subscription status
- Pro tier unlocks full 14-day meal plans

### 🏋️ Smart Workout Planning
- 7-day detailed workout split
- Push/Pull/Legs periodization
- HIIT & recovery days
- Exercise-specific rep/set ranges

### 🍽️ AI-Powered Meal Plans
- 14-day randomized meal planning
- Diet-specific options (vegetarian/non-vegetarian)
- Calorie-aligned portions
- Multiple meal variations

### 📊 Analytics Dashboard
- Progress tracking
- Calorie history visualization
- Line charts for trends

### 🎨 Modern UI/UX
- Dark theme (Indigo & Green gradient)
- Responsive 2-column layouts
- Custom styled buttons
- Emoji indicators for quick scanning

## Core Calculations

**Mifflin-St Jeor Equation** for accurate BMR:
- Base calculation: `10*weight + 6.25*height - 5*age + 5`
- Activity multipliers: low (1.2), moderate (1.55), high (1.9)
- Goal adjustments: lose (-500cal), gain (+500cal), maintain (0)

## Production Roadmap

- ✅ Streamlit UI/UX
- ✅ Authentication system
- ✅ Session history
- 🔄 Stripe payments integration
- 🔄 PostgreSQL database
- 🔄 AI-generated personalization
- 🔄 Mobile app version
- 🔄 Email notifications

## File Structure

- `app.py` - Free tier fitness planner
- `app_premium.py` - FitAI Pro with auth & subscriptions
- `test_fitai_pro.py` - Comprehensive test suite
- `requirements.txt` - All dependencies

## Testing

Run the complete test suite:
```bash
python test_fitai_pro.py
```

Tests cover:
- Calorie calculations
- Workout generation
- Meal planning
- Session management
- Analytics
