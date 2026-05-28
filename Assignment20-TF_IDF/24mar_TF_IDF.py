from sklearn.feature_extraction.text import TfidfVectorizer

# Sample documents
documents = [
    "Machine learning is amazing and powerful",
    "Python is widely used for machine learning",
    "Data science uses machine learning techniques",
    "Artificial intelligence and machine learning are related",
    "Python makes data science easier"
]

# TF-IDF Vectorizer
vectorizer = TfidfVectorizer(stop_words='english')

# Transform documents
tfidf_matrix = vectorizer.fit_transform(documents)

# Get feature names (words)
feature_names = vectorizer.get_feature_names_out()

# Convert to array
dense = tfidf_matrix.toarray()

# Print top words for each document
for i, doc in enumerate(dense):
    print(f"\nDocument {i+1}:")
    top_indices = doc.argsort()[-3:][::-1]  # top 3 words
    for idx in top_indices:
        print(f"{feature_names[idx]} -> {doc[idx]:.3f}")