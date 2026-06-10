# Career Hub - Quick Start Guide for Visual Studio

## What You Have

This is a **Career Hub Job Portal** - a modern job search and recruitment platform built with:
- **Backend**: Python Flask
- **Frontend**: HTML, CSS, JavaScript (vanilla)
- **Database**: MongoDB
- **No complex frameworks**: Just pure HTML/CSS for frontend, one language per component!

## Quick Installation (5 Minutes)

### 1. Install Python
Download from https://www.python.org/downloads/ (Python 3.8+)
✓ **Check "Add Python to PATH"** during installation

### 2. Install MongoDB
**Option A: Local MongoDB**
- Download from https://www.mongodb.com/try/download/community
- Install and start the service

**Option B: MongoDB Atlas (Free Cloud)**
- Create free account at https://www.mongodb.com/cloud/atlas
- Create a cluster and get connection string

### 3. Setup Project

Open Terminal/Command Prompt:

```bash
# Navigate to project folder
cd path/to/career-hub

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
copy .env.example .env
# (Edit .env and add your MongoDB connection string)
```

### 4. Run the Application

```bash
python flask_app.py
```

Open browser and go to: **http://localhost:5000**

## Project Structure Explained

```
career-hub/
├── flask_app.py              ← Python Backend (All server logic)
├── templates/
│   ├── base.html             ← HTML Templates (Pure HTML)
│   ├── login.html
│   ├── register.html
│   ├── jobs_list.html
│   └── ... (other pages)
├── static/
│   ├── css/
│   │   └── style.css         ← CSS Styling (All styling)
│   └── js/
│       └── main.js           ← JavaScript Utilities
└── requirements.txt          ← Python dependencies
```

**Single Language Per Component:**
✓ Backend logic = **Python only**
✓ Styling = **CSS only**
✓ Frontend = **HTML + CSS + Vanilla JS**

## How to Use in Visual Studio Code

### 1. Open in VS Code
```bash
code .
```

### 2. Install Python Extension
- Click Extensions icon (left sidebar)
- Search "Python"
- Install "Python" by Microsoft

### 3. Create Launch Configuration
- Press `Ctrl+Shift+D` (Debug sidebar)
- Click "Create a launch.json file"
- Select "Python"
- Replace content with:

```json
{
    "version": "0.2.0",
    "configurations": [
        {
            "name": "Flask App",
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

### 4. Run the App
- Press `F5` or click green play button
- Open http://localhost:5000

### 5. Edit Files
- **Backend logic**: Edit `flask_app.py`
- **HTML pages**: Edit files in `templates/`
- **Styling**: Edit `static/css/style.css`
- **JavaScript**: Edit `static/js/main.js`

## Default Test Accounts

After running, you can create new accounts, or structure is ready for:

**Job Seeker Account:**
- Email: seeker@example.com
- Password: password123
- Role: Job Seeker

**Recruiter Account:**
- Email: recruiter@example.com
- Password: password123
- Role: Recruiter

## Key Pages & Features

### For Job Seekers
| Page | URL | Features |
|------|-----|----------|
| Dashboard | /dashboard | Overview & stats |
| Browse Jobs | /jobs | Search & filter jobs |
| Job Detail | /job/<id> | Apply for jobs |
| My Applications | /applications | Track status & scores |
| Profile | /profile | Complete profile info |

### For Recruiters
| Page | URL | Features |
|------|-----|----------|
| Dashboard | /recruiter/dashboard | Job overview |
| Post Job | /jobs/create | Create new postings |
| Applications | /applications | Review applicants |
| Manage Jobs | /recruiter/dashboard | Edit/delete jobs |

## Database Schema

**MongoDB Collections:**

```javascript
// users - Authentication
{
  _id: ObjectId,
  email: String,
  password: String (hashed),
  name: String,
  role: String ("seeker" or "recruiter"),
  created_at: Date
}

// profiles - User Profile Info
{
  user_id: ObjectId,
  role: String,
  title: String,
  company: String,
  bio: String,
  location: String,
  skills: [String],
  experience: String,
  resume_url: String
}

// jobs - Job Postings
{
  recruiter_id: ObjectId,
  title: String,
  company: String,
  description: String,
  requirements: String,
  required_skills: [String],
  location: String,
  salary_range: String,
  created_at: Date,
  is_active: Boolean
}

// applications - Job Applications
{
  job_id: ObjectId,
  seeker_id: ObjectId,
  status: String ("pending", "reviewed", "accepted", "rejected"),
  match_score: Number,
  cover_letter: String,
  created_at: Date
}
```

## Common Issues & Solutions

### Issue: Port 5000 already in use
**Solution:**
```bash
# Change port in flask_app.py:
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)  # Change 5001
```

### Issue: MongoDB connection error
**Solution:**
1. Make sure MongoDB is running
2. Check MONGO_URI in .env file is correct
3. For MongoDB Atlas, check whitelist IP

### Issue: Module not found error
**Solution:**
```bash
pip install -r requirements.txt
```

## Customization Examples

### Change Colors
Edit `static/css/style.css` top section:
```css
:root {
    --primary-color: #2563eb;      /* Change blue */
    --secondary-color: #1e40af;    /* Change dark blue */
    --accent-color: #10b981;       /* Change green */
}
```

### Add New Field to Job
In `flask_app.py`, find create_job function:
```python
job_doc = {
    'recruiter_id': ObjectId(session['user_id']),
    'title': data.get('title', ''),
    'new_field': data.get('new_field', ''),  # Add here
    # ...
}
```

Then update `templates/create_job.html`:
```html
<div class="form-group">
    <label for="newField">New Field</label>
    <input type="text" id="newField" name="new_field">
</div>
```

## Deployment Ready

To deploy (to Heroku, AWS, etc.):

1. Change SECRET_KEY in .env to random value
2. Set FLASK_ENV=production
3. Use production MongoDB (Atlas)
4. Use Gunicorn server:
   ```bash
   pip install gunicorn
   gunicorn -w 4 -b 0.0.0.0:8000 flask_app:app
   ```

## File Locations

```
Project Root/
│
├── flask_app.py                          ← MAIN APP (Start here)
│
├── templates/                            ← HTML FILES
│   ├── base.html                         ← Navigation & layout
│   ├── login.html
│   ├── register.html
│   ├── seeker_dashboard.html
│   ├── recruiter_dashboard.html
│   ├── jobs_list.html
│   ├── job_detail.html
│   ├── create_job.html
│   ├── profile.html
│   ├── seeker_applications.html
│   └── recruiter_applications.html
│
├── static/                               ← CSS & JS
│   ├── css/
│   │   └── style.css                     ← ALL STYLING (Edit here)
│   └── js/
│       └── main.js                       ← JavaScript utilities
│
├── requirements.txt                      ← Dependencies
├── .env                                  ← Configuration
└── README.md                             ← Full documentation
```

## Commands Reference

```bash
# Activate environment
source venv/bin/activate  # Mac/Linux
venv\Scripts\activate     # Windows

# Install packages
pip install -r requirements.txt

# Run app
python flask_app.py

# Stop app
Ctrl + C

# Deactivate environment
deactivate

# Create new file
touch filename  # Mac/Linux
type nul > filename  # Windows
```

## Ready to Go! 🚀

You have a fully functional job portal with:
- ✅ User authentication
- ✅ Job posting & browsing
- ✅ Application system with match scoring
- ✅ Profile management
- ✅ Recruiter dashboard
- ✅ Responsive design

**Start editing `flask_app.py` to customize the backend logic!**

---

**Questions?** Check README.md for detailed documentation.
