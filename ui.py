from colorama import Fore,Style,init

init()

def section(title):

    print("\n"+"="*50)
    print(title.upper())
    print("="*50)


def info(msg):

    print(Fore.CYAN+msg+Style.RESET_ALL)


def success(msg):

    print(Fore.GREEN+msg+Style.RESET_ALL)


def warn(msg):

    print(Fore.YELLOW+msg+Style.RESET_ALL)


def error(msg):

    print(Fore.RED+msg+Style.RESET_ALL)


def step(msg):

    print("•",msg)


def tip():

    tips=[

    "Apply within 48 hours for best response",
    "Referrals increase response probability",
    "Analyst roles convert faster than ML roles",
    "Consistency beats mass applying"

    ]

    import random

    print("\nTip:",random.choice(tips))