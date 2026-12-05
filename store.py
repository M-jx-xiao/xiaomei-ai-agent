import chromadb
from chromadb.utils import embedding_functions
from chunk import chunks

zh_model = embedding_functions.SentenceTransformerEmbeddingFunction(
    model_name="BAAI/bge-small-zh-v1.5"
)

client = chromadb.PersistentClient(path="chroma_db")
collection = client.get_or_create_collection("policies_zh", embedding_function=zh_model)
if __name__ == "__main__":
    collection.upsert(
        ids=[f"chunk-{i}" for i in range(len(chunks))],
        documents=[c["full"] for c in chunks],
        metadatas=[{"page": c["page"], "section": c["section"]} for c in chunks],
    )
    print(f"已存入 {collection.count()} 段")

    results = collection.query(query_texts=["退款多久到账"],n_results=3)
    for doc in results["documents"][0]:
        print("找到：", doc)