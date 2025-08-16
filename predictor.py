import pickle

def predict(text):
    vectorizer, model = pickle.load(open('model.pkl', 'rb'))
    x = vectorizer.transform([text])
    prediction = model.predict(x)
    return prediction[0]
