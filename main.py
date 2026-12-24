import time
from datetime import datetime
from rich.console import Console
from rich.progress import track
import pygame

def alarm():
    print('⏰⏰--Alarm--⏰⏰\n')
    
    def veifier(Heure:str):
        try:
            
            heure, minute, seconde = map(int, Heure.split(':'))
            if heure in range(24) and minute in range(60) and seconde in range(60):
                Heure = datetime.strptime(Heure, '%H:%M:%S')
                heure_now = datetime.strptime(datetime.now().strftime('%H:%M:%S'), '%H:%M:%S')
                if Heure > heure_now: 
                    return True
                    
                else:
                    print('-'*50)
                    print("❌❌ L'heure est passé")
                    print('-'*50)
                    return False
            print("🫸Respecter l'heure Conventionnelle (0-24):(0-60):(0-60)🫷\n")
            return False
        except ValueError:
            print('-'*50)
            print('❌❌Réessayer❌❌($$:$$:$$)')
            print('-'*50)

            
    
    while True:
        heure_reveille = input('Entrer une heure de reveil de ce format($$:$$:$$): ')
        
        if not veifier(heure_reveille):
            continue
        break
    
    Heure = datetime.strptime(heure_reveille, '%H:%M:%S')
    heure_now = datetime.strptime(datetime.now().strftime('%H:%M:%S'), '%H:%M:%S')
    heur_r, minute_r, second_r = str(Heure - heure_now).split(':')
    
    all_seconde = int(heur_r) * 3600 + int(minute_r) * 60 + int(second_r)
    while heure_reveille != heure_now: 
        heure_now = str(datetime.strptime(datetime.strftime(datetime.now(), '%H:%M:%S'), '%H:%M:%S')).split(' ')[1]
        
        for _ in track(range(all_seconde), 'Working...'):
            time.sleep(1)
        break
    

            
                

  

    
    

def minuteur():
    print('⏳⏳--Minuteur--⏳⏳\n')
    def demande():
        
        while True:
            try:
                hour = int(input("Heure: "))
                if hour not in range(25):
                    print('Entrez une heure valide')
                    continue
                minute = int(input("Minute: "))
                if minute not in range(60):
                    print('Entrez une minute valide')
                    continue
                seconde = int(input("Seconde: "))
                if seconde not in range(60):
                    print('Entrez une seconde valide')
                    continue
                break
            except ValueError:
                print('-'*50)
                print('Entrer un nombre entier\n')
        return hour, minute, seconde
        



    hour, minute, seconde = demande()

    all_secondes = hour * 3600 + minute * 60 + seconde
    while all_secondes >= 0:
        if all_secondes == 11:
            pygame.mixer.init()
            pygame.mixer.music.load("10_secondes.wav")
            pygame.mixer.music.play()
        


        hour, reste = divmod(all_secondes, 3600)

        minute, seconde = divmod(reste, 60)
        
        print(f"{hour:02d}:{minute:02d}:{seconde:02d}")
        time.sleep(1)
        all_secondes -= 1
        
if __name__ == '__main__':
    console = Console()
    console.clear()
    print("⏲️--Bienvenue dans l'horloge--⏲️")
    while True:
        print("\nQuelle action souhaitez-vous:")
        print("1. Alarm")
        print("2. Minuteur")
        print("3. Quitter")

        choix = input('votre choix -> ')
        match choix:
            case "1":
                alarm()
                pygame.mixer.init()
                pygame.mixer.music.load("alarm.mp3")
                pygame.mixer.music.play(-1)
                while pygame.mixer.music.get_busy():
                    time.sleep(1)
                    print('Tapez (q) pour arreter la sonnerie')
                    choix = input('')
                    if choix.lower() == 'q':
                        pygame.mixer.music.stop()
                        print("Time's up")
                        break
                    print('la sonnerie continue')
            case "2":
                minuteur()
                pygame.mixer.init()
                pygame.mixer.music.load("sonnerie_minuteur.mp3")
                pygame.mixer.music.play(-1)
                while pygame.mixer.music.get_busy():
                    time.sleep(1)
                    print('Ecriver (q) pour arreter la sonnerie')
                    choix = input('')
                    if choix.lower() == 'q':
                        pygame.mixer.music.stop()
                        print("Time's up")
                        break
                    print('la sonnerie continue')
            case '3':
                break
            case _:
                print('Réessayer')
