# app.py
import gradio as gr
from emotion_to_playlist_generator import ai_chatbot

custom_css = """
/* Overall Container and Background */
.gradio-container {
    font-family: 'Poppins', sans-serif;
    background: linear-gradient(135deg, #2c3e50, #4a69bd);
    color: #ecf0f1;
    min-height: 100vh;
}
/* Heading and Description Styles */
h1, h2, h3 {
    font-weight: 700;
    text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
    color: #ecf0f1;
    margin: 5px 0;
}
/* Main Title */
.main-title {
    font-size: 2.8em;
    color: #ffffff;
    letter-spacing: 1.5px;
    animation: fadeInDown 1.0s ease-in-out;
}
/* Subtitle */
.subtitle {
    font-size: 1.2em;
    color: #bdc3c7;
    margin-top: 10px;
    animation: fadeInUp 1.0s ease-in-out;
}
/* Chatbot Specific Styles */
#chatbot {
    background-color: rgba(255, 255, 255, 0.1) !important;
    backdrop-filter: blur(10px);
    border-radius: 20px;
    padding: 15px;
    border: 1px solid rgba(255, 255, 255, 0.2);
    box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
    animation: scaleIn 0.5s ease-out;
}
#chatbot .message.user {
    background: linear-gradient(45deg, #1abc9c, #2ecc71) !important;
    color: white !important;
    font-weight: 600;
    border-radius: 20px 20px 5px 20px;
    padding: 10px 15px;
    transition: transform 0.2s ease-in-out;
}
#chatbot .message.user:hover {
    transform: scale(1.02);
}
#chatbot .message.bot {
    background: rgba(255, 255, 255, 0.95) !important;
    color: #2c3e50 !important;
    border-radius: 20px 20px 20px 5px;
    padding: 12px 18px;
    font-size: 1.05em;
    line-height: 1.5em;
    box-shadow: 0 4px 15px rgba(0,0,0,0.1);
}

/* 🎯 FINAL FIX: Target the span element inside the button and use !important */
.gradio-container .gr-examples .gr-button-secondary span {
    color: #000000 !important; /* Force the text color to be black */
}
/* Style the button itself for the background and border */
.gradio-container .gr-examples .gr-button-secondary {
    background: #ffffff !important;
    border: 1px solid #dee2e6 !important;
    font-weight: 500;
    transition: all 0.2s ease-in-out;
}
.gradio-container .gr-examples .gr-button-secondary:hover {
    background: #f1f3f5 !important;
    transform: translateY(-2px);
    box-shadow: 0 0 10px rgba(0, 0, 0, 0.1);
}

/* Input and Button Styles */
.gr-button-primary {
    background: linear-gradient(45deg, #3498db, #2980b9) !important;
    color: white !important;
    border: none;
    font-weight: bold;
    border-radius: 50px;
    padding: 10px 25px;
    transition: transform 0.2s ease-in-out, box-shadow 0.2s ease-in-out;
}
.gr-button-primary:hover {
    transform: translateY(-2px);
    box-shadow: 0 4px 10px rgba(0, 0, 0, 0.2);
}
/* Keyframe Animations */
@keyframes fadeInDown {
    from { opacity: 0; transform: translateY(-20px); }
    to { opacity: 1; transform: translateY(0); }
}
@keyframes fadeInUp {
    from { opacity: 0; transform: translateY(20px); }
    to { opacity: 1; transform: translateY(0); }
}
@keyframes scaleIn {
    from { opacity: 0; transform: scale(0.95); }
    to { opacity: 1; transform: scale(1); }
}
"""

with gr.Blocks(css=custom_css, title="Musical Vibe Assistant") as demo:
    gr.HTML(
        """
        <div style='text-align: center; margin-bottom: 30px; padding-top: 20px;'>
            <h1 class="main-title">🎶 Musical Vibe Assistant</h1>
            <p class="subtitle">Describe your mood or a scene — get a personalized playlist 🎧</p>
        </div>
        """
    )

    gr.ChatInterface(
        fn=ai_chatbot,
        chatbot=gr.Chatbot(elem_id="chatbot", height=550),
        title=None, 
        description=None, 
        examples=[
            ["I’m heartbroken after a breakup", []],
            ["I feel like dancing in the rain", []],
            ["Nostalgic and missing home", []],
            ["Studying late night and need chill vibes", []],
            ["Feeling like a main character walking through a city at night", []],
        ],
        theme=gr.themes.Soft()
    )

if __name__ == "__main__":
    demo.launch()