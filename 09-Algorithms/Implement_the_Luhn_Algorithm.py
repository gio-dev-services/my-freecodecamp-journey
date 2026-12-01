import re

def verify_card_number(num):
    if not re.fullmatch(r"\d+(?:[-\s]\d+)*", num):
        return "INVALID!"
    
    num = re.sub(r"[- ]", "", num)
    
    somma = 0
    for idx, n in enumerate(reversed(num), 1):
        n = int(n)
        if idx % 2 == 0:
            n *= 2
            if n > 9:
                n -= 9
        somma += n

    return "VALID!" if somma > 0 and somma % 10 == 0 else "INVALID!"

    
