from fastapi import FastAPI
import gradio as gr
import requests
import threading
import uvicorn

app = FastAPI()

# ----------- FastAPI Routes -----------
@app.get("/name")
def getname():
    return {"name": "Maleeha Fatima"}
@app.get("/age")
def myage():
    return {"age": 12}
@app.get("/height")
def getheight():
    return{"height":"23"}
@app.get("/width")
def getwidth():
    return{"width":"22"}
@app.get("/length")
def getlength():
    return{"length":"24"}


# ----------- Run FastAPI -----------
def run_api():
    uvicorn.run(app, host="127.0.0.1", port=8000)
threading.Thread(target=run_api, daemon=True).start()

def get_data(text):
    try:
        url = f"http://127.0.0.1:8000/{text.lower()}"
        response = requests.get(url)
        return response.json()
    except:
        return {"error": "not found"}
gr.Interface(
    fn=get_data,
    inputs=gr.Textbox(label="Type API name"),
    outputs="json"
).launch()
