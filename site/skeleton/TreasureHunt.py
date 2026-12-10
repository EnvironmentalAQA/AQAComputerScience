# Practice skeleton program TH: "Treasure Hunt" - written for this revision site (not AQA material).
# Python 3. Run it, play a few games, then answer the Section C and D questions on it.
import random

GRID_SIZE = 6
MAX_DIGS = 10
HIGH_SCORE_FILE = "highscores.txt"


class Cell:
    def __init__(self):
        self._HasTreasure = False
        self._Dug = False

    def PlaceTreasure(self):
        self._HasTreasure = True

    def HasTreasure(self):
        return self._HasTreasure

    def Dig(self):
        self._Dug = True
        return self._HasTreasure

    def IsDug(self):
        return self._Dug

    def GetSymbol(self, Reveal):
        if self._Dug and self._HasTreasure:
            return "$"
        elif self._Dug:
            return "x"
        elif Reveal and self._HasTreasure:
            return "T"
        else:
            return "."


class TrapCell(Cell):
    def __init__(self):
        super().__init__()

    def Dig(self):
        self._Dug = True
        return False

    def GetSymbol(self, Reveal):
        if self._Dug or Reveal:
            return "!"
        return "."


class Grid:
    def __init__(self, Size, NumberOfTreasures, NumberOfTraps):
        self.__Size = Size
        self.__Cells = []
        for Row in range(Size):
            NewRow = []
            for Column in range(Size):
                NewRow.append(Cell())
            self.__Cells.append(NewRow)
        self.__TreasureLocations = []
        while len(self.__TreasureLocations) < NumberOfTreasures:
            Row = random.randint(0, Size - 1)
            Column = random.randint(0, Size - 1)
            if not self.__Cells[Row][Column].HasTreasure():
                self.__Cells[Row][Column].PlaceTreasure()
                self.__TreasureLocations.append((Row, Column))
        TrapsPlaced = 0
        while TrapsPlaced < NumberOfTraps:
            Row = random.randint(0, Size - 1)
            Column = random.randint(0, Size - 1)
            if not self.__Cells[Row][Column].HasTreasure() and not isinstance(self.__Cells[Row][Column], TrapCell):
                self.__Cells[Row][Column] = TrapCell()
                TrapsPlaced += 1

    def GetSize(self):
        return self.__Size

    def DigAt(self, Row, Column):
        return self.__Cells[Row][Column].Dig()

    def IsTrap(self, Row, Column):
        return isinstance(self.__Cells[Row][Column], TrapCell)

    def AlreadyDug(self, Row, Column):
        return self.__Cells[Row][Column].IsDug()

    def DistanceToNearest(self, Row, Column):
        Nearest = -1
        for Location in self.__TreasureLocations:
            if not self.__Cells[Location[0]][Location[1]].IsDug():
                Distance = abs(Location[0] - Row) + abs(Location[1] - Column)
                if Nearest == -1 or Distance < Nearest:
                    Nearest = Distance
        return Nearest

    def Display(self, Reveal):
        print("   " + " ".join(str(Column) for Column in range(self.__Size)))
        for Row in range(self.__Size):
            Line = str(Row) + "  "
            for Column in range(self.__Size):
                Line += self.__Cells[Row][Column].GetSymbol(Reveal) + " "
            print(Line)


class Game:
    def __init__(self, PlayerName):
        self.__PlayerName = PlayerName
        self.__Grid = Grid(GRID_SIZE, 3, 2)
        self.__DigsLeft = MAX_DIGS
        self.__Found = 0
        self.__Score = 0

    def __GetCoordinate(self, Prompt):
        Value = -1
        while Value < 0 or Value >= self.__Grid.GetSize():
            try:
                Value = int(input(Prompt))
            except ValueError:
                print("Please enter a whole number.")
        return Value

    def PlayTurn(self):
        self.__Grid.Display(False)
        print("Digs left:", self.__DigsLeft, " Treasure found:", self.__Found)
        Row = self.__GetCoordinate("Row: ")
        Column = self.__GetCoordinate("Column: ")
        if self.__Grid.AlreadyDug(Row, Column):
            print("You have already dug there.")
            return
        self.__DigsLeft -= 1
        if self.__Grid.IsTrap(Row, Column):
            self.__Grid.DigAt(Row, Column)
            print("A trap! You lose two extra digs.")
            self.__DigsLeft -= 2
        elif self.__Grid.DigAt(Row, Column):
            self.__Found += 1
            self.__Score += 10 * (self.__DigsLeft + 1)
            print("Treasure!")
        else:
            print("Nothing here. The nearest treasure is", self.__Grid.DistanceToNearest(Row, Column), "squares away.")

    def Play(self):
        while self.__DigsLeft > 0 and self.__Found < 3:
            self.PlayTurn()
        self.__Grid.Display(True)
        print(self.__PlayerName, "found", self.__Found, "treasure(s) and scored", self.__Score)
        SaveScore(self.__PlayerName, self.__Score)


def SaveScore(Name, Score):
    with open(HIGH_SCORE_FILE, "a") as ScoreFile:
        ScoreFile.write(Name + "," + str(Score) + "\n")


def ShowHighScores():
    Scores = []
    try:
        with open(HIGH_SCORE_FILE) as ScoreFile:
            for Line in ScoreFile:
                Parts = Line.strip().split(",")
                Scores.append((Parts[0], int(Parts[1])))
    except FileNotFoundError:
        print("No scores yet.")
        return
    for Count in range(len(Scores) - 1):
        for Index in range(len(Scores) - 1 - Count):
            if Scores[Index][1] < Scores[Index + 1][1]:
                Scores[Index], Scores[Index + 1] = Scores[Index + 1], Scores[Index]
    for Name, Score in Scores[:5]:
        print(Name, Score)


def Main():
    Choice = ""
    while Choice != "3":
        print("1. Play  2. High scores  3. Quit")
        Choice = input("> ")
        if Choice == "1":
            Name = input("Your name: ")
            NewGame = Game(Name)
            NewGame.Play()
        elif Choice == "2":
            ShowHighScores()


if __name__ == "__main__":
    Main()
