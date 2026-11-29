from fastapi import FastAPI
from app.db.base import Base
from app.db.database import engine  # Keep the engine import
from fastapi.middleware.cors import CORSMiddleware
from app.routers import users, auth, cars, receipts
# uv run fastapi dev app/main.py

# creates the tables in the database based on the defined models, if tables do not exist already 
# for testing purposes just a sqllite db 
Base.metadata.create_all(bind=engine)  

app = FastAPI()

app.include_router(users.router)
app.include_router(auth.router)
app.include_router(cars.router)
app.include_router(receipts.router)

origins = ["http://localhost:5173", "http://127.0.0.1:5173"]

app.add_middleware(CORSMiddleware, 
                   allow_origins=origins, 
                   allow_credentials=True,
                   allow_methods = ["*"],
                   allow_headers=["*"],)

# if __name__ == "__main__":
#     uvicorn.run(app, host="0.0.0.0", port=8000)