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
"""
我现在就是关于suffix link和active node都明白了 
但是关于remainder部分还有一点没懂，当我们找到了一个active node以及他的suffix link，
在下一次extension我们应该直接找到这个activenode对应的suffixlink 指向的节点，
比如我们说她是节点a,然后我们应该沿着remainder往下走是么？所以我们之前保留了remainder的start index，
和 end index，从start index开始 用相同的思路比较 char，但这里比较的是当前a节点的child，一直往下走。
那么这里会有可能发生mismatch么，我觉得是不可能 但是我不确定；然后是否有且只有可能就是这条边恰好走完 
然后我们remainder也走完 或者说这里应该是 我们本质上还是要用到 三个rule 的那会死如何区分
rule 1的意思 如果最终版的话 是 结束在 leaf 然后我们新加入一个 char 也就是 global end 自动往后延一位就好
如果是rule 2 regular也就是 意味着 remainder走完了 但是停在一条edge的中间 所以我们这里 要split
alternate 是 我们 走到了一个 节点 下面没东西了 我们需要 挂一个新的leaf出来 所以我们这个时候 可以 使用alternate
现在关键问题是 rule 3和rule 1的区别 rule 3本质上是什么都不用管 直接break就好 关于implementation trick 时候 但是如何 区分这两个
一会重点想一下这个问题！！！
"""
def Ukkonen_alog(text:str):
    length = len(text)
    no_node = 0
    root = Node(no_node)
    root.link = root #root指向 自己 suffix link的fallback 情况
    no_node = no_node +1
    print(f"Root Node {no_node}")
    global_end  = -1
    active_node = root #当前extension真正开始判断规则的位置 可以分成 root 到activenode是一段 然后下面是一段 下面一段也就是remainder
    remainder_start = 0 #这里我先准备用start 和 end 来表示 这个 substring 的 index
    remainder_end =0 #remaindar 本质上就是 从root 到 active node u 比如是text的j 到k-1个元素，那么remainder就是从k 到第i个元素（当前加入的是i+1个新char）
    runlog = []
    last_j = -1
    for i in range(length):
        no_phase = i+1
        global_end = i
        last_internal = None
        j = 0
        while j<= i:
            no_extension = j+1
            curr_node = root
            
        if has_remainder:
            curr_node = active_node.link
            rem_pos = remainder_start
            if remainder_start <= remainder_end:
                curr_char = text[rem_pos]
                child = curr_node.children[curr_char]
                edge_pos = child.start
                if child.isleaf == False:
                    end = child.end
                else:
                    end = global_end
                #这按理来说可以直接跳 skip从这里改到时候 目前先写一个稳定的navie版
                while rem_pos <= remainder_end and edge_pos <= end:
                    if text[rem_pos] == text[edge_pos]:
                        rem_pos += 1 
                        edge_pos += 1
                    #这里按理来说 是不应该出现 问题的 就是一直可以走
                    else:
                        print("ERROR,问题出现在了remainderer部分 竟然出现了mismatch")
                        break
                if edge_pos > end:
                    curr_node = child
                if rem_pos > remainder_end:
                    break
                #到这里是走完的 思路 下一步是判断下一个char用那个rule的思路
                new_char = text[i]
                #走完edge停在child
                if rem_pos > remainder_end and edge_pos > end:
                    curr_node = child
                    if new_char not in child.children[new_char]:
                        #rule 2 alternate
                        active_node = curr_node
                        if last_internal is not None:
                            last_internal.link = curr_node
                            last_internal = None
                        new_node = Node(no_node)
                        no_node += 1
                        new_node.parent = curr_node
                        new_node.start = i
                        new_node.isleaf = True
                        new_node.end = global_end
                        curr_node.children[new_char] = new_node
                    else:
                        #rule 3
                        pass
                if rem_pos> remainder_end and edge_pos <= end:
                    if text[edge_pos] == new_char:
                        #还是rule3
                        pass
                    else:
                        #rule 2 regular split:
                        active_node = curr_node 
                        remainder_start = child.start
                        remainder_end = edge_pos
                        internal_node = Node(no_node)
                        no_node += 1
                        internal_node.parent = curr_node
                        internal_node.start = child.start
                        internal_node.end = edge_pos -1
                        curr_node.children[text[child.start]] = internal_node
                        if last_internal is not None:
                            last_internal.link = internal_node
                            last_internal = None
                        last_internal = internal_node
                        leaf_node = Node(no_node)
                        no_node += 1
                        leaf_node.isleaf = True
                        leaf_node.start = i
                        leaf_node.end = global_end #rule 1 using gloabl end implementation trick
                        leaf_node.parent = internal_node
                        internal_node.children[new_char] = leaf_node
                        child.parent = internal_node
                        internal_node.children[text[edge_pos]] = child          
                        child.start =edge_pos
        else:
            curr_node = root
            compare_pos = j
            last_j = 0
            while compare_pos <= i:
                curr_char = text[compare_pos]
                if curr_char not in curr_node.children:
                    #rule2 alternate 直接挂一个新的leaf出来 而不是split
                    #对应once a leaf, always a leaf
                    active_node = curr_node
                    if last_internal is not None:
                        last_internal.link = curr_node
                        last_internal = None #这里应该设置为none 还是设置为新创建的节点
                    new_node = Node(no_node)
                    no_node = no_node +1
                    new_node.parent = curr_node 
                    new_node.start = compare_pos
                    new_node.isleaf = True #这种情况下有且只有可能挂出来leaf 不可能internal
                    new_node.end = global_end
                    curr_node.children[curr_char] = new_node
                    break
                child = curr_node.children[curr_char] #存在这个child 节点 然后第一个char 是curr char 所以我们准备走这条边
                edge_pos = child.start
                if child.isleaf == True:
                    #子节点 是 叶节点 所以维护全局变量 global_end var
                    end = global_end
                else:
                    end = child.end
                while compare_pos<= i and edge_pos<= end: 
                    if text[compare_pos] == text[edge_pos]:
                        #当前char 相匹配 指针各往后一位 看下一次匹配
                        compare_pos += 1
                        edge_pos += 1
                    else:
                        #这里是不相等 所以要split 本质上多一个 internal node 多一个 leaf node 
                        #此时curr是root 或者说上面那个父节点  然后child 是下面那个原本的leaf node
                        #rule 2 regular
                        active_node = curr_node
                        remainder_start = child.start
                        remainder_end = edge_pos -1#这里-1还是不减
                        internal_node = Node(no_node) #这里我们新建了一个 internal node
                        no_node += 1
                        internal_node.parent = curr_node
                        internal_node.start = child.start
                        internal_node.end = edge_pos -1
                        curr_node.children[text[child.start]] = internal_node
                        #做一个判断：
                        if last_internal is not None:
                            #这之前有一个internal 但是没链接上
                            last_internal.link = internal_node
                            last_internal = None
                        last_internal = internal_node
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
                    if last_internal is not None:
                        last_internal.link  = root
                        last_internal = None
                    break
                if edge_pos > end:
                    curr_node = child
        if last_internal is not None:
            last_internal.link = root
            last_internal = None
    return root,global_end
        
            