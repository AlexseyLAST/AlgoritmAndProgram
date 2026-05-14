class Node: #task1
    def __init__(self, value):
        self.value = value   #самщ значение
        self.next = None     # ссылка на следующий узел


class LinkedList:
    def __init__(self):
        self.head = None     #список пуст cоздает новый узел
    def prepend(self, value): #task2
        new_node = Node(value)     #создаём новый узел
        new_node.next = self.head  #его next -> старый head
        self.head = new_node       #теперь он  становится новым head


    def append(self, value): #task3 новый узел таска
        new_node = Node(value)

        if self.head is None: #если список пуст то он становится новым  head
            self.head = new_node
            return

        current = self.head #если он не пустой то идем до последнего узла
        while current.next is not None:
            current = current.next

        current.next = new_node #новый к старому


    def print_list(self): #task4 выводит список листа через специальные символы
        elements = []
        current = self.head

        while current is not None:
            elements.append(str(current.value))
            current = current.next

        print(" -> ".join(elements))


    def length(self): #task5 подсчичтывает и возвращает колво элемента в список
        count = 0
        current = self.head

        while current is not None:
            count += 1
            current = current.next

        return count



print("=" * 40)
print("2 — prepend:")
ll = LinkedList()
ll.prepend(10)
ll.prepend(20)
ll.print_list()          # Ожидаем: 20 -> 10

print("\n3 — append:")
ll = LinkedList()
ll.append(1)
ll.append(2)
ll.print_list()          # Ожидаем: 1 -> 2

print("\4 — комбинация:")
ll = LinkedList()
ll.append(1)
ll.append(2)
ll.prepend(0)
ll.append(3)
ll.print_list()          # Ожидаем: 0 -> 1 -> 2 -> 3

print("\n6 — length:")
print(f"length = {ll.length()}")  # Ожидаем: 4

print("\nбонуска:")
ll = LinkedList()
ll.prepend(5)
ll.append(10)
ll.append(15)
ll.prepend(1)
ll.print_list()          # Ожидаем: 1 -> 5 -> 10 -> 15
print(f"length = {ll.length()}")  # Ожидаем: 4