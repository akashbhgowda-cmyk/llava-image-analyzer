import base64
import io
from PIL import Image
import os
import logging
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Check if API key is present
if not GROQ_API_KEY:
    raise ValueError("GROQ API KEY is not set in the .env file")

# Setup logger
logger = logging.getLogger(__name__)

# Initialize OpenAI client for Groq
client = OpenAI(
    api_key=GROQ_API_KEY,
    base_url="https://api.groq.com/openai/v1",
)

def process_image(image_content, query):
    try:
        # Encode the image to base64
        encoded_image = base64.b64encode(image_content).decode("utf-8")

        # Verify if it's a valid image
        try:
            img = Image.open(io.BytesIO(image_content))
            img.verify()
        except Exception as e:
            logger.error(f"Invalid image format: {str(e)}")
            return {"error": f"Invalid image format: {str(e)}"}

        # Create the messages payload with system instruction for clarity and accuracy
        system_content = (
            "You are an expert medical imaging consultant. Your task is to analyze the provided medical image "
            "and respond to the user's clinical query. "
            "1. Be precise, accurate, and use professional medical terminology. "
            "2. Provide a detailed description and analysis immediately without using a 'Findings' header. "
            "3. Use bullet points for all lists and observations. "
            "4. End with a clear 'Impression:' section if applicable. "
            "5. If the image is unclear or precludes definitive analysis, state limitations clearly."
        )

        messages = [
            {
                "role": "system",
                "content": system_content
            },
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": query},
                    {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{encoded_image}"}}
                ]
            }
        ]

        # Make API request to LLaMA models
        def make_api_request(model):
            try:
                chat_completion = client.chat.completions.create(
                    messages=messages,
                    model=model,
                    max_tokens=1000,
                )
                return chat_completion.choices[0].message.content
            except Exception as e:
                logger.error(f"Error calling model {model}: {str(e)}")
                return f"Error from {model}: {str(e)}"

        llama_response = make_api_request("meta-llama/llama-4-scout-17b-16e-instruct")
        
        # Process API responses (only keeping the detailed scout model)
        responses = {
            "llama": llama_response,
            "llava": None 
        }

        # Log responses
        if hasattr(llama_response, '__len__'):
             logger.info(f"Response from llama: {llama_response[:100]}...")

        return responses

    except Exception as e:
        logger.error(f"Unexpected error: {str(e)}")
        return {"error": f"Unexpected error: {str(e)}"}
