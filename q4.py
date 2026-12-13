# ask for input until the user types "quit", then print everything entered

# as for input from user repeatedly (while loop)
text = ""
saved_text = []
while True:
    text = input("Enter text: ") #takes input from user
    temp_text = text.lower().strip() # makes input lowercase and removes whitespace
    if temp_text == "quit": # ends loop when user types "quit"
        break
    saved_text.append(text) # adds input to list

print(saved_text)