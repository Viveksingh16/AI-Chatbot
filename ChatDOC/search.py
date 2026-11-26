import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
from text_splitter import chunks

model = SentenceTransformer("all-MiniLM-L6-v2")

index = faiss.read_index("faiss_index.bin")

question = input("Ask a question: ")

question_embedding = model.encode([question])

question_embedding = np.array(question_embedding).astype("float32")

distances, indices = index.search(question_embedding, k=3)

print("\nRelevant Answers:\n")

for i in indices[0]:
    print(chunks[i])
    print("-------------------")