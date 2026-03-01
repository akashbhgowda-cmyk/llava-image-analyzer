# Large Language and Vision Assistant for Biomedicine

## 1. Abstract
The **Large Language and Vision Assistant for Biomedicine** is an AI-powered diagnostic support tool designed to assist healthcare professionals and students in analyzing medical imagery. By leveraging state-of-the-art Large Multimodal Models (LMMs), specifically Groq-hosted Llama models, the application provides real-time radiological interpretation and detailed clinical analysis of uploaded medical scans (e.g., X-rays, MRIs, CT scans) based on user queries.

This report outlines the technical specifications, architectural design, and operational workflow of the developed application.

## 2. Key Features
*   **Intelligent Image Analysis**: Capable of processing various medical image formats to identify anomalies, structures, and potential pathologies.
*   **Interactive Clinical Querying**: Users can pose specific questions (e.g., "Is there a fracture in this X-ray?") to guide the AI's analysis.
*   **Real-time Processing**: Powered by high-speed inference APIs (Groq), delivering analysis in seconds.
*   **Professional Reporting**: Generates structured outputs using medical terminology, bullet points for clarity, and clear "Impression" sections.
*   **Modern User Interface**: A responsive, glassmorphism-inspired web interface featuring drag-and-drop file upload, live previews, and health awareness tips.

## 3. System Requirements

### 3.1 Hardware Requirements
*   **Processor**: Any modern dual-core processor or better (Client-side).
*   **RAM**: 4GB minimum recommended for smooth browser performance.
*   **Network**: Active high-speed internet connection (Required for communicating with the Groq API).

### 3.2 Software Requirements
*   **Operating System**: Database-agnostic; runs on Windows, macOS, or Linux.
*   **Runtime Environment**: Python 3.8 or higher.
*   **Web Browser**: Latest version of Google Chrome, Mozilla Firefox, or Microsoft Edge.
*   **Code Editor** (Optional): VS Code or PyCharm for code modifications.

### 3.3 External API Dependencies
*   **Groq Cloud API**: Essential for powering the Llama-3.2-Vision model. A valid API key is required.

## 4. Technical Architecture

### 4.1 Backend Infrastructure
*   **Framework**: FastAPI (Python) - chosen for its high performance and native support for asynchronous operations.
*   **Server**: Uvicorn - an ASGI server implementation for lightning-fast application serving.
*   **Image Processing**: 
    *   `Pillow (PIL)`: Handles image validation and format verification.
    *   `Base64`: Encoding layer to prepare images for API transmission.
*   **AI Integration**:
    *   **Provider**: Groq API (OpenAI client compatibility).
    *   **Model**: Llama-3.2-Vision (configured as `llama-4-scout-17b-16e-instruct`).
    *   **System Prompting**: Custom-engineered system instructions ensure the model acts as an "expert medical imaging consultant," strictly adhering to professional reporting standards.

### 4.2 Frontend Interface
*   **Structure**: Semantic HTML5 with Jinja2 templating for server-side rendering.
*   **Styling**: Custom CSS variables for consistent theming, implementing a "dark mode" aesthetic with glassmorphism effects (`.glass-panel`) and responsive grid layouts.
*   **Interactivity**: Vanilla JavaScript handles asynchronous (`fetch` API) form submissions, preventing page reloads and managing loading states (spinners).

## 5. Operational Workflow

1.  **Upload**: The user selects or drags a medical image file into the "Diagnostic Imagery" zone. A client-side preview is immediately rendered.
2.  **Context**: The user inputs a clinical question or specific area of interest into the "Clinical Context" text area.
3.  **Submission**: Upon clicking "Generate Analysis", the frontend wraps the image and text into a `FormData` object and posts it to the `/upload_and_query` endpoint.
4.  **Processing (Server-Side)**:
    *   The backend validates the file presence and format.
    *   The image is converted to a base64 string.
    *   A payload containing the system prompt, user query, and image data is sent to the Groq API.
5.  **Inference**: The Llama model analyzes the visual features against the query and returns a text response.
6.  **Display**: The backend returns the text as JSON. The frontend updates the "Detailed Analysis" section dynamically without refreshing the page.

## 6. Installation & Deployment Guide

### Prerequisites
*   Python 3.8+
*   A valid Groq API Key

### Setup Steps
1.  **Clone the Repository**:
    Extract the project files to a local directory.

2.  **Environment Configuration**:
    Create a `.env` file in the root directory:
    ```env
    GROQ_API_KEY=your_api_key_here
    ```

3.  **Install Dependencies**:
    Execute the following command to install required packages:
    ```bash
    pip install -r requirements.txt
    ```

4.  **Run the Application**:
    Start the local development server:
    ```bash
    python app.py
    ```
    *The server will typically start at `http://localhost:8000`.*

## 7. Future Enhancements
To further elevate the project's capability, the following features are recommended for future development stages:
*   **DICOM Support**: Native handling of `.dcm` files used in clinical radiology.
*   **PDF Export**: Functionality to download the analysis and image as a formal medical report.
*   **Multi-Model Verification**: Integrating a secondary model to "second opinion" the findings for higher accuracy.
*   **User Authentication**: Secure login for medical professionals to save patient history.

---
*Report generated for the Large Language and Vision Assistant for Biomedicine.*
