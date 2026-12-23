"""Session 6 - Hands-on Activity 1: Word counter (solution)."""
import string

text = ("Python is fun. Python is powerful, and Python is used everywhere! "
        "Dictionaries make counting words easy, and sets make them unique.")

# Step 1: lowercase, remove punctuation, split into words
text = text.lower()
text = text.translate(str.maketrans("", "", string.punctuation))
words = text.split()

# Step 2: count each word with a dictionary
counts = {}
for word in words:
    counts[word] = counts.get(word, 0) + 1

# Step 3: unique words with a set
unique = set(words)

print("Total words:", len(words))
print("Unique words:", len(unique))
print("Counts:", counts)

# Step 4: top 3 as (count, word) pairs, most frequent first
pairs = []
for word in counts:
    pairs.append((counts[word], word))
pairs.sort(reverse=True)
print("Top 3:", pairs[:3])
