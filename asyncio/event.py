import asyncio

async def wait_function(event):
    print("waiting for the event to get set")
    await event.wait()
    print("execution finished")

async def setter_function(event):
    await asyncio.sleep(2)
    event.set()
    print("event got set here ")

async def main():
    event=asyncio.Event()
    await asyncio.gather(wait_function(event),setter_function(event))

asyncio.run(main())