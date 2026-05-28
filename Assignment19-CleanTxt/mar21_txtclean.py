import string

stopwords = ["is", "a", "the", "and", "in", "on", "at", "to", "for", "of", "this"]

def clean_text(text):

    text = text.lower()
    
    text = text.translate(str.maketrans('', '', string.punctuation))
    

    words = text.split()
    filtered_words = [word for word in words if word not in stopwords]

    return " ".join(filtered_words)

sentences = [
    "Hello! This is a simple Text Cleaner.",
    "Python is amazing, and fun to learn.",
    "I am working on NLP projects."
]
for s in sentences:
    print("Original:", s)
    print("Cleaned :", clean_text(s))
    print()