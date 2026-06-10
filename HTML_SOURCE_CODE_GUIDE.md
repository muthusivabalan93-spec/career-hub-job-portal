# 📄 COMPLETE HTML SOURCE CODE GUIDE

## Overview
All HTML files are located in the `templates/` folder and use Jinja2 templating engine.

---

## File 1: base.html
**Purpose:** Master template inherited by all pages
**Lines:** ~80
**Location:** templates/base.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{% block title %}Career Hub{% endblock %}</title>
    <link rel="stylesheet" href="{{ url_for('static', filename='css/style.css') }}">
    {% block extra_css %}{% endblock %}
</head>
<body>
    <!-- Navigation Bar (shown if user logged in) -->
    {% if session.user_id %}
    <nav class="navbar">
        <div class="nav-container">
            <div class="nav-brand">
                <a href="/dashboard">Career Hub</a>
            </div>
            <ul class="nav-menu">
                <!-- Different menu for seekers vs recruiters -->
                {% if session.role == 'seeker' %}
                <li><a href="/jobs">Browse Jobs</a></li>
                <li><a href="/applications">My Applications</a></li>
                {% else %}
                <li><a href="/jobs/create">Post Job</a></li>
                <li><a href="/applications">Applications</a></li>
                {% endif %}
                <li><a href="/profile">Profile</a></li>
                <li><a href="/logout" class="btn-logout">Logout ({{ session.name }})</a></li>
            </ul>
        </div>
    </nav>
    {% endif %}

    <!-- Flash Messages (alerts, errors, success) -->
    <main class="main-content">
        {% with messages = get_flashed_messages(with_categories=true) %}
            {% if messages %}
                {% for category, message in messages %}
                <div class="alert alert-{{ category }}">
                    {{ message }}
                    <button type="button" class="close-alert" onclick="this.parentElement.style.display='none';">&times;</button>
                </div>
                {% endfor %}
            {% endif %}
        {% endwith %}

        <!-- Page Content (filled by child templates) -->
        {% block content %}{% endblock %}
    </main>

    <!-- Footer -->
    <footer class="footer">
        <p>&copy; 2024 Career Hub. All rights reserved.</p>
    </footer>

    <!-- Scripts -->
    <script src="{{ url_for('static', filename='js/main.js') }}"></script>
    {% block extra_js %}{% endblock %}
</body>
</html>
```

**Key Jinja2 Features:**
- `{% block title %}` - Allows child templates to set page title
- `{{ url_for() }}` - Generate URLs dynamically
- `{% if session.user_id %}` - Conditional navigation based on login
- `{% for %}` - Loop through flash messages
- `{{ session.name }}` - Access session variables

---

## File 2: login.html
**Purpose:** User login page
**Lines:** ~50
**Location:** templates/login.html

```html
{% extends "base.html" %}

{% block title %}Login - Career Hub{% endblock %}

{% block content %}
<div class="auth-container">
    <div class="auth-box">
        <h1>Login</h1>
        <form id="loginForm" method="POST" action="/login">
            <div class="form-group">
                <label for="email">Email</label>
                <input type="email" id="email" name="email" required>
            </div>

            <div class="form-group">
                <label for="password">Password</label>
                <input type="password" id="password" name="password" required>
            </div>

            <button type="submit" class="btn btn-primary btn-full">Login</button>
        </form>

        <p class="auth-switch">
            Don't have an account? <a href="{{ url_for('register') }}">Register here</a>
        </p>
    </div>
</div>

<script>
document.getElementById('loginForm').addEventListener('submit', async function(e) {
    e.preventDefault();
    
    const email = document.getElementById('email').value;
    const password = document.getElementById('password').value;
    
    try {
        const response = await fetch('/login', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ email, password })
        });
        
        if (response.ok) {
            const data = await response.json();
            window.location.href = data.redirect;
        } else {
            const error = await response.json();
            alert(error.error || 'Login failed');
        }
    } catch (error) {
        console.error('Error:', error);
        alert('An error occurred');
    }
});
</script>
{% endblock %}
```

**Key Features:**
- Form submission with JavaScript (AJAX)
- Error handling and display
- Link to registration page
- Secure password handling

---

## File 3: register.html
**Purpose:** User registration page
**Lines:** ~60
**Location:** templates/register.html

```html
{% extends "base.html" %}

