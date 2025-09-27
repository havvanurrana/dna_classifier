import random
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

#Sentetik DNA verisi üretimi
def generation_dna_sequence(length = 50):
    return "".join(random.choice("ATCG") for _ in range(length))
healthy_sequence = [generation_dna_sequence() for _ in range(200)]
mutant_sequence = [generation_dna_sequence().replace("A","G",5) for _ in range(200)]

X = healthy_sequence + mutant_sequence
y = [0]*200 + [1]*200

vectorizer = CountVectorizer(analyzer='char',ngram_range=(2,2))
X_vectorized = vectorizer.fit_transform(X)

X_train, X_test, y_train, y_test = train_test_split(X_vectorized, y, test_size=0.2, random_state=42)

model = LogisticRegression(max_iter=200)
model.fit(X_train, y_train)

y_pred = model.predict(X_test)

print(accuracy_score(y_test, y_pred))
print(classification_report(y_test, y_pred, target_names=['healthy', 'mutant']))