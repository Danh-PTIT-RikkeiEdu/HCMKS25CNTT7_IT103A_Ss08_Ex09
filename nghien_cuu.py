"""Nghiên cứu so sánh Node thường và Node dùng __slots__."""
import sys
import tracemalloc
from nhat_ky_bom import Node


class SlotNode:
    __slots__ = ("value", "next")

    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def measure_peak(cls_node, count):
    tracemalloc.start()
    nodes = []
    for i in range(count):
        nodes.append(cls_node(i))
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return peak


def main():
    n1 = Node(1)
    n2 = SlotNode(1)

    size_normal = sys.getsizeof(n1) + sys.getsizeof(n1.__dict__)
    size_slot = sys.getsizeof(n2)

    print("1 Node thường (cộng __dict__):", size_normal, "byte")
    print("1 SlotNode (__slots__):       ", size_slot, "byte")

    peak_normal = measure_peak(Node, 100000)
    peak_slot = measure_peak(SlotNode, 100000)

    print("Đỉnh tracemalloc 100.000 Node thường:", peak_normal, "byte")
    print("Đỉnh tracemalloc 100.000 SlotNode:   ", peak_slot, "byte")


if __name__ == "__main__":
    main()
