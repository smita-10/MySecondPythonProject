sentence = "My name is Smita"
sentence = sentence.lower()  # Make lowercase to count letters consistently
letter_count = {}

for char in sentence:
    if char.isalpha():  # Only count letters, ignore spaces and punctuation
        if char in letter_count:
            letter_count[char] += 1
        else:
            letter_count[char] = 1

# Print the result
print("Letter counts:")
for letter, count in letter_count.items():
    print(f"{letter} → {count}")