{% block title %}Register - Career Hub{% endblock %}

{% block content %}
<div class="auth-container">
    <div class="auth-box">
        <h1>Register</h1>
        <form id="registerForm" method="POST" action="/register">
            <div class="form-group">
                <label for="name">Full Name</label>
                <input type="text" id="name" name="name" required>
            </div>

            <div class="form-group">
                <label for="email">Email</label>
                <input type="email" id="email" name="email" required>
            </div>

            <div class="form-group">
                <label for="password">Password</label>
                <input type="password" id="password" name="password" required minlength="6">
                <small>Password must be at least 6 characters</small>
            </div>

            <div class="form-group">
                <label for="role">I am a:</label>
                <select id="role" name="role" required>
                    <option value="seeker">Job Seeker</option>
                    <option value="recruiter">Recruiter</option>
                </select>
            </div>

            <button type="submit" class="btn btn-primary btn-full">Register</button>
        </form>

        <p class="auth-switch">
            Already have an account? <a href="{{ url_for('login') }}">Login here</a>
        </p>
    </div>
</div>

<script>
document.getElementById('registerForm').addEventListener('submit', async function(e) {
    e.preventDefault();
    
    const name = document.getElementById('name').value;
    const email = document.getElementById('email').value;
    const password = document.getElementById('password').value;
    const role = document.getElementById('role').value;
    
    try {
        const response = await fetch('/register', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ name, email, password, role })
        });
        
        if (response.ok) {
            const data = await response.json();
            window.location.href = data.redirect;
        } else {
            const error = await response.json();
            alert(error.error || 'Registration failed');
        }
    } catch (error) {
        console.error('Error:', error);
        alert('An error occurred');
    }
});
</script>
{% endblock %}
```

**Key Features:**
- Role selection (Seeker/Recruiter)
- Password validation (minlength="6")
- Form validation before submission
- Error messages

---

## File 4: seeker_dashboard.html
**Purpose:** Job seeker home page
**Lines:** ~70
**Location:** templates/seeker_dashboard.html

```html
{% extends "base.html" %}

{% block title %}Dashboard - Career Hub{% endblock %}

{% block content %}
<div class="dashboard-container">
    <h1>Welcome, {{ session.name }}!</h1>
    
    <div class="dashboard-grid">
        <!-- Profile Completion Card -->
        <div class="dashboard-card">
            <h2>Profile Completion</h2>
            <div class="profile-status">
                {% if profile.title and profile.skills %}
                <p class="status-good">Profile looks good!</p>
                {% else %}
                <p class="status-warning">Complete your profile to improve job matches</p>
                {% endif %}
                <a href="{{ url_for('profile') }}" class="btn btn-secondary">Update Profile</a>
            </div>
        </div>

        <!-- Statistics Card -->
        <div class="dashboard-card">
            <h2>Quick Stats</h2>
            <div class="stats">
                <div class="stat-item">
                    <span class="stat-number">{{ applications|length }}</span>
                    <span class="stat-label">Applications</span>
                </div>
                <div class="stat-item">
                    <span class="stat-number">{{ recent_jobs|length }}</span>
                    <span class="stat-label">Available Jobs</span>
                </div>
            </div>
        </div>

        <!-- Recent Jobs Card -->
        <div class="dashboard-card">
            <h2>Recent Job Openings</h2>
            {% if recent_jobs %}
            <ul class="job-list">
                {% for job in recent_jobs[:3] %}
                <li>
                    <div class="job-item">
                        <h3>{{ job.title }}</h3>
                        <p class="company">{{ job.company }}</p>
                        <p class="location">📍 {{ job.location }}</p>
                        <a href="{{ url_for('job_detail', job_id=job._id) }}" class="btn btn-small">View</a>
                    </div>
                </li>
                {% endfor %}
            </ul>
            <a href="{{ url_for('jobs_list') }}" class="btn btn-secondary">Browse All Jobs</a>
            {% else %}
            <p>No jobs available yet</p>
            {% endif %}
        </div>
    </div>
