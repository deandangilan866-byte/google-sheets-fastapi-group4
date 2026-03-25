from fastapi import FastAPI, Depends, Request,Body
from fastapi.responses import JSONResponse

from slowapi.middleware import SlowAPIMiddleware
from slowapi.errors import RateLimitExceeded

from app.auth import verify_api_key
from app.rate_limiter import limiter
from app.sheets import read_sheet, write_sheet

app = FastAPI()

# RATE LIMIT SETUP
app.state.limiter = limiter
app.add_middleware(SlowAPIMiddleware)

@app.exception_handler(RateLimitExceeded)
def rate_limit_handler(request: Request, exc: RateLimitExceeded):
    return JSONResponse(
        status_code=429,
        content={"detail": "Rate limit exceeded"}
    )

# ✅ READ ENDPOINT
@app.get("/read", dependencies=[Depends(verify_api_key)])
@limiter.limit("5/minute")
def read_data(request: Request):
    data = read_sheet()
    return {"data": data}

# ✅ WRITE WITH INPUT DATA
@app.post("/write", dependencies=[Depends(verify_api_key)])
@limiter.limit("3/minute")
def write_data(request: Request, data: list = Body(...)):
    """
    Accepts a list of lists:
    Example:
    [
        ["Name", "Age", "Course"],
        ["Dean", "21", "IT"]
    ]
    """
    result = write_sheet(data)
    return {
        "message": "Data successfully written to Google Sheets",
        "data_sent": data,
        "result": result
    }