from words import *
import random


class Game:
    def __init__(self):
        self.words = advanced_adj_en
        self.meaning = advanced_adj_bn


    def round(self):
        num = [random.randint(1,len(self.words)-1) for _ in range(3)]
        english = [self.words[i] for i in num]
        bangla = [self.meaning[i] for i in num]

        print(f"{english}")


        shuffled = [random.choice(bangla) for i in range(3)]
        print(shuffled)

        ans = int(input("Bangla words serial :"))

        ans = [str(ans) for _ in range(3)]

        result = [shuffled[i] for i in ans]

        if result == bangla:
            return True










    def play(self):
        while True:
            self.round()

game = Game()

if __name__ == "__main__":
    game.play()