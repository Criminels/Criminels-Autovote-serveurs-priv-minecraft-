import time, threading, schedule, webbrowser, json, os
import pyautogui
from datetime import datetime, timedelta

CONFIG_FILE = "config_vote.json"

def clear_console():
    os.system('cls' if os.name == 'nt' else 'clear')

def config():
    url = input("🔧 Entrez l’URL du site : ").strip()
    print("Ouverture du navigateur pour config…")
    webbrowser.open(url)
    time.sleep(5)

    print("Positionne ta souris sur le **1er bouton vote** pendant 5 à 10 s.")
    time.sleep(5)
    pos1 = pyautogui.position()
    print(f"Position 1 enregistrée : {pos1}")

    print("Positionne ta souris sur le **2e bouton vote** pendant 5 à 10 s.")
    time.sleep(5)
    pos2 = pyautogui.position()
    print(f"Position 2 enregistrée : {pos2}")

    with open(CONFIG_FILE, "w") as f:
        json.dump({"url": url, "pos1": [pos1.x, pos1.y], "pos2": [pos2.x, pos2.y]}, f)

    print("✅ Configuration sauvegardée. Fermeture automatique dans 5 secondes…")
    time.sleep(5)
    pyautogui.hotkey('alt', 'f4')
    time.sleep(1)
    clear_console()

def vote_process():
    try:
        with open(CONFIG_FILE) as f:
            data = json.load(f)
    except FileNotFoundError:
        print("⚠️ Configuration introuvable. Lance d’abord l’option 1.")
        return

    url = data["url"]
    pos1 = tuple(data["pos1"])
    pos2 = tuple(data["pos2"])

    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Ouverture du site…")
    webbrowser.open(url)
    time.sleep(10)

    print("👉 Se place sur le 1er bouton…")
    pyautogui.moveTo(*pos1, duration=0.5)
    time.sleep(3.5)
    pyautogui.click()
    print("Clic 1 effectué après attente.")

    time.sleep(5)

    print("👉 Se place sur le 2e bouton…")
    pyautogui.moveTo(*pos2, duration=0.5)
    time.sleep(3.5)
    pyautogui.click()
    print("Clic 2 effectué après attente.")

    print("⌛ Fermeture automatique dans 10 secondes…")
    time.sleep(10)
    pyautogui.hotkey('alt', 'f4')

    print("✅ Vote terminé.")

def next_run_time():
    return datetime.now() + timedelta(minutes=92)

def run_vote_threaded():
    vote_process()
    nxt = next_run_time()
    print(f"📅 Prochain vote prévu à : {nxt.strftime('%Y-%m-%d %H:%M:%S')}")
    schedule.clear('vote')
    schedule.every(92).minutes.do(run_vote_threaded).tag('vote')

def launch():
    run_vote_threaded()
    while True:
        schedule.run_pending()
        time.sleep(1)

def main():
    pyautogui.FAILSAFE = True
    clear_console()
    while True:
        print("\ncriminels - VOTE")
        print("[1] Configuration de l’auto vote")
        print("[2] Lancer l’auto vote (répète toutes les 1 h 32)")
        print("[3] Quitter")
        choix = input("Choix : ").strip()
        clear_console()
        if choix == "1":
            config()
        elif choix == "2":
            print("🕒 Démarrage du vote automatique…")
            launch()
        elif choix == "3":
            print("Au revoir 👋")
            break
        else:
            print("⚠️ Entrée invalide.")

if __name__ == "__main__":
    main()
