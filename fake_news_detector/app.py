# from fastapi import FastAPI, Form
# from pydantic import BaseModel
# import joblib

# app = FastAPI()

# model = joblib.load("fake_news_model.pkl")
# vectorizer = joblib.load("vectorizer.pkl")

# class News(BaseModel):
#     text: str

# @app.get("/")
# def home():
#     return {"message": "Fake News API"}

# @app.post("/predict")
# def predict(news: News):
#     text = vectorizer.transform([news.text])
#     pred = model.predict(text)[0]

#     return {
#         "prediction": "Fake News" if pred == 0 else "Real News"
#     }

from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import joblib

app = FastAPI()

# Load model
model = joblib.load("fake_news_model.pkl")
vectorizer = joblib.load("vectorizer.pkl")

# Static files and templates
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "prediction": None,
            "text": ""
        }
    )


@app.post("/", response_class=HTMLResponse)
async def predict(request: Request, text: str = Form(...)):
    vector = vectorizer.transform([text])
    pred = model.predict(vector)[0]

    result = "Fake News" if pred == 0 else "Real News"

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "prediction": result,
            "text": text
        }
    )