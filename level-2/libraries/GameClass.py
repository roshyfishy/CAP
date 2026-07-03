# Slightly cleaned up spaghetti lol

import time
from libraries.text import print_vibrant_repeating_gradient, printCheese

class Game:
    rowCount: int = 7
    colCount: int = 20
    rowPos: int = 6 #starting row
    colPos: int = 0 #starting col
    gameOver = False
    DEFAULTSPACE = "    "
    character = " 🙂 "
    HIDDEN = " ⬜ "
    WALL = " 🧱 "
    SKULL = " 💀 "
    BOMB = " 💣 "
    EXPLOSION = " 💥 "
    ENEMY = " 👽 "
    KEY = " 🗝️  "
    DOOR = " 🚪 "
    doubleMoveCooldown = 0
    hasBomb = False
    bombPos = None
    bombTimer = 3
    hasKey = False
    hasWon = False

    maxColReached = 0
    dashes = ""
    for i in range(colCount + 1 + len(DEFAULTSPACE) * colCount):
        dashes += "-"

    def __init__(self) -> None:
        gameBoard = []
        for i in range(self.rowCount):
            curRow = []
            for k in range(self.colCount):
                curRow.append(self.DEFAULTSPACE)
            gameBoard.append(curRow)
        self.gameBoard = gameBoard
        positions = [
            (self.rowPos, self.colPos, self.character),
            (5, 0, self.WALL),
            (5, 1, self.WALL),
            (6, 1, self.WALL),
            (0, 4, self.WALL),
            (1, 4, self.WALL),
            (2, 4, self.WALL),
            (3, 4, self.WALL),
            (4, 4, self.WALL),
            (5, 4, self.WALL),
            (6, 4, self.WALL),
            (0, 5, self.WALL),
            (1, 5, self.WALL),
            (2, 5, self.WALL),
            (3, 5, self.WALL),
            (4, 5, self.WALL),
            (5, 5, self.WALL),
            (6, 5, self.WALL),
            (1, 3, self.BOMB),
            (0, 8, self.ENEMY),
            (0, 10, self.ENEMY),
            (1, 9, self.ENEMY),
            (1, 10, self.ENEMY),
            (2, 8, self.ENEMY),
            (2, 9, self.ENEMY),
            (3, 8, self.ENEMY),
            (3, 10, self.ENEMY),
            (4, 9, self.ENEMY),
            (5, 8, self.ENEMY),
            (6, 10, self.ENEMY),
            (5, 9, self.ENEMY),
            (6, 9, self.ENEMY),
            (4, 10, self.ENEMY),
            (3, 9, self.KEY),
            (0, 7, self.BOMB),
            (0, 14, self.WALL),
            (0, 15, self.WALL),
            (0, 16, self.WALL),
            (0, 17, self.WALL),
            (0, 18, self.WALL),
            (0, 19, self.WALL),
            (1, 14, self.WALL),
            (1, 15, self.WALL),
            (1, 16, self.WALL),
            (1, 17, self.WALL),
            (1, 18, self.WALL),
            (1, 19, self.WALL),
            (2, 14, self.WALL),
            (2, 15, self.WALL),
            (2, 16, self.WALL),
            (2, 17, self.WALL),
            (2, 18, self.WALL),
            (2, 19, self.WALL),
            (3, 14, self.DOOR),
            (4, 14, self.WALL),
            (4, 15, self.WALL),
            (4, 16, self.WALL),
            (4, 17, self.WALL),
            (4, 18, self.WALL),
            (4, 19, self.WALL),
            (5, 14, self.WALL),
            (5, 15, self.WALL),
            (5, 16, self.WALL),
            (5, 17, self.WALL),
            (5, 18, self.WALL),
            (5, 19, self.WALL),
            (6, 14, self.WALL),
            (6, 15, self.WALL),
            (6, 16, self.WALL),
            (6, 17, self.WALL),
            (6, 18, self.WALL),
            (6, 19, self.WALL),
        ]
        
        for position in positions:
            gameBoard[position[0]][position[1]] = position[2]
        self.printBoard(1)
    
    def printBoard(self, sleep=.75, color="\033[37m"):
        if not self.hasWon:
            print("\033[1m" + color) #change color to white and bold
            print(self.dashes)
            for row in range(self.rowCount):
                print("|", end="")
                for col in range(self.colCount):
                    if (col >= self.maxColReached + 4):
                        print(self.HIDDEN, end="")
                    else:
                        print(self.gameBoard[row][col], end="")
                    print("|", end="")
                print()
                print(self.dashes)

            print("\033[0m") #reset color
            time.sleep(sleep)
            return
        self.gameBoard[self.rowPos][self.colPos] = self.DEFAULTSPACE
        print("\033[1m" + color) #change color to white and bold
        print(self.dashes)
        for row in range(self.rowCount):
            print("|", end="")
            for col in range(self.colCount):
                print(self.gameBoard[row][col], end="")
                print("|", end="")
                if row == 3 and col == 19:
                    print(" 🙂", end="")
            print()
            print(self.dashes)

        print("\033[0m") #reset color
        time.sleep(sleep)
        return


    def update(self):
        if self.doubleMoveCooldown > 0:
            self.doubleMoveCooldown -= 1
        if self.bombPos is not None:
            self.bombTimer -= 1
        if self.bombPos is not None and self.bombTimer == 0:
            self.blowUp()


    def blowUp(self):
        if self.bombPos is None or self.bombTimer != 0:
            return
        bombRowStart = self.bombPos[0] - 1
        bombColStart = self.bombPos[1] - 1
        killCheck = False
        
        for row in range(bombRowStart, bombRowStart + 3):
            for col in range(bombColStart, bombColStart + 3):
                if self.gameBoard[row][col] == self.character:
                    killCheck = True
                self.gameBoard[row][col] = self.EXPLOSION
                    
        if killCheck:
            self.death("bomb", "Exploded by bomb!")
            return
        
        self.printBoard()
        for row in range(bombRowStart, bombRowStart + 3):
            for col in range(bombColStart, bombColStart + 3):
                self.gameBoard[row][col] = self.DEFAULTSPACE

        self.printBoard()

        self.bombTimer = 4
        self.bombPos = None



    
    def move(self, spaceRow, spaceCol):
        moveSpace = self.gameBoard[spaceRow][spaceCol]
        if moveSpace == self.DEFAULTSPACE or moveSpace == self.BOMB or moveSpace == self.KEY or moveSpace == self.DOOR:
            if moveSpace == self.BOMB:
                self.hasBomb = True
                self.bombPos = None
                self.bombTimer = 4
            elif moveSpace == self.KEY:
                self.hasKey = True
            elif moveSpace == self.DOOR:
                if not self.hasKey:
                    return
            self.gameBoard[self.rowPos][self.colPos] = self.DEFAULTSPACE
            self.gameBoard[spaceRow][spaceCol] = self.character
            self.rowPos = spaceRow
            self.colPos = spaceCol
            self.maxColReached = max(self.maxColReached, self.colPos)
        elif moveSpace == self.ENEMY:
            self.death()
        else:
            return
        
        self.printBoard()
        self.update()
        
    def bomb(self, direction: str):
        if (self.gameOver):
            return
        if (not self.hasBomb):
            self.printError("bomb", "Attempted to place bomb but had no bomb!")
            return
        if direction == "up":
            if self.rowPos - 1 >= 0 and self.gameBoard[self.rowPos - 1][self.colPos] == self.DEFAULTSPACE:
                self.gameBoard[self.rowPos - 1][self.colPos] = self.BOMB
                self.bombPos = (self.rowPos - 1,self.colPos)
            else:
                self.printError("bomb", "Unable to place bomb up!")
                return
        elif direction == "right":
            if self.colPos + 1 < self.colCount and self.gameBoard[self.rowPos][self.colPos + 1] == self.DEFAULTSPACE:
                self.gameBoard[self.rowPos][self.colPos + 1] = self.BOMB
                self.bombPos = (self.rowPos,self.colPos + 1)
            else:
                self.printError("bomb", "Unable to place bomb right!")
                return
        elif direction == "down":
            if self.rowPos + 1 < self.rowCount and self.gameBoard[self.rowPos + 1][self.colPos] == self.DEFAULTSPACE:
                self.gameBoard[self.rowPos + 1][self.colPos] = self.BOMB
                self.bombPos = (self.rowPos + 1,self.colPos)
            else:
                self.printError("bomb", "Unable to place bomb down!")
                return
        elif direction == "left":
            if self.colPos - 1 >= 0 and self.gameBoard[self.rowPos][self.colPos - 1] == self.DEFAULTSPACE:
                self.gameBoard[self.rowPos][self.colPos - 1] = self.BOMB
                self.bombPos = (self.rowPos,self.colPos - 1)
            else:
                self.printError("bomb", "Unable to place bomb left!")
                return
        else:
            self.printError("bomb", "Invalid direction for bomb!")
            return

        self.printBoard()
        self.hasBomb = False

        self.update()

        
    def win(self):
        self.hasWon = True
        self.printBoard()
        if self.hasKey:
            print_vibrant_repeating_gradient()
        else:
            printCheese()
        self.gameOver = True
        
    
    def death(self, function=None, errorMessage=None):
        self.gameBoard[self.rowPos][self.colPos] = self.SKULL
        self.printBoard(.5, "\033[31m")
        self.printBoard(.5)
        self.printBoard(.5, "\033[31m")
        self.printBoard(.5)
        self.printBoard(.5, "\033[31m")
        self.printBoard(.5)
        if function is not None and errorMessage is not None:
            self.printError(function, errorMessage)
        self.gameOver = True
        


    def moveRight(self, doubleMove=False):
        if self.gameOver:
            return
        if (doubleMove):
            if self.doubleMoveCooldown == 0:
                if self.colPos + 2 < self.colCount:
                    self.move(self.rowPos, self.colPos + 2)
                else:
                    self.win()
                self.doubleMoveCooldown = 3
            else:
                self.death("moveRight", "Double moved within 3 moves!")
                return
        elif (self.colPos + 1 < self.colCount):
            self.move(self.rowPos, self.colPos + 1)
        else:
            self.win()
        
        

    def moveLeft(self, doubleMove=False):
        if self.gameOver:
            return
        if (doubleMove):
            if self.doubleMoveCooldown == 0:
                if self.colPos - 2 >= 0:
                    self.move(self.rowPos, self.colPos - 2)
                self.doubleMoveCooldown = 3
            else:
                self.death("moveLeft", "Double moved within 3 moves!")
                return
        elif (self.colPos - 1 >= 0):
            self.move(self.rowPos, self.colPos - 1)
        

    
    def moveUp(self, doubleMove=False):
        if self.gameOver:
            return
        if (doubleMove):
            if self.doubleMoveCooldown == 0:
                if self.rowPos - 2 >= 0:
                    self.move(self.rowPos - 2, self.colPos)
                self.doubleMoveCooldown = 3
            else:
                self.death("moveUp", "Double moved within 3 moves!")
                return
        elif (self.rowPos - 1 >= 0):
            self.move(self.rowPos - 1, self.colPos)
        
    
    def moveDown(self, doubleMove=False):
        if self.gameOver:
            return
        if (doubleMove):
            if self.doubleMoveCooldown == 0:
                if self.rowPos + 2 < self.rowCount:
                    self.move(self.rowPos + 2, self.colPos)
                self.doubleMoveCooldown = 3
            else:
                self.death("moveDown", "Double moved within 3 moves!")
                return
        elif (self.rowPos + 1 < self.rowCount):
            self.move(self.rowPos + 1, self.colPos)
        



    def printError(self, function, errorMessage):
        print("Traceback (most recent call last):")
        print("  File \"level-2.py\", in " + function)
        print("Runtime error: " + errorMessage)
        self.gameOver = True