import gradio as gr
from jinja2 import Template
from card_template import MODEL_CARD_TEMPLATE, MARKDOWN_TEMPLATE
import os

def generate_visual_card(name, version, m_type, license, desc, train_data, d_size, acc, lat, f1, limits):
    template = Template(MODEL_CARD_TEMPLATE)
    html_output = template.render(
        name=name,
        version=version,
        model_type=m_type,
        license=license,
        description=desc,
        training_data=train_data,
        dataset_size=d_size,
        accuracy=acc,
        latency=lat,
        f1_score=f1,
        limitations=limits
    )
    return html_output

def export_markdown(name, version, m_type, license, desc, train_data, d_size, acc, lat, f1, limits):
    template = Template(MARKDOWN_TEMPLATE)
    md_content = template.render(
        name=name,
        version=version,
        model_type=m_type,
        license=license,
        description=desc,
        training_data=train_data,
        dataset_size=d_size,
        accuracy=acc,
        latency=lat,
        f1_score=f1,
        limitations=limits
    )
    
    file_path = "MODEL_CARD.md"
    with open(file_path, "w") as f:
        f.write(md_content)
    return file_path

# Load CSS
with open("style.css", "r") as f:
    custom_css = f.read()

# Gradio Interface
with gr.Blocks(css=custom_css, theme=gr.themes.Soft()) as demo:
    gr.Markdown("# 🔳 Model Card Generator")
    gr.Markdown("Automate your AI documentation with premium, shareable model cards.")
    
    with gr.Row():
        with gr.Column(scale=1):
            gr.Markdown("### 📝 Model Metadata")
            m_name = gr.Textbox(label="Model Name", value="NeuroFlow-X1")
            m_ver = gr.Textbox(label="Version", value="1.0.4")
            m_type = gr.Dropdown(label="Model Type", choices=["Transformer", "CNN", "RNN", "Diffusion", "GAN"], value="Transformer")
            m_lic = gr.Dropdown(label="License", choices=["MIT", "Apache 2.0", "GPL", "Restricted"], value="Apache 2.0")
            m_desc = gr.TextArea(label="Description", value="A high-performance language model optimized for low-latency edge computing.")
            
            with gr.Accordion("Dataset & Metrics", open=False):
                m_train = gr.Textbox(label="Training Data", value="OpenWebText + Proprietary Financial Data")
                m_size = gr.Number(label="Dataset Size (Samples)", value=50000000)
                m_acc = gr.Slider(label="Accuracy (%)", minimum=0, maximum=100, value=94.5)
                m_lat = gr.Number(label="Latency (ms)", value=12)
                m_f1 = gr.Slider(label="F1 Score", minimum=0, maximum=1, value=0.92)
            
            m_limits = gr.TextArea(label="Limitations & Biases", value="May struggle with highly technical medical jargon. Potential bias towards Western cultural contexts.")
            
            btn_generate = gr.Button("✨ Update Live Preview", variant="primary")
            btn_export = gr.Button("💾 Export as Markdown")
            file_output = gr.File(label="Download Card")

        with gr.Column(scale=2):
            gr.Markdown("### 👀 Preview")
            html_preview = gr.HTML()

    # Interactivity
    btn_generate.click(
        fn=generate_visual_card,
        inputs=[m_name, m_ver, m_type, m_lic, m_desc, m_train, m_size, m_acc, m_lat, m_f1, m_limits],
        outputs=html_preview
    )
    
    btn_export.click(
        fn=export_markdown,
        inputs=[m_name, m_ver, m_type, m_lic, m_desc, m_train, m_size, m_acc, m_lat, m_f1, m_limits],
        outputs=file_output
    )

    # Trigger initial load
    demo.load(
        fn=generate_visual_card,
        inputs=[m_name, m_ver, m_type, m_lic, m_desc, m_train, m_size, m_acc, m_lat, m_f1, m_limits],
        outputs=html_preview
    )

if __name__ == "__main__":
    demo.launch()
