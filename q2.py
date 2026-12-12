# count how often each word appears in a sentence

# create sentence variable
# text =  "The cat and the hat."
# text = ""
# text = "Wow! Wow! Wow?"
# text = "The cat, and the hat."
# text = "don't stop"
text = "wow ! wow"

def count_words(text):
    # make an empty dictionary
    thisdict = {}
    # split up the sentence into words
    x = (text.lower()).split()
    
    # add each word to the dictionary

    # loop through each word
    for word in x:
        word = word.strip(".,?!")
        if word == "":
            continue
        if word not in thisdict:
            thisdict[word] = 1
        else:
            # everytime the same word appears, add to its count value
            thisdict[word] += 1
    return thisdict


print(count_words(text))



