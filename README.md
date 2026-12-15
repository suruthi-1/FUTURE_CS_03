# 🔐 Read-Only API Security Risk Analysis

<p align="left">
  <img src="https://img.shields.io/badge/Future%20Interns-Cyber%20Security%20Task%203-168BCB" alt="Future Interns - Cyber Security Task 3">
  <img src="https://img.shields.io/badge/Focus-API%20Security%20Risk%20Analysis-168BCB" alt="Focus - API Security Risk Analysis">
  <img src="https://img.shields.io/badge/License-MIT-97CA00" alt="License - MIT">
</p>


A practical API security assessment project focused on examining REST API endpoints, analyzing JSON responses, identifying potential data exposure risks, and recommending security improvements.

## 📌 Project Overview

This project evaluates selected REST API endpoints using **JSONPlaceholder**, a publicly available fake REST API designed for testing and learning.

The assessment focuses on understanding API responses, reviewing publicly accessible endpoints, examining exposed data fields, and documenting potential security risks from an API security perspective.

Testing was performed using **Hoppscotch** with read-only HTTP GET requests.

> **Important:** JSONPlaceholder is intentionally public. Its unauthenticated access is expected demo behavior and is not treated as a confirmed security vulnerability.

## 🎯 Project Objectives

- Understand REST API communication and HTTP GET requests.
- Examine API responses and exposed data fields.
- Review publicly accessible API endpoints.
- Identify potential information exposure risks.
- Understand authentication and authorization concepts.
- Prepare a risk assessment with practical security recommendations.
- Document findings in a professional security report.

## 🛠️ Tools and Technologies

| Tool / Technology | Purpose |
|---|---|
| JSONPlaceholder | Public demo REST API |
| Hoppscotch | Sending HTTP requests and inspecting responses |
| REST API | API communication |
| HTTP GET | Read-only endpoint testing |
| Microsoft Word | Security report documentation |

## 🧪 API Testing Methodology

Five read-only API test cases were performed.

| Test | HTTP Method | Endpoint | Purpose |
|---|---|---|---|
| 1 | GET | `/posts` | Retrieve all sample posts |
| 2 | GET | `/posts/1` | Retrieve an individual post |
| 3 | GET | `/users/1` | Examine an individual user profile |
| 4 | GET | `/comments?postId=1` | Retrieve comments associated with a post |
| 5 | GET | `/users` | Retrieve all sample user profiles |

### Test 1: Retrieve All Posts

**Endpoint:** `GET /posts`

- Retrieved the collection of sample posts.
- Examined post identifiers, user identifiers, titles, and body fields.
- Reviewed the returned JSON structure.

**Observation:** The endpoint provides publicly accessible sample post records.

### Test 2: Retrieve a Single Post

**Endpoint:** `GET /posts/1`

- Retrieved an individual post using its identifier.
- Examined the returned JSON response.
- Reviewed the information available through a single-record endpoint.

**Observation:** The endpoint returns the selected sample post.

### Test 3: Retrieve Individual User Information

**Endpoint:** `GET /users/1`

- Examined a sample user profile.
- Reviewed name, username, email, address, phone, website, and company fields.
- Considered the importance of limiting sensitive information in real-world APIs.

**Observation:** The demo endpoint exposes multiple simulated profile fields.

### Test 4: Retrieve Post Comments

**Endpoint:** `GET /comments?postId=1`

- Retrieved comments associated with a specific post.
- Examined comment identifiers, names, email fields, and message bodies.
- Reviewed how query parameters filter API results.

**Observation:** The endpoint returns sample comments associated with the specified post.

### Test 5: Retrieve All Users

**Endpoint:** `GET /users`

- Retrieved the collection of simulated user profiles.
- Examined the available profile attributes.
- Considered the risks of excessive data exposure in production systems.

**Observation:** The endpoint returns multiple sample user profiles.

## 🔍 Key Security Observations

| Area | Observation | Security Consideration |
|---|---|---|
| Public accessibility | Demo endpoints are publicly accessible | Production APIs should enforce appropriate access controls |
| Data exposure | Multiple sample profile fields are returned | Apply data minimization |
| Authentication | Requests were sent without authentication credentials | Require authentication where appropriate |
| Authorization | No authorization bypass was tested | Enforce resource-level access controls |
| Query parameters | Comments were retrieved using a query parameter | Validate and safely process user input |
| Rate limiting | Not experimentally tested | Implement rate limiting in production |

## ⚠️ Potential Security Risks

The following are potential risks to consider when designing or deploying real-world APIs. They are not confirmed vulnerabilities in JSONPlaceholder.

