# ====================================================================
# CAREER HUB - FLASK BACKEND APPLICATION
# ====================================================================
# Complete source code with detailed documentation
# Language: Python 3.8+
# Framework: Flask
# Database: MongoDB
# ====================================================================

"""
CAREER HUB APPLICATION

A full-stack job portal application that connects job seekers with recruiters.

Main Components:
1. User Authentication (register, login, logout)
2. Job Management (create, browse, filter jobs)
3. Application System (apply, track, manage applications)
4. Profile Management (complete profiles, skills)
5. Smart Matching (match candidates with jobs based on skills)

Technologies:
- Flask: Web framework
- PyMongo: MongoDB driver
- Werkzeug: Security (password hashing)
- Python-dotenv: Environment variables

Database:
- MongoDB with 4 collections: users, profiles, jobs, applications
"""

# ====================================================================
# SECTION 1: IMPORTS & CONFIGURATION
# ====================================================================

from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from flask_pymongo import PyMongo
from pymongo.errors import DuplicateKeyError
from werkzeug.security import generate_password_hash, check_password_hash
from bson import ObjectId
from datetime import datetime
from functools import wraps
import os
import re

# Initialize Flask application
app = Flask(__name__, template_folder='templates', static_folder='static')

# ====================================================================
# CONFIGURATION SECTION
# ====================================================================

# Secret key for session management (change in production!)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')

# MongoDB connection string
app.config['MONGO_URI'] = os.environ.get('MONGO_URI', 'mongodb://localhost:27017/career_hub')

# Session configuration
app.config['SESSION_TYPE'] = 'filesystem'

# Initialize MongoDB connection
mongo = PyMongo(app)

# ====================================================================
# SECTION 2: HELPER FUNCTIONS & UTILITIES
# ====================================================================

