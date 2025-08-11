from fastmcp import Client
import asyncio
import pprint

async def main():
    async with Client("http://localhost:8000/sse") as client:
        tools = await client.list_tools()
        print("Available tools:")
        for tool in tools:
            print(f"- {tool.name}: {tool.description}")
        
        print('\nTesting add tool: (3, 5)')
        result = await client.call_tool("add", {"a": 3, "b": 5})
        print(f"Result: {result.data}")
        
        print('\nTesting multiply tool: (8, 12)')
        result = await client.call_tool("multiply", {"a": 8, "b": 12})
        print(f"Result: {result.data}")

if __name__ == "__main__":
    asyncio.run(main())

