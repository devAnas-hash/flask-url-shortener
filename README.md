# 🔗 URL Shortener - Backend Development Project

A professional-grade URL shortener service built with Flask, SQLAlchemy, and SQLite. This project demonstrates modern backend development practices including API design, database modeling, error handling, and deployment.

---

## 📚 Project Overview

**URL Shortener** is a full-stack application that:
- ✅ Converts long URLs to short, shareable codes
- ✅ Redirects users from short URLs to original URLs
- ✅ Stores URL mappings in SQLite database
- ✅ Provides REST API for URL shortening
- ✅ Includes a responsive web interface
- ✅ Validates and prevents duplicate entries
- ✅ Follows industry best practices

---

## 🎯 Learning Objectives

By completing this project, you'll master:

### Backend Development
- Building REST APIs with Flask
- Database design with SQLAlchemy ORM
- Environment configuration management
- Error handling and validation
- Testing APIs with Postman

### Database
- SQLite database design
- ORM relationships and queries
- Database migrations
- Query optimization

### Frontend Integration
- HTML/CSS/JavaScript fundamentals
- Asynchronous API calls with Fetch
- Responsive design principles
- DOM manipulation

### DevOps & Deployment
- Virtual environment management
- Git version control
- GitHub repository management
- Environment-specific configurations

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| **Backend** | Python 3.8+, Flask 2.3.3 |
| **Database** | SQLite 3, SQLAlchemy 2.0.20 |
| **Frontend** | HTML5, CSS3, Vanilla JavaScript |
| **Version Control** | Git, GitHub |
| **API Testing** | Postman |
| **IDE** | VS Code |

---

## 📋 Requirements

### System Requirements
- Python 3.8 or higher
- Git
- VS Code (or any code editor)
- Postman (for API testing)
- Internet connection

### Project Requirements
1. ✅ Flask backend server
2. ✅ API endpoint for URL shortening
3. ✅ SQLite database with SQLAlchemy ORM
4. ✅ Redirect route for short URLs
5. ✅ Responsive HTML/CSS/JavaScript frontend
6. ✅ URL validation
7. ✅ Duplicate prevention
8. ✅ Error handling
9. ✅ REST API principles
10. ✅ Production-quality code

---

## 📁 Project Structure

```
url_shortener/
│
├── app.py                    # Flask application entry point
├── config.py                 # Configuration management
├── models.py                 # SQLAlchemy database models
├── routes.py                 # API endpoints
│
├── requirements.txt          # Python dependencies
├── .env                      # Environment variables
├── .gitignore                # Git ignore rules
├── database.db               # SQLite database (auto-created)
│
├── templates/
│   └── index.html            # Frontend HTML
│
├── static/
│   ├── css/
│   │   └── style.css         # Frontend styling
│   └── js/
│       └── script.js         # Frontend JavaScript
│
├── venv/                     # Virtual environment (local)
│
└── README.md                 # This file
```

---

## 🚀 Quick Start

### 1️⃣ Setup Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Run the Application

```bash
python app.py
```

### 4️⃣ Access the Application

- **Web UI:** http://localhost:5000
- **API Base:** http://localhost:5000/api

---

## 📖 API Endpoints

### Create Short URL
```
POST /api/shorten
Content-Type: application/json

{
    "url": "https://example.com/very/long/url"
}

Response (200):
{
    "success": true,
    "short_code": "abc123",
    "short_url": "http://localhost:5000/abc123",
    "original_url": "https://example.com/very/long/url"
}
```

### Redirect to Original URL
```
GET /<short_code>

Redirects to original URL or returns 404 error
```

### Get URL Details
```
GET /api/<short_code>

Response (200):
{
    "short_code": "abc123",
    "original_url": "https://example.com/very/long/url",
    "created_at": "2024-01-15T10:30:00",
    "clicks": 5
}
```

---

## 🔐 Environment Variables

The `.env` file contains:

```env
FLASK_ENV=development              # Flask environment
FLASK_DEBUG=True                   # Debug mode
DATABASE_URL=sqlite:///database.db # Database location
SECRET_KEY=your-secret-key-here    # Flask session key
```

⚠️ **Never commit .env to Git!** Use `.env.example` in production.

---

## 🧪 Testing with Postman

### Import API Endpoints

1. Open Postman
2. Create a new collection "URL Shortener"
3. Add requests for each endpoint

### Test Shorten URL
- **Method:** POST
- **URL:** http://localhost:5000/api/shorten
- **Body (JSON):**
  ```json
  {
      "url": "https://www.python.org/ftp/python/3.11.0/"
  }
  ```

### Test Redirect
- **Method:** GET
- **URL:** http://localhost:5000/abc123

### Test Get Details
- **Method:** GET
- **URL:** http://localhost:5000/api/abc123

---

## 📚 Learning Path

### Phase 1: Foundation (Beginner)
- [ ] Understand project structure
- [ ] Set up virtual environment
- [ ] Install dependencies

### Phase 2: Backend Core (Intermediate)
- [ ] Build Flask application
- [ ] Create database models
- [ ] Develop API endpoints

### Phase 3: Integration (Intermediate)
- [ ] Build frontend interface
- [ ] Connect frontend to API
- [ ] Implement error handling

### Phase 4: Advanced (Advanced)
- [ ] Write unit tests
- [ ] Deploy to production
- [ ] Implement caching
- [ ] Add analytics

---

## 🐛 Common Issues

### Database locked error
```
Solution: Delete database.db and restart application
```

### Port 5000 already in use
```bash
# Windows
netstat -ano | findstr :5000

# macOS/Linux
lsof -i :5000

# Kill the process and restart
```

### Import errors
```bash
# Verify virtual environment is activated
which python  # or 'where python' on Windows

# Should show path inside venv/
```

---

## 📚 Best Practices Implemented

✅ **Modularity:** Separated concerns (app, config, models, routes)
✅ **Error Handling:** Proper HTTP status codes and error messages
✅ **Validation:** Input validation and URL verification
✅ **Security:** Environment variables, secret keys, CORS headers
✅ **Database:** ORM queries, relationships, constraints
✅ **Code Style:** PEP 8 compliant, well-commented
✅ **Testing:** Postman collection for endpoint testing
✅ **Documentation:** Comprehensive comments and README

---

## 🔄 Git Workflow

```bash
# Initialize git (if not done)
git init

# Add all files
git add .

# Create meaningful commits
git commit -m "feat: Add URL shortening API"

# View history
git log --oneline
```

---

## 📖 Educational Resources

### Flask Documentation
https://flask.palletsprojects.com/

### SQLAlchemy ORM
https://docs.sqlalchemy.org/

### REST API Best Practices
https://restfulapi.net/

### PEP 8 Style Guide
https://www.python.org/dev/peps/pep-0008/

---

## 🤝 Contributing

This is an educational project. Feel free to:
- Extend functionality
- Improve error handling
- Add more features
- Submit improvements

---

## 📝 License

This project is for educational purposes.

---

## 👨‍💼 Mentorship Notes

This project follows professional development practices:

1. **Code Quality:** Production-ready code structure
2. **Scalability:** Easily extendable architecture
3. **Maintainability:** Clear naming and organization
4. **Testing:** Verifiable endpoints
5. **Documentation:** Comprehensive comments

**Remember:** A good backend developer writes code for humans, not machines.

---

**Happy coding! 🚀**

For setup help, see [SETUP_GUIDE.md](SETUP_GUIDE.md)
