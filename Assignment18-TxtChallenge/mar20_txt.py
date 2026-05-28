import re
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

nltk.download('punkt', quiet=True)
nltk.download('stopwords', quiet=True)

stop_words = set(stopwords.words('english'))

sentences = [
    "Hey brooo!!!  what's up???",
    "I luv this sooo much!!! ",
    "LOL this is gr8 ",
    "Cant wait 4 the partyyyy!!!",
    "This movie is amaaazing!!! ",
    "Gud mrng frnds ",
    "I'm sooo tired rn ",
    "Thx a lot!!! ",
    "Wat r u doin??? ",
    "This is lit ",
]

slang_dict = {
    "luv": "love",
    "gr8": "great",
    "rn": "right now",
    "thx": "thanks",
    "wat": "what",
    "u": "you",
    "r": "are",
    "gud": "good",
    "mrng": "morning",
    "frnds": "friends",
    "lit": "awesome"
}

def normalize_repeated_chars(word):
    return re.sub(r'(.)\1{2,}', r'\1\1', word)

def preprocess(text):
   
    text = text.lower()
    
    text = re.sub(r'[^\w\s]', '', text)
    
    words = word_tokenize(text)
    
    words = [normalize_repeated_chars(word) for word in words]
    
    words = [slang_dict[word] if word in slang_dict else word for word in words]
    
    words = [word for word in words if word not in stop_words]
    
    return " ".join(words)

for s in sentences:
    print("Original:", s)
    print("Processed:", preprocess(s))
    print("-" * 50)