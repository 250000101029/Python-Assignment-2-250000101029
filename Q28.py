ch = input("Character: ").lower()
if ch.isalpha() and len(ch) == 1:
    print("Vowel" if ch in "aeiou" else "Consonant")
else:
    print("Not a single letter")
