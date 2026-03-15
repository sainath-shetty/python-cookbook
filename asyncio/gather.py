import asyncio


async def fetch_data(delay, api_name) -> dict:
    print(f"Fetching data...id:{api_name}")
    await asyncio.sleep(delay)
    print(f"Data fetched...id:{api_name}")
    return {f"data for {api_name}": "Sample data"}


async def main():
    results = await asyncio.gather(
        fetch_data(2, "API_1"), fetch_data(3, "API_2"), fetch_data(1, "API_3")
    )
    for result in results:
        print(f"Received Result: {result}")


asyncio.run(main())
