# MCP AWS Memory Agent

A persistent AI memory agent built using Model Context Protocol (MCP), LangChain, Gemini, and AWS S3.

The agent can store important user information as long-term memories and retrieve them across sessions using MCP tool calling and cloud-based storage.

## Features

* Persistent memory storage using AWS S3
* Memory retrieval across sessions
* MCP server with custom memory tools
* LangChain agent integration
* Gemini-powered conversational AI
* Conversation and debugging logs

## Project Structure

```text
.
├── agent.py
├── mcp_server.py
├── s3_memory.py
├── user_memory.json
├── agent.log
├── requirements.txt
└── README.md
```

## Available Tools

### save_memory

Stores important long-term user information.

Examples:

* User preferences
* Goals
* Interests
* Ongoing projects

### get_memory

Retrieves all stored memories from AWS S3.

## Example

User:

```text
Remember that I love Python and plan to learn it soon.
```

Assistant:

```text
Got it! I've remembered that you love Python and plan to learn it soon.
```

Later:

```text
What do you know about me?
```

Assistant:

```text
You love Python and plan to learn it soon.
```

## Logs

Sample inference runs, conversations, and debugging information can be found in:

```text
agent.log
```

This log file can be used to inspect agent behavior, tool usage, and conversation flow.

## Technologies Used

* Python
* Model Context Protocol (MCP)
* LangChain
* Google Gemini
* AWS S3
* Boto3

## Future Improvements

* Semantic memory search using embeddings
* Memory categorization
* FastAPI backend
* Docker support
* Cloud deployment

## License

MIT License
