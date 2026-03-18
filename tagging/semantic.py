from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer("all-MiniLM-L6-v2")

DOMAIN_TAGS = [
    "Artificial Intelligence",
    "Healthcare",
    "Climate Change",
    "Education",
    "Data Science",
    "Public Policy"
]

tag_embeddings = model.encode(DOMAIN_TAGS)

def apply_semantic_tags(text):
    text_embedding = model.encode([text])[0]

    similarities = cosine_similarity([text_embedding], tag_embeddings)[0]

    tags = []
    for i, score in enumerate(similarities):
        if score > 0.3:  # threshold
            tags.append(DOMAIN_TAGS[i])

    return tags