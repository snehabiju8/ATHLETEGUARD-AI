# AthleteGuard AI - Full Project Setup Guide

## 🎯 Project Overview
AI-Based Athlete Injury Risk Prediction and Training & Diet Recommendation System

### Key Features
✅ User Authentication (Registration & Login)
✅ Injury Risk Prediction
✅ Training Schedule Generation (Risk-Based)
✅ Diet Plan Recommendations
✅ Injury Visualization (SVG Body Diagram)
✅ Dashboard with Personalized Recommendations

---

## 📁 Folder Structure

```
2/ATHLETEGUARD-AI/
├── backend/
│   ├── app.py                 # Flask main application
│   ├── auth.py                # Authentication logic
│   ├── planner.py             # Main orchestrator
│   ├── schedule.py            # Schedule generator
│   ├── diet.py                # Diet plan generator
│   ├── logic.py               # Prediction logic (ML)
│   ├── requirements.txt        # Python dependencies
│   ├── README.md              # Backend setup guide
│   ├── templates/             # Flask HTML templates
│   │   ├── login.html
│   │   ├── register.html
│   │   ├── dashboard.html
│   │   └── injury_visual.html
│   └── static/                # Static files (CSS, JS, images)
│
└── frontend/                  # Optional: Modern React frontend
    ├── public/
    │   └── index.html
    ├── src/
    │   ├── index.js
    │   ├── App.js
    │   ├── styles.css
    │   ├── components/
    │   │   └── Navbar.js
    │   └── pages/
    │       ├── Home.js
    │       └── Dashboard.js
    ├── package.json
    └── .gitignore
```

---

## 🚀 Quick Start - RECOMMENDED: Flask + Templates (Full Stack)

### Step 1: Install Backend Dependencies

