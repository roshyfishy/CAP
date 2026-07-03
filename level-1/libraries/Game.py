# In case you are wondering why my code is so spaghetti, I'm not making new methods that I don't want the cadets to be bothered by. Wow, after pretty much finishing the code this is I think the most spaghetti code I've ever written. I apologize for anyone trying to read this, and especially to myself if I plan to update this.

import time
from libraries.text import print_vibrant_repeating_gradient

class Game:
    rowCount: int = 10
    colCount: int = 10
    rowPos: int = 9 #starting row
    colPos: int = 0 #starting col
    applePos = (9, 5)
    orangePos = (3, 5)
    bananaPos = (5, 2)
    inverted = False
    gameOver = False

    def __init__(self) -> None:
        gameBoard = []
        for i in range(self.rowCount):
            curRow = []
            for k in range(self.colCount):
                curRow.append("    ")
            gameBoard.append(curRow)
        self.gameBoard = gameBoard
        gameBoard[self.rowPos][self.colPos] = " 🙂 "
        gameBoard[self.applePos[0]][self.applePos[1]] = " 🍎 "
        gameBoard[self.orangePos[0]][self.orangePos[1]] = " 🍊 "
        gameBoard[self.bananaPos[0]][self.bananaPos[1]] = " 🍌 "

        #print board
        print("\033[1m\033[37m") #change color to white and bold
        print("---------------------------------------------------")
        for row in self.gameBoard:
            print("|", end="")
            for col in row:
                print(col + "|", end="")
            print()
            print("---------------------------------------------------")

        print("\033[0m") #reset color
        time.sleep(1)

    def moveRight(self):
        if self.gameOver:
            return
        if self.inverted:
            if self.colPos - 1 < 0:
                print("\033[1m\033[37m") #change color to white and bold
                print("---------------------------------------------------")
                for row in self.gameBoard:
                    print("|", end="")
                    for col in row:
                        print(col + "|", end="")
                    print()
                    print("---------------------------------------------------")

                print("\033[0m") #reset color
                time.sleep(.75)
                return
        elif self.colPos + 1 >= self.colCount:
            print("\033[1m\033[37m") #change color to white and bold
            print("---------------------------------------------------")
            for row in self.gameBoard:
                print("|", end="")
                for col in row:
                    print(col + "|", end="")
                print()
                print("---------------------------------------------------")

            print("\033[0m") #reset color
            time.sleep(.75)
            return
        curCell = self.gameBoard[self.rowPos][self.colPos]
        self.gameBoard[self.rowPos][self.colPos] = "    "
        if self.inverted:
            self.colPos -= 1
        else:
            self.colPos += 1
        if self.gameBoard[self.rowPos][self.colPos] == "    ":
            self.gameBoard[self.rowPos][self.colPos] = curCell
        elif self.gameBoard[self.rowPos][self.colPos] == " 🍎 ":
            self.gameBoard[self.rowPos][self.colPos] = " 😡 "
            print("\033[1m\033[31m") #change color to white and bold
            print("---------------------------------------------------")
            for row in self.gameBoard:
                print("|", end="")
                for col in row:
                    print(col + "|", end="")
                print()
                print("---------------------------------------------------")
            print("\033[0m") #reset color
            time.sleep(.5)

            print("\033[1m\033[37m") #change color to white and bold
            print("---------------------------------------------------")
            for row in self.gameBoard:
                print("|", end="")
                for col in row:
                    print(col + "|", end="")
                print()
                print("---------------------------------------------------")
            print("\033[0m") #reset color
            time.sleep(.5)

            print("\033[1m\033[31m") #change color to white and bold
            print("---------------------------------------------------")
            for row in self.gameBoard:
                print("|", end="")
                for col in row:
                    print(col + "|", end="")
                print()
                print("---------------------------------------------------")
            print("\033[0m") #reset color
            time.sleep(.5)
            self.gameBoard[self.rowPos][self.colPos] = curCell
        elif self.gameBoard[self.rowPos][self.colPos] == " 🍊 ":
            self.gameBoard[self.rowPos][self.colPos] = " 😖 "
            self.inverted = True
            print("\033[1m\033[32m") #change color to white and bold
            print("---------------------------------------------------")
            for row in self.gameBoard:
                print("|", end="")
                for col in row:
                    print(col + "|", end="")
                print()
                print("---------------------------------------------------")
            print("\033[0m") #reset color
            time.sleep(.5)

            print("\033[1m\033[37m") #change color to white and bold
            print("---------------------------------------------------")
            for row in self.gameBoard:
                print("|", end="")
                for col in row:
                    print(col + "|", end="")
                print()
                print("---------------------------------------------------")
            print("\033[0m") #reset color
            time.sleep(.5)

            print("\033[1m\033[32m") #change color to white and bold
            print("---------------------------------------------------")
            for row in self.gameBoard:
                print("|", end="")
                for col in row:
                    print(col + "|", end="")
                print()
                print("---------------------------------------------------")
            print("\033[0m") #reset color
            time.sleep(.5)
            self.gameBoard[self.rowPos][self.colPos] = " 🙃 "
        elif self.gameBoard[self.rowPos][self.colPos] == " 🍌 ":
            self.gameBoard[self.rowPos][self.colPos] = " 😄 "
            self.inverted = False
            print("\033[1m\033[33m") #change color to white and bold
            print("---------------------------------------------------")
            for row in self.gameBoard:
                print("|", end="")
                for col in row:
                    print(col + "|", end="")
                print()
                print("---------------------------------------------------")
            print("\033[0m") #reset color
            time.sleep(.5)

            print("\033[1m\033[37m") #change color to white and bold
            print("---------------------------------------------------")
            for row in self.gameBoard:
                print("|", end="")
                for col in row:
                    print(col + "|", end="")
                print()
                print("---------------------------------------------------")
            print("\033[0m") #reset color
            time.sleep(.5)

            print("\033[1m\033[33m") #change color to white and bold
            print("---------------------------------------------------")
            for row in self.gameBoard:
                print("|", end="")
                for col in row:
                    print(col + "|", end="")
                print()
                print("---------------------------------------------------")
            print("\033[0m") #reset color
            time.sleep(.5)
            self.gameBoard[self.rowPos][self.colPos] = " 🙂 "

        #print board
        print("\033[1m\033[37m") #change color to white and bold
        print("---------------------------------------------------")
        for row in self.gameBoard:
            print("|", end="")
            for col in row:
                print(col + "|", end="")
            print()
            print("---------------------------------------------------")

        print("\033[0m") #reset color

        time.sleep(.75)
        if not self.gameBoard[self.applePos[0]][self.applePos[1]] == " 🍎 " and not self.gameBoard[self.orangePos[0]][self.orangePos[1]] == " 🍊 " and not self.gameBoard[self.bananaPos[0]][self.bananaPos[1]] == " 🍌 ":
            print_vibrant_repeating_gradient()
            print_vibrant_repeating_gradient("(Dining Table Conquered)")
            self.gameOver = True
    
    def moveUp(self):
        if self.gameOver:
            return
        if self.inverted:
            if self.rowPos + 1 >= self.rowCount:
                print("\033[1m\033[37m") #change color to white and bold
                print("---------------------------------------------------")
                for row in self.gameBoard:
                    print("|", end="")
                    for col in row:
                        print(col + "|", end="")
                    print()
                    print("---------------------------------------------------")

                print("\033[0m") #reset color

                time.sleep(.75)
                return
        else:
            if self.rowPos - 1 < 0:
                print("\033[1m\033[37m") #change color to white and bold
                print("---------------------------------------------------")
                for row in self.gameBoard:
                    print("|", end="")
                    for col in row:
                        print(col + "|", end="")
                    print()
                    print("---------------------------------------------------")

                print("\033[0m") #reset color

                time.sleep(.75)
                return
        curCell = self.gameBoard[self.rowPos][self.colPos]
        self.gameBoard[self.rowPos][self.colPos] = "    "
        if self.inverted:
            self.rowPos += 1
        else:
            self.rowPos -= 1
        if self.gameBoard[self.rowPos][self.colPos] == "    ":
            self.gameBoard[self.rowPos][self.colPos] = curCell
        elif self.gameBoard[self.rowPos][self.colPos] == " 🍎 ":
            self.gameBoard[self.rowPos][self.colPos] = " 😡 "
            print("\033[1m\033[31m") #change color to white and bold
            print("---------------------------------------------------")
            for row in self.gameBoard:
                print("|", end="")
                for col in row:
                    print(col + "|", end="")
                print()
                print("---------------------------------------------------")
            print("\033[0m") #reset color
            time.sleep(.5)

            print("\033[1m\033[37m") #change color to white and bold
            print("---------------------------------------------------")
            for row in self.gameBoard:
                print("|", end="")
                for col in row:
                    print(col + "|", end="")
                print()
                print("---------------------------------------------------")
            print("\033[0m") #reset color
            time.sleep(.5)

            print("\033[1m\033[31m") #change color to white and bold
            print("---------------------------------------------------")
            for row in self.gameBoard:
                print("|", end="")
                for col in row:
                    print(col + "|", end="")
                print()
                print("---------------------------------------------------")
            print("\033[0m") #reset color
            time.sleep(.5)
            self.gameBoard[self.rowPos][self.colPos] = curCell
        elif self.gameBoard[self.rowPos][self.colPos] == " 🍊 ":
            self.gameBoard[self.rowPos][self.colPos] = " 😖 "
            self.inverted = True
            print("\033[1m\033[32m") #change color to white and bold
            print("---------------------------------------------------")
            for row in self.gameBoard:
                print("|", end="")
                for col in row:
                    print(col + "|", end="")
                print()
                print("---------------------------------------------------")
            print("\033[0m") #reset color
            time.sleep(.5)

            print("\033[1m\033[37m") #change color to white and bold
            print("---------------------------------------------------")
            for row in self.gameBoard:
                print("|", end="")
                for col in row:
                    print(col + "|", end="")
                print()
                print("---------------------------------------------------")
            print("\033[0m") #reset color
            time.sleep(.5)

            print("\033[1m\033[32m") #change color to white and bold
            print("---------------------------------------------------")
            for row in self.gameBoard:
                print("|", end="")
                for col in row:
                    print(col + "|", end="")
                print()
                print("---------------------------------------------------")
            print("\033[0m") #reset color
            time.sleep(.5)
            self.gameBoard[self.rowPos][self.colPos] = " 🙃 "
        elif self.gameBoard[self.rowPos][self.colPos] == " 🍌 ":
            self.gameBoard[self.rowPos][self.colPos] = " 😄 "
            self.inverted = False
            print("\033[1m\033[33m") #change color to white and bold
            print("---------------------------------------------------")
            for row in self.gameBoard:
                print("|", end="")
                for col in row:
                    print(col + "|", end="")
                print()
                print("---------------------------------------------------")
            print("\033[0m") #reset color
            time.sleep(.5)

            print("\033[1m\033[37m") #change color to white and bold
            print("---------------------------------------------------")
            for row in self.gameBoard:
                print("|", end="")
                for col in row:
                    print(col + "|", end="")
                print()
                print("---------------------------------------------------")
            print("\033[0m") #reset color
            time.sleep(.5)

            print("\033[1m\033[33m") #change color to white and bold
            print("---------------------------------------------------")
            for row in self.gameBoard:
                print("|", end="")
                for col in row:
                    print(col + "|", end="")
                print()
                print("---------------------------------------------------")
            print("\033[0m") #reset color
            time.sleep(.5)
            self.gameBoard[self.rowPos][self.colPos] = " 🙂 "

        #print board
        print("\033[1m\033[37m") #change color to white and bold
        print("---------------------------------------------------")
        for row in self.gameBoard:
            print("|", end="")
            for col in row:
                print(col + "|", end="")
            print()
            print("---------------------------------------------------")

        print("\033[0m") #reset color

        time.sleep(.75)
        if not self.gameBoard[self.applePos[0]][self.applePos[1]] == " 🍎 " and not self.gameBoard[self.orangePos[0]][self.orangePos[1]] == " 🍊 " and not self.gameBoard[self.bananaPos[0]][self.bananaPos[1]] == " 🍌 ":
            print_vibrant_repeating_gradient()
            print_vibrant_repeating_gradient("(Dining Table Conquered)")
            self.gameOver = True








