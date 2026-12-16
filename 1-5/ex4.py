passwords = ["qwerty", "Tash2026!", "a1", "KattaQurgon99"]

for pwd in passwords:
    number = False
    upper = False

    for check in pwd:
        if check.isupper():
            upper = True
        if check.isdigit():
            number = True

    if len(pwd) < 8:
        print(f"{pwd} -> WEAK (shorter than 8)")
    elif not number:
        print(f"{pwd} -> WEAK (no digit)")
    elif not upper:
        print(f"{pwd} -> WEAK (no uppercase)")
    else:
        print(f"{pwd} -> STRONG")