# Recipe OCR

Recipe OCR is a full-stack web application that extracts and structures recipe information from social media images. The application uses Optical Character Recognition (OCR) to identify recipe text from uploaded images and transforms unstructured content into a clean, organized recipe format.

The project was designed to simplify the process of saving and organizing recipes discovered on platforms such as Instagram and other image-based social media applications.

## Features

* Upload recipe images from social media posts
* Optical Character Recognition (OCR) text extraction
* Automatic parsing and structuring of recipe content
* Interactive React-based user interface
* Real-time recipe processing and display
* End-to-end image-to-recipe workflow

## Tech Stack

### Frontend

* React
* JavaScript
* HTML/CSS

### Backend

* Flask
* Python
* REST APIs

### OCR & Processing

* Tesseract OCR
* Image Processing Pipelines

## Architecture

Recipe OCR follows a client-server architecture.

1. Users upload an image containing recipe information.
2. The React frontend sends the image to the Flask backend.
3. The backend processes the image using Tesseract OCR.
4. Extracted text is parsed and organized into a structured recipe format.
5. The processed recipe data is returned to the frontend.
6. Results are displayed through an intuitive user interface.

## My Contributions

* Developed the React frontend for image uploads and recipe visualization
* Implemented Flask backend APIs for image processing workflows
* Integrated Tesseract OCR for text extraction
* Designed structured parsing logic to convert raw OCR output into usable recipe data
* Built end-to-end communication between frontend and backend services
* Tested and refined extraction accuracy across multiple recipe image formats

## Challenges

One of the primary challenges was handling inconsistent image quality and formatting across social media posts. OCR performance can vary significantly depending on image resolution, text placement, and background complexity. The project required iterative improvements to extraction and parsing logic to improve reliability.

## Future Improvements

* AI-assisted recipe parsing
* Ingredient and nutrition analysis
* Automatic recipe categorization
* Support for additional social media platforms
* Cloud deployment and persistent recipe storage
* User accounts and saved recipe collections

## Installation

1. Clone the repository
2. Install frontend dependencies
3. Install backend dependencies
4. Install Tesseract OCR
5. Start the Flask backend server
6. Start the React frontend
7. Open the application in a browser

## Educational Value

This project demonstrates full-stack development principles, OCR integration, API design, frontend development, backend processing, and practical problem-solving through software engineering.
