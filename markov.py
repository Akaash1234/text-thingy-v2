import json
import random
from collections import defaultdict

class Chain:
    def __init__(self, n=1):
        self.n = n
        self.d = defaultdict(lambda: defaultdict(int))

    def train(self, txt):
        w = txt.split()
        if len(w) <= self.n:
            return

        for i in range(len(w) - self.n):
            k = " ".join(w[i:i + self.n])
            nxt = w[i + self.n]
            self.d[k][nxt] += 1

    def pred(self, hist):
        if not hist:
            return None
            
        if len(hist) >= self.n:
            k = " ".join(hist[-self.n:])
        else:
            k = " ".join(hist)

        opts = self.d.get(k)
        if not opts:
            return None
        
        return random.choices(list(opts.keys()), weights=list(opts.values()))[0]

    def save(self, p):
        data = {
            "n": self.n,
            "d": {k: dict(v) for k, v in self.d.items()}
        }
        with open(p, 'w') as f:
            json.dump(data, f, indent=2)

    def load(self, p):
        try:
            with open(p, 'r') as f:
                data = json.load(f)
                self.n = data.get("n", 1)
                raw = data.get("d", {})
                self.d = defaultdict(lambda: defaultdict(int))
                for k, v in raw.items():
                    self.d[k] = defaultdict(int, v)
            return True
        except:
            return False
