# creating a node
class Node:
    def __init__(self,value,next=None):
        self.data=value
        self.next=next


# Creating actual LinkedList
class LinkedList:
    def __init__(slef):
        self.head=None
        self.n=0
    def __len__(self):
        return self.n 
    def __str__(self):
        curr=self.head
        result=""
        while curr!=None:
            result+= str(curr.data)+"->"
            curr=curr.next
        return result[:-2]

    def insertion_at_head(self,value):
        new_node=Node(value)
        new_node.next= self.head
        self.head=new_node
        self.n+=1