</div>
{% endblock %}
```

**Key Features:**
- Dashboard cards layout
- Profile completion indicator
- Statistics display
- Job listing with iteration

---

## File 5: jobs_list.html
**Purpose:** Browse all jobs
**Lines:** ~100
**Location:** templates/jobs_list.html

```html
{% extends "base.html" %}

{% block title %}Jobs - Career Hub{% endblock %}

{% block content %}
<div class="jobs-container">
    <div class="jobs-header">
        <h1>Job Opportunities</h1>
        <p>Find your perfect job match</p>
    </div>

    {% if jobs %}
    <div class="jobs-grid">
        {% for job in jobs %}
        <div class="job-card">
            <div class="job-header">
                <h2>{{ job.title }}</h2>
                <p class="company">{{ job.company }}</p>
            </div>

            <div class="job-details">
                <p class="location">📍 {{ job.location }}</p>
                {% if job.salary_range %}
                <p class="salary">💰 {{ job.salary_range }}</p>
                {% endif %}
                
                {% if job.required_skills %}
                <div class="skills-tags">
                    {% for skill in job.required_skills[:3] %}
                    <span class="skill-tag">{{ skill }}</span>
                    {% endfor %}
                    {% if job.required_skills|length > 3 %}
                    <span class="skill-tag">+{{ job.required_skills|length - 3 }} more</span>
                    {% endif %}
                </div>
                {% endif %}
            </div>

            <p class="job-description">{{ job.description[:150] }}...</p>

            <div class="job-actions">
                <a href="{{ url_for('job_detail', job_id=job._id) }}" class="btn btn-primary">View Details</a>
                
                {% if session.user_id %}
                    {% set applied = false %}
                    {% for app in applications %}
                        {% if app.job_id == job._id %}
                            {% set applied = true %}
                        {% endif %}
                    {% endfor %}
                    
                    {% if applied %}
                    <button class="btn btn-secondary" disabled>Already Applied</button>
                    {% endif %}
                {% else %}
                <a href="{{ url_for('login') }}" class="btn btn-secondary">Login to Apply</a>
                {% endif %}
            </div>
        </div>
        {% endfor %}
    </div>

    <!-- Pagination -->
    <div class="pagination">
        {% if page > 1 %}
        <a href="{{ url_for('jobs_list', page=page-1) }}" class="btn btn-small">← Previous</a>
        {% endif %}

        <span class="page-info">Page {{ page }} of {{ (total // per_page) + (1 if total % per_page else 0) }}</span>

        {% if (page * per_page) < total %}
        <a href="{{ url_for('jobs_list', page=page+1) }}" class="btn btn-small">Next →</a>
        {% endif %}
    </div>
    {% else %}
    <div class="empty-state">
        <h2>No jobs available</h2>
        <p>Check back soon!</p>
    </div>
    {% endif %}
</div>
{% endblock %}
```

**Key Features:**
- Grid layout for job cards
- Pagination controls
- Skills display with truncation
- Application status indicators
- Empty state handling

---

## File 6: job_detail.html
**Purpose:** View single job and apply
**Lines:** ~120
**Location:** templates/job_detail.html

```html
{% extends "base.html" %}

{% block title %}{{ job.title }} - Career Hub{% endblock %}

{% block content %}
<div class="job-detail-container">
    <div class="job-header-detail">
        <h1>{{ job.title }}</h1>
        <p class="company-large">{{ job.company }}</p>
    </div>

    <div class="job-detail-grid">
        <div class="job-info">
            <!-- Job Details -->
            <div class="info-section">
                <h3>Job Details</h3>
                <div class="detail-row">
                    <span class="label">Location:</span>
                    <span class="value">{{ job.location }}</span>
                </div>
                {% if job.salary_range %}
                <div class="detail-row">
                    <span class="label">Salary:</span>
                    <span class="value">{{ job.salary_range }}</span>
                </div>
                {% endif %}
                <div class="detail-row">
                    <span class="label">Posted:</span>
                    <span class="value">{{ job.created_at.strftime('%Y-%m-%d') if job.created_at else 'Recently' }}</span>
                </div>
            </div>

            <!-- Description -->
            <div class="info-section">
                <h3>Description</h3>
                <p>{{ job.description }}</p>
            </div>

            <!-- Requirements -->
            <div class="info-section">
                <h3>Requirements</h3>
                <p>{{ job.requirements }}</p>
            </div>

            <!-- Skills -->
            <div class="info-section">
                <h3>Required Skills</h3>
                <div class="skills-list">
                    {% for skill in job.required_skills %}
                    <span class="skill-badge">{{ skill }}</span>
                    {% endfor %}
                </div>
            </div>

            <!-- Apply Section -->
            {% if session.user_id and session.role == 'seeker' %}
            <div class="apply-section">
                {% if application %}
                <p class="success-message">✓ You have already applied for this position</p>
                <p class="application-status">Status: <strong>{{ application.status }}</strong></p>
                {% else %}
                <form id="applyForm">
                    <div class="form-group">
                        <label for="coverLetter">Cover Letter (Optional)</label>
                        <textarea id="coverLetter" name="cover_letter" rows="5"></textarea>
                    </div>
                    <button type="submit" class="btn btn-primary btn-full">Apply Now</button>
                </form>
                {% endif %}
            </div>
            {% elif not session.user_id %}
            <div class="apply-section">
                <a href="{{ url_for('login') }}" class="btn btn-primary btn-full">Login to Apply</a>
            </div>
            {% endif %}
        </div>

        <!-- Recruiter Info -->
        <div class="recruiter-info">
            <div class="recruiter-card">
                <h3>About the Recruiter</h3>
                {% if recruiter %}
                <div class="recruiter-details">
                    <p class="recruiter-name">{{ recruiter.name }}</p>
                    <p class="recruiter-email">{{ recruiter.email }}</p>
                </div>
                {% endif %}
            </div>
        </div>
    </div>
</div>

<script>
document.getElementById('applyForm')?.addEventListener('submit', async function(e) {
    e.preventDefault();
    
    const jobId = '{{ job._id }}';
    const coverLetter = document.getElementById('coverLetter').value;
    
    try {
        const response = await fetch(`/apply/${jobId}`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ cover_letter: coverLetter })
        });
        
        if (response.ok) {
            const data = await response.json();
            alert(`Application submitted successfully! Match Score: ${data.match_score}%`);
            window.location.reload();
        } else {
            const error = await response.json();
            alert(error.error || 'Failed to apply');
        }
    } catch (error) {
        console.error('Error:', error);
        alert('An error occurred');
    }
});
</script>
{% endblock %}
```

**Key Features:**
- Two-column layout (job info + recruiter)
- Conditional apply form
- Cover letter submission
- Application status display
- Match score feedback

---

## File 7: profile.html
**Purpose:** Edit user profile
**Lines:** ~80
**Location:** templates/profile.html

```html
{% extends "base.html" %}

