class List(): #A dynamic Array (resizable capacity)
    def __init__(self):
    
        self.capacity = 1
        self.size = 0
        self.data = [None] 

    def len(self):
        
        return self.size

    def append(self, value):
        return self.__append__(value)
                
    def __append__(self, value):

        self.check_capacity_and_resize() #add capacity (if applicable) before appending.

        self.data[self.size] = value
        self.size += 1
    
    def insert(self, index, value):
        return self.__insert_at__(index, value)

    def __insert_at__(self, index, value):

        self.validate_index(index) #confirm insert index is within existing range.

        self.check_capacity_and_resize() #add capacity (if applicable) before appending.

        #shift data positions to the right, starting from the last position, and back up to the index position.
        #the reverse iteration makes is easier for insertion at specified index.
        for position in range(self.size - 1, index, - 1): #note, iteration does not include index.

            self.data[position + 1] = self.data[position]

        self.data[index] = value

        self.size += 1

    def delete(self, index):
        return self.__delete_at__(index)

    def __delete_at__(self, index):

        self.validate_index(self, index) #confirm index to be deleted is within existing range.

        for position in range(index, self.size - 1): #shift data positions to the left, starting from the index positiion that whose value is to be deleted.

            self.data[position] = self.data[position + 1]

        self.data[self.size - 1] = None #overwrite the value of the last left-shifted item to the default value None (we have now generated capacity)
        self.size -= 1
    
    def pop(self):
        return self.__pop__(self)
    
    def __pop__(self):
        removed_item = self.data[self.size - 1]
        self.data[self.size - 1] = None #overwrite the value of the last left-shifted item to the default value None (we have now generated capacity)
        self.size -= 1

        return removed_item

    def extend(self, other_list):
        return self.__extend__(other_list)

    def __extend__(self, other_list):

        for item in other_list:
            self.append(item)


    def validate_index(self, index):

        if index < 0 or index >= self.size:
            raise("Index Error: index out of range")

    def check_capacity_and_resize(self):

        if self.size == self.capacity:
            self.resize_capacity()

    def resize_capacity(self):
                
            new_capacity = self.capacity * 2
            new_data = []

            self.print_list()
            print()
            for i in range(new_capacity):
    
                if i < self.size: #collect the data items in new_data variable of higher capacity while filtering out the None(s).

                    new_data.append(self.data[i])
                else:
                    new_data.append(None)
    
            self.data = new_data
            self.capacity = new_capacity

    def print_list(self):

        for item in self.data:
            if item is not None:
                print(item)



my_list = List()
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)
my_list.append(50)
my_list.append(60)

my_list.print_list()

print("size is " + str(my_list.len()))









        

