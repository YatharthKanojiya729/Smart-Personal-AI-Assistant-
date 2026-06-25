import asyncio
import edge_tts
import pygame
import time
import os


VOICE = "en-US-GuyNeural"

pygame.mixer.init()


async def generate_voice(text):

    communicate = edge_tts.Communicate(text, VOICE)

    await communicate.save("voice.mp3")


def speak(text):

    print(f"Jarvis: {text}")

    asyncio.run(generate_voice(text))

    pygame.mixer.music.load("voice.mp3")

    pygame.mixer.music.play()

    while pygame.mixer.music.get_busy():

        time.sleep(0.1)

    pygame.mixer.music.unload()

    os.remove("voice.mp3")