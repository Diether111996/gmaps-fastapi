### Project Title
FastAPI Maps + HuggingFace Integration API

### Description
This project integrates free map geocoding services and AI text analysis into a FastAPI backend with authentication and rate limiting.

### Features
Geocoding endpoint
AI sentiment analysis endpoint
Bearer token authentication
Rate limiting protection
Modular architecture

### Prerequisites
Python 3.10+
Hugging Face account

### Installation
pip install -r requirements.txt

### Configuration

Create a .env file and add:

API_TOKEN=your_token_here
HF_TOKEN=your_token_here

### API Endpoints
GET /geocode
Returns latitude & longitude of an address

POST /analyze
Returns AI sentiment analysis

### Authentication
All endpoints require:
Authorization: Bearer <token>

### Rate Limiting
Geocode: 5 requests/minute
Analyze: 10 requests/minute
Testing

### Run server:
uvicorn app.main:app --reload


######  Testing Instructions ######## 

Follow these steps to verify that the API is working correctly.


### 1. Start the Server

Open a terminal inside the project folder and run:

uvicorn app.main:app --reload


### If successful, you should see:

Uvicorn running on http://127.0.0.1:8000


### 2. Open API Documentation (Swagger UI)

Open your browser and go to:

http://127.0.0.1:8000/docs

This page lets you test endpoints without coding.


### 3. Authorize (Bearer Token)

1. Click **Authorize** (top-right)
2. Enter your token in this format:
 Bearer mysecrettoken123


3. Click **Authorize** → **Close**

### 4. Test Geocoding Endpoint

Endpoint: GET /geocode

Steps:

1. Click: /geocode
2. Click: Try it out
3. Enter an address, e.g.:

Bontoc, Mountain Province

4. Click **Execute**

 Expected result:

* Latitude
* Longitude
* Display name of the location


### 5. Test AI Sentiment Analysis

Endpoint: POST /analyze

Steps:

1. Click: /analyze
2. Click: Try it out**
3. Enter text: e.g.: i love Bontoc Mountain Province
4. Click: Execute

Expected result:

* Sentiment labels
* Confidence scores

### 6. Testing via cURL (Terminal)

### Geocode


curl -X GET "http://127.0.0.1:8000/geocode?address=Quezon City" \
-H "Authorization: Bearer mysecrettoken123"


#### Analyze


curl -X POST "http://127.0.0.1:8000/analyze?text=I love programming" \
-H "Authorization: Bearer mysecrettoken123"

### 7. Test Rate Limiting

Try sending many requests quickly (more than limit):

* Geocode → more than 5 requests/minute
* Analyze → more than 10 requests/minute

Expected result:

429 Too Many Requests

### 8. Test Authentication Failure

Try using:

* Wrong token
* No token

Expected result:

401 Unauthorized
Invalid or missing token


### You’re Successful If:

* Server runs without errors
* Swagger loads
* Authorized requests return data
* Wrong token returns 401
* Too many requests return 429


###### Troubleshooting Guide ######

If you encounter issues while running or testing the project, use the fixes below.

### Server Won’t Start

Error: `ModuleNotFoundError` or missing packages
Fix: pip install -r requirements.txt


Error: uvicorn not recognized
Fix: pip install uvicorn

### Port Already in Use
Error: Address already in use
Cause:Another app is using port 8000
Fix: uvicorn app.main:app --reload --port 8001
Then open: http://127.0.0.1:8001/docs

### 401 Unauthorized — Invalid or Missing Token
Cause: Missing or incorrect Authorization header

Fix: Make sure header format is exactly:

Authorization: Bearer your_token_here


**There must be a space after **Bearer**
**Token must match value in `.env`


### 429 Too Many Requests
Cause: Rate limit exceeded
Fix: Wait for 1 minute before sending requests again.

Limits:

* Geocode → 5 requests/minute
* Analyze → 10 requests/minute

### Hugging Face API Error
Error:Invalid token or 401 from Hugging Face
Fix:
1. Check your Hugging Face token in `.env`
2. Make sure it starts with: hf_
3. Restart the server after editing `.env`

### Hugging Face “API no longer supported”

Cause: Old inference endpoint used
Fix: Ensure API URL uses the router endpoint:
https://router.huggingface.co/hf-inference/models/...

### Geocoding Returns Empty Result

Cause: Address not found or incomplete
Fix:
* Use full address (e.g., *Bontoc, Mountain Ptovince*)
* Check internet connection

### .env Variables Not Working
Cause: Environment file not loaded
Fix:
* Ensure file name is exactly `.env`
* Restart server after changes
* Check code includes:

from dotenv import load_dotenv
load_dotenv()


### Swagger “Authorize” Not Working
Fix:
1. Click **Authorize**
2. Enter: Bearer your_token_here
3. Click **Authorize** → **Close**

### CORS Error (Frontend Testing)
Fix: Add CORS middleware in `main.py` if testing with a frontend:

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


### Still Not Working?

Try:

1. Restarting the server
2. Checking terminal error messages
3. Verifying tokens and internet connection
