# keep asking for a number until the input is valid

def get_number():  
    while True: # get user input repeatedly (while loop)
        text = input("Enter a number: ")
        try: 
            # we want a number so the input must be an float
            # decimals and negatives must be valid
            return float(text)
        except ValueError:
            # strings are not valid
            print("Error. Not a number. Try again.")

print(get_number())