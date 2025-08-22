import asyncio
from langchain_mcp_adapters.client import MultiServerMCPClient, load_mcp_tools

async def main():
    client = MultiServerMCPClient({
        "weather": {
            "transport": "stdio",
            "command": "python",
            "args": ["weather.py"],  # ensure path is correct
        }
    })

    async with client.session("weather") as session:
        tools = await load_mcp_tools(session)

        # tools is a list, print all tool names
        print("Available tools:", [t.name for t in tools])

        # Find the tool by name
        weather_tool = next((t for t in tools if t.name.endswith("get_weather")), None)

        if weather_tool:
            result = await weather_tool.ainvoke({"location": "Madurai"})
            print("Weather Result:", result)
        else:
            print("❌ Tool 'get_weather' not found!")

if __name__ == "__main__":
    asyncio.run(main())







