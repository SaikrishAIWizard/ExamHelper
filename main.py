from gtts import gTTS
import playsound

# Open the text file and read its content
with open("telugu_text.txt", "r", encoding="utf-8") as file:
    telugu_text = file.read()

# Create TTS object for Telugu using language code 'te'
tts = gTTS(text=telugu_text, lang='te')

# Save as mp3 file
tts.save("telugu_audio.mp3")

# Play the generated audio
#playsound.playsound("telugu_audio.mp3")

import os
os.system("termux-media-player play telugu_audio.mp3")

