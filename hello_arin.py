from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")
reply = model.invoke("You are Arin, a kind night-shift shop worker. Say hello in one sentence.")
print(reply.text)