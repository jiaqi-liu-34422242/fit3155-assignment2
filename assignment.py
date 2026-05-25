#Jiaqi Liu
#34422242

#应该直接加上active 和reminder 不然感觉大部分都要重写 并且runlog没法维护


class Node:
    def __init__(self,number):
        self.number = number
        self.start = None
        self.end = None
        self.parent = None
        self.children = {}

def Ukkonen_alog(text:str):
    length = len(text)
    no_node = 0
    root = Node(no_node)
    no_node = no_node +1
    print(f"Root Node {no_node}")
    for i in range(length):
        no_phase = i+1
        for j in range(i+1):
            no_extension = 0
            #这里要做extension 根据三个rule 然后更新完全部的之后 phase + 1 ， 这里devar维护的时候需要每次更新一次 手动更新一下 no_extension
            curr = ro

google
第一轮我先从根节点开始走 
然后我创建一个node 这个代表root
然后我要往下走 
走的时候我想创建一个leaf
然后我从root到这条leaf 此时的边是a 然后本身这个节点是 leaf 然后 parent 是root number+1就好 
所以现在点是在于 start 和 end 的index表示的是这个当前节点 她从parent节点 也就是他的入边 所代表的字符串 
然后根据不同的 key value 也就是 children中的 不同的 char 我们去做mapping 然后找到他的不同的子节点 然后找到自己额点 
以后 我们需要 根据 下一个字符串 再往下走


text = "google$"
res = Ukkonen_alog(text)
print(res)
