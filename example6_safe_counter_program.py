import threading

class SafeCounter:
    """
    A counter that is now thread-safe thanks to a lock.
    """
    def __init__(self):
        self.value = 0
        # Each instance of the counter now has its own lock object.
        self.lock = threading.Lock()

    def increment(self):
        """
        This method is now protected by a lock, making it atomic.
        Only one thread can execute this block of code at a time.
        """
        # The 'with' statement is the best practice for using locks.
        # It automatically acquires the lock when entering the block
        # and releases it when exiting, even if errors occur.
        with self.lock:
            # The "read-modify-write" sequence is now a critical section.
            # Because it's protected by the lock, the sequence cannot be interrupted
            # by another thread.
            current_value = self.value
            new_value = current_value + 1
            self.value = new_value

def worker(counter: SafeCounter, increments: int):
    """The function each thread will run."""
    for _ in range(increments):
        counter.increment()

def main():
    """
    Sets up two threads to safely increment the same counter.
    """
    increments_per_thread = 1_000_000
    counter = SafeCounter()

    print("--- Starting Thread-Safe Counter Demonstration ---")
    print(f"Initial counter value: {counter.value}")
    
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
    print("\n✅ The values now match correctly! The lock prevented the race condition. ✅")


if __name__ == "__main__":
    main()
    