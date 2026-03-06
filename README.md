# 🔌 API Testing Suite — reqres.in

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Requests](https://img.shields.io/badge/Requests-2.31-green)
![Pytest](https://img.shields.io/badge/Pytest-8.1-orange)
![Tests](https://img.shields.io/badge/Tests-25%20Passed-brightgreen)

## 📌 Overview
Automated REST API test suite covering CRUD operations,
authentication, schema validation and performance checks
on the reqres.in REST API.

**API:** https://reqres.in
**Tests:** 25 | **Result:** 25/25 ✅

## 📁 Structure
\`\`\`
qa-api-testing/
├── test_api.py       ← All 25 test cases
├── requirements.txt  ← Dependencies
└── README.md
\`\`\`

## 🧪 Test Coverage
| Module | Tests | What's Tested |
|--------|-------|--------------|
| GET Users | 7 | List, single, 404, schema, pagination |
| POST Create | 4 | Create user, fields, timestamp |
| PUT/PATCH | 4 | Full update, partial update |
| DELETE | 2 | Status 204, empty body |
| Auth | 4 | Login, register, error handling |
| Quality | 4 | Response time, content-type, data integrity |

## ⚙️ Setup & Run
\`\`\`bash
# Clone
git clone https://github.com/YOUR_USERNAME/qa-api-testing.git
cd qa-api-testing

# Install
pip install -r requirements.txt

# Add your API key from https://app.reqres.in/api-keys
# Update x-api-key value in test_api.py

# Run
pytest test_api.py -v
pytest test_api.py -v --html=report.html
\`\`\`

## 🛠️ Tools
Python · Requests · Pytest · pytest-html

## 💡 Note on API Key
reqres.in now requires a free API key.
Get yours at https://app.reqres.in/api-keys

## 👤 Author
QA Engineer — Mangalore, Karnataka, India
