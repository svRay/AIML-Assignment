from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import classification_report

messages = [
    "Win a free lottery now",
    "Claim your prize click this link",
    "Congratulations you won money",
    "Limited offer buy now",
    "Meeting at 5 pm today",
    "Please review the report",
    "Let's have lunch tomorrow",
    "Project deadline is tomorrow"
]

labels = ["spam","spam","spam","spam","ham","ham","ham","ham"]

X_train, X_test, y_train, y_test = train_test_split(messages, labels, test_size=0.25)

vectorizer = CountVectorizer()
X_train_vec = vectorizer.fit_transform(X_train)
X_test_vec = vectorizer.transform(X_test)

model = MultinomialNB()
model.fit(X_train_vec, y_train)

predictions = model.predict(X_test_vec)

print(classification_report(y_test, predictions, zero_division=0))

new_messages = ["Free gift waiting for you", "Team meeting tomorrow morning"]
new_vec = vectorizer.transform(new_messages)
print(model.predict(new_vec))