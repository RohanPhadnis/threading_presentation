import time

def fetch_user_data(user_id: int):
    """Simulates a slow I/O operation like a network request."""
    print(f"⏳ Fetching data for user {user_id}...")
    # time.sleep() is a great way to simulate waiting for I/O (e.g., a database or API)
    time.sleep(1)
    print(f"✅ Done fetching data for user {user_id}.")

def main():
    """Runs the synchronous tasks and times the execution."""
    print("--- Starting Synchronous Program ---")
    start_time = time.time()
    
    # Run the tasks one after another (sequentially)
    fetch_user_data(1)
    fetch_user_data(2)
    fetch_user_data(3)
    
    end_time = time.time()
    total_time = end_time - start_time
    print(f"\n--- Finished in {total_time:.2f} seconds ---")

if __name__ == "__main__":
    main()
