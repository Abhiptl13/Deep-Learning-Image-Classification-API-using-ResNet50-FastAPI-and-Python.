# Name : Abhi Ketankumar Patel
# Student ID : 2431401

from fastapi import FastAPI, UploadFile, File
from tensorflow.keras.applications.resnet50 import ResNet50, preprocess_input, decode_predictions
from tensorflow.keras.preprocessing import image
import numpy as np
from PIL import Image

app = FastAPI()

# Loading pretrained ResNet50 model (ImageNet)
model = ResNet50(weights="imagenet")

def prepare(img):
    img = img.resize((224, 224))            
    x = image.img_to_array(img)             
    x = np.expand_dims(x, axis=0)           
    x = preprocess_input(x)                
    return x

@app.post("/classify")
def classify(image_file: UploadFile = File(...)):

    try:
        img = Image.open(image_file.file).convert("RGB")
    except:
        return {"error": "Could not read image."}

    x = prepare(img)
    preds = model.predict(x)
    decoded = decode_predictions(preds, top=3)[0]

    results = []
    for cls_id, cls_name, prob in decoded:
        results.append({
            "class_id": cls_id,
            "class_name": cls_name,
            "probability": float(prob)
        })

    return {
        "filename": image_file.filename,
        "predictions": results
    }