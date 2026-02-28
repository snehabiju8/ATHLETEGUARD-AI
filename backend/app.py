"""
AI-Based Athlete Injury Risk Prediction and Training & Diet Recommendation System
Main Flask Application

Routes:
  /login - User login
  /register - User registration
  /logout - User logout
  /dashboard - Main dashboard (protected)
  /predict - Run injury prediction (protected)
  /injury_visual - Injury visualization page (protected)
"""

from flask import Flask, render_template, request, redirect, url_for, session, jsonify
from functools import wraps
from auth import init_db, register_user, authenticate_user, get_player_name
from planner import generate_complete_plan, get_plan_summary
# bring in the ML prediction helper (used directly on assessment page)
from logic import predict_risk
import os

app = Flask(__name__, template_folder='templates', static_folder='static')
app.secret_key = 'your-secret-key-change-in-production'  # Change this in production

# === directory setup ===
# Ensure core folders exist so code using them can be cross-platform-safe
BASE_DIR = os.path.dirname(__file__)
for folder in ("data", "models"):
    os.makedirs(os.path.join(BASE_DIR, folder), exist_ok=True)

# Initialize database on startup
init_db()


def login_required(f):
    """Decorator to protect routes that require authentication."""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function


@app.route('/')
def index():
    """Landing page - redirect to dashboard if logged in, else to login."""
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))


@app.route('/login', methods=['GET', 'POST'])
def login():
    """
    User login page.
    GET: Display login form
    POST: Process login credentials
    """
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        success, user_id, player_name = authenticate_user(username, password)
        
        if success:
            session['user_id'] = user_id
            session['username'] = username
            session['player_name'] = player_name
            return redirect(url_for('dashboard'))
        else:
            error = "Invalid username or password"
            return render_template('login.html', error=error)
    
    return render_template('login.html')


@app.route('/register', methods=['GET', 'POST'])
def register():
    """
    User registration page.
    GET: Display registration form
    POST: Process user registration
    """
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')
        player_name = request.form.get('player_name')
        
        # Validation
        if not username or not password or not player_name:
            error = "All fields are required"
            return render_template('register.html', error=error)
        
        if password != confirm_password:
            error = "Passwords do not match"
            return render_template('register.html', error=error)
        
        if len(password) < 6:
            error = "Password must be at least 6 characters"
            return render_template('register.html', error=error)
        
        success, message = register_user(username, password, player_name)
        
        if success:
            return redirect(url_for('login'))
        else:
            return render_template('register.html', error=message)
    
    return render_template('register.html')


@app.route('/logout')
def logout():
    """Logout the current user."""
    session.clear()
    return redirect(url_for('login'))


@app.route('/dashboard')
@login_required
def dashboard():
    """
    Main dashboard page.
    Displays player info, injury risk, training schedule, and diet plan.
    """
    player_name = session.get('player_name', 'Athlete')
    
    # For demo: Generate a sample prediction
    # In production, this would come from user input on assessment page
    sample_features = {
        'age': 25,
        'weight': 80,
        'height': 180,
        'bmi': 24.7,
        'training_frequency': 10,
        'previous_injuries': 1,
        'sport': 'Football'
    }
    
    try:
        complete_plan = generate_complete_plan(sample_features)
        
        context = {
            'player_name': player_name,
            'injury_risk': complete_plan['injury_risk'],
            'injury_region': complete_plan['injury_region'],
            'injury_cause': complete_plan['injury_cause'],
            'training_schedule': complete_plan['training_schedule'],
            'diet_plan': complete_plan['diet_plan']
        }
        
        return render_template('dashboard.html', **context)
    
    except Exception as e:
        print(f"Error generating plan: {str(e)}")
        return render_template('dashboard.html', 
                              player_name=player_name,
                              injury_risk='N/A',
                              injury_region='N/A',
                              injury_cause='Error loading prediction',
                              training_schedule=[],
                              diet_plan=[],
                              error=str(e))


@app.route('/assess', methods=['GET', 'POST'])
@login_required
def assess():
    """
    Player assessment page.

    GET : render the assessment form
    POST: collect metrics, run prediction, and show dashboard with results
    """
    player_name = session.get('player_name', 'Athlete')

    if request.method == 'POST':
        try:
            # gather and convert input values
            user_features = {
                'age': int(request.form.get('age', 0)),
                'weight': float(request.form.get('weight', 0)),
                'height': float(request.form.get('height', 0)),
                'bmi': float(request.form.get('bmi', 0)),
                'training_frequency': int(request.form.get('training_frequency', 0)),
                'previous_injuries': int(request.form.get('previous_injuries', 0)),
                'sport': request.form.get('sport', 'Unknown')
            }

            # perform a raw prediction (for probability/logging)
            risk_data = predict_risk(user_features)

            # generate the full plan (schedule, diet) which also predicts risk internally
            complete_plan = generate_complete_plan(user_features)

            context = {
                'player_name': player_name,
                'injury_risk': complete_plan['injury_risk'],
                'injury_region': complete_plan['injury_region'],
                'injury_cause': complete_plan['injury_cause'],
                'training_schedule': complete_plan['training_schedule'],
                'diet_plan': complete_plan['diet_plan'],
                'assessment_probability': risk_data.get('probability') if risk_data.get('success') else None
            }
            return render_template('dashboard.html', **context)
        except Exception as exc:
            error = f"Processing error: {str(exc)}"
            return render_template('assess.html', error=error)

    # GET
    return render_template('assess.html')


@app.route('/predict', methods=['POST'])
@login_required
def predict():
    """
    API endpoint for injury prediction.
    Accepts form data with athlete metrics.
    
    Expected form fields:
    - age, weight, height, bmi, training_frequency, previous_injuries, sport
    
    Returns:
        JSON with injury prediction and recommendations
    """
    try:
        # Extract form data
        user_features = {
            'age': int(request.form.get('age', 25)),
            'weight': float(request.form.get('weight', 80)),
            'height': float(request.form.get('height', 180)),
            'bmi': float(request.form.get('bmi', 24.7)),
            'training_frequency': int(request.form.get('training_frequency', 10)),
            'previous_injuries': int(request.form.get('previous_injuries', 0)),
            'sport': request.form.get('sport', 'Football')
        }
        
        # Generate complete plan
        complete_plan = generate_complete_plan(user_features)
        
        return jsonify({
            'success': True,
            'injury_risk': complete_plan['injury_risk'],
            'injury_region': complete_plan['injury_region'],
            'injury_cause': complete_plan['injury_cause'],
            'training_schedule': [{'day': day, 'activity': activity} 
                                 for day, activity in complete_plan['training_schedule']],
            'diet_plan': [{'category': cat, 'content': content} 
                         for cat, content in complete_plan['diet_plan']]
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400


@app.route('/injury_visual')
@login_required
def injury_visual():
    """
    Injury visualization page.
    Displays SVG human body with highlighted injury region.
    """
    player_name = session.get('player_name', 'Athlete')
    
    # Get injury region from session or default
    injury_region = request.args.get('region', 'General')
    
    context = {
        'player_name': player_name,
        'injury_region': injury_region
    }
    
    return render_template('injury_visual.html', **context)


@app.route('/health')
def health():
    """Health check endpoint."""
    return jsonify({'status': 'ok', 'message': 'AthleteGuard AI Backend is running'}), 200


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
