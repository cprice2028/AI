import sys;args = sys.argv[1:]
W,H,L=8,8,64
CSET=[[] for _ in range(L)]
DEFAULTBOARD=""
DEFAULTTOKEN=""
ALPHATONUM={}
OPPOSITE={}
CORNERS=[0,W-1,L-W,L-1]
CORNEREDGES={0:{1,8,9},W-1:{6,15,14},L-W:{L-W+1,L-2*W,L-2*W+1},L-1:{L-2,L-1-W,L-2-W}}
EDGES = {"u": [*range(0,W)], "d": [*range(L-W,L)], "l": [*range(0,L,W)],"r": [*range(W-1,L,W)]}
XSQUARES = {0:[9], 7:[14], 56:[49], 63:[54]}
CSQUARES = {0:[1,8],7:[6,15],56:[48,57],63:[55,62]}
MIDDLE4EDGE={2,3,4,5,58,59,60,61,16,24,32,40,23,31,39,47}

def main():
    setGlobals()
    board,moves=DEFAULTBOARD,[]
    token=""
    flag=""
    for arg in args:
        if len(arg)==L and ('x' in arg.lower() or 'o' in arg.lower() ):
            board=arg.lower()
        elif arg.lower()=="x" or arg.lower() == "o":
            token=arg.lower()
        elif len(arg)==2 or len(arg)==1:
            moves.append(int(arg))
        elif arg.lower()=='s':
            flag=arg.lower()
        elif arg[:1].upper() in ALPHATONUM:
            moves.append((int(arg[1:])-1)*W+ALPHATONUM[arg[:1].upper()])
        else:
            moves.extend([int((arg[i:i+2]).replace("_","")) for i in range(0,len(arg),2)])
            
                        
    if not token:
        movesx=findMoves(board,"x")
        moveso=findMoves(board,"o")

        if movesx and not moveso:
            token="x"
        elif moveso and not movesx:
            token="o"
        elif (L-board.count('.'))&1:
            token=OPPOSITE[DEFAULTTOKEN]
        else:
            token=DEFAULTTOKEN
            
    positions=findMoves(board,token)
    snapshots=[showSnapshot(board,token,positions,-1,token)]
    for move in moves:
        if move < 0:
            continue
        
        if move in positions:
            tokennext=OPPOSITE[token]
            board=makeMove(board,token,move)
            positions=findMoves(board,tokennext)
            if not positions:
                positions=findMoves(board,OPPOSITE[tokennext])
                snapshots.append(showSnapshot(board,token,positions,move,OPPOSITE[tokennext]))
            else:
                snapshots.append(showSnapshot(board,token,positions,move,tokennext))
                token=tokennext
        else:
            tokennext=OPPOSITE[token]
            positions=findMoves(board,tokennext)
            if not positions:
                positions=findMoves(board,OPPOSITE[tokennext])
                snapshots.append(showSnapshot(board,token,positions,move,OPPOSITE[tokennext]))
            else:
                snapshots.append(showSnapshot(board,token,positions,-1,tokennext))
                token=tokennext
                
    
    if flag:
        print(snapshots[0])
        print(snapshots[-1])
    else:
        print("".join(snapshots))
        
    if "." in board:
        mypref=quickMove(board,token)        
        print(f"The preferred move is: {mypref}")
def isSafeEdge(board,move,token):
    
    for edgelst in EDGES.values():
        if move in edgelst:
            for corner in [edgelst[0],edgelst[-1]]:
                if board[corner] == token:
                    end1 = edgelst.index(corner)
                    end2 = edgelst.index(move)

                    if all(board[edgelst[i]] == token for i in range(min(end1,end2),max(end1,end2)+1)):
                        return True
    return False
 
def quickMove(board,token):
    possibleMoves=list(findMoves(board,token))
    empty=board.count(".")
    best_score,best_move=-9999999999,-1
    
    for pm in possibleMoves:
        nextboard=makeMove(board,token,pm)
        
        if OPPOSITE[token] not in nextboard:
            return pm
        curscore=0
        
        if pm in CORNERS:
            curscore+=100
        else:
            for corner in CORNERS:
                if board[corner]=="." and pm in CORNEREDGES[corner]:
                    if pm in XSQUARES[corner]:
                        curscore -= 60
                    else:
                        curscore -= 25
            if isSafeEdge(nextboard,pm,token):
                curscore += 30
        
        if pm in MIDDLE4EDGE:
            curscore+=5
                
        oppmoves=findMoves(nextboard,OPPOSITE[token])
        if not oppmoves:
            curscore+=50
        curscore -= len(oppmoves)*4
        
        if any(m in CORNERS for m in oppmoves):
            curscore -= 60
        
        if empty<22:
            curscore+=nextboard.count(token)
        
        if empty>=30:  
            curscore -= nextboard.count(token)-board.count(token)-1
            
        if best_score is None or curscore >best_score:
            best_score,best_move=curscore,pm
        
    return best_move
    
