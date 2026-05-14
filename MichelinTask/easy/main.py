from binary_search.easy import (
    binary_search_exists,
    binary_search_index,
    first_occurrence,
    last_occurrence,
    find_min_rotated,
    integer_sqrt
)

from insertion_sort.easy import (
    insertion_sort,
    count_shifts_insertion_sort,
    insertion_sort_by_length,
    insertion_sort_list,
    ListNode,
    StreamInsertionSort
)

from merge_sort.easy import (
    merge_sort,
    count_inversions,
    merge_k_sorted,
    sort_list,
    find_median_sorted_arrays
)


def print_linked_list(head):
    curr = head
    while curr:
        print(curr.val, end=" -> ")
        curr = curr.next
    print("None")


def main():

    print("binary")

    arr = [1, 2, 3, 4, 5]

    print("binary_search_exists:", binary_search_exists(arr, 3))
    print("binary_search_index:", binary_search_index(arr, 3))
    print("first_occurrence:", first_occurrence([1, 2, 2, 2, 3], 2))
    print("last_occurrence:", last_occurrence([1, 2, 2, 2, 3], 2))
    print("find_min_rotated:", find_min_rotated([4, 5, 6, 7, 0, 1, 2]))
    print("integer_sqrt:", integer_sqrt(10))



    print("\ninsert")

    unsorted_arr = [5, 2, 4, 1, 3]
    print("original:", unsorted_arr)

    print("sorted:", insertion_sort(unsorted_arr.copy()))
    print("shifts:", count_shifts_insertion_sort(unsorted_arr.copy()))

    print("by length:", insertion_sort_by_length(["a", "k", "b", "f"]))

    head = ListNode(4, ListNode(2, ListNode(1, ListNode(3))))
    sorted_head = insertion_sort_list(head)

    print("linked list:", end=" ")
    curr = sorted_head
    while curr:
        print(curr.val, end=" -> ")
        curr = curr.next
    print("None")

    stream = StreamInsertionSort()
    for num in [5, 2, 4, 1, 3]:
        stream.add(num)
    print("stream:", stream.get_sorted())


    print("\nmerge")

    arr2 = [5, 2, 4, 1, 3]

    print("original:", arr2)
    print("sorted:", merge_sort(arr2.copy()))
    print("inversions:", count_inversions(arr2))
    print("k merged:", merge_k_sorted([[1, 4, 7], [2, 5, 8], [3, 6, 9]]))

    head2 = ListNode(4, ListNode(2, ListNode(1, ListNode(3))))
    sorted_list = sort_list(head2)

    print("linked list sorted:", end=" ")
    print_linked_list(sorted_list)

    print("median:", find_median_sorted_arrays([1, 3], [2, 4]))


    print("\nsort and pipline")

    data = [5, 2, 4, 1, 3]
    sorted_data = merge_sort(data)

    print("sorted:", sorted_data)
    print("search 4:", binary_search_exists(sorted_data, 4))


    print("\ncomplex")

    print("Insertion Sort: O(n^2)")
    print("Merge Sort: O(n log n)")


if __name__ == "__main__":
    main()