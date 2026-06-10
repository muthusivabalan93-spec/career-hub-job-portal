from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from flask_pymongo import PyMongo
from pymongo.errors import DuplicateKeyError
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
from bson import ObjectId
from datetime import datetime
from functools import wraps
import os
import re

app = Flask(__name__, template_folder='templates', static_folder='static')

# Configuration
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')
app.config['MONGO_URI'] = os.environ.get('MONGO_URI', 'mongodb://localhost:27017/career_hub')
app.config['SESSION_TYPE'] = 'filesystem'
app.config['UPLOAD_FOLDER'] = os.path.join(app.root_path, 'static', 'resumes')
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

mongo = PyMongo(app)

# ===== HELPER FUNCTIONS =====

def login_required(f):
    """Decorator to check if user is logged in"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

def get_user_from_session():
    """Get current user from session"""
    if 'user_id' in session:
        user = mongo.db.users.find_one({'_id': ObjectId(session['user_id'])})
        return user
    return None

def get_profile(user_id):
    """Get user profile"""
    return mongo.db.profiles.find_one({'user_id': user_id})

def calculate_match_score(required_skills, user_skills):
    """Calculate match score between job requirements and user skills"""
    if not required_skills:
        return 0
    
    matched = sum(1 for skill in required_skills if skill.lower() in [s.lower() for s in user_skills])
    return int((matched / len(required_skills)) * 100)

def serialize_doc(doc):
    """Convert MongoDB document to JSON serializable format"""
    if doc is None:
        return None
    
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

# ===== AUTHENTICATION ROUTES =====

@app.route('/')
def index():
    """Home page"""
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/register', methods=['GET', 'POST'])
def register():
    """User registration"""
    if request.method == 'POST':
        data = request.get_json() if request.is_json else request.form
        
        email = data.get('email', '').strip()
        password = data.get('password', '').strip()
        name = data.get('name', '').strip()
        role = data.get('role', 'seeker')  # 'seeker' or 'recruiter'
        
        # Validation
        if not email or not password or not name:
            return jsonify({'error': 'Missing required fields'}), 400
        
        if len(password) < 6:
            return jsonify({'error': 'Password must be at least 6 characters'}), 400
        
        if not re.match(r'^[^@]+@[^@]+\.[^@]+$', email):
            return jsonify({'error': 'Invalid email format'}), 400
        
        if role not in ['seeker', 'recruiter']:
            return jsonify({'error': 'Invalid role'}), 400
        
        # Check if email exists
        existing_user = mongo.db.users.find_one({'email': email})
        if existing_user:
            return jsonify({'error': 'Email already registered'}), 400
        
        # Create user
        user_doc = {
            'email': email,
            'password': generate_password_hash(password),
            'name': name,
            'role': role,
            'created_at': datetime.utcnow()
        }
        
        result = mongo.db.users.insert_one(user_doc)
        user_id = str(result.inserted_id)
        
        # Create profile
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
        
        session['user_id'] = user_id
        session['email'] = email
        session['role'] = role
        session['name'] = name
        
        if request.is_json:
            return jsonify({'success': True, 'redirect': '/dashboard'}), 201
        return redirect(url_for('dashboard'))
    
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    """User login"""
    if request.method == 'POST':
        data = request.get_json() if request.is_json else request.form
        
        email = data.get('email', '').strip()
        password = data.get('password', '').strip()
        
        if not email or not password:
            return jsonify({'error': 'Missing email or password'}), 400
        
        # Find user
        user = mongo.db.users.find_one({'email': email})
        
        if not user or not check_password_hash(user['password'], password):
            return jsonify({'error': 'Invalid email or password'}), 401
        
        # Set session
        user_id = str(user['_id'])
        session['user_id'] = user_id
        session['email'] = user['email']
        session['role'] = user['role']
        session['name'] = user['name']
        
        if request.is_json:
            return jsonify({'success': True, 'redirect': '/dashboard'}), 200
        return redirect(url_for('dashboard'))
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    """User logout"""
    session.clear()
    return redirect(url_for('login'))

# ===== DASHBOARD & PROFILE ROUTES =====

@app.route('/dashboard')
@login_required
def dashboard():
    """Main dashboard"""
    user = get_user_from_session()
    profile = get_profile(session['user_id'])
    
    if user['role'] == 'recruiter':
        return redirect(url_for('recruiter_dashboard'))
    else:
        return redirect(url_for('seeker_dashboard'))

@app.route('/seeker/dashboard')
@login_required
def seeker_dashboard():
    """Seeker dashboard"""
    user = get_user_from_session()
    if user['role'] != 'seeker':
        return redirect(url_for('dashboard'))
    
    profile = get_profile(session['user_id'])
    recent_jobs = list(mongo.db.jobs.find({'is_active': True}).sort('created_at', -1).limit(6))
    applications = list(mongo.db.applications.find({'seeker_id': ObjectId(session['user_id'])}))
    
    return render_template('seeker_dashboard.html', 
                         profile=profile, 
                         recent_jobs=recent_jobs,
                         applications=applications,
                         user=user)

@app.route('/recruiter/dashboard')
@login_required
def recruiter_dashboard():
    """Recruiter dashboard"""
    user = get_user_from_session()
    if user['role'] != 'recruiter':
        return redirect(url_for('dashboard'))
    
    profile = get_profile(session['user_id'])
    jobs = list(mongo.db.jobs.find({'recruiter_id': ObjectId(session['user_id'])}))
    
    return render_template('recruiter_dashboard.html',
                         profile=profile,
                         jobs=jobs,
                         user=user)

@app.route('/profile', methods=['GET', 'POST'])
@login_required
def profile():
    """User profile page"""
    user = get_user_from_session()
    profile = get_profile(session['user_id'])
    
    if request.method == 'POST':
        # Since we're sending FormData from the frontend, values will be in request.form
        data = request.form
        
        update_data = {
            'title': data.get('title', ''),
            'company': data.get('company', ''),
            'bio': data.get('bio', ''),
            'location': data.get('location', ''),
            'skills': [s.strip() for s in data.get('skills', '').split(',') if s.strip()],
            'experience': data.get('experience', ''),
        }
        
        # Handle file upload if present
        if 'resume' in request.files:
            file = request.files['resume']
            if file and file.filename != '':
                filename = secure_filename(f"{session['user_id']}_{file.filename}")
                filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                file.save(filepath)
                update_data['resume_url'] = f"/static/resumes/{filename}"
        
        mongo.db.profiles.update_one(
            {'user_id': ObjectId(session['user_id'])},
            {'$set': update_data}
        )
        
        # Determine if JSON request by checking content-type or accept headers, though with FormData fetch
        # usually it accepts json. We'll simply return JSON since the frontend uses fetch.
        return jsonify({'success': True}), 200
    
    return render_template('profile.html', profile=profile, user=user)

# ===== JOB ROUTES =====

@app.route('/jobs')
def jobs_list():
    """List all jobs"""
    page = request.args.get('page', 1, type=int)
    per_page = 10
    skip = (page - 1) * per_page
    
    jobs = list(mongo.db.jobs.find({'is_active': True})
               .sort('created_at', -1)
               .skip(skip)
               .limit(per_page))
    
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
    """Job detail page"""
    try:
        job = mongo.db.jobs.find_one({'_id': ObjectId(job_id)})
    except:
        return render_template('404.html'), 404
    
    if not job:
        return render_template('404.html'), 404
    
    recruiter = mongo.db.users.find_one({'_id': job['recruiter_id']})
    
    # Check if user has applied
    application = None
    if 'user_id' in session:
        application = mongo.db.applications.find_one({
            'job_id': ObjectId(job_id),
            'seeker_id': ObjectId(session['user_id'])
        })
    
    return render_template('job_detail.html',
                         job=job,
                         recruiter=recruiter,
                         application=application,
                         now=datetime.utcnow())

@app.route('/jobs/create', methods=['GET', 'POST'])
@login_required
def create_job():
    """Create a new job posting"""
    user = get_user_from_session()
    if user['role'] != 'recruiter':
        return redirect(url_for('dashboard'))
    
    if request.method == 'POST':
        data = request.get_json() if request.is_json else request.form
        
        start_date_str = data.get('start_date', '')
        end_date_str = data.get('end_date', '')
        
        start_date = None
        end_date = None
        
        if start_date_str:
            try:
                start_date = datetime.strptime(start_date_str, '%Y-%m-%d')
            except ValueError:
                pass
                
        if end_date_str:
            try:
                end_date = datetime.strptime(end_date_str, '%Y-%m-%d').replace(hour=23, minute=59, second=59)
            except ValueError:
                pass
        
        job_doc = {
            'recruiter_id': ObjectId(session['user_id']),
            'title': data.get('title', ''),
            'company': data.get('company', ''),
            'description': data.get('description', ''),
            'requirements': data.get('requirements', ''),
            'required_skills': [s.strip() for s in data.get('required_skills', '').split(',') if s.strip()],
            'location': data.get('location', ''),
            'salary_range': data.get('salary_range', ''),
            'start_date': start_date,
            'end_date': end_date,
            'created_at': datetime.utcnow(),
            'is_active': True
        }
        
        result = mongo.db.jobs.insert_one(job_doc)
        
        if request.is_json:
            return jsonify({'success': True, 'job_id': str(result.inserted_id)}), 201
        return redirect(url_for('recruiter_dashboard'))
    
    return render_template('create_job.html')

# ===== APPLICATION ROUTES =====

@app.route('/apply/<job_id>', methods=['POST'])
@login_required
def apply_job(job_id):
    """Apply for a job"""
    user = get_user_from_session()
    if user['role'] != 'seeker':
        return jsonify({'error': 'Only seekers can apply'}), 400
    
    try:
        job = mongo.db.jobs.find_one({'_id': ObjectId(job_id)})
    except:
        return jsonify({'error': 'Job not found'}), 404
    
    if not job:
        return jsonify({'error': 'Job not found'}), 404
        
    now = datetime.utcnow()
    if job.get('start_date') and now < job['start_date']:
        return jsonify({'error': 'Application window has not started yet.'}), 400
    if job.get('end_date') and now > job['end_date']:
        return jsonify({'error': 'Application window has ended.'}), 400
    
    # Check if already applied
    existing_app = mongo.db.applications.find_one({
        'job_id': ObjectId(job_id),
        'seeker_id': ObjectId(session['user_id'])
    })
    
    if existing_app:
        return jsonify({'error': 'You have already applied for this job'}), 400
    
    data = request.get_json() if request.is_json else request.form
    profile = get_profile(session['user_id'])
    
    # Handle case where profile doesn't exist
    user_skills = []
    if profile:
        user_skills = profile.get('skills', [])
    
    # Calculate match score
    match_score = calculate_match_score(job['required_skills'], user_skills)
    
    application_doc = {
        'job_id': ObjectId(job_id),
        'seeker_id': ObjectId(session['user_id']),
        'status': 'pending',
        'match_score': match_score,
        'cover_letter': data.get('cover_letter', ''),
        'created_at': datetime.utcnow()
    }
    
    result = mongo.db.applications.insert_one(application_doc)
    
    return jsonify({
        'success': True,
        'application_id': str(result.inserted_id),
        'match_score': match_score
    }), 201

@app.route('/applications')
@login_required
def applications():
    """View user applications"""
    user = get_user_from_session()
    
    if user['role'] == 'seeker':
        apps = list(mongo.db.applications.find(
            {'seeker_id': ObjectId(session['user_id'])}
        ))
        
        # Get job details for each application
        for app in apps:
            job = mongo.db.jobs.find_one({'_id': app['job_id']})
            app['job'] = job
        
        return render_template('seeker_applications.html', applications=apps)
    
    else:  # recruiter
        jobs = list(mongo.db.jobs.find({'recruiter_id': ObjectId(session['user_id'])}))
        job_ids = [j['_id'] for j in jobs]
        
        apps = list(mongo.db.applications.find(
            {'job_id': {'$in': job_ids}}
        ))
        
        # Get job and seeker details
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
    """Update application status (recruiter only)"""
    user = get_user_from_session()
    if user['role'] != 'recruiter':
        return jsonify({'error': 'Unauthorized'}), 403
    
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
    
    data = request.get_json()
    new_status = data.get('status')
    
    if new_status not in ['pending', 'reviewed', 'accepted', 'rejected']:
        return jsonify({'error': 'Invalid status'}), 400
    
    mongo.db.applications.update_one(
        {'_id': ObjectId(app_id)},
        {'$set': {'status': new_status}}
    )
    
    return jsonify({'success': True, 'status': new_status}), 200

# ===== ERROR HANDLERS =====

@app.errorhandler(404)
def not_found(e):
    return render_template('404.html'), 404

@app.errorhandler(500)
def server_error(e):
    return render_template('500.html'), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
