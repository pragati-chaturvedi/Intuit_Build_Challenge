# Producer–Consumer with Thread Synchronization - Assignment 1

This project implements the Producer–Consumer pattern using Python threads. The goal was to show proper thread synchronization, correct blocking behavior, and safe communication between two threads sharing a fixed-size buffer.

The producer reads items from a simple source container and places them into a custom bounded buffer. The consumer removes items from that buffer and writes them into a destination container. Both run in parallel, so the buffer needs to be protected correctly to avoid race conditions.

## What this assignment demonstrates 

* Thread synchronization:
    The buffer uses a Lock along with two condition variables so threads know when to wait and when to continue.

* Blocking behavior:
    The producer waits when the buffer is full, and the consumer waits when it’s empty. 

* Clean thread communication:
    The producer sends a special “terminator” value at the end so the consumer knows when to stop.

* Clear separation of roles:
    The buffer, producer, consumer, and containers are all implemented as separate pieces, which makes the code easier to test and understand.

# Setup Instructions

1. Make sure you have Python 3.9+ 
2. Run the main demo:
    ````
    python producer_consumer.py
    ````
3. To run unit tests:
    ````
    python -m unittest tests.py
    ````

# Sample Output


````
====== Starting producer and consumer threads ======

Producer started.
Consumer started.
Buffer empty. Consumer is waiting...
Producer preparing to produce item: 0
Item added to buffer: 0. Buffer = [0]
Producer preparing to produce item: 1
Item added to buffer: 1. Buffer = [0, 1]
Producer preparing to produce item: 2
Item added to buffer: 2. Buffer = [0, 1, 2]
Producer preparing to produce item: 3
Buffer full. Producer is waiting... Buffer = [0, 1, 2]
Item retrieved from buffer: 0. Buffer = [1, 2]
Consuming item: 0
Item added to buffer: 3. Buffer = [1, 2, 3]
Producer preparing to produce item: 4
Item retrieved from buffer: 1. Buffer = [2, 3]
Consuming item: 1
Item added to buffer: 4. Buffer = [2, 3, 4]
Producer finished. Sending terminator: -1
Item retrieved from buffer: 2. Buffer = [3, 4]
Consuming item: 2
Item retrieved from buffer: 3. Buffer = [4]
Consuming item: 3
Item retrieved from buffer: 4. Buffer = []
Consuming item: 4
Item added to buffer: -1. Buffer = [-1]
Item retrieved from buffer: -1. Buffer = []
Consumer received terminator: -1. Stopping.
Consumer finished.

============ Final Results ============

Source: [0, 1, 2, 3, 4]
Destination: [0, 1, 2, 3, 4]

````



