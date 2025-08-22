import asyncio
from langchain_mcp_adapters.client import MultiServerMCPClient, load_mcp_tools

async def chatbot():
    client = MultiServerMCPClient({
        "weather": {
            "transport": "stdio",
            "command": "python",
            "args": ["weather.py"]
        }
    })

    async with client.session("weather") as session:
        tools_list = await load_mcp_tools(session)

        # ✅ Convert list → dict
        tools = {tool.name: tool for tool in tools_list}
        weather_tool = tools["get_weather"]

        print("\n🌍 Weather ChatBot (type 'exit' to quit)\n")
        while True:
            city = input("You: ").strip()
            if city.lower() in ["exit", "quit"]:
                print("Bot: 👋 Bye!")
                break

            result = await weather_tool.ainvoke({"location": city})

            # Extract proper text
            if isinstance(result, dict) and "content" in result:
                message = result["content"][0]["text"]
            else:
                message = str(result)

            print(f"Bot: {message}\n")

if __name__ == "__main__":
    asyncio.run(chatbot())

