import threading
import time

def worker_alice(hammer_lock: threading.Lock, saw_lock: threading.Lock):
    """
    Alice's task: Acquire Hammer, then acquire Saw.
    """
    print("👩 Alice: Starting my work.")
    
    print("👩 Alice: Trying to grab the Hammer...")
    with hammer_lock:
        print("👩 Alice: I have the Hammer! 🔨")
        
        # This sleep gives Bob a chance to grab the Saw, setting up the deadlock.
        print("👩 Alice: Now I'll rest for a second before I grab the Saw...")
        time.sleep(1)
        
        print("👩 Alice: Now I need the Saw...")
        # This next line is where Alice will get stuck, waiting for Bob.
        with saw_lock:
            print("👩 Alice: I have the Saw! 톱")
            # This part will never be reached.
            print("👩 Alice: Doing my work with both tools.")
            
    print("👩 Alice: Work is done.")

def worker_bob(hammer_lock: threading.Lock, saw_lock: threading.Lock):
    """
    Bob's task: Acquire Saw, then acquire Hammer.
    """
    print("👨 Bob:   Starting my work.")

    print("👨 Bob:   Trying to grab the Saw...")
    with saw_lock:
        print("👨 Bob:   I have the Saw! 톱")

        print("👨 Bob:   Now I need the Hammer...")
        # This next line is where Bob will get stuck, waiting for Alice.
        with hammer_lock:
            print("👨 Bob:   I have the Hammer! 🔨")
            # This part will never be reached.
            print("👨 Bob:   Doing my work with both tools.")

    print("👨 Bob:   Work is done.")


def main():
    """
    Sets up and runs the two workers, leading to a deadlock.
    """
    print("--- Starting Deadlock Demonstration ---")
    
    # Create the two locks representing our shared resources
    hammer_lock = threading.Lock()
    saw_lock = threading.Lock()

    # Create the threads, passing the locks to each worker
    alice_thread = threading.Thread(target=worker_alice, args=(hammer_lock, saw_lock))
    bob_thread = threading.Thread(target=worker_bob, args=(hammer_lock, saw_lock))

    # Start the threads
    alice_thread.start()
    bob_thread.start()

    # Wait for the threads to finish
    # The program will hang on these join() calls forever.
    alice_thread.join()
    bob_thread.join()

    # This line is unreachable!
    print("--- All work finished ---")


if __name__ == "__main__":
    main()
