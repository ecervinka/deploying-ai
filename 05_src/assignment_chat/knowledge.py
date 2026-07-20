import chromadb
from chromadb.utils import embedding_functions


#chroma database
client = chromadb.PersistentClient(
    path="./chroma_db"
)

#embedding function
embedding_function = embedding_functions.DefaultEmbeddingFunction()
collection = client.get_or_create_collection(
    name="running_tips",
    embedding_function=embedding_function
)

#adding the very few running tips I could type out
def add_documents():
    with open("data/running_tips.txt", "r") as f:
        text = f.read()

    tips = text.split("\n\n")
    collection.add(
        documents=tips,
        ids=[str(i) for i in range(len(tips))]
    )

#searching the running tips info 
def search_running_tips(query):
    results = collection.query(
        query_texts=[query],
        n_results=2
    )
    return results["documents"][0]