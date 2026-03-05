from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

documents = [
    "This is a sample document.",
    "Another document for testing.",
    "A third document to demonstrate the vector space model."
]

vectorizer = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform(documents)
cosine_similarity = cosine_similarity(tfidf_matrix, tfidf_matrix)
print("TF-IDF Matrix:")
print(tfidf_matrix.toarray())
print("Cosine Similarity Matrix:")
print(cosine_similarity)
similarity_0_1 = cosine_similarity[0][1]
print("Similarity between document 0 and 1:", similarity_0_1)