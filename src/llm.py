
import ollama
from PIL import Image
import io
from src.utils import is_image_clear

system_prompt = """You are a Math professor who is very good at solving maths problem.
Provide the best solution of the given math problem wih the clear step by step explanation. 
Also provide the name of the solution or thery you are using in proper text formating"""

def get_ollama_response(prompt, image_bytes=None):
    """
    Gets the response from the ollama gemma3 model.
    """
    try:
        if image_bytes:
            if not is_image_clear(image_bytes):
                return "The uploaded image is not clear or doesn't look like a math problem. Please upload a clearer image."

            response = ollama.chat(
                model="gemma3",
                messages=[
                    {
                        "role": "system",
                        "content": system_prompt,
                    },
                    {
                        "role": "user",
                        "content": prompt,
                        "images": [image_bytes],
                    },
                ],
            )
        else:
            response = ollama.chat(
                model="gemma3",
                messages=[
                    {
                        "role": "system",
                        "content": system_prompt,
                    },
                    {
                        "role": "user",
                        "content": prompt,
                    },
                ],
            )
        return response["message"]["content"]
    except Exception as e:
        return f"An error occurred: {e}"
