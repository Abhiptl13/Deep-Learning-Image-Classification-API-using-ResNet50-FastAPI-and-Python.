# Deep Learning Image Classification API using ResNet50

## Project Overview

This project is a production-oriented image classification system built using **TensorFlow/Keras**, **ResNet50**, and **FastAPI**. The application leverages a pre-trained ResNet50 Convolutional Neural Network (CNN) model to perform real-time image recognition and classification across thousands of object categories.

The system exposes a RESTful API that accepts image uploads, processes them through the deep learning pipeline, and returns top predictions with confidence scores. A dashboard interface is also provided to simplify interaction with the model and demonstrate end-to-end deployment of a computer vision solution.

This project demonstrates practical applications of Deep Learning, Computer Vision, API Development, and Model Deployment using modern Python technologies.

---

## Objectives

* Build an image classification system using a state-of-the-art CNN architecture.
* Deploy the model through a FastAPI backend.
* Provide real-time predictions through API endpoints.
* Demonstrate integration between AI models and web services.
* Create a foundation for future production deployment.

---

## Features

### Deep Learning

* Pre-trained ResNet50 model from TensorFlow/Keras
* Image preprocessing and normalization
* Top-K prediction generation
* Confidence score reporting

### API Development

* FastAPI-based REST API
* Automatic Swagger documentation
* JSON response formatting
* Error handling and validation

### Dashboard Integration

* User-friendly image upload interface
* Instant prediction display
* Real-time model interaction

### Software Engineering

* Modular project structure
* Scalable architecture
* Dependency management
* Clean and maintainable codebase

---

## Technology Stack

| Category             | Technologies          |
| -------------------- | --------------------- |
| Programming Language | Python                |
| Deep Learning        | TensorFlow, Keras     |
| Computer Vision      | ResNet50              |
| API Framework        | FastAPI               |
| Server               | Uvicorn               |
| Data Processing      | NumPy                 |
| Image Processing     | Pillow                |
| Frontend Interface   | Dashboard Application |

---

## Model Architecture

The project uses **ResNet50**, a 50-layer deep residual neural network introduced by Microsoft Research.

Key advantages of ResNet50:

* Residual Learning Framework
* High ImageNet Accuracy
* Efficient Feature Extraction
* Strong Transfer Learning Performance
* Widely Used in Production AI Systems

The model is pre-trained on the ImageNet dataset containing over one million images and 1,000 object categories.

---

## Project Structure

```text
image-classification-api-resnet50/
│
├── Resnet_api.py
├── Resnet_dashboard.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/image-classification-api-resnet50.git
cd image-classification-api-resnet50
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Running the API

Start the FastAPI server:

```bash
uvicorn Resnet_api:app --reload
```

Server URL:

```text
http://127.0.0.1:8000
```

Swagger Documentation:

```text
http://127.0.0.1:8000/docs
```

---

## Example Workflow

1. User uploads an image.
2. Image is preprocessed and resized.
3. ResNet50 extracts image features.
4. Deep learning model generates predictions.
5. API returns the most likely classes with confidence scores.
6. Dashboard displays the results.

---

## Future Enhancements

* Custom model training on domain-specific datasets
* Docker containerization
* Cloud deployment (AWS, Azure, GCP)
* User authentication and authorization
* Prediction history database
* Batch image processing
* Model performance monitoring
* CI/CD pipeline integration

---

## Learning Outcomes

Through this project, the following skills were developed:

* Deep Learning Model Integration
* Computer Vision Applications
* FastAPI Backend Development
* REST API Design
* Image Processing Techniques
* Model Deployment Concepts
* Software Architecture Design
* Python Application Development

---

## Author

**Abhi Patel**

Artificial Intelligence & Machine Learning Student

Montreal, Quebec, Canada

---

## License

This project is intended for educational, research, and portfolio purposes.