| Potential Risk | Possible Impact | Recommended Mitigation |
|---|---|---|
| Missing authentication | Unauthorized access to protected resources | Implement strong authentication |
| Broken object-level authorization | Users may access other users' records | Enforce resource-level authorization |
| Excessive data exposure | Unnecessary information may be disclosed | Return only required fields |
| Lack of rate limiting | Excessive requests may affect availability | Configure request limits |
| Insufficient input validation | Unexpected inputs may cause issues | Validate and sanitize inputs |
| Weak monitoring | Suspicious activity may go unnoticed | Implement logging and monitoring |

## 🛡️ Security Recommendations

1. **Authentication:** Use appropriate authentication mechanisms such as OAuth 2.0 or secure token-based authentication.
2. **Authorization:** Apply role-based access control and verify permissions for every protected resource.
3. **Data Minimization:** Return only the information required by the client.
4. **Rate Limiting:** Apply request limits to reduce abuse and excessive traffic.
5. **Input Validation:** Validate query parameters, identifiers, and other user-supplied inputs.
6. **Logging and Monitoring:** Monitor unusual request patterns and record relevant security events.
7. **Secure Error Handling:** Avoid exposing internal implementation details through error messages.

## 📊 Testing Summary

| Metric | Result |
|---|---|
| Total test cases | 5 |
| HTTP method used | GET |
| Testing tool | Hoppscotch |
| API platform | JSONPlaceholder |
| Testing approach | Read-only |
| Confirmed vulnerabilities | None established |

**Testing limitations:** Authentication bypass, authorization exploitation, rate limiting, and input validation were not experimentally tested.

## 🔒 Ethical Testing Scope

This project was conducted within a limited and ethical testing scope.

- Only publicly available demo API endpoints were examined.
- Only HTTP GET requests were used.
- No destructive operations were performed.
- No authentication bypass or unauthorized exploitation was attempted.
- No denial-of-service or stress testing was performed.
- No private or production systems were targeted.

The project is intended for educational purposes and security awareness.

## 📸 Evidence and Documentation

The `evidence/` directory contains screenshots of the five API requests and their corresponding JSON responses.

| Screenshot | API Test |
|---|---|
| `01_GET_All_Posts.png` | GET /posts |
| `02_GET_Single_Post.png` | GET /posts/1 |
| `03_GET_User_Info.png` | GET /users/1 |
| `04_GET_Comments.png` | GET /comments?postId=1 |
| `05_GET_All_Users.png` | GET /users |

## 📁 Project Structure

```text
API-Security-Risk-Analysis/
│
├── README.md
├── LICENSE
├── API_Security_Risk_Analysis_Complete_Report.docx
│
└── evidence/
    ├── 01_GET_All_Posts.png
    ├── 02_GET_Single_Post.png
    ├── 03_GET_User_Info.png
    ├── 04_GET_Comments.png
    └── 05_GET_All_Users.png
```

*Add the report and five screenshot files using these filenames before publishing the repository.*

## 📚 Learning Outcomes

Through this project, I gained practical experience in:

- REST API fundamentals and HTTP methods.
- Sending requests and analyzing JSON responses.
- Understanding authentication and authorization concepts.
- Identifying potential API data exposure risks.
- Preparing security observations and risk assessments.
- Recommending security controls for API protection.
- Documenting technical findings in a structured report.

## Interactive API Security Dashboard

An interactive Python dashboard developed using Streamlit, Pandas and Plotly to present the API Security Risk Analysis results.

### Features
- Dashboard overview and assessment metrics
- API endpoint explorer
- Security risk register
- Business impact analysis
- Security recommendations
- Testing methodology
- Evidence and assessment limitations
- Professional light-theme interface

### Run Locally

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Launch the dashboard:

```bash
python -m streamlit run api_security_dashboard.py
```

Open `http://localhost:8501` in your browser.

**Note:** This dashboard presents documented observations and potential security review areas. It does not claim untested risks as confirmed vulnerabilities.

## 🚀 Conclusion

This project provided practical exposure to API security assessment using publicly accessible demo endpoints. The five test cases helped examine API response structures, public data accessibility, and potential security considerations.

The assessment highlights the importance of authentication, authorization, data minimization, input validation, rate limiting, and continuous monitoring when developing secure production APIs.

## 📄 License

This project is licensed under the **MIT License**. See the [LICENSE](LICENSE) file for details.

---

**Project Type:** API Security Analysis  
**Testing Approach:** Read-Only Assessment  
**API Platform:** JSONPlaceholder  
**Testing Tool:** Hoppscotch  
**License:** MIT

*Disclaimer: This project is intended solely for educational purposes. The observations relate to a public demonstration API and should not be interpreted as proof of vulnerabilities in a production system.*
