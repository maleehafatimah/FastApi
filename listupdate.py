from fastapi import FastAPI
from pydantic import BaseModel
import gradio as gr
import requests
import threading
import uvicorn
from pymongo import MongoClient
client = MongoClient("mongodb+srv://maleehafatimaah:fatima@maleehafatima.bgnaidi.mongodb.net/")
db = client["mydatabase"]
collection = db["users"]

app = FastAPI()
class User(BaseModel):
    name: str
    age: int

class UpdateUser(BaseModel):
    name: str
    new_age: int
@app.post("/user")
def create_user(user: User):
    result = collection.insert_one(user.dict())
    return {
        "message": "User saved successfully",
        "id": str(result.inserted_id)
    }
@app.put("/update")
def update_user(user: UpdateUser):
    result = collection.update_one(
        {"name": user.name}, 
        {"$set": {"age": user.new_age}}  
    )

    if result.matched_count == 0:
        return {"message": "User not found"}

    return {"message": "User updated successfully"}
@app.get("/list")
def list_users():
    users = []
    for user in collection.find():
        user["_id"] = str(user["_id"])  
        users.append(user)
    return users

def send_data(name, age):
    url = "http://127.0.0.1:8000/user"
    data = {"name": name, "age": int(age)}
    response = requests.post(url, json=data)
    return response.json()

def update_data(name, age):
    url = "http://127.0.0.1:8000/update"
    data = {"name": name, "new_age": int(age)}
    response = requests.put(url, json=data)
    return response.json()

def get_all_users():
    url = "http://127.0.0.1:8000/list"
    response = requests.get(url)
    return response.json()
def run_api():
    uvicorn.run(app, host="127.0.0.1", port=8000)

threading.Thread(target=run_api, daemon=True).start()

with gr.Blocks() as interface:
    gr.Markdown("FastApi using Gradio")

    # CREATE SECTION
    with gr.Tab("Create User"):
        name = gr.Textbox(label="Name")
        age = gr.Number(label="Age")
        create_btn = gr.Button("Create User")
        create_output = gr.JSON()
        create_btn.click(send_data, inputs=[name, age], outputs=create_output)
    with gr.Tab("Update User"):
        up_name = gr.Textbox(label="Name")
        up_age = gr.Number(label="New Age")
        update_btn = gr.Button("Update User")
        update_output = gr.JSON()
        update_btn.click(update_data, inputs=[up_name, up_age], outputs=update_output)
    with gr.Tab("List Users"):
        list_btn = gr.Button("Show All Users")
        list_output = gr.JSON()
        list_btn.click(get_all_users, inputs=[], outputs=list_output)
interface.launch()