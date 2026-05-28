from sklearn.feature_extraction.text import TfidfVectorizer

text = """
Artificial Intelligence is transforming industries by enabling machines to learn from data.
Machine learning and deep learning are important subsets of AI that are widely used today.
"""

vectorizer = TfidfVectorizer(stop_words='english')
X = vectorizer.fit_transform([text])

feature_names = vectorizer.get_feature_names_out()
scores = X.toarray()[0]

keywords = sorted(zip(feature_names, scores), key=lambda x: x[1], reverse=True)

print("Top Keywords:")
for word, score in keywords[:5]:
    print(word)