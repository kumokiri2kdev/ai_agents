from strands import Agent
from dotenv import load_dotenv

MODEL_ID="us.anthropic.claude-sonnet-4-5-20250929-v1:0"


load_dotenv()

agent = Agent(MODEL_ID)
agent("Strandsってどういう意味？")

