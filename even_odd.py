#Programm palub kasutajal sisestada arvu. Kasutaja sisestab arvu.
#Programm määrab, kas arv on paaris või paaritu, ja annab vastava tagasiside.

#Modulus (%)

from colorama import Fore,Style
n=int(input("Sisesta täisarv: "))
# if n % 2 == 0:
#     print("See on paarisarv")
# else:
#     print("See on paaritu arv")

#Ternary operator

#print("See on paarisarv" if n % 2 == 0 else "See on paaritu arv")

match n % 2:
    case 0:
        print(Fore.GREEN + "See on paarisarv" + Style.RESET_ALL)
    case _:
        print(Fore.BLUE + "See on paaritu arv" + Style.RESET_ALL)



