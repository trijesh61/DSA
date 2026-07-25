# Creating a Node 
class Node:
    def __init__(self,value,next=None):
        self.data=value
        self.next=next


# Creating the LinkedList
class SinglyLL:
    def __init__(self):
        self.head=None
        self.n=0



a=Node(5)

print(f"Reference: {a}\n Node's data: {a.data}")
        