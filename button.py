import serial
import os
import webbrowser
import time
import winsound

# ⚙️ Connect to your Arduino port (check it in Arduino IDE > Tools > Port)
arduino = serial.Serial('COM5', 9600)
time.sleep(3)  # wait for Arduino to reboot

print("Ready! Press your buttons on Arduino...")

while True:
    if arduino.in_waiting > 0:
        cmd = arduino.readline().decode('utf-8').strip()
        print("Received:", cmd)

        if cmd == "youtube":
            # Open your playlist
            webbrowser.open("https://www.youtube.com/watch?v=sKJvJCsey84&list=RDGMEMYH9CUrFO7CfLJpaD7UR85wVMsKJvJCsey84&start_radio=1")
            winsound.Beep(800, 150)  # short beep

        elif cmd == "calculator":
            os.system("calc.exe")
            winsound.Beep(1000, 150)

        else:
            print("Unknown command:", cmd)
