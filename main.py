from model import model
from stt import transcribe
from tts import spell
from langchain_core.messages import HumanMessage, SystemMessage

import time

def ask(record : str, speech : bool = False, save_as : str ="./records/response.mp3") -> str:
    start = time.time()
    user_text = transcribe(filename=record)
    print(f"Human message : {user_text}")
    response = model.invoke([
        SystemMessage(content="Tu es un assistant vocal. Réponds clairement et brièvement en français."),
        HumanMessage(content=user_text),
    ])
    print(f"Agent response : {response.content}")
    if speech :
        spell(text=response.content, save_as=save_as)
    end = time.time()
    print(f"Execution time = {end - start :.2f}s")
        
        
if __name__=="__main__":
    ask(record="./records/output.mp3")