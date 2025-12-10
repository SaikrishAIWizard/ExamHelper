import os
import json
from gtts import gTTS

# Step 1: Ask user to input Telugu text using Termux dialog
os.system('termux-dialog text -t "Paste your Telugu text here" > telugu_input.json')

# Step 2: Read the JSON output from the dialog
with open("telugu_input.json", "r", encoding="utf-8") as f:
    data = json.load(f)
telugu_text = data.get("text", "").strip()

if not telugu_text:
    print("No text entered. Exiting.")
    exit()

# Step 3: Save text to telugu_text.txt
with open("telugu_text.txt", "w", encoding="utf-8") as f:
    f.write(telugu_text)

# Step 4: Convert text to speech using gTTS
tts = gTTS(text=telugu_text, lang='te')
audio_file = "telugu_audio.mp3"
tts.save(audio_file)

# Step 5: Show the text before playing
print("Playing audio for the following text:\n")
print(telugu_text)
print("\n--- Playing audio ---")

# Step 6: Play audio using Termux media player
os.system(f"termux-media-player play {audio_file}")
