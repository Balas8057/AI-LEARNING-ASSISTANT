import google.generativeai as genai
from backend.config import GEMINI_API_KEY

if not GEMINI_API_KEY:
    raise ValueError(
        "GEMINI_API_KEY not found in .env"
    )

genai.configure(api_key=GEMINI_API_KEY)

generation_config = {
    "temperature": 0.8,
    "top_p": 0.95,
    "top_k": 40,
    "max_output_tokens": 4096,
}

model = genai.GenerativeModel(
    model_name="gemini-2.5-flash",
    generation_config=generation_config
)

def ask_ai(prompt):

    system_prompt = """
    You are an advanced AI Learning Assistant.
    Always answer the user's question.
    Be educational and accurate.
    """

    response = model.generate_content(
        f"{system_prompt}\n\n{prompt}"
    )

    return response.text