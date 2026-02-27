# AthleteGuard AI - Backend Setup & Run Instructions

## Project Overview
AI-Based Athlete Injury Risk Prediction and Training & Diet Recommendation System

## Directory Structure
```
backend/
├── app.py              # Main Flask application with routes
├── auth.py             # Authentication (login, register, password hashing)
├── planner.py          # Main orchestrator for prediction + schedule + diet
├── schedule.py         # Training schedule generator (risk-based)
├── diet.py             # Diet plan generator (risk & region-based)
├── logic.py            # Injury prediction logic (ML model)
├── requirements.txt    # Python dependencies
├── templates/          # Flask HTML templates
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   └── injury_visual.html
└── static/             # CSS, JS, images (if needed)
```

## Prerequisites
- Python 3.8+
- pip (Python package manager)

## Installation

### 1. Create a Virtual Environment
```bash
cd backend
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

## Running the Application

### Start the Flask Development Server
```bash
python app.py
```

The application will run at `http://localhost:5000`

### Access the App
1. Open your browser and go to `http://localhost:5000`
2. You'll be redirected to the login page
3. Create an account or login with existing credentials

## Features

### 1. **Authentication**
- User registration with username, password, and player name
- Password hashing using werkzeug.security
- Session-based login/logout
- Protected dashboard routes

### 2. **Dashboard**
- Player information display
- Injury risk level (Low, Medium, High)
- Probable injury region
- Weekly training schedule
- Personalized diet plan
- Button to view injury visualization

### 3. **Injury Visualization**
- SVG human body diagram (front + back view)
- Highlights predicted injury region in red
- Region-specific recommendations
- Academic and simple (no heavy animations)

### 4. **Training Schedule**
- Generated based on injury risk level
- **Low Risk**: Normal training (60 min strength, 45 min cardio, etc.)
- **Medium Risk**: Reduced intensity (45 min strength, 30 min cardio, recovery sessions)
- **High Risk**: Conservative (light drills, rest days, physiotherapy)

### 5. **Diet Planning**
- Customized based on risk level and injury region
- **Low Risk**: Balanced athlete diet
- **Medium Risk**: High-protein + anti-inflammatory
- **High Risk**: Recovery-focused with hydration emphasis
- Includes: Breakfast, Lunch, Dinner, Snacks, Hydration advice

## API Routes

### Public Routes
- `GET /` - Landing page (redirects to login or dashboard)
- `GET /login` - Login page
- `POST /login` - Process login
- `GET /register` - Registration page
- `POST /register` - Process registration
- `GET /health` - Health check endpoint

### Protected Routes (Require Login)
- `GET /dashboard` - Main dashboard with risk assessment
- `GET /logout` - Logout user
- `POST /predict` - Generate injury prediction (JSON API)
- `GET /injury_visual` - View injury visualization

## Database

SQLite database (`users.db`) is automatically created on first run.

**Users Table Schema:**
```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    player_name TEXT NOT NULL
)
```

## Code Architecture

### auth.py
- `init_db()` - Initialize database
- `register_user(username, password, player_name)` - Create new user
- `authenticate_user(username, password)` - Verify credentials
- `get_player_name(user_id)` - Retrieve player information

### schedule.py
- `generate_schedule(risk_level)` - Create weekly training plan
- `format_schedule_for_display(schedule_dict)` - Format for HTML

### diet.py
- `generate_diet_plan(risk_level, injury_region)` - Create custom diet
- `get_region_specific_advice(injury_region)` - Region-specific tips
- `format_diet_for_display(diet_dict)` - Format for HTML

### planner.py
- `generate_complete_plan(user_features)` - Main orchestrator
- `get_plan_summary(complete_plan)` - Summary generation

### logic.py
- `predict_injury_risk(user_features)` - ML-based prediction

## Testing

### Create a Test User
1. Open http://localhost:5000/register
2. Fill in details:
   - Player Name: John Doe
   - Username: johndoe
   - Password: password123
3. Click "Create Account"

### Login
1. Go to http://localhost:5000/login
2. Enter credentials from test user
3. View dashboard

### View Injury Visualization
- Click "View Injury Area" button on dashboard

## Environment Variables (Optional)

Create a `.env` file in the backend directory:
```
FLASK_ENV=development
SECRET_KEY=your-secret-key
DATABASE_PATH=./users.db
```

## Troubleshooting

### Module Not Found Errors
Ensure all dependencies are installed:
```bash
pip install -r requirements.txt
```

### Port Already in Use
If port 5000 is busy, modify `app.py`:
```python
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)  # Change 5000 to 5001
```

### Database Issues
Delete `users.db` and restart the application to reinitialize.

## Production Deployment

Before deploying:
1. Change `SECRET_KEY` in `app.py`
2. Set `debug=False` in `app.run()`
3. Use a production WSGI server (Gunicorn, uWSGI)
4. Use environment variables for sensitive data
5. Set up HTTPS

## Code Style & Standards
- Clean and well-commented
- Academic-level clarity
- Modular structure
- No unnecessary complexity
- Suitable for final-year engineering project

## Author
Created for AI-Based Athlete Injury Risk Prediction System

## License
Project-based learning
