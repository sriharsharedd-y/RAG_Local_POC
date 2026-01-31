from fastapi import FastAPI
import chromadb
import ollama

app = FastAPI()
chroma = chromadb.PersistentClient(path="./db")
collection = chroma.get_or_create_collection("docs")

@app.post("/query")
def query(q: str):
    results = collection.query(query_texts=[q], n_results=1)
    context = results["documents"][0][0] if results["documents"] else ""

    answer = ollama.generate(
        model="tinyllama",
        prompt=f"Context:\n{context}\n\nQuestion: {q}\n\nAnswer clearly and concisely:"
    )

    return {"answer": answer["response"]}

@app.post("/add")
def add(text: str, id: str):
    collection.add(documents=[text], ids=[id])
    return {"message": "Document added successfully"}   

@app.delete("/delete")
def delete(id: str):
    collection.delete(ids=[id])
    return {"message": "Document deleted successfully"}

@app.put("/update")
def update(id: str, text: str):
    collection.update(ids=[id], documents=[text])
    return {"message": "Document updated successfully"}

@app.get("/list")
def list():
    return {"documents": collection.get()}  

@app.get("/get")
def get(id: str):
    return {"document": collection.get(ids=[id])}  