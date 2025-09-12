# Corn Disease Detection App

A FastAPI web application that uses AI to detect diseases in corn plants. Upload an image of a corn plant and get instant disease detection results.

## Features

- **Disease Detection**: Identifies Blight and Healthy corn plants
- **Web Interface**: Clean, responsive UI for easy image uploads
- **AI-Powered**: Uses Roboflow's inference API for accurate predictions
- **Fast Processing**: Quick analysis and results display

## Local Development

1. Clone the repository
2. Create a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the application:
   ```bash
   uvicorn main:app --reload
   ```
5. Open your browser to `http://localhost:8000`

## Deployment on Render

This app is configured for easy deployment on Render's free tier:

1. **Push to GitHub**: Make sure your code is in a GitHub repository
2. **Connect to Render**: 
   - Go to [render.com](https://render.com)
   - Create a new Web Service
   - Connect your GitHub repository
3. **Environment Variables**: Set `ROBOFLOW_API_KEY` in Render dashboard
4. **Deploy**: Render will automatically build and deploy your app

### Required Files for Render:
- `render.yaml` - Service configuration
- `requirements.txt` - Python dependencies
- `runtime.txt` - Python version specification

## Environment Variables

- `ROBOFLOW_API_KEY`: Your Roboflow API key for inference

## Tech Stack

- **Backend**: FastAPI, Python
- **Frontend**: HTML, CSS, Jinja2 templates
- **AI/ML**: Roboflow Inference SDK
- **Deployment**: Render

## Project Structure

```
cornai/
├── main.py              # FastAPI application
├── requirements.txt     # Python dependencies
├── render.yaml         # Render deployment config
├── runtime.txt         # Python version
├── static/             # CSS and static files
├── templates/          # HTML templates
├── uploads/            # Temporary upload directory
└── README.md          # This file
```
