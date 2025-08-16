import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import PassiveAggressiveClassifier
import pickle

df = pd.read_csv('fake_or_real_news.csv')
X = df['text']
y = df['label']

# Vectorize
vectorizer = TfidfVectorizer(stop_words='english', max_df=0.7)
X_vec = vectorizer.fit_transform(X)

# Train model
model = PassiveAggressiveClassifier()
model.fit(X_vec, y)

# Save
pickle.dump((vectorizer, model), open('model.pkl', 'wb'))
print("✅ Model trained and saved.")
