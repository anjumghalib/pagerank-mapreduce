#!/usr/bin/env python3
import sys

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue

    node, rank_text, neighbours_text = line.split("\t", 2)
    rank = float(rank_text)
    neighbours = [x for x in neighbours_text.split(",") if x]

    print(f"{node}\tADJ\t{neighbours_text}")

    if neighbours:
        contribution = rank / len(neighbours)
        for destination in neighbours:
            print(f"{destination}\tCONTRIB\t{contribution:.12f}")
