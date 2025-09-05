import threading
import time
import random

# =============================================================================
# PART 1: The underlying, non-thread-safe data structure
# =============================================================================
class Node:
    """A single node in a linked list."""
    def __init__(self, value):
        self.value = value
        self.next = None

class LinkedList:
    """A simple, non-thread-safe linked list to back our queue."""
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def is_empty(self):
        return self.size == 0

    def append(self, value):
        """Adds a node to the end of the list (enqueue)."""
        node = Node(value)
        if self.is_empty():
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self.size += 1

    def pop_first(self):
        """Removes and returns the first node in the list (dequeue)."""
        if self.is_empty():
            return None
        value = self.head.value
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        self.size -= 1
        return value

# =============================================================================
# PART 2: The thread-safe queue wrapper
# =============================================================================
class SafeQueue:
    """
    A thread-safe queue that uses a Lock and a Condition variable
    to manage concurrent access.
    """
    def __init__(self):
        self._list = LinkedList()
        self._lock = threading.Lock()
        # The condition variable is bound to the lock.
        self._condition = threading.Condition(self._lock)

    def put(self, item):
        """
        Adds an item to the queue in a thread-safe manner.
        """
        # The 'with' statement handles acquiring and releasing the lock.
        with self._condition:
            self._list.append(item)
            # After adding an item, we MUST notify a waiting consumer.
            print(f"[Producer] Notifying a consumer that item '{item}' is ready.")
            self._condition.notify()

    def get(self):
        """
        Removes and returns an item from the queue in a thread-safe manner.
        If the queue is empty, the thread will wait efficiently.
        """
        with self._condition:
            # The 'while' loop is crucial. A thread must re-check the condition
            # after being woken up to ensure it's still true.
            while self._list.is_empty():
                print(f"[{threading.current_thread().name}] Queue is empty, waiting...")
                # wait() releases the lock and puts the thread to sleep
                # until it is notified by another thread.
                self._condition.wait()
            
            # Once woken and the condition is met, we can safely get an item.
            return self._list.pop_first()

# =============================================================================
# PART 3: The demonstration
# =============================================================================
def producer(queue: SafeQueue):
    """Produces work by putting items onto the queue."""
    print("[Producer] Starting to produce items...")
    for i in range(10):
        item = f"Item-{i}"
        print(f"[Producer] Creating '{item}'...")
        queue.put(item)
        time.sleep(random.uniform(0.1, 0.5))
    
    # Sentinel value to signal consumers to stop
    print("[Producer] Finished producing. Adding 'STOP' signal.")
    queue.put("STOP")


def consumer(queue: SafeQueue, consumer_id: int):
    """Consumes work by getting items from the queue."""
    name = f"Consumer-{consumer_id}"
    threading.current_thread().name = name
    print(f"[{name}] Starting to consume items...")
    
    while True:
        item = queue.get()
        if item == "STOP":
            # The producer sent the signal to stop.
            # We must put it back on the queue so the *next* consumer sees it.
            print(f"[{name}] Detected STOP signal. Re-queueing and exiting.")
            queue.put("STOP")
            break
        
        print(f"[{name}] Processing '{item}'...")
        time.sleep(random.uniform(0.5, 1.0))
    
    print(f"[{name}] Shutting down.")


if __name__ == "__main__":
    print("--- Starting Producer-Consumer Demonstration ---")
    
    queue = SafeQueue()
    
    producer_thread = threading.Thread(target=producer, args=(queue,))
    consumer_threads = [
        threading.Thread(target=consumer, args=(queue, i)) for i in range(1, 3)
    ]
    
    producer_thread.start()
    for ct in consumer_threads:
        ct.start()
        
    producer_thread.join()
    for ct in consumer_threads:
        ct.join()
        
    print("\n--- All threads have finished. Program exited cleanly. ---")
