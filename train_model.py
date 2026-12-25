import csv
import pickle

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB

# Read the dataset
descriptions = []
categories = []

with open("bug_dataset.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        descriptions.append(row["description"])
        categories.append(row["category"])

# Convert text into numerical values
vectorizer = TfidfVectorizer()

X = vectorizer.fit_transform(descriptions)

# Create and train the model
model = MultinomialNB()
model.fit(X, categories)

# Save model and vectorizer
with open("bug_model.pkl", "wb") as file:
    pickle.dump(model, file)

with open("vectorizer.pkl", "wb") as file:
    pickle.dump(vectorizer, file)

print("Model trained successfully!")