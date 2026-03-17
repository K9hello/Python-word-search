import os

rawData = ""
puzzle = []
wordList = []
foundletters = []
title = ""


def loadPuzzle():
    "Load puzzle from a file"
    global rawData
    try:
        if os.path.exists(title):
            with open(title, "r") as f:
                rawData = f.read()
                return True
        else:
            print("File not found, check spelling and try again.")
            return False
    except(OSError,ValueError) as e:
        print(f"Invalid file name or permission: {e}")
        return False

def splitPuzzle():
    global wordList
    "strip raw data into lines"
    dataArray = [w.strip() for w in rawData.split("\n") if w.strip()]
    for i,line in enumerate(dataArray):
        lineData = []
        if line == "WORD LIST":
            "stop adding to puzzle, add everything past 'word list' into the wordList"
            wordList = dataArray[i+1:]
            break
        for letter in line:
            if letter.isalpha():
                lineData.append(letter)
        puzzle.append(lineData)

def solvePuzzle():
    "solve the puzzle"
    for word in wordList:
        findWord(word)

def findWord(word):
    "find a word in the puzzle"
    found = False
    for y,row in enumerate(puzzle):
        for x,letter in enumerate(row):
            if word[0] == letter:
                "look further"
                if len(puzzle[y]) >= len(word) + x:
                    "word fits in horiz bounds"
                    found = lookHoriz(x+1,y,1,word)
                if len(puzzle) >= len(word) + y and not found:
                    "word fits in vert bounds"
                    found = lookVert(x,y+1,1,word)
                if len(puzzle) >= len(word) +y and len(puzzle[y]) > len(word) + x and not found:
                    "word fits in diag bounds"
                    found = lookDiag(x+1,y+1,1,word)
                if found:
                    item = [y,x,puzzle[y][x]]
                    foundletters.append(item)
                    #puzzle[y][x] = f"\033[31m{puzzle[y][x]}\033[0m"
                    return

def lookHoriz(x,y,i,word):
    "look horizontally"
    found = False
    if len(word) <= i:
        "Word found"
        return True
    if puzzle[y][x] == word[i]:
        found = lookHoriz(x+1,y,i+1,word)
        if found:
            item = [y,x,puzzle[y][x]]
            foundletters.append(item)
            #puzzle[y][x] = f"\033[31m{puzzle[y][x]}\033[0m"
    return found

def lookVert(x,y,i,word):
    "look vertically"
    found = False
    if len(word) <= i:
        "Word found"
        return True
    if puzzle[y][x] == word[i]:
        found = lookVert(x,y+1,i+1,word)
        if found:
            item = [y,x,puzzle[y][x]]
            foundletters.append(item)
            #puzzle[y][x] = f"\033[31m{puzzle[y][x]}\033[0m"
    return found

def lookDiag(x,y,i,word):
    "look vertically"
    found = False
    if len(word) <= i:
        "Word found"
        return True
    if puzzle[y][x] == word[i]:
        found = lookDiag(x+1,y+1,i+1,word)
        if found:
            item = [y,x,puzzle[y][x]]
            foundletters.append(item)
            #puzzle[y][x] = f"\033[31m{puzzle[y][x]}\033[0m"
    return found

def printSolution():
    "color the letters for the terminal output"
    for item in foundletters:
        y=item[0]
        x=item[1]
        l=item[2]
        puzzle[y][x] = f"\033[31m{l}\033[0m"
    puzzleStr = ""
    for row in puzzle:
        puzzleStr += ' '.join(row) + "\n"
    print(puzzleStr)

def saveSolution():
    "save the solution"
    for item in foundletters:
        y=item[0]
        x=item[1]
        l=item[2]
        puzzle[y][x] = l.upper()
    puzzleStr = ""
    for row in puzzle:
        puzzleStr += ' '.join(row) + "\n"
    puzzleStr += "\n\nWORD LIST\n"
    for word in wordList:
        puzzleStr += ' '.join(word) + "\n"
    try:
        filename = title.removesuffix(".txt")
        filename += "_Solution.txt"
        with open(filename,"x") as f:
            f.write(puzzleStr)
        cont = False
    except FileExistsError:
        print("file already exists would you like to overwrite it?\n"
            "Y/N")
        confirm = input().lower()
        if confirm == "y":
            with open(filename,"w") as f:
                f.write(puzzleStr)
            cont = False
    except FileNotFoundError:
        print("file not created due to invalid character in title please try again")


loaded = False
while not loaded:
    print("Enter the title of the puzzle you wish to solve")
    title = input()
    if ".txt" not in title:
        title = title + ".txt"
    loaded = loadPuzzle()
splitPuzzle()
solvePuzzle()
printSolution()
print("If you would like to save the solution to a .txt file,\n"
      "Keep in mind that the found letters will be converted to uppercase instead of showing up red as they do here\n"
      "Save to .txt file? Y/N")
ans = input()
if ans.lower() == "y":
    saveSolution()