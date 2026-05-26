#Jiaqi Liu
#34422242
class Node:
    def __init__(self,number):
        self.number = number #这个还没有用上 感觉到时候可以用一下 记住回来修改这一部分logic
        self.start = None
        self.end = None
        self.parent = None
        self.children = {}
        self.link = None
        self.isleaf = False

def get_edge_end(node,global_end):
    if node.isleaf == True:
        return global_end
    else:
        return node.end
    
def traverse_phase(text:str,active_node:Node,remainder_start:int,remainder_length:int,global_end:int):
    while remainder_length > 0:
        curr_char = text[remainder_start]
        if curr_char not in active_node.children:
            print("按理来说不应该 发生mismatch 在remainderer走的过程了")
            break
        child = active_node.children[curr_char]
        end = get_edge_end(child,global_end)
        edge_length = end - child.start + 1
        if remainder_length >= edge_length:
            #这个地方 一会去看一下笔记 还是有点不太懂
            pass
        else:
            #这里意味着 我们的 remaineder length 小于 这条边的长度 也就是 意味着 我们会走到这条边的某一个点上停下来 所以需要一点一点 往下走 找到我们不一样的那个char
            break
    return active_node,remainder_start,remainder_length
    
def Ukkonen_alog(text:str):
    length = len(text)
    no_node = 0
    root = Node(no_node)
    root.link = root 
    no_node = no_node +1
    global_end  = -1
    active_node = root 
    remainder_start = 0 
    remainder_length =0 
    last_j = -1
    for i in range(length):
        global_end = i
        last_internal = None
        j = 0
        while last_j + 1 <= i:
            j = last_j + 1
            if remainder_length == 0:
                remainder_start = i
            active_node,remainder_start,remainder_length = traverse_phase(text,active_node,remainder_start,remainder_length,global_end)
            if remainder_length == 0:
                remainder_start = i
            active_char = text[remainder_start]
            if active_char not in active_node.children[active_char]:
                #rule 2 alternate
                if last_internal is not None:
                    last_internal.link = active_node
                    last_internal = None
                new_node = Node(no_node)
                no_node += 1
                new_node.parent = active_node
                new_node.start = i
                new_node.isleaf = True
                new_node.end = global_end
                active_node.children[active_char] = new_node
            else:
                #rule 3
                child = active_node.children[active_char]
                if remainder_length == 0:
                    if last_internal is not None:
                        last_internal.link = active_node
                        last_internal = None
                    remainder_length += 1
                    break
                else:
                    #这个时候就是 我下一个char在 children里面 并且属于在
                    pass
                next_char = text[child.start + remainder_length]
                if next_char == text[i]:
                    #rule3 此时下一个元素就在edge中 跳过就好
                    if last_internal is not None:
                        last_internal.link = active_node
                        last_internal = None
                    remainder_length += 1
                    break
                else:
                    #rule 2 regular 因为要split出去了
                    internal_node = Node(no_node)
                    no_node == 1
                    internal_node.parent = active_node
                    internal_node.start = child.start
                    internal_node.end = child.start + remainder_length -1
                    internal_node.isleaf = False
                    active_node.children[active_char] = internal_node
                    leaf_node = Node(no_node)
                    no_node += 1
                    leaf_node.parent = internal_node
                    leaf_node.start = i
                    leaf_node.end = global_end
                    leaf_node.isleaf = True
                    internal_node.children[text[i]] = leaf_node
                    child.start = child.start + remainder_length
                    child.parent = internal_node
                    internal_node.children[text[child.start]] = child
                    if last_internal is not None:
                        last_internal.link = internal_node
                    last_internal = internal_node
            last_j += 1
            if active_node is root and remainder_length > 0:
                #最一开始的情况 我们需要去掉一个开头的char 然后更细腻一下remainder的start
                remainder_length -= 1
                remainder_start  += 1
            elif active_node is not root:
                if active_node.link is not None:
                    active_node = active_node.link
                else:
                    #按理来说也不会出错
                    print("为什么一个activenode会没有linkERROR!!")
            if last_internal is not None:
                last_internal.link = root
                last_internal = None
    return root,global_end
        
            