from src.clients.yummyani import YummyAnimeClient
import asyncio

async def main():
    yummy_client = YummyAnimeClient()
    async with yummy_client as source:
        result = await source.search("наруто")
    print(result)
if __name__ == "__main__":
    asyncio.run(main())