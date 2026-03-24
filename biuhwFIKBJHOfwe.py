# 1. Gör ett valfritt program som suddar skärmen med os.system(‘cls’) vid flera tillfällen. Du kan även uppdatera ett gammalt program

# import os

# my_list = ["Sak_1", "Sak_2", "Sak_3"]

# def clear_screen():
#     os.system('cls') 

# def write_list():
#     print("----- DIN LISTA -----")
#     for i, item in enumerate(my_list, 1):
#         print(f"{i}. {item}")
#     print("---------------------")

# while True:
#     clear_screen()
#     write_list()
    
#     print("\nSkriv en ny sak (eller skriv 'exit' för att avsluta)")
#     new_item = input("Ny sak: ")
    
#     if new_item.lower() == "exit":
#         clear_screen()
#         print("Programmet avslutas...")
#         break
    
#     my_list.append(new_item)
    
#     clear_screen()
#     print("Saken har lagts till!")
#     input("Tryck Enter för att fortsätta...")

# 2. Använd sleep()-kommandot i valfritt projekt och spara som nytt filnamn sleep() används när du vill att programmet väntar innan det fortsätter

# import time
# import os

# my_list = ["Sak_1", "Sak_2", "Sak_3"]

# def clear_screen():
#     os.system('cls') 

# def write_list():
#     print("----- DIN LISTA -----")
#     for i, item in enumerate(my_list, 1):
#         print(f"{i}. {item}")
#     print("---------------------")

#     while True:
#         clear_screen()
#         time.sleep(4)
#         write_list()
#         time.sleep(4)

# 3. Gör ett välkomstprogram som väntar på en knapptryckning (utan ENTER) innan det avslutas getwch()

# import os
# from msvcrt import getwch

# os.system('cls')

# print("VÄLKOMMEN TILL PROGRAMMET")
# print("\nTryck på valfri tangent för att avsluta...")

# getwch()

# os.system('cls')
# print("Programmet avslutas...")

# 4. Gör en modul som ändrar färg (kolla projekt här på CR)
# from colors import bcolors
# import os

# os.system("cls")

# print(bcolors.RED + "Välkommen!" + bcolors.DEFAULT)


# 5. Skapa ett färgstarkt program som använder färg samt något mer du lärt dig (se colors.txt nedan)
# from colors import bcolors
# import os
# from msvcrt import getwch   # För Windows

# def clear_screen():
#     os.system("cls")   # Byt till "clear" på Mac/Linux

# colors = [
#     bcolors.RED,
#     bcolors.YELLOW,
#     bcolors.GREEN,
#     bcolors.BLUE,
#     bcolors.PURPLE
# ]

# clear_screen()
# print("Tryck på valfri tangent för att byta färg.")
# print("Tryck på q för att avsluta.\n")

# i = 0

# while True:
#     clear_screen()
#     print(colors[i] + "Välkommen!" + bcolors.DEFAULT)
    
#     key = getwch()   # Väntar på tangent utan ENTER
    
#     if key.lower() == "q":
#         break
    
#     i = (i + 1) % len(colors)   # Går vidare till nästa färg

# clear_screen()
# print("Programmet avslutas...")

# 6. Uppdatera gärna något annat gammalt program med getwch() och färger!
# from colors import bcolors
# import os
# from msvcrt import getwch

# def clear_screen():
#     os.system("cls")   # Byt till "clear" på Mac/Linux

# print(bcolors.BOLD + "Välkommen till quizet om programmeringens historia!" + bcolors.DEFAULT)
# print("Svara genom att trycka a, b eller c.\n")

# poäng = 0

# frågor = [
#     {
#         "fråga": "Fråga 1: Vem räknas som världens första programmerare?",
#         "alternativ": ["a) Ada Lovelace", "b) Grace Hopper", "c) Margaret Hamilton"],
#         "rätt": "a"
#     },
#     {
#         "fråga": "Fråga 2: Vilket årtionde byggdes de första datorerna?",
#         "alternativ": ["a) 1920-talet", "b) 1940-talet", "c) 1960-talet"],
#         "rätt": "b"
#     },
#     {
#         "fråga": "Fråga 3: Vem utvecklade programmeringsspråket COBOL?",
#         "alternativ": ["a) Steve Jobs", "b) Grace Hopper", "c) Bill Gates"],
#         "rätt": "b"
#     },
#     {
#         "fråga": "Fråga 4: Vilken NASA-programmerare bidrog till månlandningen?",
#         "alternativ": ["a) Ada Lovelace", "b) Margaret Hamilton", "c) Alan Turing"],
#         "rätt": "b"
#     },
#     {
#         "fråga": "Fråga 5: Vilka två företag låg bakom PC-revolutionen?",
#         "alternativ": ["a) Apple och Microsoft", "b) Google och Facebook", "c) IBM och Nokia"],
#         "rätt": "a"
#     }
# ]

# for f in frågor:
#     clear_screen()
    
#     print(bcolors.CYAN + f["fråga"] + bcolors.DEFAULT)
#     for alt in f["alternativ"]:
#         print(alt)
    
#     print("\nTryck a, b eller c:")
#     svar = getwch().lower()   # Ingen ENTER
    
#     if svar == f["rätt"]:
#         print(bcolors.GREEN + "\nRätt!" + bcolors.DEFAULT)
#         poäng += 1
#     else:
#         print(bcolors.RED + f"\nFel! Rätt svar är {f['rätt']}." + bcolors.DEFAULT)
    
#     print("\nTryck valfri tangent för nästa fråga...")
#     getwch()

# clear_screen()
# print(bcolors.BOLD + "Quizet är slut!" + bcolors.DEFAULT)
# print(f"Du fick {poäng} av {len(frågor)} poäng.")


# 7. ÖVERKURS: Skapa en egen modul och importera till ett program

