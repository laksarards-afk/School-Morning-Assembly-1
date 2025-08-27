import os
import pygame

# Initialize pygame mixer
pygame.mixer.init()

# Path to songs folder
songs_folder = "songs"

# Get list of MP3 files
songs = [f for f in os.listdir(songs_folder) if f.endswith(".mp3")]

# Play first song
if songs:
    song_path = os.path.join(songs_folder, songs[0])
    pygame.mixer.music.load(song_path)
    pygame.mixer.music.play()
    print(f"Playing: {songs[0]}")
else:
    print("No songs found in the folder.")