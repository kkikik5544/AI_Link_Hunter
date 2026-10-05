print("TEST TRAIN.PY")

import pandas as pd

print("PANDAS OK")

from feature_extraction import extract_features

print("FEATURE EXTRACTION OK")


df = pd.read_csv("phiusiil+phishing+url+dataset.zip")

print("تم تحميل البيانات")

print(df["label"].value_counts())

print("تمت قراءة label")


features = [
    "URLLength",
    "DomainLength",
    "IsDomainIP",
    "NoOfSubDomain",
    "HasObfuscation",
    "NoOfObfuscatedChar",
    "NoOfEqualsInURL",
    "NoOfQMarkInURL",
    "NoOfAmpersandInURL",
    "IsHTTPS"
]
X = df["URL"].apply(extract_features).apply(pd.Series)
y = df["label"]
print("X shape:", X.shape)
print("y shape:", y.shape)

print(X.head())
print(y.head())


from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("Training:", X_train.shape)
print("Testing:", X_test.shape)


from sklearn.ensemble import RandomForestClassifier

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42,
    n_jobs=-1
)

model.fit(X_train, y_train)

print("Model trained successfully!")


from sklearn.metrics import accuracy_score

y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)

print("Accuracy:", accuracy)


from sklearn.metrics import classification_report

print(classification_report(y_test, y_pred))


from sklearn.metrics import confusion_matrix

cm = confusion_matrix(y_test, y_pred)

print("Confusion Matrix:")
print(cm)


import joblib

joblib.dump(model, "model.pkl")

print("Model saved successfully!")