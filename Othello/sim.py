import sys, io, time, random, importlib, contextlib

MODULE = sys.argv[1] if len(sys.argv) > 1 else "othello"
GAMES  = int(sys.argv[2]) if len(sys.argv) > 2 else 2000
SIDES  = sys.argv[3] if len(sys.argv) > 3 else "both"
TIME_PER_GAME = 0.15  

START = '.' * 27 + 'ox......xo' + '.' * 27
OPP = {"x": "o", "o": "x"}
real_argv = sys.argv
sys.argv = [real_argv[0]]
with contextlib.redirect_stdout(io.StringIO()):
    mod = importlib.import_module(MODULE)
sys.argv = real_argv


def play(me):
    board, token = START, "x"
    spent, illegal = 0.0, 0
    while True:
        moves = mod.findMoves(board, token)
        if not moves:                       
            token = OPP[token]
            if not mod.findMoves(board, token):
                break                        
            continue
        if token == me:
            t = time.perf_counter()
            move = mod.quickMove(board, token)
            spent += time.perf_counter() - t
            if move not in moves:    
                illegal += 1
                move = random.choice(moves)
        else:
            move = random.choice(moves)
        board = mod.makeMove(board, token, move)
        token = OPP[token]
    mine, theirs = board.count(me), board.count(OPP[me])
    return mine / (mine + theirs), spent, illegal


def run(me):
    by_side = {"x": [], "o": []}          # shares, split by the side actually played
    times, illegal = [], 0
    for _ in range(GAMES):
        side = random.choice("xo") if me == "random" else me
        share, spent, bad = play(side)
        by_side[side].append(share)
        times.append(spent)
        illegal += bad

    shares = by_side["x"] + by_side["o"]
    wins = sum(s > 0.5 for s in shares)
    label = "random side each game" if me == "random" else me
    print(f"playing {label}: {GAMES} games")
    print(f"  average share of discs : {100 * sum(shares) / GAMES:.2f}%")
    if me == "random":
        for side in ("x", "o"):
            n = len(by_side[side])
            if n:
                print(f"    as {side}: {n} games, avg {100 * sum(by_side[side]) / n:.2f}%")
    print(f"  wins                   : {wins}/{GAMES}  (lowest game {100 * min(shares):.1f}%)")
    print(f"  quickMove time per game: avg {sum(times) / GAMES:.4f}s, worst {max(times):.4f}s"
          f"  (limit {TIME_PER_GAME}s)")
    if illegal:
        print(f"  ILLEGAL MOVES returned : {illegal}")

if SIDES == "both":
    for side in ("x", "o"):
        run(side)
else:
    run(SIDES)          # "x", "o" or "random"