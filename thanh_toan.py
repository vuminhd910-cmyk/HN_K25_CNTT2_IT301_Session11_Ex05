"""Nghiệp vụ hàng đợi yêu cầu thanh toán của ví MoMo, kèm đo ba cách cài hàng đợi.

Yêu cầu là tuple (mã, số điện thoại, số tiền); gửi trước xử lý trước. Hàng đợi của hệ thống là collections.deque
(append ở cuối, popleft ở đầu). LinkedQueue (Session 09) có sẵn để so sánh.
"""
import sys
import timeit
from collections import deque


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedQueue:
    """Có sẵn. Hàng đợi liên kết của Session 09."""

    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def enqueue(self, value):
        """Có sẵn."""
        node = Node(value)
        if self.tail is None:
            self.head = node
        else:
            self.tail.next = node
        self.tail = node
        self._size += 1

    def dequeue(self):
        """Có sẵn. Rỗng báo IndexError("hàng đợi rỗng")."""
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        value = self.head.value
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        self._size -= 1
        return value


class PaymentQueue:
    """Có sẵn. Hàng đợi yêu cầu (requests là deque) và số yêu cầu đã cấp mã."""

    def __init__(self):
        self.requests = deque()
        self.issued = 0


def money(value):
    """Có sẵn. 150000 -> "150.000đ"."""
    return f"{value:,}".replace(",", ".") + "đ"

def submit(queue, phone_text, amount_text):
    phone = str(phone_text).strip()
    amount_text = str(amount_text).strip()

    if len(phone) != 10 or not phone.isdigit() or not phone.startswith("0"):
        raise ValueError("Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0")

    try:
        amount = int(amount_text)
    except (ValueError, TypeError):
        raise ValueError("Số tiền phải là số nguyên từ 1.000 đến 50.000.000")

    if amount < 1000 or amount > 50000000:
        raise ValueError("Số tiền phải là số nguyên từ 1.000 đến 50.000.000")

    queue.issued += 1
    code = "YC" + str(queue.issued).zfill(5)
    request = (code, phone, amount)
    queue.requests.append(request)

    return request

def make_queue():
    """Có sẵn. Hàng đợi mẫu 4 yêu cầu."""
    queue = PaymentQueue()
    for phone, amount in [("0901112223", "150000"), ("0934556677", "2500000"), ("0987001122", "45000"), ("0909090909", "800000")]:
        submit(queue, phone, amount)
    return queue

def process(queue, k_text):
    try:
        k = int(str(k_text).strip())
    except (ValueError, TypeError):
        raise ValueError("Số yêu cầu phải là số nguyên dương")

    if k <= 0:
        raise ValueError("Số yêu cầu phải là số nguyên dương")

    # Kiểm tra hàng đợi rỗng
    if not queue.requests:
        raise ValueError("Không có yêu cầu đang chờ")

    processed = []

    # Không xử lý quá số phần tử hiện có
    count = min(k, len(queue.requests))

    for _ in range(count):
        request = queue.requests.popleft()
        processed.append(request)

    return processed

def bench_drain(sizes):
    rows = []

    for n in sizes:
        list_times = []
        linked_times = []
        deque_times = []

        for _ in range(3):
            values = list(range(n))
            list_queue = values.copy()
            linked_queue = LinkedQueue()
            
            for value in values:
                linked_queue.enqueue(value)

            deque_queue = deque(values)

            start = timeit.default_timer()

            while list_queue:
                list_queue.pop(0)

            list_times.append((timeit.default_timer() - start) * 1000)

            start = timeit.default_timer()

            while linked_queue.head is not None:
                linked_queue.dequeue()

            linked_times.append((timeit.default_timer() - start) * 1000)

            start = timeit.default_timer()

            while deque_queue:
                deque_queue.popleft()

            deque_times.append((timeit.default_timer() - start) * 1000)

        rows.append((n, min(list_times), min(linked_times), min(deque_times)))

    return rows


def memory_report(n):
    list_size = sys.getsizeof(list(range(n)))
    deque_size = sys.getsizeof(deque(range(n)))

    return list_size, deque_size