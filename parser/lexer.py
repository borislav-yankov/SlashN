def Tokenize(INPUT):
    whitespace = " \t\n"
    special = "\"'()[]{},."
    operators = ["==", ">=", "<=", "=", "-", "+", "<", ">", "/", "*", "###"]
    comment = ["->", "[>", "<]"]
    
    tokens = []
    atLine = []
    current = ""

    stringMode = 0 #0 - off, 1 - ', 2 - "
    commentMode = 0 #0 - off, 1 - ->, 2 - [> <]
    
    def AppendToken(token):
        nonlocal current
        if token:
            tokens.append(token)
            current = ""
    
    i = 0
    line = 1
    while i < len(INPUT):
        char = INPUT[i]
        
        if char = '\n':
            line += 1
            
        atLine.append(line)
        
        if stringMode:
            current += char
            i += 1
            continue
        
        if char == "\n" and commentMode == 1:
            commentMode = 0
        elif INPUT[i : i + 2] == "<]":
            if commentMode != 2:
                raise SyntaxError ("Unexpected token '<]'. No matching '[>' found")
            commentMode = 0
            i += 2
            continue
        
        if commentMode:
            i += 1
            continue
        
        if (char == "'" and stringMode == 1) or (char == "\"" and stringMode == 2):
            stringMode = 0
            current += char
            AppendToken(current)
            i += 1
            continue
        elif char == "'" and stringMode == 0:
            stringMode = 1
            current += char
            i += 1
            continue
        elif char == "\"" and stringMode == 0:
            stringMode = 2
            current += char
            i += 1
            continue
        
        if char in whitespace:
            AppendToken(current)
            current = ""
            i += 1
            continue
        
        if INPUT[i : i + 2] == "->":
            commentMode = 1
            i += 2
            continue
        elif INPUT[i : i + 2] == "[>":
            commentMode = 2
            i += 2
            continue
        
        if INPUT[i : i + 2] in operators:
            AppendToken(INPUT[i : i + 2])
            i += 2
            continue
        
        if char in special or char in operators:
            AppendToken(current)
            AppendToken(char)
            i += 1
            continue
            
        current += char
        i += 1
        
    AppendToken(current)
    return tokens
    
if __name__ == "__main__":
    IN = input(">>> ")
    print(Tokenize(IN))