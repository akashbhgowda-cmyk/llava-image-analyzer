from fastapi import FastAPI, File, UploadFile, Form, HTTPException, Request
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse, JSONResponse
import uvicorn
from process_image import process_image
import logging
import os

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI()

# Path to templates directory
templates = Jinja2Templates(directory="templates")

# Check if index.html exists
if not os.path.exists("templates/index.html"):
    raise FileNotFoundError("Error: 'index.html' not found in the 'templates' directory.")

#To check the style exist
from fastapi.staticfiles import StaticFiles

# Mount static directory to serve CSS, JS, and other static files
app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    """
    Renders the main HTML page.
    """
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/upload_and_query")
async def upload_and_query(image: UploadFile = File(...), query: str = Form(...)):
    """
    Handles image upload and query to process the image using the model.
    """
    try:
        # Check if file is empty
        image_content = await image.read()
        if not image_content:
            raise HTTPException(status_code=400, detail="Empty file uploaded")

        # Process image and query using process_image()
        result = process_image(image_content, query)

        return JSONResponse(status_code=200, content=result)

    except HTTPException as he:
        logger.error(f"HTTP Exception: {str(he)}")
        raise he
    except Exception as e:
        logger.error(f"An unexpected error occurred: {str(e)}")
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")


if __name__ == "__main__":
    # Run the FastAPI server with uvicorn
    uvicorn.run(app, host="localhost", port=8000)
