from fastmcp import Client
import asyncio

async def main():
    async with Client("http://localhost:50873/sse") as client:
        tools = await client.list_tools()
        print("Available tools:")
        for tool in tools:
            print(f"- {tool.name}: {tool.description}")
        
        print('\n=== Testing get_database_schema ===')
        result = await client.call_tool("get_database_schema", {})
        schema = result.data
        print(f"Schema length: {len(schema)} characters")
        print("First 500 characters:")
        print(schema[:500] + "..." if len(schema) > 500 else schema)
        
        print('\n=== Testing execute_sql ===')
        query = "SELECT Name FROM Artist LIMIT 5"
        print(f"Query: {query}")
        result = await client.call_tool("execute_sql", {"query": query})
        print("Result:")
        print(result.data)

if __name__ == "__main__":
    asyncio.run(main())

