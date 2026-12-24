import streamlit as st
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

st.set_page_config(page_title="CineMatch | Movie Recommender", page_icon="🎬", layout="wide")

@st.cache_data
def load_data():
    data = pd.read_csv("movies.csv")
    required = ["title", "year", "genre", "director", "cast", "description",
                "language", "rating", "duration_min", "keywords"]
    for col in required:
        if col not in data.columns:
            raise ValueError(f"movies.csv is missing required column: {col}")
        data[col] = data[col].fillna("").astype(str)
    data["rating_num"] = pd.to_numeric(data["rating"], errors="coerce").fillna(0)
    data["year_num"] = pd.to_numeric(data["year"], errors="coerce")
    data["duration_num"] = pd.to_numeric(data["duration_min"], errors="coerce")
    data["features"] = (
        data["genre"] + " " + data["genre"] + " " +
        data["director"] + " " + data["cast"] + " " +
        data["description"] + " " + data["keywords"] + " " +
        data["language"]
    )
    return data

@st.cache_resource
def build_model(feature_text):
    vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
    matrix = vectorizer.fit_transform(feature_text)
    similarity = cosine_similarity(matrix)
    return similarity

def recommend(data, similarity, selected_title, count=5, genre_filter=None, language_filter=None):
    matches = data.index[data["title"].str.casefold() == selected_title.casefold()].tolist()
    if not matches:
        return data.iloc[0:0]
    idx = matches[0]
    scores = list(enumerate(similarity[idx]))
    scores.sort(key=lambda x: x[1], reverse=True)
    ranked = []
    for movie_idx, score in scores:
        if movie_idx == idx:
            continue
        row = data.iloc[movie_idx]
        if genre_filter and genre_filter != "All":
            if genre_filter.casefold() not in row["genre"].casefold():
                continue
        if language_filter and language_filter != "All":
            if row["language"].casefold() != language_filter.casefold():
                continue
        ranked.append((movie_idx, score))
    chosen = ranked[:count]
    result = data.iloc[[i for i, _ in chosen]].copy()
    result["similarity"] = [score for _, score in chosen]
    return result

def movie_card(row, score=None):
    with st.container(border=True):
        st.subheader(f"🎞️ {row['title']} ({row['year']})")
        st.caption(f"{row['genre']}  •  {row['language']}  •  {row['duration_min']} min")
        st.write(row["description"])
        c1, c2, c3 = st.columns(3)
        c1.metric("⭐ Rating", f"{row['rating_num']:.1f}/10")
        c2.metric("🎬 Director", row["director"] or "Not listed")
        c3.metric("🧠 Match", f"{score*100:.1f}%" if score is not None else "Selected")
        st.caption("Cast: " + (row["cast"] or "Not listed"))
        st.caption("Keywords: " + (row["keywords"] or "—"))

st.title("🎬 CineMatch")
st.markdown("### Discover your next favourite movie")
st.write("A content-based recommendation engine built with Python, Pandas, TF-IDF and cosine similarity.")

try:
    df = load_data()
    similarity_matrix = build_model(tuple(df["features"].tolist()))
except Exception as error:
    st.error(f"Could not load the movie data: {error}")
    st.info("Keep app.py and movies.csv in the same folder, then run: streamlit run app.py")
    st.stop()

with st.sidebar:
    st.header("🔎 Explore")
    all_titles = sorted(df["title"].tolist())
    selected = st.selectbox("Choose a movie you like", all_titles)
    number = st.slider("Number of recommendations", 3, 10, 5)
    genre_options = ["All"] + sorted({g.strip() for item in df["genre"] for g in item.split(",") if g.strip()})
    language_options = ["All"] + sorted(df["language"].unique().tolist())
    genre_filter = st.selectbox("Filter recommendations by genre", genre_options)
    language_filter = st.selectbox("Filter by language", language_options)
    st.divider()
    st.caption("Dataset: movies.csv")
    st.caption(f"Movies available: {len(df)}")

tab1, tab2, tab3 = st.tabs(["✨ Recommendations", "📚 Browse movies", "📊 Dataset insights"])

with tab1:
    selected_row = df[df["title"] == selected].iloc[0]
    st.markdown("## Your selected movie")
    movie_card(selected_row)
    st.markdown("## Movies you may also like")
    recs = recommend(df, similarity_matrix, selected, number, genre_filter, language_filter)
    if recs.empty:
        st.warning("No matching recommendations. Try changing the genre or language filters.")
    else:
        for _, row in recs.iterrows():
            movie_card(row, row["similarity"])

with tab2:
    st.markdown("## Browse the movie catalogue")
    q = st.text_input("Search by title, actor, director, genre or keyword")
    filtered = df.copy()
    if q.strip():
        searchable = filtered[["title", "genre", "director", "cast", "description", "keywords", "language"]].agg(" ".join, axis=1)
        filtered = filtered[searchable.str.contains(q, case=False, na=False)]
    b1, b2 = st.columns(2)
    with b1:
        browse_genre = st.selectbox("Catalogue genre", ["All"] + genre_options[1:], key="browse_genre")
    with b2:
        browse_language = st.selectbox("Catalogue language", language_options, key="browse_language")
    if browse_genre != "All":
        filtered = filtered[filtered["genre"].str.contains(browse_genre, case=False, na=False)]
    if browse_language != "All":
        filtered = filtered[filtered["language"] == browse_language]
    st.write(f"Showing **{len(filtered)}** movies")
    st.dataframe(
        filtered[["title", "year", "genre", "language", "rating", "duration_min", "director"]],
        use_container_width=True, hide_index=True
    )

with tab3:
    st.markdown("## Dataset insights")
    m1, m2, m3 = st.columns(3)
    m1.metric("Total movies", len(df))
    m2.metric("Average rating", f"{df['rating_num'].mean():.2f}/10")
    m3.metric("Languages", df["language"].nunique())
    st.markdown("### Movies by language")
    st.bar_chart(df["language"].value_counts())
    st.markdown("### Highest-rated movies")
    top = df.sort_values("rating_num", ascending=False)[["title", "rating", "language", "year"]].head(10)
    st.dataframe(top, use_container_width=True, hide_index=True)
    st.markdown("### Ratings distribution")
    st.bar_chart(df["rating_num"].value_counts().sort_index())

st.divider()
st.caption("Educational project • Recommendations are based on movie metadata, not live Netflix viewing data.")
