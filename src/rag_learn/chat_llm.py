import os
from dotenv import load_dotenv
from openai import OpenAI
from langchain_openai import ChatOpenAI
from prompt.system_prompt import SYSTEM_PROMPT
from document_embed_store import create_or_load_chroma_database
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

import warnings

warnings.filterwarnings(
    "ignore",
    message="Relevance scores must be between 0 and 1",
    category=UserWarning,
)

load_dotenv()

print(f"OLLAMA_API_KEY: {os.getenv('OLLAMA_API_KEY')}")
print(f"OLLAMA_BASE_URL: {os.getenv('OLLAMA_BASE_URL')}")
print(f"OLLAMA_MODEL: {os.getenv('OLLAMA_MODEL')}")
llm = ChatOpenAI(
    model=os.getenv("OLLAMA_MODEL", "llama3.2:latest"),  # Replace with any model pulled in Ollama
    base_url=os.getenv("OLLAMA_BASE_URL", 'http://localhost:11434/v1'),
    api_key=os.getenv("OLLAMA_API_KEY", None),
    temperature=0,
    extra_body={"options": {"num_ctx": 2048}}
)


vectorstore = create_or_load_chroma_database()

retriever = vectorstore.as_retriever(search_type="similarity_score_threshold",
    search_kwargs={
        "k": 20,
        "score_threshold": 0.10,  # Blocks negative/near-zero scores like -0.0008
    }
    )


docs = retriever.invoke("Who is Alex Chen?")

context_docs_string = (
    "\n\n---\n\n".join(
        f"[Source: {d.metadata.get('file_name', 'Unknown')} | Type: {d.metadata.get('document_type', '')}]\n{d.page_content}"
        for d in docs
        if d.page_content.strip()
    )
    if docs
    else "No relevant documents found."
)
system_prompt = SYSTEM_PROMPT.format(context=context_docs_string)
response = llm.invoke([
    SystemMessage(content=system_prompt),
    HumanMessage(content=
                 f"{"Who is Alex Chen?"}\n\n"
        "Using ONLY the Context above, write a detailed 10-to-12 sentence biography of Alex Chen. "
        "Convert every single detail (birth date, job title, location, salary, every career milestone, "
        "and every annual performance review) into its own complete sentence.")
])
print(response.content)