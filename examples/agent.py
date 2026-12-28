"""Verify an email address and look up a company's email format from your own agent.

    pip install "mcp>=1.9,<2"
    export DOMAILFIX_API_KEY="your key"     # create one at https://domailfix.com/account
    python agent.py
"""
import asyncio
import os

from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client

URL = os.environ.get("DOMAILFIX_MCP_URL", "https://domailfix.achivix.com/mcp")


async def main() -> None:
    headers = {"Authorization": f"Bearer {os.environ['DOMAILFIX_API_KEY']}"}
    async with streamablehttp_client(URL, headers=headers) as (read, write, _):
        async with ClientSession(read, write) as session:
            await session.initialize()
            print("Tools:", ", ".join(t.name for t in (await session.list_tools()).tools))
            for name, args in (("verify_email", {"email": "support@domailfix.com"}),
                               ("find_email_format", {"company": "domailfix.com"})):
                result = await session.call_tool(name, args)
                print(f"\n{name}:")
                for part in result.content:
                    print(getattr(part, "text", part))


if __name__ == "__main__":
    asyncio.run(main())
