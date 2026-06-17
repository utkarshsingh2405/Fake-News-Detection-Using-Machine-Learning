# Fake News Detection using Machine Learning

An end-to-end Machine Learning web application that classifies English and Hindi news articles as real or fake. Built with Flask and Scikit-Learn, this system utilizes custom NLP pipelines and TF-IDF vectorization to analyze linguistic patterns and detect misinformation.

## 🚀 Key Features
* **Dual-Language Support:** Processes and classifies both English and Hindi text.
* **Custom NLP Pipeline:** Implements tokenization, stop-word removal, and POS-tagged lemmatization.
* **Live Scraping:** Includes a web scraper to analyze live article URLs directly.
* **User Dashboard:** Secure login system to track history and report misclassified news.

## 🛠️ Tech Stack
* **Backend:** Python, Flask, SQLAlchemy
* **Machine Learning:** Scikit-Learn (Logistic Regression), Joblib
* **NLP:** NLTK, Indic NLP Library (optional)
* **Deployment Ready:** Configured via `render.yaml` and Gunicorn

## 👥 Team
Developed by Digital Debunkers.