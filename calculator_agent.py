from langchain_aws.chat_models import ChatBedrock
from langchain.agents import initialize_agent, AgentType
from langchain.tools import Tool
import boto3

# Bedrock client
bedrock = boto3.client("bedrock-runtime", region_name="us-west-2")

# Define LLM
llm = ChatBedrock(
    client=bedrock,
    model_id="anthropic.claude-3-sonnet-20240229-v1:0",
)

# Define Calculator toll 
def add_numbers(input_text: str) -> str:
    try:
        a, b = map(float, input_text.split())
        return str(a+b)
    except Exception:
        return "Please provide two numbers seperated by space."
add_tool = Tool(
    name="Adder",
    func=add_numbers,
    description="Adds two numbers"
)

# Initialize agent
agent = initialize_agent(
    tools=[add_tool],
    llm=llm,
    agent_type=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    verbose=False
)

# Chat loop
print ("Calculator agent ready! Type 'exit' to quit.\n")

while True:
    user_input = input ("You: ")
    if user_input.lower() == "exit":
        print("Goodbye")
        break
    response = agent.run(user_input)
    print("Bot: ", response,"\n")
