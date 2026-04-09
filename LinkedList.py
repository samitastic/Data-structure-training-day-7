import sys
class Node:
    def __init__(self,data):
        self.data= data
        self.next =None

class Linkedlist:
    def __init__(self):
         self.head = None
         self.tail =None  
           
    def addNode(self,value):
        node = Node(value)
        if self.head is None:
            self.head= node
            self.tail= node
        else:
            self.tail.next =node
            self.tail =node

    def displayNode(self):
        print("------------------------------------------------------")
        while self.head is not None :
              print(self.head.data,'|',self.head.next,'|','->',end=' ')
              self.head =self.head.next
        print("------------------------------------------------------")

    def addNodeBeginning(self,value):
        node = Node(value)
        if self.head is None:
            self.head =node
            self.tail =node
        else:
            node.next =self.head
            self.head = node
    
    def addNodeBetween(self,index,value):
        node = Node(value)
        if self.head is None:
           self.head =node
           self.tail =node
        elif index ==0:
            node.next =self.head
            self.head =node
        else:
            temp =self.head
            for _ in range(index-1):
                temp =temp.next
            node.next= temp.next
            temp.next = node


if __name__ =='__main__':
    object = Linkedlist()  

#Menu Driven option:
while True:
    print('1.Add Node Linkedlist :')
    print('2.Add Node Begining :')
    print('3.Add Node Betweeen :')
    print('4.Add Node End :')
    print('5.Display linked list :')
    print('6.Exit :')
    
    ch = int(input('Enter your choice:'))
    if ch ==1:
       value = int(input('Enter value for node:'))
       object.addNode(value)
       print('Node add sucessfuly in single Likedlist ')
    elif ch ==2:
        value =int(input("Enter a value of Beginning:"))
        object.addNodeBeginning(value)
    elif ch ==3:
        value = int(input("Enter value and add node in Between:"))
        index = int(input("Enter position after that you have to insert:"))
        object.addNodeBetween(index,value)
        print("Node added sucessfully in Between:")
    elif ch ==4:
        value = int(input("Enter value for node in End:"))

    elif ch ==5:
        object.displayNode()
    elif ch ==6:
        sys.exit()