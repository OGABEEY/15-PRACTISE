def analyze(text):
    words = text.lower().split()


    longest = words[0]
    counts = {}

    for word in words:
        if len(word) > len(longest):
            longest = word

        if word in counts:
            counts[word] += 1
        else:
            counts[word] = 1

    print(f"Words: {len(words)}")
    print(f"Longest word: {longest}")
    print(f"Counts: {counts}")


sample = "Bu yil qish sovuq keldi lekin bu yil qor kam"
analyze(sample)