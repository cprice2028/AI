import sys;args = sys.argv[1:]
W,H,L=8,8,64
CSET=[[] for _ in range(L)]
DEFAULTBOARD=""
DEFAULTTOKEN=""
ALPHATONUM={}
OPPOSITE={}
CORNERS=[0,W-1,L-W,L-1]
CORNEREDGES={0:{1,8,9},W-1:{6,15,14},L-W:{L-W+1,L-2*W,L-2*W+1},L-1:{L-2,L-1-W,L-2-W}}

def main():
    setGlobals()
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
        
def quickMove(board,token):
    possibleMoves=list(findMoves(board,token))
    score=[]
    
    for pm in possibleMoves:
        curscore=0
        

        goodCorner=[k for k in CORNERS if board[k]==token]
        
        for corner in CORNERS:
            if pm == corner:
                curscore+=20
            elif pm in CORNEREDGES[corner]:
                if board[corner]==OPPOSITE[token]:
                    curscore-=10
                else:
                    curscore+=5
                    
        score.append((curscore,pm))
        
    return max(score)[1]
    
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
        
setGlobals()
    
if __name__ == "__main__":
    #main()
    None
# Charlie Price, pd 3, 2028    