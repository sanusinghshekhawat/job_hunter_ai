from colorama import Fore,Style,init

init()

def header():

    print("\n"+"="*60)
    print("JOB HUNTER AI".center(60))
    print("="*60)


def section(title):

    print("\n"+"-"*50)
    print(title)
    print("-"*50)


def step(msg):

    print(Fore.CYAN+"[→] "+msg+Style.RESET_ALL)


def success(msg):

    print(Fore.GREEN+"[✓] "+msg+Style.RESET_ALL)


def warn(msg):

    print(Fore.YELLOW+"[!] "+msg+Style.RESET_ALL)


def error(msg):

    print(Fore.RED+"[✗] "+msg+Style.RESET_ALL)


def stat(label,value):

    print(f"{label}: {value}")