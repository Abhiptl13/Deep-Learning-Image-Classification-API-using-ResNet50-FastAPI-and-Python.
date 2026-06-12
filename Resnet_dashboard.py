# Name : Abhi Ketankumar Patel
# Student ID : 2431401
 
import streamlit as st
import requests
from PIL import Image

# URL of the FastAPI endpoint (Question 1)
API_URL = "http://localhost:8000/classify"


st.title("Image Classification using ResNet50")

uploaded = st.file_uploader("Upload an image", type=["jpg", "jpeg", "png"])

if uploaded:
    img = Image.open(uploaded)

    st.markdown("### Uploaded Image")
    st.image(img, caption="Preview", use_container_width=True)

    if st.button("Classify Image"):
        uploaded.seek(0) 
        
        files = {
            "image_file": (uploaded.name, uploaded, uploaded.type)
        }

        try:
            response = requests.post(API_URL, files=files)
        except:
            st.error("Could not connect to API. Make sure the FastAPI server is running.")
        else:
            if response.status_code == 200:
                data = response.json()
                preds = data["predictions"]

                st.markdown("---")
                st.title("Predictions")

                for p in preds:
                    st.markdown(
                        f"""
                        <div style="
                            border: 1px solid #ddd;
                            padding: 10px;
                            border-radius: 8px;
                            margin-bottom: 8px;
                            background-color: #f9f9f9;
                        ">
                            <b>Class:</b> {p['class_name']} <br>
                            <b>Probability:</b> {p['probability']:.4f}
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

            else:
                st.error("API returned an error.")
