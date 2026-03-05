import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
documents = [
    "The name of the student is Aftab.",
    "The student Aftab is studying in the university.",
    "Aftab is the student of TYCS",
    "The University is located in Pune.",
    "The students are bright.",
    "Reema is a girl.",
    "Reema mother is a teacher. She teaches in girls school.",
    "Indira Gandhi is a girl."
]
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(documents)
k = 2
kmeans = KMeans(n_clusters=k)
kmeans.fit(X)
silhouette_avg = silhouette_score(X, kmeans.labels_)
print("Silhouette Score:", silhouette_avg)
for i in range(k):
    cluster_docs_indices = np.where(kmeans.labels_ == i)[0]
    cluster_docs = [documents[idx] for idx in cluster_docs_indices]
    print(f"\nCluster {i+1}:")
    for doc in cluster_docs:
        print(f" - {doc}")