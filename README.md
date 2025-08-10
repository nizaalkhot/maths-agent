# Maths Agent

A Streamlit web application that acts as a "Maths Agent", helping users solve math problems. The agent uses the Ollama gemma3 language model to provide step-by-step solutions to problems submitted as text or images.

## Features

*   **Interactive Chat Interface:** A user-friendly chat interface built with Streamlit.
*   **Text and Image Input:** Users can type in their math problems or upload an image of a problem.
*   **LLM-Powered Solutions:** Utilizes the Ollama gemma3 model to generate detailed, step-by-step solutions.
*   **Image Clarity Check:** Includes a basic check to ensure that uploaded images are clear enough to be processed.

## How to Run

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/nizaalkhot/maths-agent.git
    ```
2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
3.  **Run the Streamlit application:**
    ```bash
    streamlit run main.py
    ```

## Dependencies

The project's dependencies are listed in the `pyproject.toml` file and can be installed from `requirements.txt`.

*   langchain>=0.3.27
*   langgraph>=0.6.4
*   streamlit>=1.36.0
*   ollama>=0.2.1
*   Pillow>=10.4.0