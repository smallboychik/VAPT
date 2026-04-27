import os
import time
C = "\033[96m" # Cyan
Y = "\033[93m" # Yellow
G = "\033[92m" # Green
R = "\033[91m" # Red
RESET = "\033[0m"

def logo():
    print(f"""{C}
░▒▓█▓▒░░▒▓█▓▒░░▒▓██████▓▒░░▒▓███████▓▒░▒▓████████▓▒░ 
░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░ ░▒▓█▓▒░     
 ░▒▓█▓▒▒▓█▓▒░░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░ ░▒▓█▓▒░     
 ░▒▓█▓▒▒▓█▓▒░░▒▓████████▓▒░▒▓███████▓▒░  ░▒▓█▓▒░     
  ░▒▓█▓▓█▓▒░ ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░        ░▒▓█▓▒░     
  ░▒▓█▓▓█▓▒░ ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░        ░▒▓█▓▒░     
   ░▒▓██▓▒░  ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░        ░▒▓█▓▒░
    {RESET}""")

def run_cmd(cmd):
    os.system(cmd)
    input(f"\n{G}Task finished. Press Enter to return...{RESET}")

def main():
    while True:
        os.system('clear')
        logo()
        print(f"{Y}--- VAPT: VISUAL APT HELPER ---{RESET}")
        print("1. Software (btop, kitty, cava)")
        print("2. Desktop Environments (DE)")
        print("3. Window Managers (WM)")
        print("4. System Maintenance")
        print("q. Exit")

        choice = input(f"\n{C}vapt > {RESET}").strip().lower()

        if choice == '1':
            os.system('clear')
            logo()
            print(f"{Y}--- Software ---{RESET}\n1. btop\n2. kitty\n3. cava\n4. Back")
            s_choice = input(f"\n{C}select > {RESET}")
            if s_choice == '1': run_cmd("sudo apt install -y btop")
            elif s_choice == '2': run_cmd("sudo apt install -y kitty")
            elif s_choice == '3': run_cmd("sudo apt install -y cava")

        elif choice == '2':
            os.system('clear')
            logo()
            print(f"{Y}--- Desktop Environments ---{RESET}")
            print("1. GNOME\n2. KDE Plasma\n3. XFCE\n4. Cosmic\n5. Back")
            de_choice = input(f"\n{C}select > {RESET}")
            if de_choice == '1': run_cmd("sudo apt install -y gnome-shell")
            elif de_choice == '2': run_cmd("sudo apt install -y kde-standard")
            elif de_choice == '3': run_cmd("sudo apt install -y xfce4")
            elif de_choice == '4': run_cmd("sudo apt install -y cosmic-desktop")

        elif choice == '4':
            print(f"{G}Cleaning and Updating...{RESET}")
            run_cmd("sudo apt update && sudo apt upgrade -y && sudo apt autoremove")

        elif choice == 'q':
            print(f"{R}Shutting down VAPT...{RESET}")
            break

if __name__ == "__main__":
    main()

