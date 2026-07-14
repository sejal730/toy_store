import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load Dataset
df = pd.read_csv("toy_dataset.csv")

# Fill missing values
df = df.fillna("")

# Create Tags
df["Tags"] = (
    df["Category"].astype(str) + " " +
    df["AgeGroup"].astype(str)
)

# Convert text to vectors
cv = CountVectorizer()
vectors = cv.fit_transform(df["Tags"])

# Similarity Matrix
similarity = cosine_similarity(vectors)

# Recommendation Function
def recommend_toys(toy_name):
    toy_name = toy_name.strip().lower()

    # Check if toy exists
    if toy_name not in df["ToyName"].str.lower().values:
        return pd.DataFrame()

    # Get selected toy index
    index = df[df["ToyName"].str.lower() == toy_name].index[0]

    # Similarity scores
    distances = list(enumerate(similarity[index]))

    # Sort by similarity
    distances = sorted(distances, key=lambda x: x[1], reverse=True)

    # Get top 5 recommendations (excluding selected toy)
    toy_list = []

    for i in distances[1:6]:
        toy_list.append(df.iloc[i[0]])

    return pd.DataFrame(toy_list)