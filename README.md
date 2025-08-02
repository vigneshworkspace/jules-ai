# Gemini RAG Chatbot

This is a simple command-line chatbot built with Python that uses Google's Gemini Pro model and Retrieval-Augmented Generation (RAG).

## Features

*   **Conversational AI:** Powered by the `gemini-1.5-flash` model.
*   **Retrieval-Augmented Generation (RAG):** The chatbot uses a local document (`chatbot/rag_document.txt`) to provide context-aware answers. It finds the most relevant information from the document to answer your questions.
*   **Simple Command-Line Interface:** Easy to run and interact with from your terminal.

## Prerequisites

*   Python 3.6+
*   A Google API key with the "Generative Language API" enabled. You can get one from the [Google AI Studio](https://aistudio.google.com/app/apikey).

## Setup

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd <repository-directory>
    ```

2.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Set your Google API Key:**
    You need to set your Google API key as an environment variable.

    **On macOS/Linux:**
    ```bash
    export GOOGLE_API_KEY="YOUR_API_KEY"
    ```

    **On Windows (Command Prompt):**
    ```bash
    set GOOGLE_API_KEY="YOUR_API_KEY"
    ```
    > **Note:** Replace `"YOUR_API_KEY"` with your actual Google API key.

## Running the Chatbot

Once you have completed the setup, you can run the chatbot with the following command:

```bash
python chatbot/app.py
```

You can then start chatting with the bot. Type `quit` to exit.

## Project Structure

*   `chatbot/app.py`: The main application file containing the chatbot logic.
*   `chatbot/rag_document.txt`: The document used for Retrieval-Augmented Generation. You can modify this file to change the chatbot's knowledge base.
*   `requirements.txt`: A list of the Python dependencies required for this project.