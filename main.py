from fastapi import FastAPI
from pydantic import BaseModel,Field
from typing import Annotated
from fastapi.responses import JSONResponse
import torch
from transformers import DistilBertTokenizerFast,DistilBertForSequenceClassification


"""
uvicorn main:app --reload
"""

# App initialization
app = FastAPI(title="Fake News Detection API")

# Device configuration
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# Load model & tokenizer

MODEL_PATH = "./model"
tokenizer = DistilBertTokenizerFast.from_pretrained(MODEL_PATH)
model = DistilBertForSequenceClassification.from_pretrained(MODEL_PATH)

model.to(device)
model.eval()

# Pydantic model for input validation
class NewsInput(BaseModel):
    text:Annotated[str,Field(...,description="News text to be classified as Fake or Real")]
    

# home endpoint
@app.get("/")
def home():
    return {"message":"Welcome to the Fake News Detection API. Use the /predict endpoint to classify news text."}

# health check endpoint
@app.get("/health")
def health_check():
    return {
        "status":"API is healthy and running.",
        "device": str(device),
        "model_loaded": model is not None
        }


# Prediction endpoint
@app.post("/predict")
def predict_news(request: NewsInput):
    
    inputs = tokenizer(
        request.text,
        truncation=True,
        padding=True,
        max_length=256,
        return_tensors="pt"
    )
    
    input_ids = inputs['input_ids'].to(device)
    attention_mask = inputs['attention_mask'].to(device)
    
    with torch.no_grad():
        outputs = model(
            input_ids=input_ids,
            attention_mask=attention_mask
            )
        
        logits = outputs.logits 
        prediction = torch.argmax(logits, dim=1).item()
        predict_prob = torch.softmax(logits, dim=1).cpu().numpy()[0]
        confidence = predict_prob[prediction]
    
    label_map = {
        0: "Fake",
        1: "Real"
    }
    
    return JSONResponse(status_code=200, content={
        "predicted_label": label_map[prediction],
        "confidence": round(float(confidence),4)
    })
        