import os # to handle the api_key from .env file 
from google import genai #to import the genai
from google.genai import types #to import the genai models
from dotenv import load_dotenv # to import the envirnonment variables ffor storing the api_keys
import gradio as gr #to import the gradio for UI

load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=GEMINI_API_KEY)

languages = {
    "Hindi": "Translate the given sentence into Hindi.",
    "Telugu": "Translate the given sentence into Telugu.",
    "French": "Translate the given sentence into French."
}

def language_translator(question, language):
    system_prompt = languages[language]

    response = client.models.generate_content(
        model="gemini-3.1-flash-lite",
        config=types.GenerateContentConfig(
            system_instruction=system_prompt,
            temperature=0.3,
            max_output_tokens=2000
        ),
        contents=question
    )
    return response.text

demo = gr.Interface(
    fn = language_translator,
    inputs = [
        gr.Textbox(lines = 4, placeholder = " As a question...",label = "Question"),
        gr.Radio(choices = list(languages.keys()), value ="Hindi", label = "Language")

    ],
    outputs = gr.Textbox(lines = 10, label = "Response"),
    title = "Language_Translator",
    description = "Ask a question to convert the langugae from your AI Language Translator witha chosen language."

) 



import os # to handle the api_key from .env file 
from google import genai #to import the genai
from google.genai import types #to import the genai models
from dotenv import load_dotenv # to import the envirnonment variables ffor storing the api_keys
import gradio as gr #to import the gradio for UI

load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=GEMINI_API_KEY)

languages = {
    "Hindi": "Translate the given sentence into Hindi.",
    "Telugu": "Translate the given sentence into Telugu.",
    "French": "Translate the given sentence into French."
}

def language_translator(question, language):
    system_prompt = languages[language]

    response = client.models.generate_content(
        model="gemini-3.1-flash-lite",
        config=types.GenerateContentConfig(
            system_instruction=system_prompt,
            temperature=0.3,
            max_output_tokens=2000
        ),
        contents=question
    )
    return response.text

demo = gr.Interface(
    fn = language_translator,
    inputs = [
        gr.Textbox(lines = 4, placeholder = " As a question...",label = "Question"),
        gr.Radio(choices = list(languages.keys()), value ="Hindi", label = "Language")

    ],
    outputs = gr.Textbox(lines = 10, label = "Response"),
    title = "Language_Translator",
    description = "Ask a question to convert the langugae from your AI Language Translator witha chosen language."

) 


demo.launch(
    server_name="0.0.0.0",
    server_port=7860,
    root_path="/gradio",
    share = True
)





