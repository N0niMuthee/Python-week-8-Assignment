# cord19_app.py

# ===============================
# 1. Import Libraries
# ===============================
import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud
import streamlit as st

# ===============================
# 2. Load and Explore Data
# ===============================
st.title("CORD-19 Data Explorer")
st.write("Simple exploration of COVID-19 research publications")

# Load dataset from Google Drive
url = "https://drive.google.com/uc?export=download&id=1SrSilbOEOmhX9tYraDGhURK1mSlpmAiX"
df = pd.read_csv(url)

st.subheader("Raw Data Sample")
st.dataframe(df.head())

st.write("Dataset dimensions:", df.shape)

# ===============================
# 3. Data Cleaning & Preparation
# ===============================
# Keep relevant columns
df = df[['title', 'abstract', 'publish_time', 'journal', 'source_x']]

# Drop rows without title or publish_time
df = df.dropna(subset=['title', 'publish_time'])

# Convert publish_time to datetime
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')

# Drop rows where conversion failed
df = df.dropna(subset=['publish_time'])

# Extract publication year
df['year'] = df['publish_time'].dt.year

# Abstract word count
df['abstract_word_count'] = df['abstract'].apply(lambda x: len(str(x).split()))

st.subheader("Cleaned Data Sample")
st.dataframe(df.head())

# ===============================
# 4. Interactive Filters
# ===============================
year_range = st.slider(
    "Select publication year range",
    int(df['year'].min()),
    int(df['year'].max()),
    (2020, 2021)
)

df_filtered = df[(df['year'] >= year_range[0]) & (df['year'] <= year_range[1])]

# ===============================
# 5. Visualizations
# ===============================

# Publications by Year
st.subheader("Number of Publications by Year")
year_counts = df_filtered['year'].value_counts().sort_index()
fig, ax = plt.subplots()
ax.bar(year_counts.index, year_counts.values, color='skyblue')
ax.set_xlabel("Year")
ax.set_ylabel("Number of Publications")
ax.set_title("Publications by Year")
st.pyplot(fig)

# Top Journals
st.subheader("Top 10 Journals")
top_journals = df_filtered['journal'].value_counts().head(10)
fig2, ax2 = plt.subplots()
top_journals.plot(kind='bar', ax=ax2, color='lightgreen')
ax2.set_ylabel("Number of Publications")
ax2.set_xlabel("Journal")
ax2.setTitle("Top 10 Journals")
st.pyplot(fig2)

# Word Cloud of Titles
st.subheader("Word Cloud of Paper Titles")
text = " ".join(title for title in df_filtered['title'].dropna())
wordcloud = WordCloud(width=800, height=400, background_color='white').generate(text)
fig3, ax3 = plt.subplots(figsize=(15, 7))
ax3.imshow(wordcloud, interpolation='bilinear')
ax3.axis('off')
st.pyplot(fig3)

# Show filtered data sample
st.subheader("Sample of Filtered Data")
st.dataframe(df_filtered[['title', 'journal', 'year']].head(10))
