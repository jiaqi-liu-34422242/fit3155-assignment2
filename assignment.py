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
            no_extension = j
            #这里要做extension 根据三个rule 然后更新完全部的之后 phase + 1 ， 这里devar维护的时候需要每次更新一次 手动更新一下 no_extension
            curr_node = root
            compare_pos = j
            while compare_pos <= i:
                curr_char = text[compare_pos]
                if curr_char not in curr_node.children:
                    new_node = Node(no_node)
                    no_node = no_node +1
                    new_node.parent = curr_node #这里写root还是curr
                    new_node.start = j
                    new_node.end = i
                    curr_node.children[curr_char] = new_node
                    break
                child = curr_node.children[curr_char]
                edge_pos = child.start
                while compare_pos<= i and edge_pos<= end: #一会回来看一下是< 还是 <=
                    if text[compare_pos] == text[edge_pos]:
                        compare_pos += 1
                        edge_pos += 1
                    else:
                        #这里发生mismatching：
                        #我们优先处理regular形式 目前不考虑 alternative形式：
                        #如果是regular的话 貌似是先创建了俩node
                        old_parent = curr_node.parent
                        old_start = curr_node.start
                        old_end = curr_node.end
                        new_node = Node(no_node)
                        no_node += 1
                        new_node.parent = old_parent
                        new_node.start = old_start
                        new_node.end = edge_pos-1
                        new_node.children[text[edge_pos]] = curr_node
                        curr_node.parent.children[text[old_start]] = new_node
                        curr_node.parent = new_node
                        curr_node.start = edge_pos
                        curr_node.end = old_end
                        leaf_node = Node(no_node)
                        no_node  = no_node +1
                        new_node.children[text[compare_pos]] = leaf_node
                        leaf_node.parent = new_node
                        leaf_node.start = compare_pos
                        leaf_node.end = i
                        break
                        #啥都没有 发生rule3 直接skip就好
                if compare_pos > i:
                    break
                




text = "google$"
res = Ukkonen_alog(text)
print(res)
