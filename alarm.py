import os
os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = "1"

import datetime
import time
import pygame

def set_alarm(alarm):
    print(f"Alarm set for {alarm}")
    sound_file="mymusic.mp3"
    is_running=True

    while is_running:
        current_time=datetime.datetime.now().strftime("%H:%M:%S")
        print(current_time)

        if current_time == alarm:
          print("Wake Up 🛌")
          
          pygame.mixer.init()
          pygame.mixer.music.load(sound_file)
          pygame.mixer.music.play()
          
          while pygame.mixer.music.get_busy():
              time.sleep(1)


          is_running=False
 
        time.sleep(1)

if __name__ == "__main__":
    alarm=input("Enter the alarm time (HH:MM:SS): ")
    set_alarm(alarm)