# AI-Powered Birthday Card Generator

This project is a web-based application that generates personalized meme-style birthday cards using AI. It leverages Hugging Face's Stable Diffusion model to create unique background images (e.g., festive scenes with cats, dogs, or custom themes) and overlays personalized text messages. The app is built with Flask for the backend, providing a simple HTML form for user input, and runs locally without needing external API keys.

The core functionality includes AI image generation via Stable Diffusion, dynamic text sizing to ensure visibility (covering ~30-40% of the card height), and downloadable PNG outputs. It's ideal for creating fun, customized birthday greetings.

## Features
- AI-generated backgrounds using Stable Diffusion (local inference).
- Personalized name and message overlay with dynamic font sizing.
- Customizable prompts for themes (e.g., cats, dogs, Transformers).
- Simple web interface for easy card creation and download.
- Stroke-enhanced text for better visibility on varied backgrounds.

## Libraries Used
This project relies on the following Python libraries:
- **Flask**: For building the web server and handling requests.
- **Pillow (PIL)**: For image manipulation and text overlay.
- **Torch**: As the backend for machine learning operations.
- **Diffusers**: Hugging Face library for Stable Diffusion pipelines.
- **Transformers**: Hugging Face library for model handling.
- **Accelerate**: For optimized model inference (e.g., GPU acceleration).

## Requirements
- Python 3.8 or higher.
- GPU recommended for faster image generation (CPU fallback available but slower).
- Optional: A custom font file (e.g., `impact.ttf`) for meme-style text.

## Setup
1. Clone the repository:
2. Install dependencies (as above).
3. (Optional) Place a font file like `impact.ttf` in the project directory.
4. (Optional) Customize the `ai_prompt` in `backend.py` for different image styles.

## How to Run
1. Run the Flask app:
2. Open `http://127.0.0.1:5000` in your browser.
3. Enter the name and message, then submit to generate and download the card.

Note: The first run downloads the Stable Diffusion model, which may take time.

## Usage
- Access the web form and input details.
- The app generates a unique AI image and adds text.
- Download the PNG file directly.

## Example Code (backend.py)
For the full code, see `backend.py` in the repository. Here's a snippet of the core function:
