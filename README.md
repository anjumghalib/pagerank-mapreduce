PageRank Algorithm Using Hadoop MapReduce

Project Overview

This project demonstrates the implementation of the PageRank algorithm using the Hadoop MapReduce programming model.

PageRank is a link-analysis algorithm used to determine the importance of nodes in a directed graph based on the links pointing towards them. Hadoop MapReduce helps distribute the rank calculation and process contributions efficiently.

Objectives

- Understand the PageRank algorithm.
- Represent a directed graph using an adjacency list.
- Distribute rank contributions using the Mapper.
- Aggregate contributions using the Reducer.
- Perform iterative PageRank calculations.

Technologies Used

- Python
- Apache Hadoop
- Hadoop MapReduce
- Hadoop Streaming
- Hadoop Distributed File System (HDFS)
- NumPy

Algorithm and Implementation

The PageRank algorithm calculates the importance of each node using the formula:

PR(v) = (1 − d) / N + d × Σ [PR(u) / L(u)]

Where:

- PR(v) – PageRank of the destination node.
- d – Damping factor (0.7).
- N – Total number of nodes.
- L(u) – Number of outgoing links.

The implementation consists of two main components:

1. Mapper

- Reads node information and current PageRank.
- Distributes rank contributions to outgoing neighbours.
- Preserves adjacency information for the next iteration.

2. Reducer

- Collects incoming rank contributions.
- Calculates their total.
- Applies the damping factor and teleportation probability.
- Generates updated PageRank values.

The process repeats until convergence or the maximum iteration count is reached.

System Workflow

Input Graph (HDFS)
       ↓
     Mapper
       ↓
 Shuffle & Sort
       ↓
     Reducer
       ↓
 Updated PageRank
       ↓
 Repeat Iterations
       ↓
 Final PageRank

Sample Results

The supplied three-node Python matrix example produces the following approximate results:

Node| PageRank
A| 0.375
B| 0.231
C| 0.393

Observation: Node C has the highest PageRank, followed by A and B. The total PageRank is approximately 1.0.

Note: These are reference results from the Python matrix example, not measured Hadoop cluster output.

Execution Steps

1. Install and configure Java, Hadoop and Python.
2. Create the graph input file.
3. Upload the input file to HDFS.
4. Prepare and test the Mapper and Reducer scripts.
5. Execute the Hadoop Streaming job.
6. Repeat the MapReduce process using updated ranks until convergence.

Conclusion

This project demonstrates how the PageRank algorithm can be implemented using Hadoop MapReduce. It explains how the Mapper distributes rank contributions and the Reducer aggregates them to calculate updated scores.

The project provides an understanding of distributed graph processing and the use of Big Data technologies.

References

1. "Apache Hadoop Streaming Documentation" (https://hadoop.apache.org/docs/stable/hadoop-streaming/HadoopStreaming.html)
2. "Apache Hadoop MapReduce Tutorial" (https://hadoop.apache.org/docs/stable/hadoop-mapreduce-client/hadoop-mapreduce-client-core/MapReduceTutorial.html)
3. Page et al. – The PageRank Citation Ranking: Bringing Order to the Web (1999).
