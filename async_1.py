import asyncio
import time

def sync_function(test):
    print("Syncronous function")
    time.sleep(1)
    return test

async def main():
    sync_result = sync_function("Test")
    print(sync_result)

if __name__ == "__main__":
    asyncio.run(main())


