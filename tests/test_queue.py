import pytest
from algorithms.queue import Queue


def test_empty_queue():
    queue = Queue()
    assert len(queue) == 0
    assert not queue


def test_enqueue():
    queue = Queue()
    queue.enqueue(10)
    queue.enqueue(20)

    assert len(queue) == 2
    assert queue


def test_fifo():
    queue = Queue()
    queue.enqueue(10)
    queue.enqueue(20)
    queue.enqueue(30)

    assert queue.dequeue() == 10
    assert queue.dequeue() == 20
    assert queue.dequeue() == 30
    assert not queue


def test_peek():
    queue = Queue()
    queue.enqueue(10)
    queue.enqueue(20)

    assert queue.peek() == 10
    assert queue.peek() == 10
    assert len(queue) == 2


def test_empty_dequeue():
    queue = Queue()
    with pytest.raises(IndexError):
        queue.dequeue()


def test_empty_peek():
    queue = Queue()
    with pytest.raises(IndexError):
        queue.peek()


def test_queue_reuse():
    queue = Queue()
    queue.enqueue(1)
    queue.dequeue()
    queue.enqueue(2)

    assert queue.dequeue() == 2
    assert len(queue) == 0


def test_queue_invariant():
    queue = Queue()
    queue.enqueue(42)
    assert queue._head is queue._tail
    assert queue._tail.next is None

    queue.dequeue()
    assert queue._head is None
    assert queue._tail is None
    assert len(queue) == 0


def test_mixed_operations():
    queue = Queue()
    queue.enqueue(1)
    queue.enqueue(2)
    assert queue.dequeue() == 1

    queue.enqueue(3)
    assert queue.dequeue() == 2
    assert queue.dequeue() == 3