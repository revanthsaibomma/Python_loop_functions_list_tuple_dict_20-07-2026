# Assignment C: Smart Sentence Analyzer
# Problem Statement
# Create a Text Analyzer Tool for processing user input sentences.
# Requirements:
# 1.	Take a sentence as input.
# 2.	Loop through each character.
# 3.	Skip spaces.
# 4.	Stop processing if ! is encountered.
# 5.	Count:
# o	Total vowels
# o	Total consonants
# ________________________________________
# Expected Logic:
# •	Use for ch in sentence
# •	Conditions:
# o	If space → continue
# o	If ! → break
# o	Check vowel vs consonant using .isalpha()


sentence = str(input("Enter a sentence: "))
vowel_count = 0
consonant_count = 0
for ch in sentence:
    if ch == " ":
        continue
    if ch == "!":
        break
    if ch.isalpha():
        if ch.lower() in "aeiou":
            vowel_count = vowel_count + 1
        else:
            consonant_count = consonant_count + 1

print("Total vowels:", vowel_count)
print("Total consonants:", consonant_count)