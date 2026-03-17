wordList = []
longestword = 0
usedletters = []
puzzlegrid = []
gridsize = 0 #assigned 1 less than true size to account for 0 index
import random



def inputWords():
    print("Input words to be used in the puzzle\n"
          "Words may only contain alphabetic characters, numbers and symbols will not be accepted\n"
          "Input each word on a single line, pressing enter to continue to the next\n"
          "To load words from a words.txt file, press 1\n"
          "Otherwise press X when done inputting words")
    cont = True
    while(cont):
        word = input().lower()
        if word == "1":

            #load from a file

            print("To load from a file, ensure that words.txt is in the same directory\n"
                  "The words need to be separated by commas with no non-alphabetic characters\n"
                  "Press any key to continue")
            x=input()
            loadWords()
            if len(wordList) < 1:
                print("An error occurred when viewing words.txt\n"
                      "Please check the words.txt file and try again or enter the words manually")
            else:
                cont = False
        elif word == "x":
            
            #done inputting words

            if len(wordList) < 1:
                print("Please input at least 1 word")
            else:
                cont = False
        else:

            #confirm valid word

            checkWord(word)
    wordList.sort(key=len, reverse=True)

def loadWords():
    """Load comma-separated words from a wards.txt file"""
    try:
        with open("words.txt", "r") as file:
            content = file.read().strip()  # Read the whole file and remove leading/trailing spaces
            words = [w.strip().lower() for w in content.split(",") if w.strip()]
            for word in words:
                checkWord(word)
    except FileNotFoundError:
        print(f"File words.txt not found.")

def checkWord(word):
    global longestword
    if not word.isalpha():
        print(f"only use words with alphabetic characters, no spaces\n'{word}' not included")
    else:
        #check duplicates
        if word not in wordList:
            wordList.append(word)
            #add used letters
            for letter in word:
                if letter not in usedletters:
                    usedletters.append(letter)
            #check longest word
            if len(word) > longestword:
                longestword = len(word)
        else:
            print(f"{word} is alreadly in the word list")

def createGrid():
    global puzzlegrid
    global gridsize
    margin = chooseDiff()
    #may change the 2 from margin/2 to alter the difficulties
    gridsize = max(longestword + margin, int(len(wordList) * (margin/2))+1) #add 1 to account for rounding down
    puzzlegrid = [["0" for _ in range(gridsize)] for _ in range(gridsize)]
    gridsize = gridsize-1 #minus 1 to account for 0 index later

def chooseDiff():
    """Selects the margin to be used in creating the grid. Higher difficulty = higher margin"""
    print("What difficulty would you like?\n1. Easy\n2. Medium\n3. Hard")
    while True:
        choice = input()
        #may change the margin here to alter difficulties
        match(choice):
            case "1": return 3 #Easy
            case "2": return 4 #Medium
            case "3": return 5 #Difficult
            case _:
                print("please select 1, 2, or 3")

def placeWords():
    for word in wordList[:]:
        placed = False        
        #CHANGE RANGE IF NEEDED
        for i in range(100):
            orient = random.randint(1,3)

            match orient:
                case 1:
                    #horizontal
                    for x in range(10):
                        placed = placeHoriz(word)
                        if placed:
                            break
                    if(placed):
                        break
                case 2:
                    #vertical
                    for x in range(10):
                        placed = placeVert(word)
                        if placed:
                            break
                    if(placed):
                        break
                case 3:
                    #diagonal
                    for x in range(10):
                        placed = placeDiag(word)
                        if placed:
                            break
            if(placed):
                break
        if not placed:
            print(f"Unable to place {word} in puzzle")
            wordList.remove(word)


def placeHoriz(word):
    placed = True
    starty = random.randint(0,gridsize)
    startx = random.randint(0,gridsize-len(word))
    if puzzlegrid[starty][startx] in ("0", word[0]):
        for i,letter in enumerate(word):
            if puzzlegrid[starty][startx+i] not in ("0", letter):
                #word cant be placed here
                placed = False
    else:
        #start not good
        placed = False
    #no problems
    if placed:
        for i,letter in enumerate(word):
            placeLetter(starty,startx+i,letter)
    return placed

def placeVert(word):
    placed = True
    starty = random.randint(0,gridsize-len(word))
    startx = random.randint(0,gridsize)
    if puzzlegrid[starty][startx] in ("0", word[0]):
        for i,letter in enumerate(word):
            if puzzlegrid[starty+i][startx] not in ("0", letter):
                #word cant be placed here
                placed = False
    else:
        #start not good
        placed = False
    #no problems
    if placed:
        for i,letter in enumerate(word):
            placeLetter(starty+i,startx,letter)
    return placed

def placeDiag(word):
    placed = True
    starty = random.randint(0,gridsize-len(word))
    startx = random.randint(0,gridsize-len(word))
    if puzzlegrid[starty][startx] in ("0", word[0]):
        for i,letter in enumerate(word):
            if puzzlegrid[starty+i][startx+i] not in ("0", letter):
                #word cant be placed here
                placed = False
    else:
        #start not good
        placed = False
    #no problems
    if placed:
        for i,letter in enumerate(word):
            placeLetter(starty+i,startx+i,letter)
    return placed

def placeLetter(y,x,letter):
    '''This is a one line function that allows to easily change hidden words into capitals. Just swap the commented line'''
    puzzlegrid[y][x] = letter
    #puzzlegrid[y][x] = letter.upper()

def fillSpaces():
    for y in range(gridsize+1):
        for x in range(gridsize+1):
            if puzzlegrid[y][x] == "0":
                puzzlegrid[y][x] = random.choice(usedletters)

def exportPuzzle(puzzle):  
    cont = True
    while cont:
        print("Please input the title of the puzzle")
        title = input()
        title = f"{title}.txt"
        try:
            with open(title,"x") as f:
                f.write(puzzle)
            cont = False
        except FileExistsError:
            print("file already exists would you like to overwrite it?\n"
                "Y/N")
            confirm = input().lower()
            if confirm == "y":
                with open(title,"w") as f:
                    f.write(puzzle)
                cont = False
        except FileNotFoundError:
            print("file not created due to invalid character in title please try again")
          






inputWords()
createGrid()
placeWords()
fillSpaces()
#Create puzzle string and print it
puzzle = ""
for row in puzzlegrid:
    puzzle += ' '.join(row) + "\n"
puzzle += "\nWORD LIST\n"
puzzle += '\n'.join(wordList)
print(puzzle)
exportPuzzle(puzzle)
