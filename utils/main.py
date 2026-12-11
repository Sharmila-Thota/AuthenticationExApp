
from fastapi import FastAPI
from utils.email import router as email_router

from utils.database import Base, engine
from users import router
from studentrouters import student
import models

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(router.user_routes, tags=["User"])
app.include_router(student.router, tags=["Student"])

# from fastapi import FastAPI

# from utils.database import Base, engine
# import router
# from studentrouters import student
# import models
# Base.metadata.create_all(engine)

# app=FastAPI()
# app.include_router(router.user_routes,tags=['User']) 
# app.include_router(student.router,tags=['Student'])