{% block title %}Profile - Career Hub{% endblock %}

{% block content %}
<div class="profile-container">
    <h1>Your Profile</h1>
    
    <form id="profileForm" method="POST" action="/profile" class="profile-form">
        <div class="form-section">
            <h2>Professional Information</h2>
            
            <div class="form-group">
                <label for="title">Job Title / Position</label>
                <input type="text" id="title" name="title" value="{{ profile.title or '' }}" placeholder="e.g., Senior Developer">
            </div>

            <div class="form-group">
                <label for="company">Company</label>
                <input type="text" id="company" name="company" value="{{ profile.company or '' }}" placeholder="Your current company">
            </div>

            <div class="form-group">
                <label for="location">Location</label>
                <input type="text" id="location" name="location" value="{{ profile.location or '' }}" placeholder="e.g., New York, NY">
            </div>

            <div class="form-group">
                <label for="experience">Years of Experience</label>
                <input type="text" id="experience" name="experience" value="{{ profile.experience or '' }}" placeholder="e.g., 5 years">
            </div>
        </div>

        <div class="form-section">
            <h2>Skills & Bio</h2>
            
            <div class="form-group">
                <label for="skills">Skills (comma-separated)</label>
                <input type="text" id="skills" name="skills" value="{{ profile.skills|join(', ') if profile.skills else '' }}" placeholder="Python, JavaScript, React, etc.">
                <small>Separate skills with commas</small>
            </div>

            <div class="form-group">
                <label for="bio">Bio</label>
                <textarea id="bio" name="bio" rows="4" placeholder="Tell us about yourself...">{{ profile.bio or '' }}</textarea>
            </div>
        </div>

        <button type="submit" class="btn btn-primary">Save Profile</button>
    </form>
