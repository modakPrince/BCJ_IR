import re
# Function to clean and split text into words
def preprocess(text):
    return re.findall(r'\b\w+\b', text.lower())
# Training data
positive_reviews = ["The movie was amazing I like great acting and plot"]
negative_reviews = ["Terrible would not recommend to anyone"]
# Word counts
positive_words = {}
negative_words = {}
# Count reviews
positive_count = len(positive_reviews)
negative_count = len(negative_reviews)
# Train using positive reviews
for review in positive_reviews:
    for word in preprocess(review):
        positive_words[word] = positive_words.get(word, 0) + 1
# Train using negative reviews
for review in negative_reviews:
    for word in preprocess(review):
        negative_words[word] = negative_words.get(word, 0) + 1
# Test data
X_test = ["The acting was superb"]
y_test = ["positive"]
# Prediction
predictions = []
for review in X_test:
    pos_score = positive_count
    neg_score = negative_count
    for word in preprocess(review):
        pos_score += positive_words.get(word, 0)
        neg_score += negative_words.get(word, 0)
    if pos_score > neg_score:
        predictions.append("positive")
    else:
        predictions.append("negative")
print("Predictions:", predictions)
# Accuracy calculation
correct = 0
for true, pred in zip(y_test, predictions):
    if true == pred:
        correct += 1
accuracy = correct / len(y_test)
print("Accuracy:", accuracy)