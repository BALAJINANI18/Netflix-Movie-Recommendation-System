# CineMatch — Netflix-style Movie Recommendation System

## Project files
- `app.py` — Streamlit web application and ML recommendation logic
- `movies.csv` — included movie catalogue used by the model
- `requirements.txt` — Python dependencies

## Run locally
1. Install Python 3.9 or newer.
2. Open a terminal in this project folder.
3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Start Streamlit:

   ```bash
   streamlit run app.py
   ```

5. Open the local URL shown in your terminal (usually http://localhost:8501).

## How the ML works
1. Movie genres, director, cast, description, language and keywords are combined.
2. `TfidfVectorizer` converts this text into numerical feature vectors.
3. `cosine_similarity` measures similarity between every pair of movies.
4. The app ranks movies similar to the selected title and applies optional filters.

## Dataset note
`movies.csv` is a small, curated educational catalogue. It is not an official Netflix catalogue and does not contain live Netflix availability data. Ratings are included as example metadata.
