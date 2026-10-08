\# 🛡️ AI Link Hunter



AI Link Hunter is a machine learning project that detects whether a URL is \*\*legitimate or phishing\*\*.



The project analyzes different features of a URL and uses a trained Machine Learning model to classify the link.



\## 🎯 Project Goal



The goal of this project is to help users identify suspicious links and reduce the risk of phishing attacks.



\## 🧠 Technologies Used



\- Python

\- Flask

\- Pandas

\- Scikit-learn

\- Joblib

\- HTML

\- CSS

\- Machine Learning



\## 🔍 How It Works



1\. The user enters a URL.

2\. The system extracts important features from the URL.

3\. The trained Machine Learning model analyzes these features.

4\. The system predicts whether the URL is:

&#x20;  - ✅ Safe

&#x20;  - ⚠️ Suspicious / Phishing



\## 🤖 Machine Learning Model



The project uses a \*\*Random Forest Classifier\*\* trained on the PhiUSIIL Phishing URL Dataset.



The model was trained using 10 URL features, including:



\- URL length

\- Domain length

\- Whether the domain is an IP address

\- Number of subdomains

\- URL obfuscation

\- Number of obfuscated characters

\- Number of `=` characters

\- Number of `?` characters

\- Number of `\&` characters

\- HTTPS usage



\### Model Accuracy



The model achieved approximately \*\*99.42% accuracy\*\* on the test set.



\## 📁 Project Structure



```text

AI\_Link\_Hunter/

│

├── app.py

├── train.py

├── feature\_extraction.py

├── model.pkl

├── requirements.txt

├── .gitignore

│

├── templates/

│   └── index.html

│

└── static/

&#x20;   └── style.css

