import gradio as gr
import whisper

model = whisper.load_model("tiny")

def transcribe_audio(audio_path):
    result = model.transcribe(audio_path)
    return result["text"]

iface = gr.Interface(
    fn=transcribe_audio,
    inputs=gr.Audio(type="filepath"),
    outputs="text",
    title="Transcritor de Áudio/Vídeo",
    description="Envie um arquivo de áudio ou vídeo para transcrever o conteúdo para texto. A transcrição será exibida na tela e poderá ser baixada como um arquivo .txt."
)

if __name__ == "__main__":
    iface.launch()

