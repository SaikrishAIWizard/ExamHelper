import easyocr
import os
from google import genai


def extract_text_easyocr(image_path):
    """
    Extracts text from an image using EasyOCR, which is strong for
    both printed and handwritten text.
    """
    # Initialize the reader. 'en' is for English. Use gpu=True if you have CUDA enabled.
    reader = easyocr.Reader(['en'], gpu=True) 

    # Read the text from the image
    # detail=0 returns only the text string, without bounding box coordinates.
    results = reader.readtext(image_path, detail=0) 

    # Join the list of extracted text lines into a single string
    extracted_text = '\n'.join(results)
    
    return extracted_text

# --- Example Usage ---
image_file = 'your_handwritten_image.jpeg' # Replace with your image file name/path

# NOTE: You must provide a real image file for this to run.
# Extracted text will be:
extracted_handwritten_text = extract_text_easyocr(image_file)
print(f"\n--- Extracted Text (EasyOCR) from {image_file} ---")
print(extracted_handwritten_text)
print("--------------------------------------------------\n")


# =====================================================================
# ⚠️ STEP 1: Replace this placeholder with your actual Gemini API Key
# =====================================================================
GEMINI_API_KEY = "AIzaSyA0U7WCcuxuBLJ05NWE0SgVlnB2xinmkHM"

# --- Configuration ---
try:
    # Pass the API key directly to the client constructor
    client = genai.Client(api_key=GEMINI_API_KEY)
except Exception as e:
    print(f"ERROR: Could not initialize Gemini Client. Check your API key. Details: {e}")
    exit()

MODEL_NAME = 'gemini-2.5-flash' 

# ---------------------------------------------------------------------
# STEP 3: Define the Full Prompt for Translation
# ---------------------------------------------------------------------
translation_instruction = "Translate this text to very easy and simple Telugu."

# Combine the instruction and the text data into the final prompt
full_prompt = f"""
{translation_instruction}

---
Text to Translate:
{extracted_handwritten_text}
---
"""

# ---------------------------------------------------------------------
# STEP 4: Send the Translation Request to the Gemini API
# ---------------------------------------------------------------------
print("--- Sending text to Gemini for Telugu translation... ---")

try:
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=full_prompt
    )

    # ---------------------------------------------------------------------
    # STEP 5: Print the Translated Text
    # ---------------------------------------------------------------------
    print("\n=============================================")
    print("      Translated Text (Very Simple Telugu)")
    print("=============================================")
    print(response.text)
    print("=============================================")

except Exception as e:
    print(f"An error occurred while calling the Gemini API: {e}")