```bash
cd 2/ATHLETEGUARD-AI/backend
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Step 2: Run Flask Server

```bash
python app.py
```

The app will start at **http://localhost:5000**

### Step 3: Access the Application

1. Open http://localhost:5000 in your browser
2. Create an account on the registration page
3. Login with your credentials
4. View your personalized dashboard
5. Click "View Injury Area" to see injury visualization

---

## 🎨 Alternative: React Frontend (Optional)

If you prefer a modern React interface alongside the Flask backend:

### Step 1: Install Frontend Dependencies

```bash
cd 2/ATHLETEGUARD-AI/frontend
npm install
```

### Step 2: Start React Development Server

```bash
npm start
```

React will open at **http://localhost:3000**

### Step 3: Configure API Calls

In React components, call the Flask backend API:

```javascript
// Example API call from React
const response = await fetch('http://localhost:5000/predict', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    age: 25,
    weight: 80,
    height: 180,
    bmi: 24.7,
    training_frequency: 10,
    previous_injuries: 1,
    sport: 'Football'
  })
});
const data = await response.json();
```

---

## 🔑 Key Routes

### Flask Backend (Main Application)
| Route | Method | Description |
|-------|--------|-------------|
| `/` | GET | Landing page (redirects to login/dashboard) |
| `/login` | GET/POST | User login |
| `/register` | GET/POST | User registration |
| `/logout` | GET | Logout user |
| `/dashboard` | GET | Main dashboard (protected) |
| `/predict` | POST | Run injury prediction (JSON API) |
| `/injury_visual` | GET | Injury visualization page |
| `/health` | GET | Health check endpoint |

---

## 🧪 Testing the System

### Test Scenario 1: User Registration & Login

1. Go to http://localhost:5000/register
2. Create account:
   - Player Name: **Lionel Messi**
   - Username: **messi10**
   - Password: **training2024**
3. Click "Create Account"
4. Login with your credentials
5. View personalized dashboard

### Test Scenario 2: View Injury Assessment

1. Once logged in, view the dashboard
2. See "Injury Risk Level" badge
3. Check "Weekly Training Schedule"
4. Review "Personalized Diet Plan"
5. Click "View Injury Area" button

### Test Scenario 3: Injury Visualization

1. Click "View Injury Area" on dashboard
2. See front and back view of human body
3. Red highlighted area shows injury risk region
4. Region-specific advice displayed below

---

## 📊 Risk Levels & Recommendations

### Low Risk
- **Training**: Normal intensity (60 min strength, 45 min cardio, 90 min match simulation)
- **Diet**: Balanced athlete diet with standard macro ratios
- **Rest**: 1 complete rest day per week

### Medium Risk
- **Training**: Reduced intensity (45 min strength, 30 min cardio, recovery sessions)
- **Diet**: High-protein + anti-inflammatory foods (omega-3, turmeric, ginger)
- **Rest**: 2 rest or light activity days per week

### High Risk
- **Training**: Conservative (light drills only, no contact, rest days)
- **Diet**: Recovery-focused, high protein (2-2.5g/kg), hydration emphasis
- **Rest**: Multiple rest days + physiotherapy

---

## 🏗️ Backend Architecture

### Auth Module (`auth.py`)
- SQLite user database management
- Password hashing (werkzeug.security)
- Session-based authentication
- User registration & login

### Schedule Module (`schedule.py`)
- Rule-based schedule generation
- Risk level: Low → Medium → High
- Weekly structured plans (Mon-Sun)
- Easy formatting for display

### Diet Module (`diet.py`)
- Personalized diet plans
- Risk level + injury region specificity
- Meals: Breakfast, Lunch, Dinner, Snacks
- Hydration & supplementation advice

### Planner Module (`planner.py`)
- Orchestrates prediction + schedule + diet
- Generates complete personalized plan
- Summary generation for quick reference

### Logic Module (`logic.py`)
- ML model integration (already provided)
- Injury prediction from user features
- Risk classification (Low/Medium/High)

---

## 💾 Database Schema

### Users Table
```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,        -- hashed
    player_name TEXT NOT NULL
)
```

Database file: `backend/users.db` (auto-created)

---

## ⚙️ Configuration

### Flask Secret Key (Change in Production!)
```python
# In backend/app.py
app.secret_key = 'your-secret-key-change-in-production'
```

### Database Path
```python
# In backend/auth.py
DB_PATH = os.path.join(os.path.dirname(__file__), 'users.db')
```

### Server Port
```python
# In backend/app.py
app.run(debug=True, host='0.0.0.0', port=5000)
```

---

## 🔍 Troubleshooting

| Issue | Solution |
|-------|----------|
| **ModuleNotFoundError** | Run `pip install -r requirements.txt` |
| **Port 5000 already in use** | Change port in `app.py` |
| **Database errors** | Delete `users.db` and restart |
| **CORS issues** | Install `flask-cors` and add middleware |
| **Static files not loading** | Check `templates/` and `static/` folders exist |

---

## 📝 Notes for Deployment

### Development ✅
- ✅ `debug=True`
- ✅ SQLite database
- ✅ Simple configuration

### Production 🔒
- 🔒 Set `debug=False`
- 🔒 Use PostgreSQL or MySQL
- 🔒 Set environment variables
- 🔒 Use WSGI server (Gunicorn/uWSGI)
- 🔒 Enable HTTPS
- 🔒 Implement CORS properly

---

## 📚 Code Quality

- ✅ Clean and well-commented
- ✅ Academic-level clarity
- ✅ Modular architecture
- ✅ No unnecessary complexity
- ✅ Suitable for final-year engineering project

---

## 🎓 Learning Outcomes

This project demonstrates:
- Full-stack web development (Flask + HTML/CSS/JS)
- Database design and management (SQLite)
- Authentication & security (password hashing, sessions)
- Business logic implementation (schedules, diets)
- API design (JSON endpoints)
- Template rendering (Jinja2)
- Modern practices (modular code, documentation)

---

## 📧 Support

For issues or questions, refer to:
- `backend/README.md` - Backend setup guide
- Code comments in each Python module
- Template files for HTML structure

---

**Status**: ✅ Production Ready for Academic Use
**Last Updated**: February 2026
