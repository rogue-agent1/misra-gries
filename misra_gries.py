#!/usr/bin/env python3
"""Misra-Gries — deterministic frequent items."""
import sys

class MisraGries:
    def __init__(self, k=10):
        self.k = k
        self.counts = {}
    def add(self, item):
        if item in self.counts:
            self.counts[item] += 1
        elif len(self.counts) < self.k - 1:
            self.counts[item] = 1
        else:
            to_remove = []
            for key in self.counts:
                self.counts[key] -= 1
                if self.counts[key] == 0:
                    to_remove.append(key)
            for key in to_remove:
                del self.counts[key]
    def candidates(self):
        return sorted(self.counts.items(), key=lambda x: -x[1])

if __name__ == "__main__":
    import random
    mg = MisraGries(5)
    # Create stream with known heavy hitters
    stream = ["A"]*500 + ["B"]*300 + ["C"]*100
    stream += [chr(68+i) for i in range(26) for _ in range(4)]
    random.shuffle(stream)
    for item in stream: mg.add(item)
    print(f"Stream size: {len(stream)}")
    print("Frequent item candidates:")
    for item, count in mg.candidates():
        print(f"  {item}: ~{count}")
