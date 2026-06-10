​# 🚀 CAREER HUB - COMPLETE PROJECT SETUP GUIDE FOR VISUAL STUDIO

## 📋 PROJECT OVERVIEW

**Career Hub** is a complete Job Portal Application built with:
- **Backend**: Python (Flask)
- **Frontend**: HTML, CSS, JavaScript
- **Database**: MongoDB
- **Status**: Production Ready ✅

---

## 📁 FOLDER STRUCTURE

```
career-hub-complete/
│
├── 📚 DOCUMENTATION (Start here!)
│   ├── README.md ........................ Full guide
│   ├── QUICK_START.md .................. 5-min setup
│   ├── COMPLETE_SOURCE_CODE.md ......... Complete code docs
│   ├── PYTHON_SOURCE_CODE_DETAILED.py .. Python code with comments
│   ├── HTML_SOURCE_CODE_GUIDE.md ....... HTML code guide
│   ├── PROJECT_SUMMARY.md .............. Features overview
│   ├── INDEX.md ........................ File listing
│   └── COMPLETE_SOURCE_CODE_INDEX.md ... All files guide
│
├── 🐍 BACKEND
│   ├── flask_app.py .................... Main Flask application (620+ lines)
│   ├── requirements.txt ................ Python dependencies
│   └── .env ............................ Configuration file
│
├── 🎨 FRONTEND - Templates (11 HTML files)
│   └── templates/
│       ├── base.html ................... Master template
│       ├── login.html .................. Login page
│       ├── register.html ............... Registration page
│       ├── seeker_dashboard.html ....... Seeker home
│       ├── recruiter_dashboard.html .... Recruiter home
│       ├── jobs_list.html .............. Job listings
│       ├── job_detail.html ............. Job details
│       ├── create_job.html ............. Post job
│       ├── profile.html ................ Edit profile
│       ├── seeker_applications.html .... View applications
│       └── recruiter_applications.html . Manage applications
│
├── 🎨 STYLING & SCRIPTS
│   └── static/
│       ├── css/
│       │   └── style.css ............... Complete styling (800+ lines)
│       └── js/
│           └── main.js ................. JavaScript utilities (200+ lines)
│
├── ⚙️ SETUP SCRIPTS
│   ├── setup.bat ....................... Windows setup (double-click to run)
│   └── setup.sh ........................ Mac/Linux setup (bash setup.sh)
│
└── 📄 CONFIG FILES
    └── .env ............................ Environment variables (MongoDB URI, etc)
```

---

## ⚡ QUICK START (3 Steps)

### Step 1: Install Prerequisites
- **Python 3.8+** → https://www.python.org/downloads/
  - ✓ Check "Add Python to PATH" during installation
- **MongoDB** → https://www.mongodb.com/
  - Option A: Local MongoDB (download & install)
  - Option B: MongoDB Atlas (free cloud, no installation needed)
- **Visual Studio Code** (optional) → https://code.visualstudio.com/

### Step 2: Run Setup Script

**Windows:**
```bash
# Double-click setup.bat OR run in Command Prompt:
setup.bat
```

**Mac/Linux:**
```bash
# Run in Terminal:
bash setup.sh
```

The script will:
- Create virtual environment
- Install Python dependencies
- Create .env file
- Ready to run!

### Step 3: Start Application

```bash
# Activate virtual environment (if not auto-activated)
# Windows:
venv\Scripts\activate

# Mac/Linux:
source venv/bin/activate

# Start Flask server
python flask_app.py
```

**Then open:** http://localhost:5000

---

## 🔧 MANUAL SETUP (If Scripts Don't Work)

### Windows Command Prompt
```bash
cd career-hub-complete

# Create virtual environment
python -m venv venv

# Activate virtual environment
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure MongoDB in .env file
# Edit .env file and add your MongoDB URI

# Run application
python flask_app.py
```

### Mac/Linux Terminal
```bash
cd career-hub-complete

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Configure MongoDB in .env file
# Edit .env file and add your MongoDB URI

# Run application
python flask_app.py
```

---

## 🗄️ MONGODB SETUP

### Option 1: Local MongoDB (Recommended for Learning)

**Windows:**
1. Download MongoDB Community Edition
2. Install it (default path is fine)
3. MongoDB service starts automatically
4. MONGO_URI in .env: `mongodb://localhost:27017/career_hub`

**Mac:**
```bash
# Install with Homebrew
brew tap mongodb/brew
brew install mongodb-community

# Start MongoDB
brew services start mongodb-community

# MONGO_URI: mongodb://localhost:27017/career_hub
```

