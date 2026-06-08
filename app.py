import gradio as gr
from agent import run_agent

demo = gr.Interface(
    fn = run_agent,
    inputs= gr.Textbox(
        label="chat with the agent",
        placeholder="Ask anything..."
    ),
    outputs=[
        gr.Textbox(label="Agent Response"),
        gr.File(label="Download report")     
        ],
    title="Autonomous Research AI Agent",
    description="Project 1 - AI Engineering Journey"

)

demo.launch()
