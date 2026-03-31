import os
import io
import sys
from dotenv import load_dotenv
from openai import OpenAI
import gradio as gr
from IPython.display import Markdown, display

load_dotenv(override=True)

groq_api_key=os.getenv("GROQ_API_KEY")

groq_url="https://api.groq.com/openai/v1"

groq=OpenAI(base_url=groq_url,api_key=groq_api_key)

GROQ_MODEL="openai/gpt-oss-120b"

def system_prompt_for(input_lang, output_lang):
    return f"""
Your task is to convert {input_lang} code into high performance {output_lang} code.
Respond only with {output_lang} code. Do not provide any explanation other than occasional comments.
The {output_lang} response must produce identical output in the fastest possible time.
"""

def user_prompt_for(code, input_lang, output_lang):
    return f"""
Port this {input_lang} code to {output_lang} with the fastest possible implementation.

Respond only with {output_lang} code.

{input_lang} code to port:

```{input_lang}
{code}
"""

def messages_for(code, input_lang, output_lang):
    return [
        {"role": "system", "content": system_prompt_for(input_lang, output_lang)},
        {"role": "user", "content": user_prompt_for(code, input_lang, output_lang)}
    ]
 
        
def port(code, input_lang, output_lang):
    response = groq.chat.completions.create(
        model=GROQ_MODEL,
        messages=messages_for(code, input_lang, output_lang)
    )
    
    reply = response.choices[0].message.content
    reply = reply.replace(f'```{output_lang.lower()}', '')
    reply = reply.replace(f'```{output_lang.upper()}', '')
    reply = reply.replace('```', '')
    
    return reply.strip()


from styles import CSS

LANGUAGES = ["python", "cpp", "java", "rust", "go", "javascript", "c"]

with gr.Blocks(css=CSS, theme=gr.themes.Monochrome(), title="Code Converter") as ui:

    with gr.Row(equal_height=True):
        with gr.Column(scale=6):
            input_code = gr.Code(
                label="Input Code",
                language="python",
                lines=26
            )

        with gr.Column(scale=6):
            output_code = gr.Code(
                label="Converted Code",
                value="",
                language=None,
                lines=26
            )

    with gr.Row(elem_classes=["controls"]):
        input_lang = gr.Dropdown(
            choices=LANGUAGES,
            value="python",
            label="Input Language"
        )

        output_lang = gr.Dropdown(
            choices=LANGUAGES,
            value="cpp",
            label="Output Language"
        )

        convert = gr.Button("Convert", elem_classes=["convert-btn"])

    # 🔥 Direct call to port (no wrapper)
    convert.click(
        fn=port,
        inputs=[input_code, input_lang, output_lang],
        outputs=[output_code]
    )

    # 🔥 Dynamically update editor languages
    input_lang.change(
        lambda lang: gr.Code(language=lang),
        inputs=input_lang,
        outputs=input_code
    )

    output_lang.change(
        lambda lang: gr.Code(language=lang),
        inputs=output_lang,
        outputs=output_code
    )

ui.launch(inbrowser=True)