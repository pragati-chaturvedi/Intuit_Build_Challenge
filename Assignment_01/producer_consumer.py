import threading


class SourceContainer:
    """
    For holding input items for the producer.
    """

    def __init__(self, items):
        # Store a simple list copy
        self._items = list(items)

    def __iter__(self):
        return iter(self._items)

    def __len__(self):
        return len(self._items)


class DestinationContainer:
    """
    For storing items consumed by the consumer.
    Used lock to make writes safe.
    """

    def __init__(self):
        self._items = []
        self._lock = threading.Lock()

    def add(self, item):
        with self._lock:
            self._items.append(item)

    def get_all(self):
        with self._lock:
            return list(self._items)


class BoundedBuffer:
    """
    Fixed-size shared buffer.
    - Producer blocks when buffer is full
    - Consumer blocks when buffer is empty
    Implemented using a lock + two condition variables.
    """

    def __init__(self, capacity):
        if capacity <= 0:
            raise ValueError("Capacity must be positive")

        self._capacity = capacity
        self._buffer = []

        self._lock = threading.Lock()
        self._not_empty = threading.Condition(self._lock)
        self._not_full = threading.Condition(self._lock)

    def put(self, item):
        # Add an item to the buffer but wait if full
        with self._not_full:
            while len(self._buffer) >= self._capacity:
                print(f"Buffer full. Producer is waiting... Buffer = {self._buffer}")
                self._not_full.wait()

            self._buffer.append(item)
            print(f"Item added to buffer: {item}. Buffer = {self._buffer}")

            self._not_empty.notify()

    def get(self):
        # Remove an item from the buffer but wait if empty
        with self._not_empty:
            while not self._buffer:
                print("Buffer empty. Consumer is waiting...")
                self._not_empty.wait()

            item = self._buffer.pop(0)
            print(f"Item retrieved from buffer: {item}. Buffer = {self._buffer}")

            # Notify producer that space is available
            self._not_full.notify()
            return item

    def __len__(self):
        with self._lock:
            return len(self._buffer)


class Producer(threading.Thread):
    """
    Reads items from SourceContainer and pushes them into BoundedBuffer.
    Sends a terminator when finished.
    """

    def __init__(self, source, buffer, terminator, name="Producer"):
        super().__init__(name=name)
        self._source = source
        self._buffer = buffer
        self._terminator = terminator

    def run(self):
        print("Producer started.")
        for item in self._source:
            print(f"Producer preparing to produce item: {item}")
            self._buffer.put(item)
        
        # Indicating completion
        print(f"Producer finished. Sending terminator: {self._terminator}")
        self._buffer.put(self._terminator)


class Consumer(threading.Thread):
    """
    Pulls items from the buffer and stores them into DestinationContainer.
    Stops when terminator is received.
    """

    def __init__(self, buffer, destination, terminator, name="Consumer"):
        super().__init__(name=name)
        self._buffer = buffer
        self._destination = destination
        self._terminator = terminator

    def run(self):
        print("Consumer started.")
        while True:
            item = self._buffer.get()
            if item == self._terminator:
                print(f"Consumer received terminator: {self._terminator}. Stopping.")
                break
            
            print(f"Consuming item: {item}")
            self._destination.add(item)
        
        print("Consumer finished.")


def run_demo():
    """
    For demonstration 
    """
    source = SourceContainer(items=range(5))
    destination = DestinationContainer()
    buffer = BoundedBuffer(capacity=3)
    end_marker = -1

    producer = Producer(source, buffer, end_marker)
    consumer = Consumer(buffer, destination, end_marker)

    print("\n====== Starting producer and consumer threads ======\n")
    producer.start()
    consumer.start()

    producer.join()
    consumer.join()

    print("\n============ Final Results ============\n")
    print("Source:", list(source))
    print("Destination:", destination.get_all())


if __name__ == "__main__":
    run_demo()
