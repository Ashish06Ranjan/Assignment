import os
import time

from dotenv import load_dotenv
from google import genai

from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

# -----------------------------
# Load API Key
# -----------------------------
load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise ValueError("GOOGLE_API_KEY not found in .env file")

client = genai.Client(api_key=api_key)

# -----------------------------
# Gemini Models (Fallback Order)
# -----------------------------
MODELS = [
    "gemini-3.5-flash",
    "gemini-2.5-flash",
    "gemini-2.0-flash",
    "gemini-flash-latest"
]

# -----------------------------
# Embedding Model
# -----------------------------
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# -----------------------------
# Load PDFs
# -----------------------------
def load_documents():

    documents = []

    folder = "documents"

    if not os.path.exists(folder):
        os.makedirs(folder)

    for file in os.listdir(folder):

        if file.endswith(".pdf"):

            path = os.path.join(folder, file)

            loader = PyPDFLoader(path)

            documents.extend(loader.load())

    return documents


# -----------------------------
# Split Documents
# -----------------------------
def split_documents(documents):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )

    return splitter.split_documents(documents)


# -----------------------------
# Create Vector Database
# -----------------------------
def create_vectorstore():

    docs = load_documents()

    if len(docs) == 0:
        print("No PDF found.")
        return

    chunks = split_documents(docs)

    db = FAISS.from_documents(
        chunks,
        embeddings
    )

    db.save_local("vectorstore")

    print("Vector database updated successfully!")


# -----------------------------
# Load Vector Database
# -----------------------------
def load_vectorstore():

    return FAISS.load_local(
        "vectorstore",
        embeddings,
        allow_dangerous_deserialization=True
    )


# -----------------------------
# Ask Question
# -----------------------------
def ask_question(question):

    db = load_vectorstore()

    docs = db.similarity_search(
        question,
        k=3
    )

    context = "\n\n".join(
        doc.page_content
        for doc in docs
    )

    prompt = f"""
You are a helpful AI assistant.

Answer ONLY from the context below.

If the answer is not found in the documents, reply exactly:

"I could not find that information in the uploaded documents."

Context:
{context}

Question:
{question}
"""

    last_error = None

    # Try each Gemini model
    for model in MODELS:

        print(f"\nTrying model: {model}")

        for attempt in range(3):

            try:

                response = client.models.generate_content(
                    model=model,
                    contents=prompt
                )

                print(f"Success using {model}")

                return response.text

            except Exception as e:

                last_error = e

                print(f"Attempt {attempt + 1} failed for {model}")
                print(e)

                if attempt < 2:
                    print("Retrying in 5 seconds...\n")
                    time.sleep(5)

        print(f"{model} unavailable. Trying next model...\n")

    return f"""
⚠️ All Gemini models are currently unavailable.

Please try again in a few minutes.

Last Error:

{last_error}
"""


# -----------------------------
# Run Directly
# -----------------------------
if __name__ == "__main__":

    if not os.path.exists("vectorstore"):
        create_vectorstore()

    while True:

        question = input("\nAsk a question (type exit to quit): ")

        if question.lower() == "exit":
            break

        answer = ask_question(question)

        print("\nAnswer:\n")
        print(answer)