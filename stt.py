import os
from dotenv import load_dotenv
from groq import Groq


load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")

client = Groq(api_key=groq_api_key)

def transcribe(filename : str) -> str:
    with open(filename, "rb") as file:
        transcription = client.audio.transcriptions.create(
            file=(filename, file.read()),
            model="whisper-large-v3-turbo",
            response_format="json",
            temperature=0.0,
        )
    return transcription.text

if __name__=="__main__":
    print(transcribe("./records/output.mp3"))