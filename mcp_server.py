from mcp.server.fastmcp import FastMCP
import json
from logger import log_message

from s3_memory import (
    save_memory_to_s3,
    get_memories_from_s3
)

mcp = FastMCP("MemoryAgent")


@mcp.tool()
def save_memory(memory: str) -> str:
    """
    Save a single important long-term memory.

    Rules:
    - Call this tool at most ONCE per user message.
    - Save only one concise memory statement.
    - Do not save multiple paraphrases or variations.
    - Store long-term useful facts such as:
      * preferences
      * goals
      * projects
      * interests
      * skills
    - Do not store temporary details or casual conversation.
    - If the information is already stored, do not save it again.
    """
    
    save_memory_to_s3(memory)

    log_message("Memory Saved", memory)

    return "Memory saved successfully."


@mcp.tool()
def get_memory() -> list[str]:
    """
    Retrieve stored user memories.

    Use this tool only when:
    - The user asks what you know about them.
    - The user asks to recall saved memories.
    - A previously saved memory is directly relevant to answering the user's question.

    Do not call this tool unnecessarily.
    """

    log_message("Memory Retrieved", "Retrieving memories from S3...")

    return get_memories_from_s3()


if __name__ == "__main__":
    mcp.run(transport="streamable-http")