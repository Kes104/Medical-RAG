from langchain import embeddings
from langchain.vectorstores import Qdrant
from langchain.embeddings import SentenceTransformerEmbeddings
from qdrant_client import QdrantClient, client_base

embeddings = SentenceTransformerEmbeddings(
    model_name="NeuML/pubmedbert-base-embeddings"
)

url = "http://localhost:6333"

client = QdrantClient(
    url=url,
    prefer_grpc=False,
)

print(client)

db = Qdrant(client=client, embeddings=embeddings, collection_name="vector_database")

print(db)
print("######################################")

query = "What are the main strategies health professionals should use to manage eye health in diabetes patients?"

docs = db.similarity_search_with_score(query=query, k=2)

for i in docs:
    doc, score = i
    print({"Score": score, "Content": doc.page_content, "metadata": doc.metadata})
