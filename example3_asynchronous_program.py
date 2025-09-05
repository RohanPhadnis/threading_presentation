import asyncio
import time

async def fetch_user_data(user_id: int):
    """Simulates a non-blocking I/O operation like a network request."""
    print(f"⏳ Fetching data for user {user_id}...")
    # Use asyncio.sleep() for a non-blocking pause.
    # The 'await' keyword allows other tasks to run while this one "waits".
    await asyncio.sleep(1)
    print(f"✅ Done fetching data for user {user_id}.")

async def main():
    """Schedules the asynchronous tasks to run concurrently and times the execution."""
    print("--- Starting Asynchronous Program ---")
    start_time = time.time()
    
    # Create a list of tasks to run.
    # asyncio.create_task() schedules the coroutine to run on the event loop.
    tasks = [
        asyncio.create_task(fetch_user_data(1)),
        asyncio.create_task(fetch_user_data(2)),
        asyncio.create_task(fetch_user_data(3))
    ]
    
    # 'asyncio.gather' waits for all tasks in the list to complete.
    await asyncio.gather(*tasks)
    
    end_time = time.time()
    total_time = end_time - start_time
    print(f"\n--- Finished in {total_time:.2f} seconds ---")

if __name__ == "__main__":
    # asyncio.run() starts the event loop and runs the main coroutine.
    asyncio.run(main())
