import unittest
import time

from producer_consumer import (
    SourceContainer,
    DestinationContainer,
    BoundedBuffer,
    Producer,
    Consumer,
)


class ProducerConsumerTests(unittest.TestCase):
    def test_items_transferred_in_order(self):
        """
        All items from source should reach destination in the same order.
        """

        data = list(range(20))
        source = SourceContainer(data)
        dest = DestinationContainer()
        buffer = BoundedBuffer(capacity=5)
        terminator = -1  # not in data

        producer = Producer(source, buffer, terminator)
        consumer = Consumer(buffer, dest, terminator)

        producer.start()
        consumer.start()

        producer.join(timeout=5)
        consumer.join(timeout=5)

        self.assertFalse(producer.is_alive(), "Producer thread did not finish")
        self.assertFalse(consumer.is_alive(), "Consumer thread did not finish")

        self.assertEqual(dest.get_all(), data)

    def test_empty_source_results_in_empty_destination(self):
        """
        If source is empty, destination should remain empty.
        """

        source = SourceContainer([])
        dest = DestinationContainer()
        buffer = BoundedBuffer(capacity=3)
        terminator = -1

        producer = Producer(source, buffer, terminator)
        consumer = Consumer(buffer, dest, terminator)

        producer.start()
        consumer.start()

        producer.join(timeout=5)
        consumer.join(timeout=5)

        self.assertFalse(producer.is_alive())
        self.assertFalse(consumer.is_alive())
        self.assertEqual(dest.get_all(), [])

    def test_buffer_capacity_one(self):
        """
        capacity = 1 is the hardest scenario for correct synchronization.
        The producer and consumer must alternate perfectly: the producer cannot put a new item until the consumer removes the old one.
        """
        data = list(range(10))
        source = SourceContainer(data)
        dest = DestinationContainer()
        buffer = BoundedBuffer(capacity=1)
        terminator = -1

        producer = Producer(source, buffer, terminator)
        consumer = Consumer(buffer, dest, terminator)

        start_time = time.time()

        producer.start()
        consumer.start()
        producer.join(timeout=5)
        consumer.join(timeout=5)

        self.assertFalse(
            producer.is_alive(), "Producer deadlocked with capacity=1 buffer"
        )
        self.assertFalse(
            consumer.is_alive(), "Consumer deadlocked with capacity=1 buffer"
        )
        self.assertLess(time.time() - start_time, 5.0, "Test took too long")

        self.assertEqual(dest.get_all(), data)

    def test_large_capacity_more_than_items(self):
        """
        Buffer capacity larger than number of items should still work
        (no unnecessary blocking).
        """
        data = list(range(15))
        source = SourceContainer(data)
        dest = DestinationContainer()

        # capacity larger than data size
        buffer = BoundedBuffer(capacity=100)
        terminator = -1

        producer = Producer(source, buffer, terminator)
        consumer = Consumer(buffer, dest, terminator)

        producer.start()
        consumer.start()
        producer.join(timeout=5)
        consumer.join(timeout=5)

        self.assertFalse(producer.is_alive())
        self.assertFalse(consumer.is_alive())
        self.assertEqual(dest.get_all(), data)

    def test_invalid_capacity_raises_value_error(self):
        """
        BoundedBuffer should reject non-positive capacity.
        """
        with self.assertRaises(ValueError):
            BoundedBuffer(0)
        with self.assertRaises(ValueError):
            BoundedBuffer(-5)

    def test_multiple_runs_do_not_share_state(self):    
        """
        Running the pipeline multiple times should not leak state
        between runs.
        """
        def run_once(n):
            source = SourceContainer(range(n))
            dest = DestinationContainer()
            buffer = BoundedBuffer(capacity=3)
            terminator = -1

            producer = Producer(source, buffer, terminator)
            consumer = Consumer(buffer, dest, terminator)

            producer.start()
            consumer.start()
            producer.join(timeout=5)
            consumer.join(timeout=5)

            self.assertFalse(producer.is_alive())
            self.assertFalse(consumer.is_alive())
            return dest.get_all()

        first = run_once(5)
        second = run_once(8)

        self.assertEqual(first, list(range(5)))
        self.assertEqual(second, list(range(8)))

    def test_stress_many_items(self):
        """
        Basic stress test: larger number of items should still be processed
        without deadlock and with correct result.
        """
        data = list(range(1000))
        source = SourceContainer(data)
        dest = DestinationContainer()
        buffer = BoundedBuffer(capacity=10)
        terminator = -1

        producer = Producer(source, buffer, terminator)
        consumer = Consumer(buffer, dest, terminator)

        producer.start()
        consumer.start()

        producer.join(timeout=10)
        consumer.join(timeout=10)

        self.assertFalse(producer.is_alive(), "Producer did not finish under stress")
        self.assertFalse(consumer.is_alive(), "Consumer did not finish under stress")
        self.assertEqual(dest.get_all(), data)


if __name__ == "__main__":
    unittest.main()
