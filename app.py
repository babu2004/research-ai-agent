import gradio as gr
from agent import run_agent


def chat_agent(message, history):

    response, file_path = run_agent(message)

    history.append(
        {"role": "user", "content": message}
    )

    history.append(
        {"role": "assistant", "content": response}
    )

    return history, file_path


with gr.Blocks() as demo:

    gr.Markdown("# Autonomous Research AI Agent")

    chatbot = gr.Chatbot(
        height=500,
     
    )

    msg = gr.Textbox(
        placeholder="Ask something..."
    )

    file_output = gr.File(
        label="Download Report"
    )

    send_btn = gr.Button("Send")

    send_btn.click(
        fn=chat_agent,
        inputs=[msg, chatbot],
        outputs=[chatbot, file_output]
    )

demo.launch()