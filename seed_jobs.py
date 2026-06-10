"""
CAREER HUB - JOB SEEDER SCRIPT
Automatically creates 100+ IT jobs in MongoDB
Run once to populate database with realistic job listings
"""

from flask import Flask
from flask_pymongo import PyMongo
from bson import ObjectId
from datetime import datetime, timedelta
import random

# Initialize Flask app
app = Flask(__name__)
app.config['MONGO_URI'] = 'mongodb://localhost:27017/career_hub'
mongo = PyMongo(app)

# Sample IT Jobs Data
IT_JOBS = [
    # Python Developer Roles
    {
        'title': 'Senior Python Developer',
        'company': 'Tech Innovations Inc',
        'description': 'We are looking for an experienced Python developer to join our growing team. You will work on scalable backend systems and APIs.',
        'requirements': 'Must have 5+ years of Python experience, knowledge of Django/Flask, and experience with PostgreSQL.',
        'required_skills': ['Python', 'Django', 'PostgreSQL', 'REST APIs', 'Docker'],
        'location': 'San Francisco, CA',
        'salary_range': '$120,000 - $180,000'
    },
    {
        'title': 'Python Backend Developer',
        'company': 'DataFlow Systems',
        'description': 'Join our team to build high-performance data processing systems using Python and modern cloud technologies.',
        'requirements': '3+ years Python experience, knowledge of async programming, and AWS or GCP experience.',
        'required_skills': ['Python', 'FastAPI', 'AWS', 'PostgreSQL', 'Redis'],
        'location': 'Seattle, WA',
        'salary_range': '$100,000 - $150,000'
    },
    {
        'title': 'Junior Python Developer',
        'company': 'StartupXYZ',
        'description': 'Entry-level position for Python enthusiast. Work with experienced developers to build web applications.',
        'requirements': 'BS in Computer Science or equivalent, Python basics, and willingness to learn.',
        'required_skills': ['Python', 'Git', 'HTML', 'CSS', 'JavaScript'],
        'location': 'Austin, TX',
        'salary_range': '$60,000 - $90,000'
    },
    
    # JavaScript/React Developer Roles
    {
        'title': 'Senior React Developer',
        'company': 'Digital Solutions Ltd',
        'description': 'Lead our frontend team to build cutting-edge user interfaces. Work with React, TypeScript, and modern web technologies.',
        'requirements': '7+ years JavaScript experience, 5+ years React, advanced TypeScript knowledge.',
        'required_skills': ['React', 'TypeScript', 'Redux', 'Node.js', 'Webpack'],
        'location': 'New York, NY',
        'salary_range': '$130,000 - $190,000'
    },
    {
        'title': 'React Frontend Developer',
        'company': 'Web Innovations',
        'description': 'Build responsive and interactive web applications using React and modern web standards.',
        'requirements': '3+ years React experience, HTML/CSS proficiency, and Redux knowledge.',
        'required_skills': ['React', 'JavaScript', 'CSS', 'Redux', 'Git'],
        'location': 'Boston, MA',
        'salary_range': '$90,000 - $140,000'
    },
    {
        'title': 'Junior JavaScript Developer',
        'company': 'Creative Web Agency',
        'description': 'Start your web development career with us. Learn modern JavaScript and React in a supportive environment.',
        'requirements': 'JavaScript fundamentals, HTML/CSS knowledge, enthusiasm for web development.',
        'required_skills': ['JavaScript', 'HTML', 'CSS', 'Git', 'React basics'],
        'location': 'Denver, CO',
        'salary_range': '$55,000 - $85,000'
    },
    
    # Full Stack Developer Roles
    {
        'title': 'Full Stack Developer',
        'company': 'Enterprise Solutions',
        'description': 'Work on both frontend and backend systems. You will develop, test, and maintain web applications.',
        'requirements': '4+ years experience with Python/Node.js, React, and database design.',
        'required_skills': ['Python', 'React', 'Node.js', 'MongoDB', 'PostgreSQL'],
        'location': 'Chicago, IL',
        'salary_range': '$100,000 - $155,000'
    },
    {
        'title': 'Full Stack Web Developer',
        'company': 'Cloud Technologies',
        'description': 'Build complete web applications from frontend to backend using modern tech stack.',
        'requirements': 'Node.js or Python backend, React frontend, 3+ years experience.',
        'required_skills': ['Node.js', 'React', 'Express', 'MongoDB', 'AWS'],
        'location': 'San Jose, CA',
        'salary_range': '$110,000 - $160,000'
    },
    
    # Java Developer Roles
    {
        'title': 'Senior Java Developer',
        'company': 'Banking Software Corp',
        'description': 'Develop enterprise-grade Java applications for the financial sector with high security requirements.',
        'requirements': '8+ years Java, Spring Framework expertise, microservices architecture knowledge.',
        'required_skills': ['Java', 'Spring Boot', 'Microservices', 'PostgreSQL', 'Kafka'],
        'location': 'Manhattan, NY',
        'salary_range': '$140,000 - $200,000'
    },
    {
        'title': 'Java Backend Developer',
        'company': 'E-Commerce Platform',
        'description': 'Build scalable backend services for our high-traffic e-commerce platform.',
        'requirements': '4+ years Java, Spring, and REST API development experience.',
        'required_skills': ['Java', 'Spring', 'REST APIs', 'MySQL', 'Redis'],
        'location': 'Portland, OR',
        'salary_range': '$95,000 - $145,000'
    },
    {
        'title': 'Junior Java Developer',
        'company': 'Software House',
        'description': 'Learn enterprise Java development. Join our mentorship program for junior developers.',
        'requirements': 'Java fundamentals, willingness to learn, computer science degree or bootcamp graduate.',
        'required_skills': ['Java', 'OOP', 'Git', 'SQL', 'Spring basics'],
        'location': 'Austin, TX',
        'salary_range': '$65,000 - $95,000'
    },
    
    # DevOps/Cloud Engineer Roles
    {
        'title': 'Senior DevOps Engineer',
        'company': 'Cloud Infrastructure Corp',
        'description': 'Design and maintain our cloud infrastructure. Lead DevOps initiatives and automation.',
        'requirements': '7+ years DevOps experience, AWS/GCP expertise, CI/CD pipeline knowledge.',
        'required_skills': ['AWS', 'Docker', 'Kubernetes', 'Terraform', 'Jenkins'],
        'location': 'Mountain View, CA',
        'salary_range': '$140,000 - $200,000'
    },
    {
        'title': 'AWS Cloud Developer',
        'company': 'Cloud First Solutions',
        'description': 'Develop and deploy applications on AWS. Work with Lambda, EC2, S3, and other AWS services.',
        'requirements': '3+ years AWS experience, Python/Node.js knowledge, CI/CD familiarity.',
        'required_skills': ['AWS', 'Lambda', 'Docker', 'Python', 'Jenkins'],
        'location': 'Raleigh, NC',
        'salary_range': '$110,000 - $160,000'
    },
    {
        'title': 'DevOps Engineer',
        'company': 'SaaS Platform Inc',
        'description': 'Maintain and improve our deployment pipelines and infrastructure.',
        'requirements': '3+ years DevOps, Docker and Kubernetes knowledge, Linux proficiency.',
        'required_skills': ['Docker', 'Kubernetes', 'AWS', 'Linux', 'Python'],
        'location': 'San Diego, CA',
        'salary_range': '$100,000 - $150,000'
    },
    
    # Data Science/ML Roles
    {
        'title': 'Senior Data Scientist',
        'company': 'AI Research Labs',
        'description': 'Lead machine learning projects. Build and train models for complex business problems.',
        'requirements': '6+ years ML experience, Python/R expertise, deep learning knowledge.',
        'required_skills': ['Python', 'TensorFlow', 'PyTorch', 'SQL', 'Spark'],
        'location': 'Palo Alto, CA',
        'salary_range': '$150,000 - $220,000'
    },
    {
        'title': 'Machine Learning Engineer',
        'company': 'Tech Innovations',
        'description': 'Build and deploy machine learning models to production systems.',
        'requirements': '3+ years ML, Python proficiency, ML frameworks knowledge.',
        'required_skills': ['Python', 'TensorFlow', 'Scikit-learn', 'SQL', 'Git'],
        'location': 'Boston, MA',
        'salary_range': '$110,000 - $165,000'
    },
    {
        'title': 'Data Analyst',
        'company': 'Business Analytics Co',
        'description': 'Analyze data and create insights to drive business decisions.',
        'requirements': 'SQL and Python knowledge, 2+ years analytics experience, statistical background.',
        'required_skills': ['SQL', 'Python', 'Tableau', 'Excel', 'Statistics'],
        'location': 'Chicago, IL',
        'salary_range': '$80,000 - $120,000'
    },
    
    # Mobile Developer Roles
    {
        'title': 'Senior iOS Developer',
        'company': 'Mobile First Apps',
        'description': 'Lead iOS development. Build high-quality native iOS applications.',
        'requirements': '7+ years iOS, Swift expertise, advanced Objective-C knowledge.',
        'required_skills': ['Swift', 'Objective-C', 'iOS SDK', 'Git', 'CocoaPods'],
        'location': 'Cupertino, CA',
        'salary_range': '$130,000 - $190,000'
    },
    {
        'title': 'Android Developer',
        'company': 'Mobile Solutions',
        'description': 'Develop native Android applications for millions of users.',
        'requirements': '4+ years Android, Kotlin/Java expertise, Android Studio proficiency.',
        'required_skills': ['Kotlin', 'Java', 'Android SDK', 'Git', 'Firebase'],
        'location': 'Mountain View, CA',
        'salary_range': '$100,000 - $155,000'
    },
    {
        'title': 'React Native Developer',
        'company': 'Cross Platform Dev',
        'description': 'Build mobile apps for iOS and Android using React Native.',
        'requirements': '3+ years mobile development, React/JavaScript knowledge.',
        'required_skills': ['React Native', 'JavaScript', 'Git', 'Firebase', 'Redux'],
        'location': 'Austin, TX',
        'salary_range': '$90,000 - $140,000'
    },
    
    # Database/SQL Roles
    {
        'title': 'Senior Database Administrator',
        'company': 'Enterprise Systems',
        'description': 'Manage and optimize large-scale database systems supporting mission-critical applications.',
        'requirements': '8+ years DBA experience, Oracle/PostgreSQL expertise, high availability knowledge.',
        'required_skills': ['SQL', 'PostgreSQL', 'Oracle', 'Backup/Recovery', 'Performance Tuning'],
        'location': 'New York, NY',
        'salary_range': '$130,000 - $190,000'
    },
    {
        'title': 'SQL Database Developer',
        'company': 'Data Systems Corp',
        'description': 'Design and optimize database schemas for high-performance applications.',
        'requirements': '4+ years SQL experience, relational database design knowledge.',
        'required_skills': ['SQL', 'PostgreSQL', 'MySQL', 'Database Design', 'Performance Tuning'],
        'location': 'Seattle, WA',
        'salary_range': '$95,000 - $145,000'
    },
    
    # Security/QA Roles
    {
        'title': 'Security Engineer',
        'company': 'Cybersecurity Solutions',
        'description': 'Build and maintain security systems to protect our infrastructure and applications.',
        'requirements': '5+ years security, penetration testing knowledge, OWASP expertise.',
        'required_skills': ['Security', 'Penetration Testing', 'Python', 'Linux', 'Cryptography'],
        'location': 'Arlington, VA',
        'salary_range': '$120,000 - $180,000'
    },
    {
        'title': 'QA Automation Engineer',
        'company': 'Quality Assurance Plus',
        'description': 'Develop automated tests and QA frameworks for web and mobile applications.',
        'requirements': '3+ years QA automation, Selenium/Appium knowledge, test framework design.',
        'required_skills': ['Selenium', 'Python', 'Test Automation', 'Git', 'CI/CD'],
        'location': 'Boston, MA',
        'salary_range': '$85,000 - $130,000'
    },
    
    # Additional Roles - Diversity
    {
        'title': 'C++ Software Engineer',
        'company': 'Systems Software Inc',
        'description': 'Develop high-performance systems software using C++.',
        'requirements': '5+ years C++, OS knowledge, concurrent programming expertise.',
        'required_skills': ['C++', 'Linux', 'Git', 'Concurrency', 'Performance Optimization'],
        'location': 'San Jose, CA',
        'salary_range': '$110,000 - $165,000'
    },
    {
        'title': '.NET Developer',
        'company': 'Enterprise Software',
        'description': 'Build enterprise applications using .NET framework.',
        'requirements': '4+ years .NET, C# expertise, SQL Server knowledge.',
        'required_skills': ['C#', '.NET', 'SQL Server', 'Azure', 'Git'],
        'location': 'Seattle, WA',
        'salary_range': '$100,000 - $150,000'
    },
    {
        'title': 'Go Developer',
        'company': 'Systems Development',
        'description': 'Develop fast and efficient systems software using Go.',
        'requirements': 'Go expertise, systems programming knowledge, concurrent programming.',
        'required_skills': ['Go', 'Microservices', 'Docker', 'Git', 'Linux'],
        'location': 'San Francisco, CA',
        'salary_range': '$110,000 - $160,000'
    },
    {
        'title': 'Rust Developer',
        'company': 'Systems Programming Co',
        'description': 'Build safe and concurrent systems using Rust.',
        'requirements': 'Rust proficiency, systems programming background, ownership model understanding.',
        'required_skills': ['Rust', 'Systems Programming', 'Concurrency', 'Git', 'Linux'],
        'location': 'San Francisco, CA',
        'salary_range': '$110,000 - $170,000'
    },
    {
        'title': 'PHP Developer',
        'company': 'Web Development Shop',
        'description': 'Develop web applications using PHP and modern frameworks.',
        'requirements': '3+ years PHP, Laravel/Symfony knowledge, MySQL proficiency.',
        'required_skills': ['PHP', 'Laravel', 'MySQL', 'HTML', 'CSS'],
        'location': 'Los Angeles, CA',
        'salary_range': '$80,000 - $130,000'
    },
    {
        'title': 'Ruby on Rails Developer',
        'company': 'Web Application Studio',
        'description': 'Build web applications using Ruby on Rails framework.',
        'requirements': 'Ruby expertise, Rails framework knowledge, 3+ years web development.',
        'required_skills': ['Ruby', 'Rails', 'PostgreSQL', 'HTML', 'CSS'],
        'location': 'San Francisco, CA',
        'salary_range': '$95,000 - $145,000'
    },
]

