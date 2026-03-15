import asyncio

async def set_future(future,value):
    print("Fetching the value of the future")
    await asyncio.sleep(2)
    future.set_result(value)
    print("setted the future value")
    print('snfkajn')
    await asyncio.sleep(2)
    print('future value cannot be set ')

async def main():
    loop = asyncio.get_running_loop()
    future=loop.create_future()

    asyncio.create_task(set_future(future,"sainath"))
    # in the future we are not waiting for the task to get completed but we are just waiting for the value of the future to get set
    result = await future
    print(f"future : {result}")

asyncio.run(main())