# backend.py
# Updated Flask backend for personalized meme-style birthday cards.
# Now uses Hugging Face's Stable Diffusion (via diffusers library) for generating the background image.
# This runs locally without needing an API key, but requires a GPU for faster generation (e.g., via CUDA).
# Install required libraries: pip install flask pillow torch diffusers transformers accelerate
# Run this with: python backend.py
# Then visit http://127.0.0.1:5000 in your browser.

from flask import Flask, request, send_file
from PIL import Image, ImageDraw, ImageFont
import io
import torch
from diffusers import StableDiffusionPipeline

app = Flask(__name__)

# Load the Stable Diffusion model (this may take time on first run as it downloads the model)
pipe = StableDiffusionPipeline.from_pretrained("runwayml/stable-diffusion-v1-5", torch_dtype=torch.float16)
pipe = pipe.to("cuda" if torch.cuda.is_available() else "cpu")  # Use GPU if available, else CPU (slower)

def create_birthday_card(name, message, font_path=None, text_color=(255, 255, 255)):
    try:
        # Generate AI background using Stable Diffusion
        ai_prompt = f"A fun, meme-style birthday scene with cats and dogs celebrating, colorful and festive"
        img = pipe(ai_prompt, guidance_scale=7.5).images[0]
        draw = ImageDraw.Draw(img)
        image_width, image_height = img.size

        # Combine name and message
        full_message = f"Happy Birthday, {name}!\n{message}"

        # Function to compute text block height with given font size
        def text_block_height(font, text):
            bbox = font.getbbox(text)
            return bbox[3] - bbox[1]

        # Find max font size so that combined text height covers ~35% height of image, capped at 150
        max_font_size = 150
        min_font_size = 20
        font_size = max_font_size
        while font_size >= min_font_size:
            try:
                font = ImageFont.truetype(font_path, font_size) if font_path else ImageFont.load_default()
            except IOError:
                print("Warning: Font file not found. Using default font.")
                font = ImageFont.load_default()

            height = text_block_height(font, full_message)
            if height <= image_height * 0.35:
                break
            font_size -= 5

        # Get text bounding box
        text_bbox = draw.textbbox((0, 0), full_message, font=font)
        text_width = text_bbox[2] - text_bbox[0]
        text_height = text_bbox[3] - text_bbox[1]

        # Calculate text position (centered at the bottom)
        text_x = (image_width - text_width) // 2
        text_y = image_height - text_height - 20  # 20 pixels from the bottom

        # Add text to the image with stroke for visibility
        draw.text((text_x, text_y), full_message, fill=text_color, font=font, align="center", stroke_width=3, stroke_fill=(0, 0, 0))

        # Save to bytes for sending as file
        img_byte_arr = io.BytesIO()
        img.save(img_byte_arr, format='PNG')
        img_byte_arr.seek(0)
        return img_byte_arr

    except Exception as e:
        print(f"An error occurred: {e}")
        return None

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        name = request.form.get('name')
        message = request.form.get('message')
        img_byte_arr = create_birthday_card(name, message, font_path='impact.ttf')  # Specify a font if available
        if img_byte_arr:
            return send_file(img_byte_arr, mimetype='image/png', as_attachment=True, download_name='ai_generated_card.png')
        else:
            return "Error generating card", 500
    return '''
    <!doctype html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <title>Hugging Face AI Birthday Card Generator</title>
        <style>
            body { font-family: Arial, sans-serif; background-color: #f0f0f0; text-align: center; padding: 50px; }
            form { background: white; padding: 20px; border-radius: 8px; display: inline-block; box-shadow: 0 0 10px rgba(0,0,0,0.1); }
            input, button { margin: 10px; padding: 10px; width: 80%; }
            button { background-color: #4CAF50; color: white; border: none; cursor: pointer; }
            button:hover { background-color: #45a049; }
        </style>
    </head>
    <body>
        <h1>Create Your AI-Generated Meme-Style Birthday Card with Hugging Face</h1>
        <form method="post">
            <label for="name">Enter the birthday person's name:</label><br>
            <input type="text" id="name" name="name" required><br>
            <label for="message">Enter a personalized message:</label><br>
            <input type="text" id="message" name="message" required value="Hope you have a fantastic day!"><br>
            <button type="submit">Generate AI Card</button>
        </form>
    </body>
    </html>
    '''

if __name__ == '__main__':
    app.run(debug=True)