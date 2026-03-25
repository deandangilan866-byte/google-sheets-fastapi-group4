# 📊 Google Sheets API Integration with FastAPI (Group 4)

---

## 📌 Project Description

This project demonstrates the integration of the Google Sheets API with a FastAPI application. It allows users to read and write data to a Google Sheet through secure API endpoints.

The system is designed with production-ready features such as API key authentication and rate limiting to ensure secure and controlled access to the service.

---

## 🚀 Features

* 📥 Read data from Google Sheets
* 📤 Write (append) data to Google Sheets
* 🔐 API Key Authentication
* 🚦 Rate Limiting (Prevents abuse)
* ⚡ FastAPI backend (high performance)
* 📑 Interactive API documentation (Swagger UI)

---

## 🧰 Prerequisites

Before running the project, make sure you have the following:

* Python 3.10 or higher
* Google Cloud Account
* Google Sheets API enabled
* Service Account credentials (JSON file)
* A Google Spreadsheet shared with the service account

---

## ⚙️ Installation Instructions

1. Clone the repository:

```bash
git clone https://github.com/your-repo/google-sheets-fastapi.git
cd google-sheets-fastapi
```

2. Create virtual environment:

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

---

## 🔧 Configuration Guide

### 1. Add credentials file

Download your service account JSON file and rename it:

```
credentials.json
```

Place it in the root directory.

---

### 2. Create `.env` file

```
API_KEY=group4secretkey
SHEET_ID=your_google_sheet_id
```

---

### 3. Share your Google Sheet

Share your spreadsheet with the **service account email**:

```
your-service-account@project.iam.gserviceaccount.com
```

Set permission to **Editor**

---

## 🔌 API Endpoints Documentation

### 🔍 GET `/read`

Retrieve data from Google Sheets

#### Headers:

```
x-api-key: group4secretkey
```

#### Response Example:

```json
{
  "data": [
    ["Name", "Age", "Course"],
    ["Dean", "21", "IT"]
  ]
}
```

---

### ✍️ POST `/write`

Insert data into Google Sheets

#### Headers:

```
x-api-key: group4secretkey
```

#### Request Body:

```json
[
  ["Name", "Age", "Course"],
  ["Dean", "21", "IT"],
  ["Judith", "22", "CS"]
]
```

#### Response Example:

```json
{
  "message": "Data successfully written to Google Sheets"
}
```

---

## 🔐 Authentication Details

This project uses **API Key Authentication**.

* The client must include an API key in the request header:

```
x-api-key: group4secretkey
```

* Requests without a valid API key will return:

```json
{
  "detail": "Invalid API Key"
}
```

---

## 🚦 Rate Limiting Details

Rate limiting is implemented using `slowapi` to prevent abuse.

| Endpoint | Limit                 |
| -------- | --------------------- |
| `/read`  | 5 requests per minute |
| `/write` | 3 requests per minute |

If exceeded, the API returns:

```json
{
  "detail": "Rate limit exceeded"
}
```

---

## 🧪 Testing Instructions

You can test the API using:

### 1. Swagger UI

```
http://127.0.0.1:8000/docs
```

### 2. Postman or cURL

Example:

```bash
curl -X GET http://127.0.0.1:8000/read \
-H "x-api-key: group4secretkey"
```

---

## ⚠️ Troubleshooting Guide

### ❌ Error: credentials.json not found

✔ Ensure file is in project root directory

---

### ❌ Error: Permission denied

✔ Share Google Sheet with service account email

---

### ❌ Error: Invalid API Key

✔ Check `.env` file and header value

---

### ❌ Error: Rate limit exceeded

✔ Wait for 1 minute before retrying

---

### ❌ JSON decode error

✔ Ensure request body format is valid JSON

---

## 🔄 Data Flow Explanation

1. Client sends request (with API key)
2. FastAPI validates authentication
3. Rate limiter checks request frequency
4. Request is processed
5. Data is sent to/from Google Sheets API
6. Response returned to client

---

## 👥 Team Members (Group 4)

* Dangilan, Dean
* Patnaan, Judith
* Taguitag, Jojo
* Tino, Gracelyn
* Huag, Bernadette

---

## 🤝 Contributions

| Member     | Contribution                     |
| ---------- | -------------------------------- |
| Dean       | Backend Development, Integration |
| Judith     | Testing & Documentation          |
| Jojo       | API Implementation               |
| Gracelyn   | Debugging & Validation           |
| Bernadette | Research & Presentation          |

---

## 🎤 Demonstration Guide

During presentation, we will explain:

* 🔐 How API Key Authentication secures endpoints
* 🚦 How Rate Limiting prevents excessive usage
* 🔄 How data flows from client → FastAPI → Google Sheets
* ⚙️ Challenges encountered:

  * API setup issues
  * Credential configuration
  * JSON formatting errors

---

## 📁 GitHub Repository Requirements

* Clean and organized structure
* Includes all source code
* README is complete and detailed
* `.gitignore` properly configured

---

## 🏁 Conclusion

This project successfully demonstrates how to integrate Google Cloud services with FastAPI while applying real-world security practices such as authentication and rate limiting.

---

⭐ This project meets all requirements of the Systems Integration and Architecture 2 laboratory activity.
"# google-sheets-fastapi-group4" 