</div>

<script>
document.getElementById('profileForm').addEventListener('submit', async function(e) {
    e.preventDefault();
    
    const formData = {
        title: document.getElementById('title').value,
        company: document.getElementById('company').value,
        location: document.getElementById('location').value,
        experience: document.getElementById('experience').value,
        skills: document.getElementById('skills').value,
        bio: document.getElementById('bio').value
    };
    
    try {
        const response = await fetch('/profile', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(formData)
        });
        
        if (response.ok) {
            alert('Profile updated successfully!');
            window.location.reload();
        } else {
            const error = await response.json();
            alert(error.error || 'Failed to update profile');
        }
    } catch (error) {
        console.error('Error:', error);
        alert('An error occurred');
    }
});
</script>
{% endblock %}
```

**Key Features:**
- Pre-filled form values
- Grouped sections
- Skills parsing (comma-separated)
- Form submission with validation

---

## File 8: create_job.html
**Purpose:** Post a new job (recruiter)
**Lines:** ~100
**Location:** templates/create_job.html

[Content similar to profile.html but for job creation]

---

## File 9: seeker_applications.html
**Purpose:** View seeker's applications
**Lines:** ~90
**Location:** templates/seeker_applications.html

[Shows applications with status, match score, and applied date]

---

## File 10: recruiter_applications.html
**Purpose:** Manage received applications
**Lines:** ~110
**Location:** templates/recruiter_applications.html

[Shows applications with ability to update status]

---

## File 11: recruiter_dashboard.html
**Purpose:** Recruiter home page
**Lines:** ~60
**Location:** templates/recruiter_dashboard.html

[Shows posted jobs, statistics, and action buttons]

---

## 📚 Jinja2 Template Features Used

```
Variable Interpolation:  {{ variable }}
Conditionals:          {% if condition %} ... {% endif %}
Loops:                 {% for item in list %} ... {% endfor %}
Template Inheritance:  {% extends "base.html" %}
Blocks:                {% block name %} ... {% endblock %}
Filters:               {{ variable|filter }}
Comments:              {# comment #}
Include:               {% include 'file.html' %}
```

---

## Form Types

1. **Login/Register** - Simple credential forms
2. **Profile** - Text inputs with existing values
3. **Job Creation** - Large text areas for descriptions
4. **Job Application** - Optional cover letter textarea

---

## Pagination Example

```html
{% if page > 1 %}
<a href="{{ url_for('jobs_list', page=page-1) }}">Previous</a>
{% endif %}

Page {{ page }} of {{ total_pages }}

{% if page < total_pages %}
<a href="{{ url_for('jobs_list', page=page+1) }}">Next</a>
{% endif %}
```

---

End of HTML Source Code Guide