'''def setGlobals():
    
    global CSET,DEFAULTBOARD,DEFAULTTOKEN,ALPHATONUM,OPPOSITE
    DEFAULTBOARD='.'*27+'ox......xo'+'.'*27
    DEFAULTTOKEN="x"
    ALPHATONUM={'A':0,'B':1,'C':2,'D':3,'E':4,'F':5,'G':6,'H':7}
    OPPOSITE={'x':'o','o':'x'}
    
    for i in range(L):
        ci=i%W
        ri=i//W
        
        rowdown=[r*W+ci for r in range(ri+1,H)]
        CSET[i].append(rowdown)
        rowup=[r*W+ci for r in range(ri-1,-1,-1)]
        CSET[i].append(rowup)
        colleft=[ri*W+c for c in range(ci-1,-1,-1)]
        CSET[i].append(colleft)
        colright=[ri*W+c for c in range(ci+1,W)]
        CSET[i].append(colright)
        
        tl=[(ri-d)*W+(ci-d) for d in range(1,min(ri,ci)+1)]
        CSET[i].append(tl)
        tr=[(ri-d)*W+(ci+d) for d in range(1,min(ri,W-ci-1)+1)]
        CSET[i].append(tr)
        bl=[(ri+d)*W+(ci-d) for d in range(1,min(H-ri-1,ci)+1)]
        CSET[i].append(bl)
        br=[(ri+d)*W+(ci+d) for d in range(1,min(H-ri-1,W-ci-1)+1)]
        CSET[i].append(br)
    
    board,moves=DEFAULTBOARD,[]
    token=""
    flag=""
    for arg in args:
        if len(arg)==L and 'x' in arg.lower() or 'o' in arg.lower() :
            board=arg.lower()
        elif arg.lower()=="x" or arg.lower() == "o":
            token=arg.lower()
        elif len(arg)==2 or len(arg)==1:
            moves.append(int(arg))
        elif arg.lower()=='s':
            flag=arg.lower()
        elif arg[:1].upper() in ALPHATONUM:
            moves.append((int(arg[1:])-1)*W+ALPHATONUM[arg[:1].upper()])
        else:
            moves.extend([int((arg[i:i+2]).replace("_","")) for i in range(0,len(arg),2)])
            
                        
    if not token:
        movesx=findMoves(board,"x")
        moveso=findMoves(board,"o")

        if movesx and not moveso:
            token="x"
        elif moveso and not movesx:
            token="o"
        elif (L-board.count('.'))&1:
            token=OPPOSITE[DEFAULTTOKEN]
        else:
            token=DEFAULTTOKEN
    
    positions=findMoves(board,token)
    snapshots=[showSnapshot(board,token,positions,-1,token)]
    for move in moves:
        if move < 0:
            continue
        
        if move in positions:
            tokennext=OPPOSITE[token]
            board=makeMove(board,token,move)
            positions=findMoves(board,tokennext)
            if not positions:
                positions=findMoves(board,OPPOSITE[tokennext])
                snapshots.append(showSnapshot(board,token,positions,move,OPPOSITE[tokennext]))
            else:
                snapshots.append(showSnapshot(board,token,positions,move,tokennext))
                token=tokennext
        else:
            tokennext=OPPOSITE[token]
            positions=findMoves(board,tokennext)
            if not positions:
                positions=findMoves(board,OPPOSITE[tokennext])
                snapshots.append(showSnapshot(board,token,positions,move,OPPOSITE[tokennext]))
            else:
                snapshots.append(showSnapshot(board,token,positions,-1,tokennext))
                token=tokennext
                
    
    if flag:
        print(snapshots[0])
        print(snapshots[-1])
    else:
        print("".join(snapshots))
        
    if "." in board:
        mypref=quickMove(board,token)        
        print(f"The preferred move is: {mypref}")
        
setGlobals()'''
        
def findMoves(board,token):
    indices=[]
    for i in range(L):
        if board[i]==token:
            for constraint in CSET[i]:
                if constraint:
                    chars=[]
                    for pos in constraint:
                        if board[pos]==OPPOSITE[token]:
                            chars.append(pos)
                        elif board[pos]=='.':
                            if chars:
                                indices.append(pos)
                            break
                        else:
                            break
                    
                        
    return list(set(indices))

def makeMove(board,token,index):
    lstboard=list(board)
    indices=[]
    for constraint in CSET[index]:
        if constraint:
            chars=[]
            for pos in constraint:
                if board[pos]==OPPOSITE[token]:
                    chars.append(pos)
                elif board[pos]==token:
                    if chars:
                        indices.extend(chars)
                    break
                else:
                    break
    lstboard[index]=token
              
    for i in indices:
        lstboard[i]=token
    return "".join(lstboard)
                    
                
