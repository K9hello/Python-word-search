# Python-word-search
a word search generator/solver built in python

The generator portion of this program takes a list of words, either from input or from a properly formatted TXT file, and creates a word search puzzle for those words.
The word list may be given to the program if it is in the same folder as the program and the words are separated by commas
If any given words are invalid, the TXT file is not formatted properly, or a word was not given, an error is thrown and the user is prompted to enter the words again
Once the word list has been given and has been verified, the puzzle grid is created using a mixture of the length of the longest word and the difficulty selected by the user
The words in the list are then placed in the puzzle grid horizontally, vertically, or diagonally allowing for overlapping letters
If by some small chance a word is unable to be placed, the user is notified
