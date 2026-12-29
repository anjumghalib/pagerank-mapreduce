#!/usr/bin/env python3
import sys

DAMPING = 0.7
N = 3

current_key = None
incoming_sum = 0.0
adjacency = ""

def emit(node, total, adj):
    new_rank = (1.0 - DAMPING) / N + DAMPING * total
    print(f"{node}\t{new_rank:.12f}\t{adj}")

for line in sys.stdin:
    key, record_type, value = line.rstrip("\n").split("\t", 2)

    if current_key is not None and key != current_key:
        emit(current_key, incoming_sum, adjacency)
        incoming_sum = 0.0
        adjacency = ""

    current_key = key
    if record_type == "CONTRIB":
        incoming_sum += float(value)
    elif record_type == "ADJ":
        adjacency = value

if current_key is not None:
    emit(current_key, incoming_sum, adjacency)
