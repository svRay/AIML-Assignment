from textblob import TextBlob
reviews = [
    "The movie was absolutely amazing, I loved it!",
    "It was a terrible film, very boring and slow.",
    "The acting was decent but the story was weak.",
    "An excellent masterpiece with शानदार visuals!",
    "Not good, I wouldn't recommend it."
]

# Analyze sentiment
for i, review in enumerate(reviews):
    analysis = TextBlob(review)
    polarity = analysis.sentiment.polarity
    
    # Determine sentiment
    if polarity > 0:
        sentiment = "Positive"
    elif polarity < 0:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"
    
    print(f"\nReview {i+1}: {review}")
    print(f"Sentiment: {sentiment} (Polarity: {polarity:.2f})")