def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key

    return arr


def count_shifts_insertion_sort(arr):
    shifts = 0

    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
            shifts += 1

        arr[j + 1] = key

    return shifts


def insertion_sort_by_length(strings):
    for i in range(1, len(strings)):
        key = strings[i]
        j = i - 1

        while j >= 0 and len(strings[j]) > len(key):
            strings[j + 1] = strings[j]
            j -= 1

        strings[j + 1] = key

    return strings


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def insertion_sort_list(head):
    dummy = ListNode(0)
    curr = head

    while curr:
        prev = dummy

        while prev.next and prev.next.val < curr.val:
            prev = prev.next

        next_node = curr.next

        curr.next = prev.next
        prev.next = curr

        curr = next_node

    return dummy.next


class StreamInsertionSort:
    def __init__(self):
        self.sorted_data = []

    def add(self, value):
        i = len(self.sorted_data) - 1
        self.sorted_data.append(value)

        while i >= 0 and self.sorted_data[i] > value:
            self.sorted_data[i + 1] = self.sorted_data[i]
            i -= 1

        self.sorted_data[i + 1] = value

    def get_sorted(self):
        return self.sorted_data