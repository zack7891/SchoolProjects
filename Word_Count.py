#Part A This program gets a sentence typed in by the user and returns it with the amount of words entered
#User Input
sentence = input("Please enter a sentence:")
#Counts the words; split() ignores repeated, leading and trailing spaces
number_of_words = len(sentence.split())
#Returns sentence user entered 
print("The user entered:", sentence)
#Returns amount of words
print("The number of words in the sentence is", number_of_words)
#Added to prevent program from closing
input("Press 'Enter' key to close")
