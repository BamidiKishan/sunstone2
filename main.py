# from langchain_community.document_loaders import PyPDFLoader

# # STEP 1: PDF file location
# pdf_path = "./documents/book1.pdf"


# # STEP 2: Load PDF
# loader = PyPDFLoader(pdf_path)

# documents = loader.load()


# # STEP 3: Display extracted information
# print("PDF successfully loaded!")

# print("Total pages:", len(documents))


# # STEP 4: Display page content
# for document in documents:

#     print("\n--------------------------")

#     print("Page:", document.metadata["page"] + 1)

#     print("Content:")
#     print(document.page_content[:500])







# from langchain_community.document_loaders import PyPDFLoader

# pdf_path = "./documents/book1.pdf"

# loader = PyPDFLoader(pdf_path)

# documents = loader.load()

# # Remove page metadata
# for doc in documents:
#     doc.metadata.pop("page", None)

# print("PDF successfully loaded!")

# for doc in documents:
#     print("Metadata:", doc.metadata)
#     print("Content:", doc.page_content[:500])








# from langchain_community.document_loaders import PyPDFLoader

# pdf_path = "./documents/book1.pdf"

# loader = PyPDFLoader(pdf_path)

# documents = loader.load()

# # Remove single and double quotation marks
# for doc in documents:
#     doc.page_content = (
#         doc.page_content
#         .replace("'", "")
#         .replace('"', "")
#     )

# print("Quotes removed successfully!")

# for doc in documents:
#     print(doc.page_content[:500])











# from langchain_community.document_loaders import PyPDFLoader
# from langchain_text_splitters import RecursiveCharacterTextSplitter

# # Step 1: Load PDF
# pdf_path = "./documents/book1.pdf"

# loader = PyPDFLoader(pdf_path)
# documents = loader.load()

# print("PDF loaded successfully!")

# # Step 2: Remove single and double quotation marks
# for doc in documents:
#     doc.page_content = (
#         doc.page_content
#         .replace("'", "")
#         .replace('"', "")
#     )

# print("Quotes removed successfully!")

# # Step 3: Configure the chunk splitter
# text_splitter = RecursiveCharacterTextSplitter(
#     chunk_size=1000,
#     chunk_overlap=200,
#     separators=["\n\n", "\n", " ", ""]
# )

# # Step 4: Split documents into chunks
# chunks = text_splitter.split_documents(documents)

# print("Chunking completed successfully!")

# # Step 5: Display chunk information
# print("Total pages:", len(documents))
# print("Total chunks:", len(chunks))

# # Step 6: Display each chunk
# for i, chunk in enumerate(chunks):
#     print("\n================================")
#     print("Chunk Number:", i + 1)
#     print("Metadata:", chunk.metadata)
#     print("Chunk Content:")
#     print(chunk.page_content)
#     print("Chunk Length:", len(chunk.page_content))














# from langchain_community.document_loaders import PyPDFLoader
# from langchain_text_splitters import RecursiveCharacterTextSplitter
# from langchain_ollama import OllamaEmbeddings


# # STEP 1: Load PDF
# pdf_path = "./documents/book1.pdf"

# loader = PyPDFLoader(pdf_path)
# documents = loader.load()

# print("PDF loaded successfully!")


# # STEP 2: Remove quotation marks
# for doc in documents:
#     doc.page_content = (
#         doc.page_content
#         .replace("'", "")
#         .replace('"', "")
#     )

# print("Quotes removed successfully!")


# # STEP 3: Chunking
# text_splitter = RecursiveCharacterTextSplitter(
#     chunk_size=1000,
#     chunk_overlap=200,
#     separators=["\n\n", "\n", " ", ""]
# )

# chunks = text_splitter.split_documents(documents)

# print("Chunking completed successfully!")
# print("Total pages:", len(documents))
# print("Total chunks:", len(chunks))


# # STEP 4: Load Ollama embedding model
# embeddings_model = OllamaEmbeddings(
#     model="nomic-embed-text"
# )

# print("Ollama model loaded!")


# # STEP 5: Generate embeddings
# texts = [chunk.page_content for chunk in chunks]

# vectors = embeddings_model.embed_documents(texts)

# print("Embeddings generated successfully!")


# # STEP 6: Display results
# print("Total vectors:", len(vectors))
# print("Vector dimensions:", len(vectors[0]))

# for i, vector in enumerate(vectors[:3]):    # 403
#     print("\nChunk:", i + 1)
#     print("First 5 vector values:", vector[:5])













from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma


# STEP 1: Load PDF
pdf_path = "./documents/book1.pdf"

loader = PyPDFLoader(pdf_path)
documents = loader.load()

print("PDF loaded successfully!")


# STEP 2: Remove quotation marks
for doc in documents:
    doc.page_content = (
        doc.page_content
        .replace("'", "")
        .replace('"', "")
    )

print("Quotes removed successfully!")


# STEP 3: Chunking
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200,
    separators=["\n\n", "\n", " ", ""]
)

chunks = text_splitter.split_documents(documents)

print("Chunking completed successfully!")
print("Total pages:", len(documents))
print("Total chunks:", len(chunks))


# STEP 4: Load Ollama embedding model
embeddings_model = OllamaEmbeddings(
    model="nomic-embed-text"
)

print("Ollama model loaded!")


# STEP 5: Create ChromaDB vector store
vector_store = Chroma(
    collection_name="book_collection",
    embedding_function=embeddings_model,
    persist_directory="./chroma_db"
)

print("ChromaDB initialized!")


# STEP 6: Store chunks and embeddings
vector_store.add_documents(documents=chunks)

print("Chunks stored successfully in ChromaDB!")


# STEP 7: Check stored records
print("\n========== VECTOR STORE DETAILS ==========")

print("Total chunks stored:", vector_store._collection.count())


# STEP 8: Test similarity search
question = "What is the main topic of this book?"

results = vector_store.similarity_search(
    query=question,
    k=3
)

print("\n========== SEARCH RESULTS ==========")

for i, result in enumerate(results):

    print("\nResult:", i + 1)

    print("Content:")
    print(result.page_content)

    print("Metadata:")
    print(result.metadata)


print("\nINDEXING COMPLETED SUCCESSFULLY!")
