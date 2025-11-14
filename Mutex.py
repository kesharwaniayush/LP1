import threading
import time
from threading import Semaphore

item = 0
max_items = 10

mutex = Semaphore(1)
empty = Semaphore(5)
full = Semaphore(0)

class Producer(threading.Thread):
    def run(self):
        global item
        for _ in range(max_items):
            empty.acquire()     
            mutex.acquire()     

            item += 1
            print(f"Producer produced item {item}")

            mutex.release()     
            full.release()       
            time.sleep(0.5)      

class Consumer(threading.Thread):
    def run(self):
        global item
        for _ in range(max_items):
            full.acquire()       
            mutex.acquire()      

            print(f"Consumer consumed item {item}")
            item -= 1

            mutex.release()      
            empty.release()      
            time.sleep(0.5)      

if __name__ == "__main__":
    p = Producer()
    c = Consumer()
    p.start()
    c.start()

    p.join()
    c.join()

    print("\nAll items produced and consumed successfully.")
