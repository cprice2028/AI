import sys;args = sys.argv[1:]
import time
WORDS=[w for w in open(args[0]).read().splitlines() if w]
WORD1ARGS=""
WORD2ARGS=""
if len(args)>1:
    WORD1ARGS=args[1]
if len(args)>2:
    WORD2ARGS=args[2]

def main():
    start_time=time.time()
    
    print(f"Word count: {(word_count:=len(WORDS))}")
    
    group_bucket = buckets()
            
    edges,edgdict=edges_and_dict(group_bucket)
                
    print(f"Edge count: {len(edges)}")
    
    deg_counts,second_degree_word = degrees(edgdict)
        
    print(f"Degree list: {' '.join(deg_counts)}")    
    
    elapsed_time=time.time()-start_time
    
    print(f"Construction time: {elapsed_time:.3g}s")
    
    print(f"Second degree word: {second_degree_word}")
    
    numconnected,maxconnected=connections(edgdict,edges)
    
    print(f"Connected component size count: {numconnected}")
    
    print(f"Largest component size: {maxconnected}")
    
    k2,k3,k4=ks(edgdict,edges)
    
    print(f"K2 count: {k2}")
    print(f"K3 count: {k3}")
    print(f"K4 count: {k4}")
    
    if WORD1ARGS:
        print(f"Neighbors: {' '.join(edgdict[WORD1ARGS])}")
        furthest_word=furthest(edgdict,edges)
        print(f"Farthest: {furthest_word}")
        if WORD2ARGS:
            pathw1tow2=path(edgdict,edges)
            print(f"Path: {' '.join(pathw1tow2)}")
     
def furthest(edgdict,edges):
    nbrdict = {w: set(nbr) for w, nbr in edgdict.items()}
    
    parseMe=[WORD1ARGS] #initialize the nodes to get the neighbors of
    dctSeen={WORD1ARGS:""} #dictionary of nodes that have been passed, the value is the parent
    lastParse=WORD1ARGS
    
    while parseMe: #while parseMe is not empty
        node = parseMe.pop(0) # removes the first index of parseMe and stores it in node
        lastParse=node
        
        for nbr in [n for n in nbrdict[node] if n not in dctSeen]: #simple list comprehensions of neighbors not in dictionary of seen nodes
            parseMe.append(nbr) #if the current neighbor isnt the goal, we need to add it to the list of nodes we need to process
            dctSeen[nbr]=node #because we only loop through nodes not in dictionary, we can add the neighbor as a key and the value as its parent
            
    return lastParse
    
def connections(edgdict,edges):
    component_sizes = []            
    seen=set()
    for w in WORDS:
        if w not in seen:     
            seen.add(w)
            parseMe=[w]
            dctSeen={w:""}             
            component_size = 1   
                
            while parseMe:
                node = parseMe.pop(0) 
                
                for nbr in [n for n in edgdict[node] if n not in dctSeen]: 
                    if nbr not in seen:
                        seen.add(nbr)
                        parseMe.append(nbr)
                        dctSeen[nbr] = node
                        component_size += 1     

            component_sizes.append(component_size)
        
    return len(set(component_sizes)),max(component_sizes)
    
     
def path(edgdict,edges):
    nbrdict = {w: set(nbr) for w, nbr in edgdict.items()}
    
    parseMe=[WORD1ARGS] #initialize the nodes to get the neighbors of
    dctSeen={WORD1ARGS:""} #dictionary of nodes that have been passed, the value is the parent
    
    while parseMe: #while parseMe is not empty
        node = parseMe.pop(0) # removes the first index of parseMe and stores it in node
        
        for nbr in [n for n in nbrdict[node] if n not in dctSeen]: #simple list comprehensions of neighbors not in dictionary of seen nodes
            if nbr == WORD2ARGS: #if a neighbor equals goal
                path=[WORD2ARGS] #start the path at the goal
                parent=node # the first parent should be "node", the parent of the goal
                
                while path[-1]!=WORD1ARGS: # while the last index of the list is not start
                    path.append(parent) #append parents, traversing up the tree
                    parent=dctSeen[parent] #set the parent to the current nodes parent
                return path[::-1]
            
            parseMe.append(nbr) #if the current neighbor isnt the goal, we need to add it to the list of nodes we need to process
            dctSeen[nbr]=node #because we only loop through nodes not in dictionary, we can add the neighbor as a key and the value as its parent
    
    return ""       
       

def ks(edgdict,edges):
    k2=0
    k3=0
    k4=0
    
    nbrdict = {w: set(nbr) for w, nbr in edgdict.items()}
    
    for word_1,word_2 in edges:
        if len(nbrdict[word_1]) == 1 and len(nbrdict[word_2]) == 1:
            k2+=1
    
    for word_1,word_2 in edges:
        overlap = nbrdict[word_1].intersection(nbrdict[word_2])
        for w in overlap:
            if len(nbrdict[w]) == 2 and len(nbrdict[word_1]) == 2 and len(nbrdict[word_2]) == 2:
                k3+=1
    
    for word_1,word_2 in edges:
        overlap = nbrdict[word_1].intersection(nbrdict[word_2])
        overlaplst=list(overlap)
        for i in range(len(overlaplst)):
            for x in range(i+1,len(overlaplst)):
                wordfor_1,wordfor_2=overlaplst[i],overlaplst[x]
                if (len(nbrdict[word_1]) == 3 and len(nbrdict[word_2]) == 3 and len(nbrdict[wordfor_1]) == 3 and len(nbrdict[wordfor_2]) == 3):
                    k4+=1

    return (k2,k3//3,k4//6)

def buckets():
    group_bucket = {}
    for w in WORDS:
        for i in range(len(w)):
            pattern = w[:i] + '_' + w[i+1:]
            if pattern not in group_bucket:
                group_bucket.update({pattern:[]})
            group_bucket[pattern].append(w)
    return group_bucket

def edges_and_dict(group_bucket):
    edges = set()
    edgdict = {w: [] for w in WORDS}
    
    for _,group in group_bucket.items():
        for i in range(len(group)):
            for x in range(i + 1, len(group)):
                word_1, word_2 = group[i], group[x]
                edges.add((word_1, word_2))
                edgdict[word_1].append(word_2)
                edgdict[word_2].append(word_1)
                
    return (edges,edgdict)
    
def degrees(edgdict):    
    degrees = [len(edgdict[w]) for w in WORDS]
    max_deg = max(degrees)+1
    
    diff_degs = sorted(list(set(degrees)), reverse=True)
    second_highest_deg = diff_degs[1] if len(diff_degs) > 1 else diff_degs[0]
    sdegword = next(w for w in WORDS if len(edgdict[w]) == second_highest_deg)
    
    deg_counts = [0] * (max_deg)
    for d in degrees:
        deg_counts[d] += 1
        
    for d in degrees:
        deg_counts[d]=str(deg_counts[d])
        
    return deg_counts,sdegword

if __name__ == "__main__":
    main()

# Charlie Price, pd 3, 2028