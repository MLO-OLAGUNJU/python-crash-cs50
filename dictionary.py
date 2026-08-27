words = set()    

def check(word):
    if words in words:
        return True
    else:        
        return False


def load(dictionary):
    file= open(dictionary, "r")
    for line in file:
        word = line.rstrip()
        words.add(word)

def size():
    return len(words)


def unload():
    return True