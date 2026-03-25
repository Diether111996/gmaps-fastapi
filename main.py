from fastapi import FastAPI, Header, Request, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from app.auth import verify_token
from app.services.geocode import geocode_address
from app.services.huggingface import analyze_text
from app.rate_limit import limiter, rate_limit_handler
from slowapi.errors import RateLimitExceeded

app = FastAPI(title="Maps + AI API")

# Swagger Bearer Auth
security = HTTPBearer()

# Rate limit setup
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, rate_limit_handler)


# Geocoding Endpoint
@app.get("/geocode")
@limiter.limit("5/minute")


def geocode(request: Request, address: str, creds: HTTPAuthorizationCredentials = Depends(security)):
    verify_token(f"Bearer {creds.credentials}")

    result = geocode_address(address)
    if not result:
        return {"error": "Address not found"}

    return {
        "query": address,
        "result": result
    }



# AI Sentiment Endpoint
@app.post("/analyze")
@limiter.limit("10/minute")
def analyze(request: Request, text: str, creds: HTTPAuthorizationCredentials = Depends(security)):
    verify_token(f"Bearer {creds.credentials}")

    result = analyze_text(text)
    return {
        "input": text,
        "analysis": result
    }