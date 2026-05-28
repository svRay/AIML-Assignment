import nltk
from nltk.corpus import wordnet as wn

nltk.download('wordnet')
nltk.download('omw-1.4')

# Word pairs
word_pairs = [
    ("car", "automobile"),
    ("dog", "cat"),
    ("computer", "keyboard"),
    ("happy", "joyful"),
    ("book", "pen")
]

# Calculate similarity
for w1, w2 in word_pairs:
    syns1 = wn.synsets(w1)
    syns2 = wn.synsets(w2)
    
    max_sim = 0
    
    for s1 in syns1:
        for s2 in syns2:
            sim = s1.wup_similarity(s2)
            if sim and sim > max_sim:
                max_sim = sim
    
    print(f"{w1} - {w2} similarity: {round(max_sim, 2)}")