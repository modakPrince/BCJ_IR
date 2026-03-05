import re
from collections import defaultdict
class DocumentRetrievalSystem:
	def __init__(self):
		# index maps token -> set of document ids
		self.index = defaultdict(set)
		# documents maps doc_id -> text
		self.documents = {}

	def tokenize(self, text):
		"""Split text into lowercase word tokens."""
		return re.findall(r"\b\w+\b", text.lower())

	def index_document(self, doc_id, text):
		"""Add a document to the index."""
		tokens = self.tokenize(text)
		for token in tokens:
			self.index[token].add(doc_id)
		# store original text
		self.documents[doc_id] = text

	def retrieve_documents(self, query):
		"""Return list of (doc_id, text) that match all tokens in query (AND semantics)."""
		tokens = self.tokenize(query)
		if not tokens:
			return []

		relevant_docs = set()
		for token in tokens:
			if token in self.index:
				if not relevant_docs:
					relevant_docs.update(self.index[token])
				else:
					relevant_docs.intersection_update(self.index[token])
			else:
				# token not in any document -> no match
				return []

		return [(doc_id, self.documents[doc_id]) for doc_id in sorted(relevant_docs)]

if __name__ == "__main__":
	doc_system = DocumentRetrievalSystem()
	# Add documents
	doc_system.index_document(1, "This is the first document")
	doc_system.index_document(2, "This is the second document")
	doc_system.index_document(3, "Another document is here")

	# Search
	query = "first document"
	results = doc_system.retrieve_documents(query)

	# Print results
	print("Query:", query)
	for doc_id, text in results:
		print(f"Document {doc_id}: {text}")