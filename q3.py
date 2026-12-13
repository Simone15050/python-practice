# print only the lines of a text files that contains a keyword
#target_word = "Aang"

def find_lines(filename, keyword):
    count = 0
    keywords_list = []

    with open(filename) as f: # open text file
        keyword = keyword.lower()
        for line in f:    
            count += 1
            #print(f.read()) # read text file
            # print(count, repr(line))
            lowered = line.lower()
            if keyword in lowered:
                # print(count, line.strip())
                pair = (count, line.strip())
                keywords_list.append(pair)
    return keywords_list


try:
    matches = find_lines("sample.txt", "error")
except FileNotFoundError:
    print("That file doesn't exist, check the name.")
else:
    for number, text in matches:
        print(number, text)