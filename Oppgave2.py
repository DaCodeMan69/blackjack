import random
from operator import truediv

import blackjack_module as bjm

kortstokk=bjm.get_new_shuffled_deck()

dealer_hand=[]
player_hand=[]

# Hoved loop for at det skal være enkelt med flere spiller eller avslutning.

while True:
    bjm.del_ut_start_kort_spiller(player_hand, kortstokk)

    bjm.del_ut_start_kort_dealer(dealer_hand, kortstokk)
    print("Kortene har blitt delt ut")
    print(f"Spilleren dro {player_hand[0]} and {player_hand[1]}")
    print(f"Dealeren dro {dealer_hand[0]}")

    verdi_spiller = bjm.calculate_hand_value(player_hand)
    verdi_dealer = bjm.calculate_hand_value(dealer_hand)
    print(f"Verdien av spiller kort er: {verdi_spiller}")
    print(f"Verdien av dealer kort er: {verdi_dealer} ")

    if verdi_spiller == 21:
        print("Du har fått black jack!")

    hit_eller_stand = input("Vil du hitte eller stå?\n 1- Hit \n 2- Stå")

#Hvis valget til spiller er 2 - Stå, så sjekker den verdien til dealer og hvis den er under 17 så hitter dealer til den får 17 eller høyere.
    if hit_eller_stand == "2":
        while verdi_dealer < 17:
            bjm.hit(dealer_hand, kortstokk)
            verdi_dealer = bjm.calculate_hand_value(dealer_hand)
            print(f"Dealer: {dealer_hand} with a total value of {verdi_dealer}")
            print(f"spiller: {player_hand} with a total value of {verdi_spiller}")
        if verdi_dealer > 21:
            print("Dealer har over 21 og bustet --> spiller vinner")
        else:
            bjm.print_result(verdi_dealer, verdi_spiller)

#Hvis valget til spiller er hit, så kalles hit funksjonen, også blir spiller gitt valg om den vil hitte igjen om spiller ikke har bustet.
    if hit_eller_stand == "1":
        while verdi_spiller < 21:
            print("Spilleren valtge å hitte!")
            bjm.hit(player_hand, kortstokk)
            verdi_spiller = bjm.calculate_hand_value(player_hand)
            print(f"Spilleren dro {player_hand[-1]} \nDin nye hånd består av {player_hand[0]},{player_hand[1]} og {player_hand[2]}\nNy verdi: {verdi_spiller} ")
            if verdi_spiller > 21:
                print("Spilleren  har over 21 og bustet --> spiller taper")
            if verdi_spiller < 21:
                hitte_igjen = input("Vil du hitte eller stå?\n1 - Hit\n2 - Stå")
                if hitte_igjen == "2":
                    while verdi_dealer < 17:
                        bjm.hit(dealer_hand, kortstokk)
                        verdi_dealer = bjm.calculate_hand_value(dealer_hand)
                        print(f"Dealer: {dealer_hand} with a total value of {verdi_dealer}")
                        print(f"spiller: {player_hand} with a total value of {verdi_spiller}")
                    if verdi_dealer > 21:
                        print("Dealer har over 21 og bustet --> spiller vinner")
                    else:
                        bjm.print_result(verdi_dealer, verdi_spiller)
                    break

 #spør om bruker vil spille igjen, om spiller vil så tømmes hender og hovedstokken fylles opp og stokkes om.
    # Hvis spiller ikke vil spille så exiter programmet
    spill_igjen=input("Vil du spille igjen?\n1 - ja\n2 - nei")
    if spill_igjen=="2":
        exit()
    else:
        player_hand=[]
        dealer_hand=[]
        kortstokk=bjm.get_new_shuffled_deck()










