import os
import google.generativeai as genai
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

# Get the API key from the environment variable
# Make sure to set the GOOGLE_API_KEY environment variable in your terminal
# export GOOGLE_API_KEY="YOUR_API_KEY"
try:
    api_key = os.environ["GOOGLE_API_KEY"]
except KeyError:
    print("Error: GOOGLE_API_KEY environment variable not set.")
    print("Please set it to your Google API key.")
    exit(1)


genai.configure(api_key=api_key)

# --- RAG Implementation ---

# 1. Load the document
try:
    with open("chatbot/rag_document.txt", "r") as f:
        rag_document = f.read()
except FileNotFoundError:
    print("Error: rag_document.txt not found in the 'chatbot' directory.")
    exit(1)


# 2. Split the document into chunks (sentences)
document_chunks = rag_document.split('.')
# Remove any empty strings from the list
document_chunks = [chunk.strip() for chunk in document_chunks if chunk.strip()]


# 3. Embed the document chunks
# Use the embedding model
embedding_model = 'models/embedding-001'
# Create embeddings for the document chunks
# The result is a list of lists, where each inner list is an embedding
result = genai.embed_content(
    model=embedding_model,
    content=document_chunks,
    task_type="retrieval_document"
)
document_embeddings = result['embedding']

# Convert to a numpy array for easier calculations
document_embeddings = np.array(document_embeddings)


# --- Chatbot Logic ---

# Create the generative model
generative_model = genai.GenerativeModel('gemini-1.5-flash')

def get_relevant_chunk(user_input):
    """
    Finds the most relevant chunk from the document based on user input.
    """
    # Embed the user's input
    user_embedding = genai.embed_content(
        model=embedding_model,
        content=user_input,
        task_type="retrieval_query"
    )['embedding']

    user_embedding = np.array(user_embedding).reshape(1, -1)

    # Calculate cosine similarity
    similarities = cosine_similarity(user_embedding, document_embeddings)

    # Get the index of the most similar chunk
    most_similar_index = np.argmax(similarities)

    return document_chunks[most_similar_index]


def main():
    """
    A simple command-line chatbot with RAG.
    """
    print("\nWelcome to the Gemini RAG Chatbot!")
    print("Type 'quit' to exit.")

    chat = generative_model.start_chat(history=[])

    while True:
        user_input = input("\nYou: ")
        if user_input.lower() == 'quit':
            break

        # Get the most relevant chunk from the document
        relevant_chunk = get_relevant_chunk(user_input)

        # Create a new prompt with the relevant context
        prompt = f"Based on this information: '{relevant_chunk}', answer the following question: {user_input}"

        print(f"DEBUG: Using context: {relevant_chunk}")

        response = chat.send_message(prompt)
        print(f"Gemini: {response.text}")

if __name__ == "__main__":
    main()
