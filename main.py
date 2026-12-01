room = 'starting'
coins = 0 #tries
game_running = True
while game_running:
    #plan: games
    if room == 'starting':
        coins +=1
        print("Who wrote Fur Elise? Ludwig van Beethoven (1) or Wolfgang Amadeus Mozart(2)?")

        answer = input("1-2: ")

        if answer == "1":
            room = "correct1"
        elif answer == "2":
            room = "wrong"
        else:
            print("Invalid input entered")
    elif room == "correct1":
        coins+=1
        print("Who wrote Clair de Lune? Frederic Chopin (1) or Claude Debussy (2)")

        answer = input("1-2: ")

        if answer=="2":
            room="correct2"
        elif answer == "1":
            room = "wrong"
        else:
            print("Invalid input entered")
    elif room == "correct2":
        coins+=1
        print("Who wrote Nocturne in E-flat Major, Op. 9, No. 2? Frederic Chopin (1) or Franz Liszt (2)")

        answer = input("1-2: ")

        if answer=="1":
            room="correct3"
        elif answer == "2":
            room = "wrong"
        else:
            print("Invalid input entered")
    elif room== "correct3":
        coins +=1
        if(coins==3):
            print("Good job! You know your composers!")
            game_running=False
        else:
            print("Now you learned some famous composers and their pieces. You're welcome to play again to try to get them in one go!")
            print("Do you want to play again?")
            answer = input("1-2: ")
            if answer == "1":
                room = "starting"
            elif answer == "2":
                print("Goodbye!")
                game_running= False
            else:     
                print("Invalid input entered")

    elif room == "wrong":
        print("You matched the wrong composer! Do you want to go back to the beginning and try again (1) or end the game (2)?")
        answer = input("1-2: ")
        if answer == "1":
            room = "starting"
        elif answer == "2":
            print("Goodbye!")
            game_running= False
        else:     
            print("Invalid input entered")

