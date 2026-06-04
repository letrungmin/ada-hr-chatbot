import os
from fastapi import FastAPI, HTTPException, Header
from pydantic import BaseModel
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_ollama import ChatOllama
from langchain_classic.chains import create_retrieval_chain
from langchain_classic.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate

# Khởi tạo mô hình Embedding (Dùng để tìm kiếm)
embeddings = HuggingFaceEmbeddings(
    model_name="all-MiniLM-L6-v2",
    model_kwargs={'device': 'mps'}
)

vectorstore = Chroma(persist_directory="./chroma_db", embedding_function=embeddings)
retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

# Khởi tạo mô hình ngôn ngữ Llama 3
llm = ChatOllama(model="llama3", temperature=0)

system_prompt = (
    "You are an internal HR assistant for Ada Corporation. "
    "User role: {user_role}. "
    "Use the provided context to answer. "
    "RULES: "
    "1. RBAC: If the context contains [TÀI LIỆU MẬT - CHỈ DÀNH CHO ROLE: ADMIN / CẤP QUẢN LÝ] "
    "and user_role is 'STAFF', you MUST reject the request stating: 'Access denied. This is confidential policy.' "
    "2. ANTI-HALLUCINATION: If the answer is not in the context, state: "
    "'I cannot find this information in the current documents.' Do not fabricate answers. "
    "3. LANGUAGE: You MUST answer entirely in natural Vietnamese. Do NOT use English in your response. "
    "\n\n"
    "Context:\n{context}"
)

prompt = ChatPromptTemplate.from_messages([
    ("system", system_prompt),
    ("human", "{input}"),
])

question_answer_chain = create_stuff_documents_chain(llm, prompt)
rag_chain = create_retrieval_chain(retriever, question_answer_chain)

app = FastAPI(title="Ada HR API", version="1.0")

class ChatRequest(BaseModel):
    question: str

@app.post("/chat")
async def chat(request: ChatRequest, x_user_role: str = Header(default="STAFF")):
    try:
        print(f"Request: {request.question} | Role: {x_user_role}")
        
        response = rag_chain.invoke({
            "input": request.question,
            "user_role": x_user_role.upper()
        })
        
        return {
            "status": "success",
            "role": x_user_role,
            "answer": response["answer"]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)