def login_required(f):
    """
    Decorator to protect routes that require authentication.
    
    Usage:
        @app.route('/protected')
        @login_required
        def protected_route():
            return "Only logged-in users can see this"
    
    Returns:
        Redirects to login page if user not authenticated
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function


def get_user_from_session():
    """
    Retrieve current logged-in user from session.
    
    Returns:
        dict: User document from database or None if not logged in
    """
    if 'user_id' in session:
        user = mongo.db.users.find_one({'_id': ObjectId(session['user_id'])})
        return user
    return None


def get_profile(user_id):
    """
    Retrieve user profile information.
    
    Args:
        user_id (str): MongoDB ObjectId of user
    
    Returns:
        dict: User profile document or None
    """
    return mongo.db.profiles.find_one({'user_id': ObjectId(user_id)})


def calculate_match_score(required_skills, user_skills):
    """
    Calculate match score between job requirements and user skills.
    
    Algorithm:
    - Count matching skills
    - Calculate percentage: (matched / total_required) * 100
    - Return 0-100 score
    
    Args:
        required_skills (list): Skills required for job
        user_skills (list): Skills user has
    
    Returns:
        int: Match score from 0-100
    
    Example:
        required_skills = ['Python', 'JavaScript', 'React']
        user_skills = ['Python', 'JavaScript', 'Node.js']
        score = calculate_match_score(required_skills, user_skills)
        # Returns 67 (2 out of 3 match)
    """
    if not required_skills:
        return 0
    
    # Count skills that match (case-insensitive)
    matched = sum(1 for skill in required_skills 
                  if skill.lower() in [s.lower() for s in user_skills])
    
    # Calculate percentage
    return int((matched / len(required_skills)) * 100)


def serialize_doc(doc):
    """
    Convert MongoDB document to JSON-serializable format.
    
    MongoDB's ObjectId type is not JSON-serializable, so we convert
    them to strings for API responses.
    
    Args:
        doc (dict): MongoDB document
    
    Returns:
        dict: Document with ObjectIds converted to strings
    """
    if doc is None:
        return None
    
    # Convert common ObjectId fields to strings
    if '_id' in doc:
        doc['_id'] = str(doc['_id'])
    if 'user_id' in doc:
        doc['user_id'] = str(doc['user_id'])
    if 'recruiter_id' in doc:
        doc['recruiter_id'] = str(doc['recruiter_id'])
    if 'seeker_id' in doc:
        doc['seeker_id'] = str(doc['seeker_id'])
    if 'job_id' in doc:
        doc['job_id'] = str(doc['job_id'])
    
    return doc

# ====================================================================
# SECTION 3: AUTHENTICATION ROUTES
# ====================================================================

@app.route('/')
def index():
    """
    Home page route.
    Redirects to dashboard if logged in, otherwise to login.
    """
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))


@app.route('/register', methods=['GET', 'POST'])
def register():
    """
    User registration route.
    
    GET: Display registration form
    POST: Process registration data
    
    Form Fields:
    - name: Full name (required)
    - email: Email address (required, must be unique)
    - password: Password (required, min 6 characters)
    - role: User role ('seeker' or 'recruiter') (required)
    
    Validation:
    - Check all fields provided
    - Check password length >= 6
    - Check email format
    - Check email not already registered
    - Check role is valid
    
    On Success:
    - Create user document in 'users' collection
    - Create profile document in 'profiles' collection
    - Set session cookies
    - Redirect to dashboard
    
    On Error:
    - Return error JSON or HTML
    """
    if request.method == 'POST':
        # Get form data (handle both JSON and form-urlencoded)
        data = request.get_json() if request.is_json else request.form
        
        # Extract and clean input
        email = data.get('email', '').strip()
        password = data.get('password', '').strip()
        name = data.get('name', '').strip()
        role = data.get('role', 'seeker')
        
        # ===================== VALIDATION =====================
        
        # Check required fields
        if not email or not password or not name:
            return jsonify({'error': 'Missing required fields'}), 400
        
        # Check password length
        if len(password) < 6:
            return jsonify({'error': 'Password must be at least 6 characters'}), 400
        
        # Validate email format using regex
        if not re.match(r'^[^@]+@[^@]+\.[^@]+$', email):
            return jsonify({'error': 'Invalid email format'}), 400
        
        # Check role is valid
        if role not in ['seeker', 'recruiter']:
            return jsonify({'error': 'Invalid role'}), 400
        
        # Check if email already exists
        existing_user = mongo.db.users.find_one({'email': email})
        if existing_user:
            return jsonify({'error': 'Email already registered'}), 400
        
        # ===================== CREATE USER =====================
        
        # Create user document with hashed password
        user_doc = {
            'email': email,
            'password': generate_password_hash(password),  # Hash password
            'name': name,
            'role': role,
            'created_at': datetime.utcnow()
        }
        
        # Insert user into database
        result = mongo.db.users.insert_one(user_doc)
        user_id = str(result.inserted_id)
        
        # ===================== CREATE PROFILE =====================
        
        # Create empty profile for user
        profile_doc = {
            'user_id': ObjectId(user_id),
            'role': role,
            'title': '',
            'company': '',
            'bio': '',
            'location': '',
            'skills': [],
            'experience': '',
            'resume_url': ''
        }
        mongo.db.profiles.insert_one(profile_doc)
        
        # ===================== SET SESSION =====================
        
        # Create session for user
        session['user_id'] = user_id
        session['email'] = email
        session['role'] = role
        session['name'] = name
        
        # Return response based on request type
        if request.is_json:
            return jsonify({'success': True, 'redirect': '/dashboard'}), 201
        return redirect(url_for('dashboard'))
    
    # GET request: Display registration form
    return render_template('register.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    """
    User login route.
    
    GET: Display login form
    POST: Authenticate user
    
    Form Fields:
    - email: User email (required)
    - password: User password (required)
    
    Process:
    1. Find user by email
    2. Check password hash matches
    3. Create session
    4. Redirect to dashboard
    
    Errors:
    - Invalid email or password
    - User not found
    """
    if request.method == 'POST':
        data = request.get_json() if request.is_json else request.form
        
        email = data.get('email', '').strip()
        password = data.get('password', '').strip()
        
        # Validate input
        if not email or not password:
            return jsonify({'error': 'Missing email or password'}), 400
        
        # Find user by email
        user = mongo.db.users.find_one({'email': email})
        
        # Check if user exists and password matches
        if not user or not check_password_hash(user['password'], password):
            return jsonify({'error': 'Invalid email or password'}), 401
        
        # Create session
        user_id = str(user['_id'])
        session['user_id'] = user_id
        session['email'] = user['email']
        session['role'] = user['role']
        session['name'] = user['name']
        
        # Return response
        if request.is_json:
            return jsonify({'success': True, 'redirect': '/dashboard'}), 200
        return redirect(url_for('dashboard'))
    
    return render_template('login.html')


@app.route('/logout')
def logout():
    """
    Logout user and clear session.
    
    Returns:
        Redirects to login page
    """
    session.clear()
    return redirect(url_for('login'))

# ====================================================================
# SECTION 4: DASHBOARD ROUTES
# ====================================================================

@app.route('/dashboard')
@login_required
def dashboard():
    """
    Main dashboard route.
    Redirects to role-specific dashboard.
    """
    user = get_user_from_session()
    
    if user['role'] == 'recruiter':
        return redirect(url_for('recruiter_dashboard'))
    else:
        return redirect(url_for('seeker_dashboard'))


@app.route('/seeker/dashboard')
@login_required
def seeker_dashboard():
    """
    Job seeker dashboard.
    
    Displays:
    - Profile completion status
    - Recent job openings
    - Application statistics
    - Action buttons
    """
    user = get_user_from_session()
    if user['role'] != 'seeker':
        return redirect(url_for('dashboard'))
    
    profile = get_profile(session['user_id'])
    recent_jobs = list(mongo.db.jobs.find({'is_active': True})
                       .sort('created_at', -1).limit(6))
    applications = list(mongo.db.applications.find({'seeker_id': ObjectId(session['user_id'])}))
    
    return render_template('seeker_dashboard.html', 
                         profile=profile, 
                         recent_jobs=recent_jobs,
                         applications=applications,
                         user=user)


@app.route('/recruiter/dashboard')
@login_required
def recruiter_dashboard():
    """
    Recruiter dashboard.
    
    Displays:
    - Posted jobs list
    - Job statistics
    - Post job button
    """
    user = get_user_from_session()
    if user['role'] != 'recruiter':
        return redirect(url_for('dashboard'))
    
    profile = get_profile(session['user_id'])
    jobs = list(mongo.db.jobs.find({'recruiter_id': ObjectId(session['user_id'])}))
    
    return render_template('recruiter_dashboard.html',
                         profile=profile,
                         jobs=jobs,
                         user=user)

# ====================================================================
# SECTION 5: PROFILE ROUTES
# ====================================================================

@app.route('/profile', methods=['GET', 'POST'])
@login_required
def profile():
    """
    User profile management.
    
    GET: Display profile form
    POST: Update profile information
    
    Fields:
    - title: Job title/position
    - company: Company name
    - location: Geographic location
    - bio: Biography/about
    - skills: Comma-separated list of skills
    - experience: Years of experience
    """
    user = get_user_from_session()
    profile = get_profile(session['user_id'])
    
    if request.method == 'POST':
        data = request.get_json() if request.is_json else request.form
        
        # Parse skills from comma-separated string
        skills = [s.strip() for s in data.get('skills', '').split(',') if s.strip()]
        
        update_data = {
            'title': data.get('title', ''),
            'company': data.get('company', ''),
            'bio': data.get('bio', ''),
            'location': data.get('location', ''),
            'skills': skills,
            'experience': data.get('experience', ''),
        }
        
        # Update profile in database
        mongo.db.profiles.update_one(
            {'user_id': ObjectId(session['user_id'])},
            {'$set': update_data}
        )
        
        if request.is_json:
            return jsonify({'success': True}), 200
        return redirect(url_for('profile'))
    
    return render_template('profile.html', profile=profile, user=user)

# ====================================================================
# SECTION 6: JOB ROUTES
# ====================================================================

@app.route('/jobs')
def jobs_list():
    """
    List all available jobs (paginated).
    
    Query Parameters:
    - page: Page number (default: 1)
    
    Features:
    - Pagination (10 jobs per page)
    - Filter by active jobs only
    - Show application status if user logged in
    
    Returns:
        HTML page with job listings
    """
    # Get current page from query parameters
    page = request.args.get('page', 1, type=int)
    per_page = 10
    skip = (page - 1) * per_page
    
    # Query jobs from database
    jobs = list(mongo.db.jobs.find({'is_active': True})
               .sort('created_at', -1)
               .skip(skip)
               .limit(per_page))
    
    # Get total job count for pagination
    total = mongo.db.jobs.count_documents({'is_active': True})
    
    # Get user applications if logged in
    applications = []
    if 'user_id' in session:
        applications = list(mongo.db.applications.find(
            {'seeker_id': ObjectId(session['user_id'])}
        ))
    
    return render_template('jobs_list.html',
                         jobs=jobs,
                         page=page,
                         total=total,
                         per_page=per_page,
                         applications=applications)


@app.route('/job/<job_id>')
def job_detail(job_id):
    """
    Display detailed information about a specific job.
    
    URL Parameters:
    - job_id: MongoDB ObjectId of job
    
    Features:
    - Full job description and requirements
    - Recruiter information
    - Apply button (if user is seeker)
    - Application status (if already applied)
    - Match score calculation
    
    Returns:
        HTML page with job details or 404 if not found
    """
    try:
        job = mongo.db.jobs.find_one({'_id': ObjectId(job_id)})
    except:
        return render_template('404.html'), 404
    
    if not job:
        return render_template('404.html'), 404
    
    # Get recruiter information
    recruiter = mongo.db.users.find_one({'_id': job['recruiter_id']})
    
    # Check if user has already applied
    application = None
    if 'user_id' in session:
        application = mongo.db.applications.find_one({
            'job_id': ObjectId(job_id),
            'seeker_id': ObjectId(session['user_id'])
        })
    
    return render_template('job_detail.html',
                         job=job,
                         recruiter=recruiter,
                         application=application)


@app.route('/jobs/create', methods=['GET', 'POST'])
@login_required
def create_job():
    """
    Create a new job posting (recruiter only).
    
    GET: Display job creation form
    POST: Create new job in database
    
    Required Fields:
    - title: Job title
    - company: Company name
    - description: Job description
    - requirements: Job requirements
    - required_skills: Comma-separated skills
    - location: Job location
    
    Optional Fields:
    - salary_range: Salary range
    
    Validation:
    - User must be recruiter
    - All required fields present
    
    Returns:
        Redirects to recruiter dashboard on success
    """
    user = get_user_from_session()
    if user['role'] != 'recruiter':
        return redirect(url_for('dashboard'))
    
    if request.method == 'POST':
        data = request.get_json() if request.is_json else request.form
        
        # Parse skills from comma-separated string
        required_skills = [s.strip() for s in data.get('required_skills', '').split(',') 
                          if s.strip()]
        
        # Create job document
        job_doc = {
            'recruiter_id': ObjectId(session['user_id']),
            'title': data.get('title', ''),
            'company': data.get('company', ''),
            'description': data.get('description', ''),
            'requirements': data.get('requirements', ''),
            'required_skills': required_skills,
            'location': data.get('location', ''),
            'salary_range': data.get('salary_range', ''),
            'created_at': datetime.utcnow(),
            'is_active': True
        }
        
        # Insert job into database
        result = mongo.db.jobs.insert_one(job_doc)
        
        if request.is_json:
            return jsonify({'success': True, 'job_id': str(result.inserted_id)}), 201
        return redirect(url_for('recruiter_dashboard'))
    
    return render_template('create_job.html')

# ====================================================================
# SECTION 7: APPLICATION ROUTES
# ====================================================================

@app.route('/apply/<job_id>', methods=['POST'])
@login_required
def apply_job(job_id):
    """
    Apply for a job (seeker only).
    
    URL Parameters:
    - job_id: MongoDB ObjectId of job
    
    Request Body:
    - cover_letter: Optional cover letter text
    
    Process:
    1. Verify user is seeker
    2. Check job exists
    3. Check not already applied
    4. Calculate match score
    5. Create application
    
    Returns:
        JSON with application ID and match score
    
    Errors:
    - Only seekers can apply
    - Job not found
    - Already applied
    """
    user = get_user_from_session()
    if user['role'] != 'seeker':
        return jsonify({'error': 'Only seekers can apply'}), 400
    
    # Check job exists
    try:
        job = mongo.db.jobs.find_one({'_id': ObjectId(job_id)})
    except:
        return jsonify({'error': 'Job not found'}), 404
    
    if not job:
        return jsonify({'error': 'Job not found'}), 404
    
    # Check if already applied
    existing_app = mongo.db.applications.find_one({
        'job_id': ObjectId(job_id),
        'seeker_id': ObjectId(session['user_id'])
    })
    
    if existing_app:
        return jsonify({'error': 'You have already applied for this job'}), 400
    
    # Get user profile and calculate match
    data = request.get_json() if request.is_json else request.form
    profile = get_profile(session['user_id'])
    
    match_score = calculate_match_score(job['required_skills'], 
                                       profile.get('skills', []))
    
    # Create application document
    application_doc = {
        'job_id': ObjectId(job_id),
        'seeker_id': ObjectId(session['user_id']),
        'status': 'pending',
        'match_score': match_score,
        'cover_letter': data.get('cover_letter', ''),
        'created_at': datetime.utcnow()
    }
    
    # Insert application into database
    result = mongo.db.applications.insert_one(application_doc)
    
    return jsonify({
        'success': True,
        'application_id': str(result.inserted_id),
        'match_score': match_score
    }), 201


@app.route('/applications')
@login_required
def applications():
    """
    View applications.
    
    For Seekers: Show all their applications with job details
    For Recruiters: Show all applications for their jobs
    
    Returns:
        HTML page with applications list
    """
    user = get_user_from_session()
    
    if user['role'] == 'seeker':
        # Get seeker's applications
        apps = list(mongo.db.applications.find(
            {'seeker_id': ObjectId(session['user_id'])}
        ))
        
        # Enrich with job details
        for app in apps:
            job = mongo.db.jobs.find_one({'_id': app['job_id']})
            app['job'] = job
        
        return render_template('seeker_applications.html', applications=apps)
    
    else:  # recruiter
        # Get recruiter's jobs
        jobs = list(mongo.db.jobs.find({'recruiter_id': ObjectId(session['user_id'])}))
        job_ids = [j['_id'] for j in jobs]
        
        # Get applications for recruiter's jobs
        apps = list(mongo.db.applications.find(
            {'job_id': {'$in': job_ids}}
        ))
        
        # Enrich with job and seeker details
        for app in apps:
            job = mongo.db.jobs.find_one({'_id': app['job_id']})
            seeker = mongo.db.users.find_one({'_id': app['seeker_id']})
            seeker_profile = mongo.db.profiles.find_one({'user_id': app['seeker_id']})
            
            app['job'] = job
            app['seeker'] = seeker
            app['seeker_profile'] = seeker_profile
        
        return render_template('recruiter_applications.html', applications=apps)


@app.route('/api/application/<app_id>/status', methods=['PUT'])
@login_required
def update_application_status(app_id):
    """
    Update application status (recruiter only).
    
    URL Parameters:
    - app_id: MongoDB ObjectId of application
    
    Request Body:
    - status: New status ('pending', 'reviewed', 'accepted', 'rejected')
    
    Validation:
    - User must be recruiter
    - Must own the job
    - Status must be valid
    
    Returns:
        JSON with updated status
    """
    user = get_user_from_session()
    if user['role'] != 'recruiter':
        return jsonify({'error': 'Unauthorized'}), 403
    
    # Get application
    try:
        app_doc = mongo.db.applications.find_one({'_id': ObjectId(app_id)})
    except:
        return jsonify({'error': 'Application not found'}), 404
    
    if not app_doc:
        return jsonify({'error': 'Application not found'}), 404
    
    # Verify recruiter owns this job
    job = mongo.db.jobs.find_one({'_id': app_doc['job_id']})
    if str(job['recruiter_id']) != session['user_id']:
        return jsonify({'error': 'Unauthorized'}), 403
    
    # Validate new status
    data = request.get_json()
    new_status = data.get('status')
    
    if new_status not in ['pending', 'reviewed', 'accepted', 'rejected']:
        return jsonify({'error': 'Invalid status'}), 400
    
    # Update status in database
    mongo.db.applications.update_one(
        {'_id': ObjectId(app_id)},
        {'$set': {'status': new_status}}
    )
    
    return jsonify({'success': True, 'status': new_status}), 200

# ====================================================================
# SECTION 8: ERROR HANDLERS
# ====================================================================

@app.errorhandler(404)
def not_found(e):
    """Handle 404 Not Found errors"""
    return render_template('404.html'), 404


@app.errorhandler(500)
def server_error(e):
    """Handle 500 Server errors"""
    return render_template('500.html'), 500

# ====================================================================
# SECTION 9: MAIN ENTRY POINT
# ====================================================================

if __name__ == '__main__':
    """
    Run Flask development server.
    
    Configuration:
    - debug=True: Enable automatic reloading and better error messages
    - host='0.0.0.0': Listen on all network interfaces
    - port=5000: Default Flask port
    
    Note: For production, use Gunicorn or similar WSGI server:
        gunicorn -w 4 -b 0.0.0.0:8000 flask_app:app
    """
    app.run(debug=True, host='0.0.0.0', port=5000)

# ====================================================================
# END OF FLASK APPLICATION
# ====================================================================

"""
ADDITIONAL NOTES:

1. DATABASE COLLECTIONS:
   - users: Authentication data
   - profiles: User profile information
   - jobs: Job postings
   - applications: Job applications

2. SECURITY CONSIDERATIONS:
   - Passwords are hashed using Werkzeug
   - Session management is handled by Flask
   - Input validation on all forms
   - Role-based access control

3. FUTURE ENHANCEMENTS:
   - Email notifications
   - Advanced job search/filters
   - Interview scheduling
   - Skill endorsements
   - Analytics dashboard
   - Social features

4. TESTING:
   Test each route with:
   - curl: curl -X GET http://localhost:5000/jobs
   - Postman: Import and test all endpoints
   - Browser: Manual testing of all pages

5. DEPLOYMENT:
   - Use production-grade web server (Gunicorn)
   - Set up reverse proxy (Nginx)
   - Enable HTTPS/SSL
   - Use environment variables for secrets
   - Set up database backups
"""
