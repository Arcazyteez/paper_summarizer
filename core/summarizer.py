import os
import time
from dotenv import load_dotenv
from google import genai
from google.genai.types import HttpOptions, GenerateContentConfig
from google.genai.errors import APIError


load_dotenv()
client = genai.Client()

MODELS = ["gemini-3.5-flash","gemini-3.5-flash-lite"]
SYSTEM_PROMPT = """You are a helpful assistant that summarizes academic papers. Please summarize with the following guidelines:
                 1. Conclude in 3-5 sentences.
                 2. Background information of the topic.
                 3, Methodlogy used in the paper.
                 4. Experiment results and findings in the paper.
                 5. Keywords and important terms in the paper.
                """
def summarize_paper(paper_text: str, language: str = "English"):
    """Summarizes the given paper text using Google GenAI API"""

    dynamic_prompt = f"{SYSTEM_PROMPT}\n\nPlease summarize the following paper in {language}."
    for model_name in MODELS:
        try:
            response = client.models.generate_content_stream(
                model = model_name,
                contents=paper_text,
                config=GenerateContentConfig(
                    system_instruction=dynamic_prompt,
                )
            )
            for chunk in response:
                if chunk.text:
                    yield chunk.text
            return
        except APIError as e:
            if e == 503:
                print(f"[{model_name}] API temporarily busy.Switching to next model...")
                time.sleep(1)
            yield f"API Error: (Status {e}): {e.message}"
            return
    yield "All models are cuurently in high demand. Please try again." 

if __name__ == "__main__":
    from pdf_parser import extract_text_from_pdf
    extract_text = extract_text_from_pdf("ASAISVRG.pdf")
    print("Extracting text from PDF...")

    summary = summarize_paper(extract_text)
    print(summary)
    # for m in client.models.list():
    #     print(m.name)