def showSnapshot(board,token,positions,move,nexttoken):
    movesstr=""
    lstboard=list(board)
    tempboard=board
    posmoves=f"Possible moves for {nexttoken}: "
    
    if move>-1:
        movesstr=f"\n{token} plays to {move}"
        lstboard[move]=lstboard[move].upper()
    seen=False
    
    if not positions:
        posmoves="No moves possible"
        
    for pos in positions:
        lstboard[pos]='*'
        posmoves+=f"{pos}, "
        seen=True
    
    if seen:
        posmoves=posmoves[:-2]
    board="".join(lstboard)
    board="\n".join(board[i:i+W] for i in range(0,L,W))
    return movesstr+'\n'+board+'\n'+tempboard+f" {tempboard.count('x')}/{tempboard.count('o')}\n" +posmoves+"\n"

def setGlobals():
    
    global CSET,DEFAULTBOARD,DEFAULTTOKEN,ALPHATONUM,OPPOSITE
    DEFAULTBOARD='.'*27+'ox......xo'+'.'*27
    DEFAULTTOKEN="x"
    ALPHATONUM={'A':0,'B':1,'C':2,'D':3,'E':4,'F':5,'G':6,'H':7}
    OPPOSITE={'x':'o','o':'x'}
    
    for i in range(L):
        ci=i%W
        ri=i//W
        
        rowdown=[r*W+ci for r in range(ri+1,H)]
        CSET[i].append(rowdown)
        rowup=[r*W+ci for r in range(ri-1,-1,-1)]
        CSET[i].append(rowup)
        colleft=[ri*W+c for c in range(ci-1,-1,-1)]
        CSET[i].append(colleft)
        colright=[ri*W+c for c in range(ci+1,W)]
        CSET[i].append(colright)
        
        tl=[(ri-d)*W+(ci-d) for d in range(1,min(ri,ci)+1)]
        CSET[i].append(tl)
        tr=[(ri-d)*W+(ci+d) for d in range(1,min(ri,W-ci-1)+1)]
        CSET[i].append(tr)
        bl=[(ri+d)*W+(ci-d) for d in range(1,min(H-ri-1,ci)+1)]
        CSET[i].append(bl)
        br=[(ri+d)*W+(ci+d) for d in range(1,min(H-ri-1,W-ci-1)+1)]
        CSET[i].append(br)
    
    board,moves=DEFAULTBOARD,[]
    token=""
    flag=""
    for arg in args:
        if len(arg)==L and ('x' in arg.lower() or 'o' in arg.lower()) :
            board=arg.lower()
        elif arg.lower()=="x" or arg.lower() == "o":
            token=arg.lower()
        elif len(arg)==2 or len(arg)==1:
            moves.append(int(arg))
        elif arg.lower()=='s':
            flag=arg.lower()
        elif arg[:1].upper() in ALPHATONUM:
            moves.append((int(arg[1:])-1)*W+ALPHATONUM[arg[:1].upper()])
        else:
            moves.extend([int((arg[i:i+2]).replace("_","")) for i in range(0,len(arg),2)])
            
                        
    if not token:
        movesx=findMoves(board,"x")
        moveso=findMoves(board,"o")

        if movesx and not moveso:
            token="x"
        elif moveso and not movesx:
            token="o"
        elif (L-board.count('.'))&1:
            token=OPPOSITE[DEFAULTTOKEN]
        else:
            token=DEFAULTTOKEN
    
    positions=findMoves(board,token)
    snapshots=[showSnapshot(board,token,positions,-1,token)]
    for move in moves:
        if move < 0:
            continue
        
        if move in positions:
            tokennext=OPPOSITE[token]
            board=makeMove(board,token,move)
            positions=findMoves(board,tokennext)
            if not positions:
                positions=findMoves(board,OPPOSITE[tokennext])
                snapshots.append(showSnapshot(board,token,positions,move,OPPOSITE[tokennext]))
            else:
                snapshots.append(showSnapshot(board,token,positions,move,tokennext))
                token=tokennext
        else:
            tokennext=OPPOSITE[token]
            positions=findMoves(board,tokennext)
            if not positions:
                positions=findMoves(board,OPPOSITE[tokennext])
                snapshots.append(showSnapshot(board,token,positions,move,OPPOSITE[tokennext]))
            else:
                snapshots.append(showSnapshot(board,token,positions,-1,tokennext))
                token=tokennext
                
    
    if flag:
        print(snapshots[0])
        print(snapshots[-1])
    else:
        print("".join(snapshots))
        
    if "." in board:
        mypref=quickMove(board,token)        
        print(f"The preferred move is: {mypref}")
        
setGlobals()
    
if __name__ == "__main__":
    #main()
    None
# Charlie Price, pd 3, 2028    