"""
emojis = [
    ["😀", "😃", "😄", "😁", "😆", "😅", "😂", "🤣", "😊", "😇"],
    ["🙂", "🙃", "😉", "😌", "😍", "🥰", "😘", "😗", "😙", "😚"],
    ["😋", "😛", "😝", "😜", "🤪", "🤨", "🧐", "🤓", "😎", "🤩"],
    ["🥳", "😏", "😒", "😞", "😔", "😟", "😕", "🙁", "☹️", "😣"],
    ["😖", "😫", "😩", "🥺", "😭", "😤", "😠", "😡", "🤬", "🤯"],
    ["👍", "👎", "👌", "🤌", "👏", "🙌", "🤝", "🙏", "💪", "🫶"],
    ["👀", "👁️", "🧠", "🫀", "💀", "👻", "🤖", "👽", "👾", "😺"],
    ["🐶", "🐱", "🐭", "🐹", "🐰", "🦊", "🐻", "🐼", "🐨", "🐯"],
    ["🐸", "🐵", "🐔", "🐧", "🐦", "🐤", "🦄", "🐝", "🐛", "🦋"],
    ["🍎", "🍌", "🍇", "🍓", "🍒", "🍑", "🍍", "🥝", "🍉", "🍊"],
    ["🍔", "🍟", "🍕", "🌭", "🥪", "🌮", "🍿", "🍩", "🍪", "🍫"],
    ["⚽", "🏀", "🏈", "⚾", "🎾", "🏐", "🎮", "🎲", "🎯", "🎳"],
    ["🚗", "✈️", "🚀", "🚲", "🛴", "🚢", "🚉", "🚦", "🛣️", "🧭"],
    ["🔥", "⭐", "🌟", "✨", "⚡", "💥", "🌈", "☀️", "🌙", "🌧️"],
    ["❤️", "🧡", "💛", "💚", "💙", "💜", "🖤", "🤍", "🤎", "💔"]
]

"""