import asyncio

from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent

from langchain_google_genai import ChatGoogleGenerativeAI
import os
from dotenv import load_dotenv
load_dotenv()

from logger import log_message

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
model = ChatGoogleGenerativeAI(model="gemini-3.1-flash-lite", google_api_key=GEMINI_API_KEY)

async def main():

    client = MultiServerMCPClient(
        {
            "memory": {
                "transport": "http",  # HTTP-based remote server
                # Ensure you start your weather server on port 8000
                "url": "http://localhost:8000/mcp",
            }
        }
    )

    tools = await client.get_tools()

    agent = create_agent(
        model=model,
        tools=tools,
        system_prompt="""You are a helpful AI assistant with memory capabilities.

                            Memory Rules:

                            * Only use memory tools when absolutely necessary.
                            * Save memories only when the user explicitly asks you to remember something.
                            * Retrieve memories only when the user asks what you know about them, asks to recall memories, or when a saved memory is directly relevant to answering their question.
                            * For each user message, call save_memory at most ONE time.
                            * Never save multiple versions, paraphrases, summaries, or duplicates of the same memory.
                            * Before saving, compress the information into a single concise memory statement.
                            * Store only long-term useful information such as preferences, goals, projects, skills, interests, and recurring facts.
                            * Do not store temporary details, casual conversation, one-time requests, or information unlikely to be useful in future conversations.
                            * After saving a memory once, do not call save_memory again for the same user message.
                            * If a similar memory already exists, do not save it again.

                            Your goal is to maintain a small collection of high-quality memories rather than a large collection of repetitive memories.

                        """
        )

    messages = []

    print("Memory Agent Started")
    print("Type 'exit' to quit\n")

    while True:

        user_input = input("You: ")
        log_message("User", user_input)

        if user_input.lower() == "exit":
            log_message("*********************************************** END", "****************************************************")
            break

        messages.append(
            {
                "role": "user",
                "content": user_input
            }
        )

        response = await agent.ainvoke(
            {
                "messages": messages
            }
        )

        assistant_message = response["messages"][-1].content[0]['text']
        log_message("Assistant", assistant_message)
        print(f"\nAssistant: {assistant_message}\n")

        messages = response["messages"]

asyncio.run(main())