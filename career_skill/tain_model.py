import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
import pickle
import os

def train_career_model():
    print("--- ML Model Training Started ---")
    
    # 1. Dataset check aur load karna
    csv_path = 'dataset.csv'
    if not os.path.exists(csv_path):
        print(f"Error: {csv_path} nahi mili! Pahle CSV file banao.")
        return
        
    df = pd.read_csv(csv_path)
    
    # 2. Features aur Target alag karna
    # Hum skills aur interests ko combine kar rahe hain taaki model ek saath dono text ko samajh sake
    df['combined_features'] = df['skills'] + " " + df['interests']
    X = df['combined_features']
    y = df['career']
    
    # 3. Text Data ko Numbers me badalna (TF-IDF Vectorization)
    # stop_words='english' se common words jaise 'and', 'the' remove ho jayenge
    vectorizer = TfidfVectorizer(stop_words='english', ngram_range=(1, 2))
    X_vectorized = vectorizer.fit_transform(X)
    
    # 4. Model Training (Random Forest)
    # n_estimators=100 ka matlab 100 decision trees milkar predict karenge
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_vectorized, y)
    
    print("Model successfully train ho gaya hai!")
    
    # 5. Model aur Vectorizer ko save karna
    # Hum dono ko ek single dictionary me save kar rahe hain taaki load karna aasan ho
    model_data = {
        'vectorizer': vectorizer,
        'model': model
    }
    
    model_path = 'career_model.pkl'
    with open(model_path, 'wb') as f:
        pickle.dump(model_data, f)
        
    print(f"Model successfully save ho gaya: '{model_path}' ke naam se.")
    print("--- Training Completed ---")

if __name__ == "__main__":
    train_career_model()