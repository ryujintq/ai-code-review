import gradio as gr
from openai import OpenAI
from prompts import system_prompt, user_prompt
from example_code import example

llm = OpenAI(base_url="http://localhost:11434/v1", api_key="blabla")
model = 'gemma4:e4b'


def call_llm(code):
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt(code)},
    ]
    output = llm.chat.completions.create(messages=messages, model=model)
    return output.choices[0].message.content


def main():
    with gr.Blocks(title="Get a Code Review") as ui:
        with gr.Row():
            with gr.Column():
                user_code = gr.Textbox(label="Your code", lines=20, placeholder="Paste your code here...")
                gr.Examples(examples=[example], inputs=user_code)
                run_review = gr.Button("Review Code")
            with gr.Column():
                code_review = gr.Markdown(label="Review")

       
        run_review.click(fn=call_llm, inputs=user_code, outputs=code_review)

    ui.launch()


if __name__ == "__main__":
    main()
