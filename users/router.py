
from fastapi import APIRouter, Depends, status, Request, HTTPException
from sqlalchemy.orm import Session

from schemas import UserSchema, UserResponseSchema, LoginSchema
from utils.database import get_db
from users.services import user_services
from utils.email import send_mail

user_routes = APIRouter(prefix='/user')


# Register route
@user_routes.post(
    '/register',
    response_model=UserResponseSchema,
    status_code=201
)
async def register(
    body: UserSchema,
    db: Session = Depends(get_db)
):
    result = user_services.register(body, db)

    await send_mail([str(body.email)])

    return result


# Login route
@user_routes.post('/login', status_code=200)
def login(
    body: LoginSchema,
    db: Session = Depends(get_db)
):
    return user_services.login_user(body, db)


# Is authenticated route
@user_routes.get(
    '/is_auth',
    status_code=200,
    response_model=UserResponseSchema
)
def is_auth(
    request: Request,
    db: Session = Depends(get_db)
):
    return user_services.is_authenticated(request, db)


# Delete user route
@user_routes.delete('/{user_id}', status_code=200)
def delete_user_route(
    user_id: int,
    db: Session = Depends(get_db)
):
    user = user_services.delete_user(db, user_id)

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return {
        "message": "User and related students deleted successfully"
    }

# from fastapi import APIRouter, Depends, status, Request
# from sqlalchemy.orm import Session

# from schemas import UserSchema, UserResponseSchema, LoginSchema
# from utils.database import get_db
# from users.services import user_services
# # from emails import send_mail
# from utils.email import send_mail
# user_routes = APIRouter(prefix='/user')


# # register route
# @user_routes.post('/register', response_model=UserResponseSchema, status_code=201)
# async def register(body: UserSchema, db: Session = Depends(get_db)):

#     result = user_services.register(body, db)

#     await send_mail([str(body.email)])

#     return result


# # login route
# @user_routes.post('/login', status_code=200)
# def login(body: LoginSchema, db: Session = Depends(get_db)):
#     return user_services.login_user(body, db)


# # is_authenticated
# @user_routes.get('/is_auth', status_code=200, response_model=UserResponseSchema)
# def is_auth(request: Request, db: Session = Depends(get_db)):
#     return user_services.is_authenticated(request, db)

#-----------------

# # from fastapi import APIRouter,Depends,status,Request
# # from sqlalchemy.orm import Session
# # from schemas import UserSchema,UserResponseSchema,LoginSchema
# # from database import get_db
# # import user_services

# from fastapi import APIRouter, Depends, status, Request
# from sqlalchemy.orm import Session

# from schemas import UserSchema, UserResponseSchema, LoginSchema
# from utils.database import get_db
# from users.services import user_services

# user_routes=APIRouter(prefix='/user')

# # register route
# @user_routes.post('/register',response_model=UserResponseSchema,status_code=201)
# def register(body:UserSchema,db:Session=Depends(get_db)):
#     return user_services.register(body,db)

# # login route


# @user_routes.post('/login',status_code=200)
# def login(body:LoginSchema,db:Session=Depends(get_db)):
#     return user_services.login_user(body,db)


# # is_authenticated

# @user_routes.get('/is_auth',status_code=200,response_model=UserResponseSchema)
# def is_auth(request:Request,db:Session=Depends(get_db)):
#     return user_services.is_authenticated(request,db)


@user_routes.delete("/{user_id}")
def delete_user_route(
    user_id: int,
    db: Session = Depends(get_db)
):
    user = delete_user(db, user_id)

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return {"message": "User and related students deleted successfully"}