import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
print("Boolean Document Retrieval System using Pandas and Scikit-learn")
corpus = [
    "This is the first document",
    "This is the second document",
    "Another document is here",
    "This document is the first one",
]
print("The documents in the corpus are:")
print(corpus)
vectorizer= CountVectorizer()
X = vectorizer.fit_transform(corpus)
df = pd.DataFrame(X.toarray(), columns=vectorizer.get_feature_names_out())
print("The document-term matrix is:")
print(df)
and_data = df[(df['this']==1) & (df['first']==1)]
print("Documents matching the AND query 'this AND first':")
print(and_data)
or_data = df[(df['second']==1) | (df['another']==1)]
print("Documents matching the OR query 'second OR another':")
print(or_data)
not_data = df[~(df['here']==1)]
print("Documents matching the NOT query 'NOT here':")
print(not_data)
print("End of Boolean Document Retrieval System")