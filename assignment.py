#Jiaqi Liu
#34422242

#现在先不考虑link 和active reminder这些 如果就是实现base版本 如何实现

class Node:
    def __init__(self,number):
        self.number = number
        self.start = None
        self.end = None
        self.parent = None
        self.children = None

def Ukkonen_alog(text:str):
    length = len(text)
    print("Root Node 1")
    new_node = Node()
    for i in range(length):
        no_phase = i
        for j in range(1,i+1):


text = "google$"
