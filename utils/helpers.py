
import jwt

from jwt import ExpiredSignatureError, InvalidTokenError
from fastapi import HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session

from models import UserModel
from utils.database import get_db

security = HTTPBearer()

# SECRET_KEY = "YOUR_EXISTING_SECRET_KEY"
SECRET_KEY = "09d25e094faa6ca2556c818166b7a9563b93f7099f6f0f4caa6cf63b88e8d3e7"

def is_authenticated(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
):
    token = credentials.credentials

    try:
        data = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])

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


# import jwt
# from jwt import ExpiredSignatureError, InvalidTokenError

# from fastapi import HTTPException, Request,Depends
# from sqlalchemy.orm import Session

# from models import UserModel

# # from router import get_db

# from utils.database import get_db
# # get token from request
# def is_authenticated(request:Request,db:Session=Depends(get_db)):
#     token=request.headers.get("authorization")
#     if not token:
#         raise HTTPException(status_code=401,detail="your not autherized,Authorization header is missing")


#     token=token.split(" ")[-1]
#     print(token)
#     # data=jwt.decode(token,"09d25e094faa6ca2556c818166b7a9563b93f7099f6f0f4caa6cf63b88e8d3e7","HS256")
#     try:
#         data=jwt.decode(token,"09d25e094faa6ca2556c818166b7a9563b93f7099f6f0f4caa6cf63b88e8d3e7","HS256")
#     except ExpiredSignatureError:
#         raise HTTPException(
#             status_code=401,
#             detail="Token has expired. Please login again."
#         )
#     except InvalidTokenError:
#         raise HTTPException(
#             status_code=401,
#             detail="Invalid token"
#         )
#     print(data)
#     user_id=data.get('id')
#     print(user_id)
#     user=db.query(UserModel).filter(UserModel.id==user_id).first()
#     if not user:
#         raise HTTPException(status_code=401,detail="your not autherized,User not found. Please login again.")
#     #Return authenticated user
#     return user