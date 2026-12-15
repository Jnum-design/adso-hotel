from datetime import datetime, timedelta, timezone

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from jose import JWTError, jwt
from sqlalchemy.orm import Session

from core.config import settings
from core.security import create_acces_token, create_refresh_token, hash_password, verify_password
from db.database import get_db
from schemas.user_schema import (
    ForgotPasswordRequest,
    ResetPasswordRequest,
    Token,
    UserCreate,
    UserResponse,
)
from services.user_service import create_user, get_user_by_document, get_user_by_email

router = APIRouter(prefix="/auth", tags=["auth"])


def create_reset_token(email: str) -> str:
    expire = datetime.now(timezone.utc) + timedelta(minutes=15)
    to_encode = {
        "sub": email,
        "type": "password_reset",
        "exp": expire,
    }
    return jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)


@router.post("/login", response_model=Token)
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db),
):
    user_db = get_user_by_email(db, form_data.username)

    if not user_db:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email no registrado",
        )
    if not verify_password(form_data.password, user_db.password):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Contrase?a inv?lida",
        )

    access_token = create_acces_token({"sub": user_db.email})
    refresh_token = create_refresh_token({"sub": user_db.email})

    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer",
    }


@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def register_guest(user_data: UserCreate, db: Session = Depends(get_db)):
    user_dict = user_data.model_dump()
    user_dict["role"] = "guest"
    user_dict["disabled"] = False

    if get_user_by_email(db, user_dict["email"]):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="El email ya est? registrado",
        )

    if user_dict.get("document_number") and get_user_by_document(db, user_dict["document_number"]):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="El n?mero de documento ya est? registrado",
        )

    return create_user(db, user_dict)


@router.post("/forgot-password", status_code=status.HTTP_200_OK)
def forgot_password(data: ForgotPasswordRequest, db: Session = Depends(get_db)):
    user_db = get_user_by_email(db, data.email)
    if user_db:
        reset_token = create_reset_token(user_db.email)
        reset_link = f"http://localhost:5173/reset-password?token={reset_token}"
        # En producci?n se enviar?a por correo (SMTP).
        print(f"\n[RECUPERACI?N DE CONTRASE?A] Enlace para {user_db.email}:\n {reset_link}\n")
    return {
        "message": "Si el correo est? registrado, recibir?s instrucciones para restablecer tu contrase?a"
    }


@router.post("/reset-password", status_code=status.HTTP_200_OK)
def reset_password(data: ResetPasswordRequest, db: Session = Depends(get_db)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_400_BAD_REQUEST,
        detail="El enlace de recuperaci?n es inv?lido o ha expirado",
    )
    try:
        payload = jwt.decode(data.token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        email: str = payload.get("sub")
        token_type: str = payload.get("type")

        if email is None or token_type != "password_reset":
            raise credentials_exception
    except JWTError:
        raise credentials_exception

    user_db = get_user_by_email(db, email)
    if not user_db:
        raise credentials_exception

    user_db.password = hash_password(data.new_password)
    db.commit()
    db.refresh(user_db)

    return {"message": "Contrase?a actualizada exitosamente. Ya puedes iniciar sesi?n"}
