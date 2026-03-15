import asyncio

shared_resource=0

lock = asyncio.Lock()

async def memory_update(id):
    global shared_resource
    print("Resource modification function")
    async with lock:
        # whatever inside the async with lock is protected by the lock and only one task can access it at a time
        print(f"Resource before modify by {id}: {shared_resource}")
        shared_resource+=1
        await asyncio.sleep(1)
        print(f"Resource after modify by {id}: {shared_resource}")


async def main():
    await asyncio.gather(*(memory_update(i) for i in range(0,5)))
asyncio.run(main())
