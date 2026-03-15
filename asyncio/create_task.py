import asyncio


async def fetch_data(delay, api_name) -> dict:
    print(f"Fetching data...id:{api_name}")
    await asyncio.sleep(delay)
    print(f"Data fetched...id:{api_name}")
    return {f"data for {api_name}": "Sample data"}


async def main():

    task1 = asyncio.create_task(fetch_data(2, "API_1"))
    task2 = asyncio.create_task(fetch_data(3, "API_2"))
    task3 = asyncio.create_task(fetch_data(1, "API_3"))
    data1 = await task1
    data2 = await task2
    data3 = await task3
    print(data1, data2, data3)


asyncio.run(main())
