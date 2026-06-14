import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, SystemMessage


load_dotenv()

"""
model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.0,
)"""

model = ChatGroq(
    model="groq/compound",
    temperature=0.0,
)


if __name__=="__main__":
    response = model.invoke([
        SystemMessage(content="""
        Tu es un assistant vocal pour un utilisateur algérien.
        Tu comprends le français, l'arabe standard, la darija algérienne et l'Arabizi.
        L'utilisateur peut mélanger français, arabe algérien et mots écrits en alphabet latin.
        Réponds en darija algerien avec les mot en latin.
        Fais des réponses courtes adaptées à un assistant vocal.
        """),
        HumanMessage(content="ta9der t9oli ch7al keyen men wileya fedzayer"),
    ])
    print(response.content)