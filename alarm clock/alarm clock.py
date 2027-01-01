from playsound3 import playsound
import time


CLEAR_AND_RETURN = "\r\033[k"


def alarm(seconds):
    time_elapsed = 0
    
    while time_elapsed < seconds:
        time.sleep(1)
        time_elapsed += 1

        time_left = seconds - time_elapsed
        minutes_left = time_left // 60
        seconds_left = time_left % 60

        print(f"{CLEAR_AND_RETURN}Alarm will ring in:{minutes_left:02d}:{seconds_left:02d}",
              end="", flush=True)

    playsound('alarm sound.mp3')

minutes = int(input("How many minutes to wait? "))
seconds = int(input("How many seconds to wait? "))
total_seconds = minutes * 60 + seconds
alarm(10)