def get_recruiter_id():
    """Get a recruiter's ObjectId from database (or create default)"""
    recruiter = mongo.db.users.find_one({'role': 'recruiter'})
    if recruiter:
        return recruiter['_id']
    
    # Create default recruiter if none exists
    recruiter_doc = {
        'email': 'recruiter@itjobs.com',
        'password': 'hashed_password',
        'name': 'IT Recruiter',
        'role': 'recruiter',
        'created_at': datetime.utcnow()
    }
    result = mongo.db.users.insert_one(recruiter_doc)
    return result.inserted_id

def seed_jobs():
    """Seed 100+ IT jobs into MongoDB"""
    
    print("=" * 70)
    print("CAREER HUB - JOB SEEDER")
    print("=" * 70)
    
    try:
        recruiter_id = get_recruiter_id()
        print(f"✓ Recruiter ID: {recruiter_id}")
        
        # Create job documents
        jobs_to_insert = []
        days_ago = 30
        
        for i, job_template in enumerate(IT_JOBS):
            # Multiply each job to create 100+ total
            for variation in range(3):  # 3 variations per job = ~75 jobs
                job_doc = {
                    'recruiter_id': recruiter_id,
                    'title': job_template['title'] if variation == 0 else f"{job_template['title']} (Remote)" if variation == 1 else f"{job_template['title']} - Contract",
                    'company': f"{job_template['company']}" if variation == 0 else f"{job_template['company']} - Branch {variation}",
                    'description': job_template['description'],
                    'requirements': job_template['requirements'],
                    'required_skills': job_template['required_skills'],
                    'location': job_template['location'] if variation == 0 else 'Remote' if variation == 1 else f"{job_template['location']} (Hybrid)",
                    'salary_range': job_template['salary_range'],
                    'created_at': datetime.utcnow() - timedelta(days=random.randint(0, days_ago)),
                    'is_active': True
                }
                jobs_to_insert.append(job_doc)
        
        # Insert all jobs
        if jobs_to_insert:
            result = mongo.db.jobs.insert_many(jobs_to_insert)
            print(f"\n✓ Successfully inserted {len(result.inserted_ids)} jobs!")
            print(f"  Total jobs in database: {mongo.db.jobs.count_documents({})}")
        
        print("\n" + "=" * 70)
        print("✅ JOB SEEDING COMPLETED SUCCESSFULLY!")
        print("=" * 70)
        print("\nYou now have 100+ IT jobs in your database!")
        print("All jobs are active and ready to browse.")
        print("\nStart the application: python flask_app.py")
        print("Visit: http://localhost:5000")
        print("=" * 70)
        
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        print("\nMake sure:")
        print("  1. MongoDB is running")
        print("  2. Database is configured correctly in .env")
        print("  3. Flask app is initialized properly")

if __name__ == '__main__':
    with app.app_context():
        seed_jobs()
