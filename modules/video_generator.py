import os
import numpy as np
from moviepy.editor import ImageClip, AudioFileClip
from PIL import Image, ImageDraw, ImageFont
import pyttsx3

# Generate Voice
def generate_audio(text, output_path="audio.mp3"):
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)  # smoother speed
    engine.save_to_file(text, output_path)
    engine.runAndWait()
    return output_path

# Create Gradient Background

def create_gradient_background(width, height):
    img = Image.new("RGB", (width, height))
    draw = ImageDraw.Draw(img)

    for y in range(height):
        r = int(20 + (y / height) * 30)
        g = int(30 + (y / height) * 50)
        b = int(80 + (y / height) * 100)
        draw.line([(0, y), (width, y)], fill=(r, g, b))

    return img

# Create Styled Text Frame

def create_text_image(text, width=1000, height=500):
    img = create_gradient_background(width, height)
    draw = ImageDraw.Draw(img)

    # Load font (fallback safe)
    try:
        font = ImageFont.truetype("arial.ttf", 40)
    except:
        font = ImageFont.load_default()

    # Word wrapping
    words = text.split()
    lines = []
    line = ""

    for word in words:
        if len(line + word) < 35:
            line += word + " "
        else:
            lines.append(line)
            line = word + " "
    lines.append(line)

    # Draw title
    draw.text((50, 40), "📰 AI News Update", font=font, fill=(255, 215, 0))

    # Draw text lines
    y = 120
    for l in lines:
        draw.text((50, y), l, font=font, fill=(255, 255, 255))
        y += 50

    return np.array(img)

# Main Video Generator

def generate_cinematic_video(text):
    try:
        # Step 1: Generate audio
        audio_path = generate_audio(text)

        # Step 2: Load audio
        audio = AudioFileClip(audio_path)

        # Step 3: Create styled frame
        img_array = create_text_image(text)

        # Step 4: Create video
        video_clip = ImageClip(img_array).set_duration(audio.duration)

        # Step 5: Add audio
        final_clip = video_clip.set_audio(audio)

        # Step 6: Export video
        output_path = "output_video.mp4"
        final_clip.write_videofile(output_path, fps=24)

        return output_path

    except Exception as e:
        print("Error:", e)
        return None