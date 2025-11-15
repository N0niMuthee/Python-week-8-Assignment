🦠 COVID-19 Text Analysis App

A Streamlit application for analyzing the CORD-19 dataset using text processing techniques such as word frequency, word cloud generation, and simple exploratory data visualization.

📌 Features

Upload and preview the dataset (metadata.csv)

Generate a word cloud from article titles or abstracts

View basic statistics and text insights

Interactive UI built with Streamlit

🛠️ Frameworks & Libraries Used
Frameworks / Tools

Google Colab (for experimentation)

VS Code (development environment)

Streamlit (web app framework)

Python Libraries

pandas

numpy

matplotlib

wordcloud

streamlit

Pillow

** nltk ** (if used for preprocessing)

🚀 How to Run the App
1. Install Dependencies
pip install -r requirements.txt

2. Run Streamlit
streamlit run cord19_app.py

📂 Project Structure
├── cord19_app.py
├── metadata.csv
├── README.md
└── requirements.txt