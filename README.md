# Learning Depth First Search and Breadth First Search.

## Implementation of Breadth-First Search and Depth-First Search in Python.

## Algorithm
'''
ALGORITHM BFS(graph, start)
    CREATE empty queue Q
    CREATE empty set visited
    ADD start to visited
    ENQUEUE start into Q
    WHILE Q is not empty DO
        v ← DEQUEUE from Q
        PROCESS v
        FOR EACH neighbour u of v in graph DO
            IF u is not in visited THEN
                ADD u to visited
                ENQUEUE u into Q
            END IF
        END FOR
    END WHILE
    ...
END ALGORITHM

ALGORITHM DFS(graph, v, visited)
    ADD v to visited
    PROCESS v
    FOR EACH neighbour u of v in graph DO
        IF u is not in visited THEN
            DFS(graph, u, visited)
        END IF
    END FOR
    ...
END ALGORITHM
'''
## Run
'DFS_and_BFS.py'

## Output
```
BFS: ['A', 'B', 'C', 'D', 'E', 'F']
DFS: ['A', 'B', 'D', 'E', 'F', 'C']
```
