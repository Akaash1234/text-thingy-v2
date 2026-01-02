import argparse
import sys
import os
from markov import Chain

M_FILE = "model.json"

def train(args):
    c = Chain(n=args.n)
    if os.path.exists(M_FILE):
        print(f"loading {M_FILE}...")
        c.load(M_FILE)
    
    try:
        with open(args.f, 'r') as f:
            txt = f.read()
    except:
        print("file not found")
        return

    print(f"training on {len(txt.split())} words...")
    c.train(txt)
    c.save(M_FILE)
    print("saved")

def chat(args):
    c = Chain()
    if not c.load(M_FILE):
        print("no model found")
        return

    print(f"loaded (n={c.n}). type start (q to quit)")
    
    try:
        while True:
            i = input("> ").strip()
            if i == 'q': break
                
            w = i.split()
            res = w[:]
            
            for _ in range(10):
                nxt = c.pred(w)
                if not nxt: break
                w.append(nxt)
                res.append(nxt)
                
            print(" ".join(res))
    except KeyboardInterrupt:
        print()
        return

def main():
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)

    t_p = sub.add_parser("train")
    t_p.add_argument("f")
    t_p.add_argument("--n", type=int, default=1)

    c_p = sub.add_parser("chat")

    a = p.parse_args()

    if a.cmd == "train":
        train(a)
    elif a.cmd == "chat":
        chat(a)

if __name__ == "__main__":
    main()
