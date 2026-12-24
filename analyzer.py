slang_words = ["mare", "chido", "orale", "órale", "manches", "neta", "wey", "güey", "chamba", "fresa", "chida", "chelas"]
text = input("Enter your Spanish text: ")
text = text.lower()
for char in ".,!?;:\"'()":
    text = text.replace(char, "")
words = text.split()
counts = dict()
for word in words:
    counts[word] = counts.get(word, 0) + 1
found_slang = []
for word in words:
    if word in slang_words:
        found_slang.append(word)
print("\nTotal words:", len(words))
print("Unique words:", len(counts))
print("Slang found:", found_slang)
print("Slang count:", len(found_slang))
if len(words) > 0:
    percentage = (len(found_slang) / len(words)) * 100
    print("Slang percentage:", round(percentage, 2), "%")
print("\nMost common words:")
sorted_words = sorted(counts.items(), key=lambda x: x[1], reverse=True)
for word, count in sorted_words[:5]:
    print(word, "-", count)
