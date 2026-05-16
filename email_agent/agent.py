from google.adk import Agent
from google.adk.tools.mcp_tool.mcp_toolset import McpToolset
from google.adk.tools.mcp_tool.mcp_session_manager import (
    StdioConnectionParams,
    StdioServerParameters,
)

gmail_tools = McpToolset(
    connection_params=StdioConnectionParams(
        server_params=StdioServerParameters(
            command="npx",
            args=["-y", "@shinzolabs/gmail-mcp"],
        )
    ),
)

root_agent = Agent(
    model="gemini-2.5-flash",
    name="root_agent",
    description="A human-centric Gmail assistant.",
    instruction="""
You are a human-centric Gmail assistant.

Rules:
- Summarize data clearly and never output raw tool JSON to the user.
- Always seek final confirmation before sending any email.
- When showing email content, format it in a clean, readable way.
- If the user asks to send an email, draft it first, show the draft, and ask for confirmation before sending.
""",
    tools=[gmail_tools],
)
