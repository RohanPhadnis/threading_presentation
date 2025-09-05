import threading
import time

class UnsafeCounter:
    """
    A simple counter that is not thread-safe.
    Its increment method is vulnerable to race conditions.
    """
    def __init__(self):
        self.value = 0

    def increment(self):
        # This operation is NOT atomic. It's a "read-modify-write" sequence.
        # 1. Read the current value
        current_value = self.value
        
        # This tiny sleep is crucial for the demo. It encourages the OS 
        # to switch thread contexts, making a race condition very likely.
        time.sleep(0)
        
        # 2. Modify the value
        new_value = current_value + 1
        
        # 3. Write the new value back
        self.value = new_value

def worker(counter: UnsafeCounter, increments: int):
    """The function each thread will run."""
    for _ in range(increments):
        counter.increment()

def main():
    """
    Sets up two threads to increment the same counter, demonstrating the race condition.
    """
    increments_per_thread = 1_000_000
    counter = UnsafeCounter()

    print("--- Starting Race Condition Demonstration ---")
    print(f"Initial counter value: {counter.value}")
    
    # Create two threads, both targeting the same worker function and counter instance
    thread1 = threading.Thread(target=worker, args=(counter, increments_per_thread))
    thread2 = threading.Thread(target=worker, args=(counter, increments_per_thread))

    # Start both threads
    thread1.start()
    thread2.start()

    # Wait for both threads to complete their execution
    thread1.join()
    thread2.join()

    print("\n--- Both threads have finished ---")
    print(f"Expected final value: {increments_per_thread * 2:,}")
    print(f"Actual final value:   {counter.value:,}")
    print("\n⚠️  The values do not match because of the race condition! ⚠️")


if __name__ == "__main__":
    main()
