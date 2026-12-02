
# threat_model.py

# os allows us to read environment variables.
import os

# dotenv loads environment variables from the .env file.
from dotenv import load_dotenv

# LangChain's model integration.
from langchain_openai import ChatOpenAI
from langchain_core.messages import AIMessage


# Load environment variables from the project's .env file.
load_dotenv()


# Initialize the actual LLM through the FreeModel API.
llm: ChatOpenAI = ChatOpenAI(
    model="gpt-6-astra",
    base_url="https://freemodel.in/v1",
    api_key=os.environ["FREEMODEL_API_KEY"],
    temperature=0,
)

query: str = input("Enter your query!")

response: AIMessage = llm.invoke(query)

print(f"\n{response.content}\n")