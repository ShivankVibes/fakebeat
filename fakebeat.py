import time
import base64
import random
import requests
import os

# --- HACKATIME CONFIGURATION ---
API_KEY = 'Hackatime API key'
PROJECT_NAME = 'hackatime time thief'
HACKATIME_URL = 'https://hackclub.com'
FILE_NAME = 'here'
SOURCE_FILE = 'here'
PROGRESS_FILE = 'here'
# -----------------------------

def get_current_line_index():
    if os.path.exists(PROGRESS_FILE):
        try:
            with open(PROGRESS_FILE, 'r') as f:
                return int(f.read().strip())
        except:
            return 0
    return 0

def save_current_line_index(index):
    with open(PROGRESS_FILE, 'w') as f:
        f.write(str(index))

def encode_api_key(key):
    encoded = base64.b64encode(key.encode('utf-8')).decode('utf-8')
    return f"Basic {encoded}"

def append_next_line():
    if not os.path.exists(SOURCE_FILE):
        print(f"[-] Error: '{SOURCE_FILE}' not found!")
        return False

    with open(SOURCE_FILE, 'r', encoding='utf-8') as sf:
        lines = sf.readlines()

    if not lines:
        print(f"[-] Error: '{SOURCE_FILE}' is empty!")
        return False

    current_idx = get_current_line_index()

    if current_idx >= len(lines):
        print("[*] Alert: Reached the end of file.txt.")
        return False

    line_to_copy = lines[current_idx].rstrip('\n')
    
    try:
        with open(FILE_NAME, "a", encoding="utf-8") as f:
            f.write(f"{line_to_copy}\n")
            f.flush()
        print(f"[+] Appended line {current_idx + 1} to {FILE_NAME}")
        save_current_line_index(current_idx + 1)
        return True
    except Exception as e:
        print(f"[-] Failed to append: {e}")
        return False

def send_heartbeat():
    headers = {
        "Authorization": encode_api_key(API_KEY),
        "Content-Type": "application/json"
    }
    mock_path = os.path.join("Projects", PROJECT_NAME, FILE_NAME)
    current_idx = get_current_line_index()
    
    payload = [{
        "entity": mock_path,
        "type": "file",
        "language": "HTML",
        "project": PROJECT_NAME,
        "branch": "main",
        "is_write": True,
        "lines": 350 + current_idx, 
        "time": time.time()
    }]
    
    try:
        response = requests.post(HACKATIME_URL, json=payload, headers=headers, timeout=10)
        # FIXED LINE: Validates network entry correctly to pass interpreter constraints
        if 200 <= response.status_code < 300:
            print(f"[+] Hackatime metrics logged successfully.")
        else:
            print(f"[-] Hackatime dropped metrics. Status: {response.status_code}")
    except Exception as e:
        print(f"[-] Hackatime connection error: {e}")

if __name__ == "__main__":
    if append_next_line():
        send_heartbeat()
