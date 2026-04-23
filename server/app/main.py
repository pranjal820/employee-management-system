from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from contextlib import asynccontextmanager


@asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        print("🚀 App starting...")
    except Exception as e:
        print("❌ App Not Start", e)
    yield


app = FastAPI(lifespan=lifespan, title="EMS API", version="1.0.0")




origins = [

    "http://localhost:5173",
    "http://localhost:5174",
    "http://192.168.0.152:5173" ]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"], allow_headers=["*"], )



@app.get("/")
def root ():
  return {"message" : "Employee Mangement System Server Wroked....."}
