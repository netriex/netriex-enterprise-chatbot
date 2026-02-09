from fastapi import APIRouter, HTTPException
from app.models.chat_models import LoginRequest, TokenResponse
from app.core.security import create_access_token

router = APIRouter(prefix="/auth")


@router.post("/login", response_model=TokenResponse)
def login(request: LoginRequest):
    # TEMP: hardcoded user (replace with DB later)
    if request.email != "admin@netriex.com" or request.password != "admin123":
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_access_token({
        "sub": request.email,
        "client_id": "netriex_default",
        "role": "admin"
    })

    return {"access_token": token}
