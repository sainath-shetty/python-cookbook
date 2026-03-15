import asyncio

shared_resource = 0

# Semaphore = "At most N tasks can access the resource simultaneously"


async def access_resource(id, semaphore):
    global shared_resource
    print(f"Task {id} is waiting to access the resource")
    async with semaphore:
        print(f"Task {id} reached the resource:{shared_resource}")
        shared_resource += 1
        await asyncio.sleep(2)
        print(f"Task {id} modified the resource:{shared_resource}")


async def main():
    semaphore = asyncio.Semaphore(2)  # Only 2 tasks can access the resource at a time
    tasks = [access_resource(i, semaphore) for i in range(5)]
    await asyncio.gather(*tasks)


asyncio.run(main())
