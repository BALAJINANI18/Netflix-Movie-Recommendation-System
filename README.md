# 🎬 CineMatch – Netflix Movie Recommendation System

### Discover movies you'll love with Machine Learning!

CineMatch is a content-based movie recommendation system built using Python, Machine Learning and Streamlit. It analyses movie metadata, including genres, directors, cast, descriptions and keywords, to recommend movies similar to a user's favourite movie.

The application provides an interactive interface where users can explore movies, discover similar titles, filter recommendations and analyse movie datasets.

---

## 🚀 Project Overview

Finding movies worth watching can be difficult when there are thousands of choices.

CineMatch solves this problem using Machine Learning techniques to identify similarities between movies and generate personalised recommendations based on the movie selected by the user.

**The system uses TF-IDF Vectorization and Cosine Similarity to calculate movie similarity and recommend relevant titles.**

---

## ✨ Key Features

- 🎯 **Smart Movie Recommendations:** Discover movies similar to your favourite selections.
- 🔍 **Movie Search:** Search movies by title, actor, director, genre and keywords.
- 🎭 **Genre Filtering:** Filter recommendations based on movie genres.
- 🌍 **Language Filtering:** Explore movies in different languages.
- ⭐ **Movie Ratings:** View movie ratings and information.
- 🎬 **Movie Information:** Explore descriptions, directors, cast and release years.
- 📊 **Dataset Analytics:** Visualize movie ratings and language distributions.
- ⚡ **Interactive Dashboard:** Simple and user-friendly Streamlit interface.
- 🔢 **Custom Recommendations:** Choose how many movies you want to discover.

---

## 🧠 Machine Learning Approach

This project implements a **Content-Based Filtering Recommendation System**.

### 1. Data Preprocessing
- Load movie information using Pandas.
- Handle missing values.
- Clean and prepare movie metadata.
- Combine relevant movie features.

### 2. Feature Extraction – TF-IDF

TF-IDF (Term Frequency–Inverse Document Frequency) converts textual movie information into numerical feature vectors.

Features include:
- Genres
- Directors
- Cast
- Descriptions
- Keywords
- Languages

### 3. Similarity Calculation – Cosine Similarity

Cosine Similarity calculates the similarity between movie feature vectors.

The system compares the selected movie with other movies and ranks them based on similarity scores.

### 4. Recommendation Generation

The system returns the top similar movies based on the calculated similarity scores.

---

## 🏗️ Project Architecture

```text
              USER
               |
               v
       STREAMLIT INTERFACE
               |
               v
        MOVIE SELECTION
               |
               v
         MOVIES.CSV
               |
               v
        DATA PREPROCESSING
               |
               v
        FEATURE EXTRACTION
               |
               v
         TF-IDF VECTORS
               |
               v
       COSINE SIMILARITY
               |
               v
       SIMILARITY RANKING
               |
               v
       RECOMMENDATION ENGINE
               |
               v
        RECOMMENDED MOVIES
```

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data manipulation and preprocessing |
| NumPy | Numerical operations |
| Scikit-learn | Machine Learning |
| TF-IDF | Text feature extraction |
| Cosine Similarity | Similarity calculation |
| Streamlit | Interactive web application |
| Git & GitHub | Version control |

---

## 📂 Project Structure

```text
Netflix-Movie-Recommendation-System/
│
├── app.py                 # Streamlit application
│
├── movies.csv             # Movie dataset
│
├── requirements.txt       # Project dependencies
│
└── README.md              # Project documentation
```

---

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.9+
- Git
- VS Code (recommended)

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to Project Directory

```bash
cd Netflix-Movie-Recommendation-System
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the Application

```bash
streamlit run app.py
```

### Step 5: Open in Browser

```text
http://localhost:8501
```

---

## 📊 Dataset Information

The project includes a curated educational dataset containing 51 movies.

### Dataset Features

| Column | Description |
|---|---|
| title | Movie title |
| year | Release year |
| genre | Movie genres |
| director | Movie director |
| cast | Main actors |
| description | Movie description |
| language | Movie language |
| rating | Movie rating |
| duration_min | Movie duration |
| keywords | Movie-related keywords |

---

## 🎯 Learning Outcomes

Through this project, I explored and implemented:

- Data preprocessing using Pandas.
- Text feature extraction using TF-IDF.
- Vector similarity using Cosine Similarity.
- Content-Based Recommendation Systems.
- Machine Learning integration with Streamlit.
- Building interactive Python applications.
- Organizing and managing projects using Git and GitHub.

---

## 🔮 Future Improvements

- [ ] Implement Collaborative Filtering.
- [ ] Integrate user ratings and preferences.
- [ ] Develop a hybrid recommendation engine.
- [ ] Add movie posters and trailers.
- [ ] Integrate a larger movie dataset.
- [ ] Improve recommendation accuracy.
- [ ] Deploy the application online.
- [ ] Add user authentication and watchlists.

---

## 👨‍💻 Developer

**Balaji Nani**

Computer Science Engineering | Artificial Intelligence & Machine Learning

Interested in Machine Learning, Artificial Intelligence, Backend Development and Building Real-World Applications.

---

### ⭐ Support

If you find this project interesting, consider giving this repository a star!

**Built with Python, Machine Learning and curiosity. 🚀**
