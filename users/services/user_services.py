
from schemas import UserSchema, LoginSchema
from sqlalchemy.orm import Session
from models import UserModel
import jwt
from pwdlib import PasswordHash
from fastapi import HTTPException, Request
from datetime import datetime, timedelta, timezone
from jwt.exceptions import ExpiredSignatureError, InvalidTokenError

password_hash = PasswordHash.recommended()

SECRET_KEY = "09d25e094faa6ca2556c818166b7a9563b93f7099f6f0f4caa6cf63b88e8d3e7"


def get_password_hash(password):
    return password_hash.hash(password)


def verify_password(plain_password, hashed_password):
    return password_hash.verify(plain_password, hashed_password)


# Register user
def register(body: UserSchema, db: Session):

    is_user = db.query(UserModel).filter(
        UserModel.username == body.username
    ).first()

    if is_user:
        raise HTTPException(400, detail="Username already exist..")

    is_user = db.query(UserModel).filter(
        UserModel.email == body.email
    ).first()

    if is_user:
        raise HTTPException(400, detail="Email already exist..")

    hash_password = get_password_hash(body.password)

    new_user = UserModel(
        name=body.name,
        username=body.username,
        hash_password=hash_password,
        email=body.email
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


# Login user
def login_user(body: LoginSchema, db: Session):

    user = db.query(UserModel).filter(
        UserModel.username == body.username
    ).first()

    if not user:
        raise HTTPException(
            status_code=401,
            detail="invalid username"
        )

    if not verify_password(body.password, user.hash_password):
        raise HTTPException(
            status_code=401,
            detail="invalid password"
        )

    # Calculate expiry time for every login
    expiry_time = datetime.now(timezone.utc) + timedelta(minutes=30)

    token = jwt.encode(
        {
            "id": user.id,
            "exp": expiry_time
        },
        SECRET_KEY,
        algorithm="HS256"
    )

    return {"token": token}


# Get token from request and verify
def is_authenticated(request: Request, db: Session):

    token = request.headers.get("authorization")

    if not token:
        raise HTTPException(
            status_code=401,
            detail="Authorization header is missing"
        )

    token = token.split(" ")[-1]

    try:
        data = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=["HS256"]
        )

    except ExpiredSignatureError:
        raise HTTPException(
            status_code=401,
            detail="Token has expired. Please login again."
        )

    except InvalidTokenError:
        raise HTTPException(
            status_code=401,
            detail="Invalid token"
        )

    user_id = data.get("id")

    user = db.query(UserModel).filter(
        UserModel.id == user_id
    ).first()

    if not user:
        raise HTTPException(
            status_code=401,
            detail="User not found. Please login again."
        )

    return user




def delete_user(db: Session, user_id: int):

    user = db.query(UserModel).filter(
        UserModel.id == user_id
    ).first()

    if not user:
        return None

    db.delete(user)
    db.commit()

    return user


# def delete_user(db: Session, user_id: int):
#     user = db.query(UserModel).filter(
#         UserModel.id == user_id
#     ).first()

#     if not user:
#         return None

#     db.delete(user)
#     db.commit()

#     return user