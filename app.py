import os
from flask import Flask, render_template, request, jsonify
from langchain_community.document_loaders import PyMuPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_ollama import OllamaLLM
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

app = Flask(__name__)

# Config from your local stack
MODEL_PATH = "./local_minilm_model"
DB_PATH = "./faiss_db"
embeddings = HuggingFaceEmbeddings(model_name=MODEL_PATH)
llm = OllamaLLM(model="llama3.2")
vectorstore = None

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload():
    global vectorstore
    file = request.files['file']
    if file:
        path = os.path.join("./data", file.filename)
        file.save(path)
        
        # Ingestion logic
        loader = PyMuPDFLoader(path)
        chunks = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200).split_documents(loader.load())
        vectorstore = FAISS.from_documents(chunks, embeddings)
        vectorstore.save_local(DB_PATH)
        return jsonify({"message": "Document indexed!"})

@app.route('/query', methods=['POST'])
def query():
    global vectorstore
    user_input = request.json.get('query')
    
    if not vectorstore and os.path.exists(DB_PATH):
        vectorstore = FAISS.load_local(DB_PATH, embeddings, allow_dangerous_deserialization=True)
    
    if not vectorstore:
        return jsonify({"answer": "Upload a PDF first."})

    # Your LCEL pipeline
    retriever = vectorstore.as_retriever(search_kwargs={"k": 2})
    template = "Context: {context}\nQuestion: {input}\nAnswer:"
    prompt = PromptTemplate(template=template, input_variables=["context", "input"])
    
    chain = (
        {"context": retriever | (lambda docs: "\n\n".join(d.page_content for d in docs)), "input": RunnablePassthrough()}
        | prompt | llm | StrOutputParser()
    )
    
    return jsonify({"answer": chain.invoke(user_input)})

if __name__ == '__main__':
    if not os.path.exists("./data"): os.makedirs("./data")
    app.run(debug=True, port=5000)