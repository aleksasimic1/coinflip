from coinflip import flip
heads = 0
tails = 0
while(True):
    inp = input("1 to flip, else to exit: ")
    if inp == "1":
        if flip() == True:
            heads += 1
            print("flipped heads! heads " + str(heads) + " - " + str(tails) + " tails")
        else:
            tails += 1
            print("flipped tails! heads " + str(heads) + " - " + str(tails) + " tails")
    else:
        break
        
    