**Linux:**
```bash
# Ubuntu/Debian
sudo apt-get install mongodb

# Start MongoDB
sudo systemctl start mongodb

# MONGO_URI: mongodb://localhost:27017/career_hub
```

### Option 2: MongoDB Atlas (Cloud - Easiest)

1. Go to https://www.mongodb.com/cloud/atlas
2. Create free account
3. Create cluster
4. Get connection string
5. Update .env with connection string

**Example connection string:**
```
mongodb+srv://username:password@cluster.mongodb.net/career_hub
```

---

## 📝 CONFIGURATION (.env FILE)

Edit `.env` file and add:

```
MONGO_URI=mongodb://localhost:27017/career_hub
SECRET_KEY=your-secret-key-here
FLASK_ENV=development
FLASK_HOST=0.0.0.0
FLASK_PORT=5000
```

**For MongoDB Atlas:**
```
MONGO_URI=mongodb+srv://username:password@cluster.mongodb.net/career_hub
SECRET_KEY=your-secret-key-here
FLASK_ENV=development
```

---

## 💻 USING IN VISUAL STUDIO CODE

### 1. Open Project in VS Code
```bash
# From command line
code .

# Or: File → Open Folder → Select career-hub-complete
```

### 2. Install Python Extension
- Click Extensions (left sidebar)
- Search "Python"
- Install "Python" by Microsoft

### 3. Select Python Interpreter
- Press `Ctrl+Shift+P` (Windows) or `Cmd+Shift+P` (Mac)
- Type "Python: Select Interpreter"
- Choose `.\venv\Scripts\python` (Windows) or `./venv/bin/python` (Mac/Linux)

