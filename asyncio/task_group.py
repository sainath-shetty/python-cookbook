import asyncio


async def fetch_data(delay, api_name) -> dict:
    print(f"Fetching data...id:{api_name}")
    await asyncio.sleep(delay)
    print(f"Data fetched...id:{api_name}")
    return {f"data for {api_name}": "Sample data"}


async def main():
    # limitation of gather() is that it doesnot handle errors if one of the job fails it wont stop other jobs sp we will use task group 
    async with asyncio.TaskGroup() as tg:
        task1 = tg.create_task(fetch_data(2, "API_1"))
        task2 = tg.create_task(fetch_data(3, "API_2"))
        task3 = tg.create_task(fetch_data(1, "API_3"))
    for task in [task1, task2, task3]:
        print(f"Received Result: {task.result()}")


asyncio.run(main())
