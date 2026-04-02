from collections import Counter
import random


#Open list of possible wordle answers

# Got this list from this link https://gist.github.com/dracos/dd0668f281e685bad51479e5acaadb93. Some words admittedly don't seem very plausible or used much

with open('wordle-answers.txt', 'r') as file:
     answers = file.read().splitlines()


#Document of what worked
# Wordle - W, Initial guess - G
# W: Chimp, G: least



######------------Test Word------------#######

wordle = 'befit'

####--------------Initialization--------####


green_val = 2
yellow_val = 1
black_val = 0

guess = 'least' #intital guess

guess_letters = list(guess) #split into characters, I think is a remnant from other code, i don't think I need 
guess_colors = [black_val] * 5  
letter_list = list(guess) #List of each letter for our guess
black_letters = {0: [], 1: [], 2: [], 3:[], 4:[]}  #Directionary to know what letters are black and in hwat index
yellow_letters = {0: [], 1: [], 2: [], 3:[], 4:[]} #Direction to know what letters are yellow and in what index

# possible = []
perfect_word = ['*','*','*','*','*']  #This will be our updated word, it will serve as reference to get rid of words that don't look like it. It's updated with green and yellow



#### Function Definitons #######

#This is where we update our guess and check against the wordle


def guessing(): 
    for index, letter in enumerate(guess_letters):

        #Green if letter is the same as wordle in that possiiton
        if letter == wordle[index]:
            guess_colors[index] = green_val
            perfect_word[index] = letter

        #Yellow if out letter is in the wordle but not in the same position as our wordle
        elif letter in wordle and guess_letters[index] != wordle[index] :  #Need to fix this since if the wordle is chunk and I gues Cocoa then both of those Cs get yellow. Will probably use Counter
            guess_colors[index] = yellow_val
            perfect_word[index] = letter + "-" #the - denotes a yellow
            yellow_letters[index].append(letter)

        #black if they don't match at all, have this since it might not match 
        elif letter != wordle[index]:
            guess_colors[index] = black_val
            black_letters[index].append(letter)

        else:
            guess_colors[index] = black_val
            black_letters[index].append(letter)
    # return guess_dict, not_in
       



def update_guess(word_list):

    possible = [] #Possible word choices
    avoid = []  #Words that don't fit what we want so we completely avoid them 
    all_words_colors = []  #all the colours of the worlds

    if green_val not in guess_colors and yellow_val not in guess_colors: #If we hit an all black guess, just pick a new random word.  Same as just checking guess_colors == [black_val] * 5  
        print("Shot in the dark")
        best_guesses = ['stale', 'adieu', 'crane', 'trace'] #These are just some common good guesses for wordle i saw when playing the game. Don't want to pull a dumb word like acaba or something
        new_guess = list(random.choice(best_guesses))
        print()
        return new_guess, word_list

    else:
        #Find the list of words that we can avoid since they don't have a green in the right place.
        # test = [0,0,0] This was a debugging trick to see which condition is happening

        for word in word_list: #Go through my list of possible words 
            if word not in avoid: #Here so we don't have duplicates

                #Add words that don't have green_vals 
                for i,x in enumerate(word):
                    if x != perfect_word[i] and guess_colors[i] == green_val: 
                        # test[0] += 1
                        avoid.append(word) 
                        break #if it doesn't have the certified greens then skip it)
            
                    elif x in black_letters[i]:
                        # test[1] += 1
                        avoid.append(word)
                        break

                    elif x in yellow_letters[i]:
                        # test[2] += 1
                        avoid.append(word)
                        break


        ##############----------------------------------------------------------------------------------------

        #Now check which words are possibles 

        for word in word_list:
            word_char_colors = [0,0,0] #Number of Greens, Yellows, Blacks
            if word not in avoid:
                for index, char in enumerate(word): #go through each character and keep track of its index
                    s = char + '-'
                    #If we know a green and the word doesn't have it in the right place skip it           
                    #If Green 
                    if char == guess_letters[index] and guess_colors[index] == green_val: #If our character is equal to the letter at its index and we know thats green
                        if word not in possible:
                            possible.append(word)
                        word_char_colors[0] += 1 

                    #If yellow
                    #if at this position our guess was yellow, and this letter is in the word and the character in the word is not the same same letter then that implies the letter is somewhere else and may be the answer
                  
                    elif (s in perfect_word and guess_colors[perfect_word.index(s)] == yellow_val and char not in yellow_letters[index]):
                    # elif char in guess_letters and guess_colors[guess_letters.index(char)] == yellow_val and char not in yellow_letters[index]:
                        if word not in possible: #Trying to see if I can only add words that don't have have a green. Though this may not catch ones that come after. 
                            # print("Yellow:", word)
                            possible.append(word)
                        word_char_colors[1] += 1 
                    #If we don't find a yellow or a green, then its black so we don't really care
                    else:
                        continue

                if word in possible:
                    all_words_colors.append(word_char_colors)
            #once done with your word add its color collection to all the words so we can pick the word with most greens

    num_greens = [2*x[0] + x[1] for x in all_words_colors] #pick out the most number of greens and yellows for now, weighted it for green
    max_value = max(num_greens)  #Pick out the one with the max number of 
    new_guess = possible[num_greens.index(max_value)] #Pick the word that maximized the number of greens
    return new_guess, possible


######-------------------------------Running the Game-------------------------------------########

for turn in range(1,7):
        
    #begining and ending loop
    if "".join(guess_letters) == wordle and turn <= 6:
        print("Wordle was", wordle)
        print("Won in ", str(turn))
        break

    elif turn > 6:
        print("You lost, the answer was:", wordle)
        break
    
    print("Turn", turn )
    print('Your guess:', ''.join(guess_letters))
    guessing()
    guess_letters, answers = update_guess(answers)
    print()
    




"""
Overall Code assessments

Works but needs some advancements
There are redundant steps, having both an avoid and possible list is not the best. 



"""