# Creating Node
class Node:
    def __init__(self,value):
        self.data=value
        self.next=None


# Creating LinkedList 
class LinkedList:
    def __init__(self):
        self.head=None
        self.n=0
    
    
    def __len__(self):
        return self.n
    
    
    def __str__(self):
        curr=self.head
        result=""
        while curr!=None:
            result = result + str(curr.data) + "->"
            curr=curr.next
        return result[:-2]
    
    
    def insert_head(self,value):
        new_node=Node(value)
        new_node.next=self.head
        self.head=new_node
        self.n += 1 
    
    def append(self,value):
        if self.head==None:
            self.head=value
        new_node=Node(value)
        curr=self.head

        while curr.next!=None:
            curr=curr.next
        curr.next=new_node
        self.n+=1


    def insert_value(self,value,after):
        new_node=Node(value)
        curr=self.head
        while curr!=None:
            if curr.data==after:
                break
            curr=curr.next
        if curr!=None:
            new_node.next=curr.next
            curr.next=new_node
            curr.n += 1
        else:
            return "ITEM NOT FOUND"
        
    

    def clear(self):
        self.head=None
        self.n = 0
    
    def delete_head(self):
        if self.head==None:
            return "Empty Linkedlist"
        self.head=self.head.next
        self.n -= 1
    

    def pop(self):
        curr=self.head
        if curr.next==None:
            self.head=None
        while curr.next.next!=None:
            curr=curr.next
        
        curr.next=None
        self.n -= 1

    

    def delete_value(self,value):
        curr=self.head
        while curr.next!=None:
            if curr.next.data==value:
                break
            curr=curr.next
        if curr.next==None:
            return "Item Not Found !!"
        else:
            curr.next=curr.next.next
            self.n -= 1


    def search(self,value):
        curr=self.head
        pos=0
        while curr!=None:
            if curr.data==value:
                return pos
            curr=curr.next
            pos += 1
        return "ITEM NOT FOUND"