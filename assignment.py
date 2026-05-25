#Jiaqi Liu
#34422242

#应该直接加上active 和reminder 不然感觉大部分都要重写 并且runlog没法维护


#现在开始尝试加入 active 和reminder部分 并且实现 runlog 当作debug的一个步骤
class Node:
    def __init__(self,number):
        self.number = number
        self.start = None
        self.end = None
        self.parent = None
        self.children = {}
        self.link = None
        self.isleaf = False

#现在关于 suffix link的实现 应该是 最新的
#本质上 我们这里一定是不需要 第二个循环的 也就是意味着 我们不需要在一个phase中
#每一个 extension 都不一定从 root开始 那就是 我们这里如果不从 root开始的话1 也就是 从root开始 如果走到一个internal node 我们下意识的应该走他的suffix link
#也就是 顺着suffix link往下走么 或者这里面引入remainder
def Ukkonen_alog(text:str):
    length = len(text)
    no_node = 0
    root = Node(no_node)
    root.link = root #root指向 自己 suffix link的fallback 情况
    no_node = no_node +1
    print(f"Root Node {no_node}")
    global_end  = -1
    active_node = root #当前extension真正开始判断规则的位置 可以分成 root 到activenode是一段 然后下面是一段 下面一段也就是remainder
    remindar_start = None #这里我先准备用start 和 end 来表示 这个 substring 的 index
    remindar_end = None
    runlog = []
    for i in range(length):
        no_phase = i+1
        global_end = i
        for j in range(i+1):
            #if active_node != root:#我这里比较是怎么比 我忘记了py中有没有类似于==和equals之间说法 先表达这个意思 后续后来debug：
            no_extension = j
            curr_node = root
            compare_pos = j
            while compare_pos <= i:
                curr_char = text[compare_pos]
                if curr_char not in curr_node.children:
                    new_node = Node(no_node)
                    no_node = no_node +1
                    new_node.parent = curr_node 
                    new_node.start = compare_pos
                    new_node.isleaf = True
                    new_node.end = global_end
                    curr_node.children[curr_char] = new_node
                    break
                child = curr_node.children[curr_char]
                edge_pos = child.start
                if child.isleaf == True:
                    end = global_end
                else:
                    end = child.end
                while compare_pos<= i and edge_pos<= end: 
                    if text[compare_pos] == text[edge_pos]:
                        compare_pos += 1
                        edge_pos += 1
                    else:
                        #这里是不相等 所以要split 本质上多一个 internal node 多一个 leaf node 此时curr是root 然后child 是下面那个原本的leaf node
                        #rule 2 regular
                        active_node = curr_node
                        remindar_start = child.start
                        remindar_end = edge_pos -1
                        internal_node = Node(no_node)
                        no_node += 1
                        internal_node.parent = curr_node
                        internal_node.start = child.start
                        internal_node.end = edge_pos -1
                        curr_node.children[text[child.start]] = internal_node
                        leaf_node = Node(no_node)
                        no_node += 1
                        leaf_node.isleaf = True
                        leaf_node.start = compare_pos
                        leaf_node.end = global_end #rule 1 using gloabl end implementation trick
                        leaf_node.parent = internal_node
                        internal_node.children[text[compare_pos]] = leaf_node
                        child.parent = internal_node
                        internal_node.children[text[edge_pos]] = child          
                        child.start =edge_pos
                        compare_pos = i+1
                        break
                if compare_pos > i:
                    #rule 3
                    break
                if edge_pos > end:
                    curr_node = child
    return root,global_end

