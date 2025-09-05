import threading
import time

def print_numbers(thread_id: int):
    """
    The simple task each thread will perform: count from 1 to 5.
    A small sleep is added to make the OS context switching more obvious.
    """
    for i in range(1, 6):
        print(f"Thread-{thread_id}: counting {i}")
        # Without this sleep, one thread might finish before the others start.
        # This makes the interleaving more visible.
        time.sleep(0.01)

def main():
    """Creates, starts, and waits for the threads to complete."""
    print("--- Starting Multiple Threads ---")
    
    threads = []
    # Create 3 threads
    for i in range(1, 4):
        # Create a Thread instance with our function as the target
        thread = threading.Thread(target=print_numbers, args=(i,))
        threads.append(thread)
        # Start the thread's execution. This call returns immediately.
        thread.start()
        print(f"  -> Started Thread-{i}")

    print("... Main thread is now waiting for all worker threads to finish ...")

    # The 'join()' method blocks the main thread until the worker thread is done.
    for thread in threads:
        thread.join()

    print("--- All threads have finished their tasks ---")


if __name__ == "__main__":
    main()
