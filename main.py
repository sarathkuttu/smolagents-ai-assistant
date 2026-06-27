import os
from dotenv import load_dotenv

from smolagents import CodeAgent, OpenAIModel

load_dotenv()

model = OpenAIModel(
    model_id="gemini-2.5-flash",
    api_base="https://generativelanguage.googleapis.com/v1beta/openai/",
    api_key=os.getenv("GOOGLE_API_KEY"),
)

agent = CodeAgent(
    model=model,
    tools=[],
)

result = agent.run("What is the capital of Japan?")

print(result)