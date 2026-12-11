# from fastapi import FastAPI
# from starlette.responses import JSONResponse
# from fastapi_mail import FastMail, MessageSchema, ConnectionConfig, MessageType
# from pydantic import EmailStr, BaseModel
# from typing import List
# from fastapi import APIRouter
# router = APIRouter()
# class EmailSchema(BaseModel):
#     email: List[EmailStr]


# conf = ConnectionConfig(
#     MAIL_USERNAME = "sharmila",
#     MAIL_PASSWORD = "nowk vaou chxo bifi",
#     MAIL_FROM = "sharmila.thota9@email.com",
#     MAIL_PORT = 587,
#     MAIL_SERVER = "smtp.gmail.com",
#     MAIL_FROM_NAME="Sharmila Thota",
#     MAIL_STARTTLS = True,
#     MAIL_SSL_TLS = False,
#     USE_CREDENTIALS = True,
#     VALIDATE_CERTS = True
# )

# app = FastAPI()

# @router.post("/email")
# async def simple_send(email: EmailSchema):
#     html = "<p>Hi, this is a test email. Thanks for using FastAPI-Mail.</p>"

#     message = MessageSchema(
#         subject="FastAPI-Mail Module",
#         recipients=email.email,
#         body=html,
#         subtype=MessageType.html
#     )

#     fm = FastMail(conf)
#     await fm.send_message(message)

#     return JSONResponse(status_code=200,content={"message": "Email has been sent"})



from fastapi import FastAPI, APIRouter
from starlette.responses import JSONResponse
from fastapi_mail import FastMail, MessageSchema, ConnectionConfig, MessageType
from pydantic import EmailStr, BaseModel
from typing import List

router = APIRouter()

class EmailSchema(BaseModel):
    email: List[EmailStr]


conf = ConnectionConfig(
    MAIL_USERNAME="sharmila.thota9@gmail.com",
    MAIL_PASSWORD="nowk vaou chxo bifi",
    MAIL_FROM="sharmila.thota9@gmail.com",
    MAIL_PORT=587,
    MAIL_SERVER="smtp.gmail.com",
    MAIL_FROM_NAME="Sharmila Thota",
    MAIL_STARTTLS=True,
    MAIL_SSL_TLS=False,
    USE_CREDENTIALS=True,
    VALIDATE_CERTS=True
)

async def send_mail(emails: List[str]):

    html = "<p>Hi, thanks for registration, our team will contact you</p>"

    message = MessageSchema(
        subject="Registration confirmation",
        recipients=emails,
        body=html,
        subtype=MessageType.html
    )

    fm = FastMail(conf)
    await fm.send_message(message)

    return {"message": "Email has been sent"}