### 4. Run Flask App
Press **F5** to start debugging, or:
- Open Terminal (`Ctrl+` `)
- Run: `python flask_app.py`

### 5. Access Application
Open browser: **http://localhost:5000**

---

## 🎯 TESTING THE APPLICATION

### Create Test Accounts

**Job Seeker Account:**
```
Email: seeker@test.com
Password: password123
Role: Job Seeker
```

**Recruiter Account:**
```
Email: recruiter@test.com
Password: password123
Role: Recruiter
```

### Features to Test

1. **Authentication**
   - Register new account
   - Login with credentials
   - Logout

2. **Job Seeker Features**
   - Browse jobs
   - View job details
   - Apply for jobs
   - Track applications
   - Edit profile
   - Add skills

3. **Recruiter Features**
   - Post new job
   - View job listings
   - See applications
   - Review candidates
   - Update application status
   - Edit profile

---

## 📚 PROJECT CONTENTS

### Python Backend (flask_app.py - 620+ Lines)

**Sections:**
- Authentication (register, login, logout)
- Job Management (create, list, details)
- Applications (apply, track, manage)
- Profile Management
- Error Handling
- Database Operations (MongoDB)

**Routes:**
- POST /register
- POST /login
- GET /logout
- GET /jobs (paginated)
- GET /job/<id>
- POST /jobs/create
- POST /apply/<id>
- GET /applications
- GET /profile
- POST /profile
- PUT /api/application/<id>/status

### HTML Templates (11 Files)

- **base.html** - Master layout with navigation
- **login.html** - User login
- **register.html** - User registration
- **seeker_dashboard.html** - Job seeker home
- **recruiter_dashboard.html** - Recruiter home
- **jobs_list.html** - Browse jobs (paginated)
- **job_detail.html** - View job and apply
- **create_job.html** - Post new job
- **profile.html** - Edit user profile
- **seeker_applications.html** - View applications
- **recruiter_applications.html** - Manage applications

### CSS Styling (800+ Lines)

- Responsive design (mobile-friendly)
- Modern UI components
- Color scheme with CSS variables
- Animations and transitions
- Breakpoints for all screen sizes

### JavaScript (200+ Lines)

- Form validation
- API helpers
- DOM manipulation
- Event handlers
- Alert notifications

---

## 🔐 SECURITY FEATURES

✅ Password hashing (Werkzeug)
✅ Session management
✅ Input validation
✅ Role-based access
✅ CSRF protection ready
✅ Error handling
✅ Environment variables for secrets

---

## 🐛 TROUBLESHOOTING

### Issue: "Python not found"
**Solution:** Install Python from https://www.python.org/downloads/
Ensure you check "Add Python to PATH" during installation

### Issue: "ModuleNotFoundError"
**Solution:** 
```bash
pip install -r requirements.txt
```

### Issue: "MongoDB connection failed"
**Solution:** 
1. Make sure MongoDB is running
2. Check MONGO_URI in .env file
3. For MongoDB Atlas, verify connection string and IP whitelist

### Issue: "Port 5000 already in use"
**Solution:** 
```bash
# Change FLASK_PORT in .env to 5001 or another port
# OR kill process using port 5000
# Windows: netstat -ano | findstr :5000
# Mac/Linux: lsof -i :5000
```

### Issue: "Module 'flask_pymongo' not found"
**Solution:**
```bash
pip install Flask-PyMongo
pip install -r requirements.txt
```

### Issue: Styles not loading
**Solution:**
- Hard refresh browser: `Ctrl+Shift+R` (Windows) or `Cmd+Shift+R` (Mac)
- Check browser console for errors (F12)

---

## 📖 DOCUMENTATION FILES

| File | Purpose |
|------|---------|
| **README.md** | This file - Main guide |
| **QUICK_START.md** | Fast 5-minute setup |
| **COMPLETE_SOURCE_CODE.md** | Full code documentation |
| **PYTHON_SOURCE_CODE_DETAILED.py** | Python code with comments |
| **HTML_SOURCE_CODE_GUIDE.md** | HTML code guide |
| **PROJECT_SUMMARY.md** | Features & architecture |
| **INDEX.md** | File directory |
| **COMPLETE_SOURCE_CODE_INDEX.md** | Overview of all files |

---

## 🚀 DEPLOYMENT

### For Production:
1. Change `FLASK_ENV=production` in .env
2. Generate strong `SECRET_KEY`
3. Use MongoDB Atlas (not local)
4. Install Gunicorn:
   ```bash
   pip install gunicorn
   gunicorn -w 4 -b 0.0.0.0:8000 flask_app:app
   ```
5. Set up HTTPS/SSL
6. Configure domain

---

## 📊 PROJECT STATISTICS

```
Total Lines of Code:    2,600+
├─ Python:               620+
├─ HTML:               1,000+
├─ CSS:                  800+
└─ JavaScript:           200+

Total Files:             23+
Total Size:              ~150 KB
Database Collections:     4
API Endpoints:           10
```

---

## 🎓 LEARNING PATH

### Day 1: Setup & Explore
- [ ] Extract zip file
- [ ] Read README.md
- [ ] Run setup script
- [ ] Start application
- [ ] Create test accounts
- [ ] Explore all pages

### Day 2: Understand Code
- [ ] Read COMPLETE_SOURCE_CODE.md
- [ ] Review flask_app.py
- [ ] Check HTML templates
- [ ] Review CSS styling
- [ ] Study JavaScript code

### Day 3: Customize
- [ ] Change colors in style.css
- [ ] Add new field to profile
- [ ] Create new page
- [ ] Modify routes in flask_app.py

### Week 2: Advanced
- [ ] Add new features
- [ ] Optimize code
- [ ] Add email notifications
- [ ] Deploy to production

---

## ✅ CHECKLIST

Before starting, ensure you have:

- [ ] Downloaded and extracted zip file
- [ ] Installed Python 3.8+
- [ ] Installed MongoDB or have MongoDB Atlas account
- [ ] Visual Studio Code (optional)
- [ ] Read README.md
- [ ] Run setup script
- [ ] Configured .env file
- [ ] Started Flask application
- [ ] Opened http://localhost:5000
- [ ] Created test accounts

---

## 📞 HELP & SUPPORT

### For Installation Issues:
- See **QUICK_START.md**
- Check "Troubleshooting" section above
- Verify MongoDB is running
- Check .env configuration

### For Code Questions:
- See **COMPLETE_SOURCE_CODE.md**
- Read **PYTHON_SOURCE_CODE_DETAILED.py**
- Check **HTML_SOURCE_CODE_GUIDE.md**
- Review comments in source files

### For Feature Questions:
- See **PROJECT_SUMMARY.md**
- Check **INDEX.md** for file listing
- Review specific template/route code

---

## 🎉 YOU'RE READY!

Everything is set up and ready to use:

✅ Complete source code
✅ Full documentation
✅ Working application
✅ Setup scripts
✅ Configuration examples
✅ HTML/CSS/Python/MongoDB

**Start with QUICK_START.md if you want 5-minute setup!**

---

**Version:** 1.0.0
**Status:** Complete & Production Ready ✅
**Last Updated:** 2024
**License:** MIT

Enjoy building! 🚀
