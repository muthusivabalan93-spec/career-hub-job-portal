# Career Hub - Job Portal Application

A full-stack job portal application built with **Flask (Python)**, **HTML/CSS**, and **MongoDB**. This application connects job seekers with recruiters, featuring job listings, applications, and profile management.

## Features

### For Job Seekers
- User registration and login
- Complete professional profile
- Browse and search jobs
- Apply for jobs with cover letters
- View application history and match scores
- Track application status

### For Recruiters
- Post and manage job listings
- View applications received
- Review candidate profiles
- Update application status (pending, reviewed, accepted, rejected)
- Match scores for candidate skill alignment

## Tech Stack

- **Backend**: Python Flask
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Database**: MongoDB
- **Authentication**: Session-based with password hashing

## Project Structure

```
career-hub/
├── flask_app.py              # Main Flask application
├── requirements.txt          # Python dependencies
├── .env.example              # Environment variables template
├── static/
│   ├── css/
│   │   └── style.css         # Main stylesheet
│   └── js/
│       └── main.js           # JavaScript utilities
├── templates/
│   ├── base.html             # Base template with navigation
│   ├── login.html            # Login page
│   ├── register.html         # Registration page
│   ├── profile.html          # User profile
│   ├── seeker_dashboard.html # Seeker dashboard
│   ├── recruiter_dashboard.html # Recruiter dashboard
│   ├── jobs_list.html        # Jobs listing page
│   ├── job_detail.html       # Job detail page
│   ├── create_job.html       # Create job post
│   ├── seeker_applications.html # Seeker applications
│   └── recruiter_applications.html # Recruiter applications
└── README.md                 # This file
```

## Installation & Setup

### Prerequisites
- Python 3.8+
- MongoDB (local or cloud instance)
- pip (Python package manager)

### Step 1: Clone/Download the Project
```bash
cd career-hub
```

### Step 2: Create Virtual Environment (Recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables
```bash
# Copy the example environment file
cp .env.example .env

# Edit .env and update:
# - MONGO_URI: Your MongoDB connection string
# - SECRET_KEY: A strong secret key for sessions
```

### Step 5: Run the Application
```bash
python flask_app.py
```

The application will be available at `http://localhost:5000`

## MongoDB Setup

### Using MongoDB Locally
```bash
# Install MongoDB and start the service
mongod

# Or use MongoDB Atlas (cloud):
# 1. Create account at https://www.mongodb.com/cloud/atlas
# 2. Create a cluster
# 3. Get your connection string
# 4. Update MONGO_URI in .env
```

### Database Collections
The application automatically creates the following collections:
- `users` - User accounts and authentication
- `profiles` - User profile information
- `jobs` - Job postings
- `applications` - Job applications

## Usage

### User Registration
1. Visit `http://localhost:5000/register`
2. Select role: **Job Seeker** or **Recruiter**
3. Fill in required information
4. Submit to create account

### For Job Seekers
1. **Browse Jobs**: Navigate to "Browse Jobs"
2. **View Details**: Click on any job to see full details
3. **Apply**: Fill in cover letter (optional) and apply
4. **Track Applications**: View "My Applications" to track status
5. **Update Profile**: Complete profile to improve job matches

### For Recruiters
1. **Post Job**: Click "Post Job" on dashboard
2. **Fill Job Details**: Include title, description, requirements, skills
3. **Manage Applications**: View all applications on "Applications" page
4. **Review Candidates**: See candidate profiles and match scores
5. **Update Status**: Change application status as you review

## API Endpoints

### Authentication
- `POST /register` - Register new user
- `POST /login` - User login
- `GET /logout` - User logout

### Jobs
- `GET /jobs` - List all jobs (paginated)
- `GET /job/<job_id>` - View job details
- `POST /jobs/create` - Create new job (recruiter only)

### Applications
- `POST /apply/<job_id>` - Apply for a job
- `GET /applications` - View applications
- `PUT /api/application/<app_id>/status` - Update application status

### Profile
- `GET /profile` - View/edit profile
- `POST /profile` - Update profile

## Features in Detail

### Smart Matching
- Calculates match score based on job requirements vs. user skills
- Helps recruiters identify best candidates
- Visible on application cards

### Session Management
- Secure password hashing
- Session-based authentication
- Automatic login redirects

### Responsive Design
- Mobile-friendly interface
- Works on all screen sizes
- Touch-friendly buttons

## Customization

### Styling
Edit `static/css/style.css` to customize colors and layout.

CSS Variables (top of style.css):
```css
--primary-color: #2563eb;      /* Blue */
--secondary-color: #1e40af;    /* Dark Blue */
--accent-color: #10b981;       /* Green */
--text-dark: #1f2937;          /* Dark Gray */
--text-light: #6b7280;         /* Light Gray */
```

### Database Schema
Modify the Python models in `flask_app.py` to add new fields or collections.

## Troubleshooting

### MongoDB Connection Error
```
Error: Failed to connect to MongoDB
Solution: Ensure MongoDB is running and MONGO_URI is correct
```

### Port Already in Use
```
Error: Address already in use (port 5000)
Solution: Change FLASK_PORT in .env or kill process using port 5000
```

### Import Errors
```
Error: No module named 'flask_pymongo'
Solution: Run: pip install -r requirements.txt
```

## Deployment

### To Production
1. Set `FLASK_ENV=production` in `.env`
2. Change `SECRET_KEY` to a strong, random value
3. Use a production WSGI server (Gunicorn, etc.)
4. Set up MongoDB with authentication
5. Use HTTPS

### Example with Gunicorn:
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 flask_app:app
```

## Security Notes

- Passwords are hashed using Werkzeug's secure methods
- Session cookies are used for authentication
- Always change `SECRET_KEY` in production
- Use environment variables for sensitive data
- Enable HTTPS in production
- Validate all user inputs

## Future Enhancements

- Email notifications for applications
- Advanced job search filters
- Interview scheduling
- Skill verification/endorsements
- Job recommendations AI
- Analytics dashboard
- Social features

## Support

For issues or questions, check:
1. MongoDB is running and configured
2. All dependencies are installed (`pip install -r requirements.txt`)
3. Environment variables are set correctly (`.env` file)
4. Port 5000 is available

## License

MIT License - Feel free to use this project for learning and development.

## Notes for Visual Studio Code

### Launch Configuration (.vscode/launch.json)
```json
{
    "version": "0.2.0",
    "configurations": [
        {
            "name": "Flask",
            "type": "python",
            "request": "launch",
            "module": "flask",
            "env": {
                "FLASK_APP": "flask_app.py",
                "FLASK_ENV": "development"
            },
            "args": ["run"],
            "jinja": true,
            "justMyCode": true
        }
    ]
}
```

### Running in VS Code
1. Install Python extension
2. Open terminal in VS Code
3. Run: `python flask_app.py`
4. Open browser to `http://localhost:5000`

---

**Created**: 2024
**Version**: 1.0.0
