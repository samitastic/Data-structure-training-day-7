#program 1
# import sys
# class Queue:
#     def __init__(self,queueSize):     #parameterize constructor
#         self.queueList=[]
#         self.queueSize = queueSize   

#     def isFull(self):
#         if len(self.queueList) ==self.queueSize:
#             return True
#         else:
#             return False

#     def Enqueue(self,value):
#         if self.isFull():
#             print("Queue is Full")
#         else:
#             self.queueList.append(value)
        
#     def displayQueue(self):
#         print("---------------")
#         print(self.queueList)
#         print("----------------")

#     def isEmpty(self):

#         if self.queueList ==[]:
#             return True
#         else:
#             return False  
#     def Dequeue(self):
#         if self.isEmpty():
#             return "Queue is empty"
#         else:
#             return self.queueList.pop(0)
#     def deleteQueue(self):
#         self.queueList =None 
#         return "Queue is deleted" 
#     def peek(self):   #it returns 1st element of queue
#         if self.isEmpty():
#             return "Queue is empty:"
#         else:
#             return self.queueList[0] #slicing of list


# size = int(input("Enter the size of Queue:"))
# queueObj = Queue(size)    

# while True:
   
#     print("1. Enqueue Element in Queue:")
#     print("2.Display Queue Element:")
#     print("3.Check Queue isempty:")
#     print("4.Dequeue operation:")
#     print("5.Delete Stack:")
#     print("6.Peek operation:")
#     print("7.Exit")

#     choice = int(input("Enter Your choice:"))
#     if choice ==1:
#         val = int(input("Enter the value for queue:"))
#         queueObj.Enqueue(val)
#     elif choice ==2:
#         queueObj.displayQueue() 
#     elif choice ==3:
#         print(queueObj.isEmpty())   
#     elif choice ==4:
#         print(queueObj.Dequeue())
#     elif choice ==5:
#         print(queueObj.deleteQueue()) 
#     elif choice ==6:
#         print(queueObj.peek())  
#     elif choice ==7:
#          sys.exit()


#program 2
# def findBiggestNumber(array):
#     firstValue = array[0]
#     for i in range(1, len(array)):
#         if array[i] >firstValue:
#             firstValue = array[i]
#             return firstValue

# array =[2,4,5,6,7,1,9,3,4,5,6]
# findBiggestNumber(array)


#program  3
# var = 'gasgs54@vscsdls'
# count = 0

# for i in var:
#     z = ord(i)   # typecast in  # print(z)
#     if z >= 97 and z <= 122:
#         continue
#     elif z >= 48 and z <= 57:
#         continue
#     else:
#         count += 1

# print(count)


#program 4
# import math

# n = int(input())
# arr = list(map(int, input().split()))

# count = 0

# for num in arr:
#     root = int(math.sqrt(num))
#     if root * root == num:
#         count += 1

# print(count)


#program 5
# def linearSearch(array, target): #[1,2,3,4,5,6,7,8,9] ==> O(n)
#     for i in range(len(array)): #=======================> O(n)
#         if array[i] == target: #========================> O(1)
#             return i #==================================> O(1)
#         return -1 #=====================================> O(1)
    
# array=[1,2,3,4,5,6,7,8,9]
# target = 55 #we hve to search
# result = linearSearch(array, target)
# if result == -1:
#     print("Not Found")
# else:
#     print("Elemet found at index no =", result)


#program 6
#Binary Search
# def binarySearch(array, target):
#     start = 0
#     end = len(array)-1
#     while start <=end:
#         mid = start+end
#         if array[mid] == target:
#             return mid
#         elif array[mid] < target:
#             start = mid+1
#         else:
#             end = mid-1
#     return -1

# sortedArray = [1,2,3,4,5,6,7,8,9]
# target = 55
# result = binarySearch(sortedArray, target)
# if result == -1:
#     print("Not found")
# else:
#     print("Element found at index no ")


#program 7
# class Node:
#     def __init__(self, data):
#         self.data = data #instance var(5)
#         self.next = None

# class LinkedList:
#     def __init__(self): 
#         self.head = None

# linkedList = LinkedList()

# linkedList.head = Node(5) #first node
# second          = Node(10)
# third           = Node(15)
# fourth          = Node(20)

# #linking part
# linkedList.head.next = second
# second.next = third
# third.next = fourth

# print(linkedList.head.data)
# print(second.data)
# print(third.data)
# print(fourth.data)

# print(linkedList.head.next)
# print(second.next)
# print(third.next)
# print(fourth.next)

# #display Linkedlist
# while linkedList.head != None:
#     print("|",linkedList.head.data,"|",linkedList.head.next,"->",end="")
#     linkedList.head = linkedList.head.next






























