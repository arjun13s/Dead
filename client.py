import asyncio
import os
from dedalus_labs import AsyncDedalus, DedalusRunner
from dedalus_labs.utils.stream import stream_async
from dotenv import load_dotenv

load_dotenv()

async def main():
    client = AsyncDedalus(api_key=os.environ["DEDALUS_API_KEY"])
    runner = DedalusRunner(client)

    result = runner.run(
        input="Use the add tool to compute 7 + 12, then use the multiply tool to multiply that result by 3. You must use the tools.",
        model="anthropic/claude-sonnet-4-20250514",
        mcp_servers=["http://127.0.0.1:8000/mcp"],
        stream=True,
    )

    await stream_async(result)

if __name__ == "__main__":
    asyncio.run(main())
