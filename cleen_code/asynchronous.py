import asyncio

async def task(name):
    print(f"{name} started")
    await asyncio.sleep(1)        # gives control back to the event loop
    print(f"{name} finished")

async def main():
    await asyncio.gather(
        task("A"),
        task("B"),
        task("C")
    )

#asyncio.run(main())


async def task1():
    while True:

        print("task1 start")
        await asyncio.sleep(5)
        print("task1 end")

async def task2():
    while True:
        print("task2 is running")
        await asyncio.sleep(1)

async def main():
    asyncio.create_task(task1())
    await task2()

asyncio.run(main())

from machine import ADC,Pin
import uasyncio as asyncio

soil=ADC(Pin(26))
relay=Pin(15,Pin.OUT)
async def chek_soil():
    while True:
        val=soil.read_u16()
        if val > 48000:
            relay.value(1)
            await asyncio.sleep(180)
        
        else:
            relay.value(0)
            await asyncio.sleep(7200)

async def main():
    await chek_soil()

asyncio.run(main())
