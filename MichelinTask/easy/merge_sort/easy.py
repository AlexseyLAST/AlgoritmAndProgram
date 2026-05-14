def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)


def merge(left, right):
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result



def count_inversions(arr):
    def sort_and_count(a):
        if len(a) <= 1:
            return a, 0

        mid = len(a) // 2
        left, inv_left = sort_and_count(a[:mid])
        right, inv_right = sort_and_count(a[mid:])

        merged, inv_split = merge_and_count(left, right)

        return merged, inv_left + inv_right + inv_split

    def merge_and_count(left, right):
        result = []
        i = j = 0
        inv = 0

        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                inv += len(left) - i
                j += 1

        result.extend(left[i:])
        result.extend(right[j:])
        return result, inv

    _, inv = sort_and_count(arr)
    return inv


def merge_k_sorted(lists):
    import heapq

    heap = []
    for i, lst in enumerate(lists):
        if lst:
            heapq.heappush(heap, (lst[0], i, 0))

    result = []

    while heap:
        val, i, j = heapq.heappop(heap)
        result.append(val)

        if j + 1 < len(lists[i]):
            heapq.heappush(heap, (lists[i][j + 1], i, j + 1))

    return result



class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def sort_list(head):
    if not head or not head.next:
        return head

    def get_mid(node):
        slow = fast = node
        prev = None

        while fast and fast.next:
            prev = slow
            slow = slow.next
            fast = fast.next.next

        prev.next = None
        return slow

    def merge_lists(l1, l2):
        dummy = ListNode()
        curr = dummy

        while l1 and l2:
            if l1.val < l2.val:
                curr.next = l1
                l1 = l1.next
            else:
                curr.next = l2
                l2 = l2.next
            curr = curr.next

        curr.next = l1 or l2
        return dummy.next

    mid = get_mid(head)
    left = sort_list(head)
    right = sort_list(mid)

    return merge_lists(left, right)


def find_median_sorted_arrays(a, b):
    merged = merge(a, b)
    n = len(merged)

    if n % 2 == 1:
        return merged[n // 2]
    return (merged[n // 2 - 1] + merged[n // 2]) / 2