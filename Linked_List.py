class Node():
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList():
    def __init__(self):
        self.head = None
        self.length = 0

    
    def append(self, new_node):
        
        if self.head is None:
            self.head = new_node
            self.length += 1
            return
        

        current = self.head

        while current.next is not None:
            current = current.next
        
        current.next = new_node
        self.length += 1

        return
    

    def print(self):
        
        current = self.head


        while current is not None:
            print(current.data)
            current = current.next
        
        return


    def insert_at(self, i, new_node):
        
        j = 0
        while j < i: # e.g., i = 3

            if j == 0:
                current = self.head
            else:
                current = current.next
            
            j += 1

            

        old_node = current.next
        current.next = new_node
        new_node.next = old_node

        self.length += 1
        return
    
    
    def delete(self, this_node):

        current = self.head

        while current.next is not this_node:
            current = current.next
        
        current.next = this_node.next
        self.length -= 1
        
    #if rotate list is true, this_node becomes the new head while all data preceeding this_node, moves to the right end.
    #if rotate list is false, this_node becomes the new head, while preceeding data is lost.
    
    def make_head_at(self, this_node, rotate_list = True): 

        if not rotate_list:
            self.head = this_node #set new head. This new head knows the remaining member nodes that succeeds it
            return
        
        
        if rotate_list:
            current = self.head

            while current.next is not this_node:
                current = current.next

            current.next = None #cut-off the old list before rotation.
            
            old_head = self.head #keep preceeding data up to cut off point.
        
            self.head = this_node #set new head

            new_currrent = self.head #set for traversal to the last node (for connection to the old head).

            while new_currrent.next is not None:

                new_currrent = new_currrent.next
            
            new_currrent.next = old_head #connect to the old head.

            return



#**************Main*************************#

first_node = Node(10)
second_node = Node(20)
third_node = Node(30)
fourth_node = Node(40)
fifth_node = Node(50)

ll = LinkedList()

ll.append(first_node)
ll.append(second_node)
ll.append(third_node)
ll.append(fourth_node)
ll.append(fifth_node)

new_node = Node(70)
ll.insert_at(3, new_node)

print()
ll.print()

ll.delete(new_node)

print()
ll.print()

ll.make_head_at(third_node)

print()
ll.print()

ll.make_head_at(first_node, rotate_list=False)

print()
ll.print()