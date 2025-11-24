def translation(text):
    vowels = "aeiouy"       
    result = []
    i = 0
    
    while i < len(text):
        ch = text[i]
        
        
        if not ch.isalpha():
            result.append(ch)
            i += 1
            continue
        
        result.append(ch)
        
        if ch in vowels:
            i += 3      
        else:
            i += 2      

    return ''.join(result)
print(translation("hieeelalaooo"))  
print(translation("hoooowe yyyooouuu duoooiiine"))