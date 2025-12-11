import asyncio
import time

async def main1():
    print('Hello ...')
    await asyncio.sleep(1)
    print('... World!')

asyncio.run(main1())

async def say_after(delay,what):
    await asyncio.sleep(delay)
    print(what)

async def main():
    print("Started at ",{time.strftime('%X')})
    task1 = asyncio.create_task(say_after(1,'hello'))
    task2 = asyncio.create_task(say_after(2,'world'))

    await task1
    await task2

    print("Finished at ",{time.strftime('%X')})

asyncio.run(main())

