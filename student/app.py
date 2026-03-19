from fastapi import FastAPI
from pymongo import MongoClient
import uvicorn
import os
from dotenv import load_dotenv
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates  

load_dotenv()

app = FastAPI()

#Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

#Setup tempates
templates = Jinja2Templates(directory="templlates")

# Connect to MongoDB (local)
client = MongoClient("mongodb://localhost:27017/")
db = client["mydatabase"]
collection = db["students"]


#MongoDB connection
#MongoDB__URI = os.getenv("MONGO_URI")
#DB_Name = os.getenv("DB_NAME")

#client = MongoClient(MONGO_URI)
#db = client[DB_NAME]
#students_collection = db["students"]

#CREATE

@app.post("/students/")
def create_student(name: str, age: int):
    student = {"name" : name, "age": age}
    collection.insert_one(student)
    return {"message": "Student added successfully: "}
    
#READ

@app.get("/students/")
def get_students():
    students = []
    for student in collection.find():
        students["_id"] = str(student["_id"])
        students.append(student)
    return students

#UPDATE
@app.put("/students/")
def update_student(name: str, new_age: int):
    collection.update_one(
        {"name": name},
        {"$set": {"age": new_age}}
    )
    return {"message": "Student updated successfully"}

#DELETE
@app.delete("/students/")
def delete_student(name: str):
    collection.delete_one({"name": name})
    return {"message": "Student deleted successfully"}  

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=6711)