# Python Data Structures

A comprehensive Python reference repository covering all major data structures used in real-world programming and algorithm interviews. Organized as a study guide with code examples for each structure.

## Data Structures Covered

### Linear Structures
| Structure | Key Operations | Use Case |
|-----------|---------------|----------|
| **List** | append, pop, slice, sort | Dynamic arrays, stacks |
| **Tuple** | immutable indexing | Fixed data, dictionary keys |
| **Set** | add, remove, union, intersection | Deduplication, membership testing |
| **Dictionary** | get, set, delete, iterate | Key-value lookups, caching |

### Stack & Queue
| Structure | Key Operations | Use Case |
|-----------|---------------|----------|
| **Stack (list)** | append (push), pop | LIFO — undo history, DFS |
| **Queue (deque)** | append, popleft | FIFO — BFS, task scheduling |

### Trees & Graphs
| Structure | Key Operations | Use Case |
|-----------|---------------|----------|
| **Binary Tree** | insert, traverse | Hierarchical data |
| **BST** | search O(log n) | Sorted data, range queries |
| **Graph (dict)** | add_edge, BFS, DFS | Social networks, routing |

### Advanced
| Structure | Key Operations | Use Case |
|-----------|---------------|----------|
| **Heap (heapq)** | heappush, heappop | Priority queues, top-k elements |
| **Hash Map** | O(1) lookup | Caching, frequency counting |
| **Linked List** | insert, delete, traverse | Dynamic insertion/deletion |

## Code Examples

### List Operations
```python
nums = [3, 1, 4, 1, 5, 9]
nums.sort()           # [1, 1, 3, 4, 5, 9]
nums.append(2)        # add to end
nums.pop()            # remove from end
unique = list(set(nums))  # remove duplicates
```

### Dictionary
```python
freq = {}
for char in "hello":
    freq[char] = freq.get(char, 0) + 1
# {'h': 1, 'e': 1, 'l': 2, 'o': 1}
```

### Stack & Queue
```python
from collections import deque

# Stack (LIFO)
stack = []
stack.append(1); stack.append(2)
stack.pop()  # returns 2

# Queue (FIFO)
queue = deque()
queue.append(1); queue.append(2)
queue.popleft()  # returns 1
```

### Binary Tree BFS
```python
from collections import deque

def bfs(root):
    queue = deque([root])
    while queue:
        node = queue.popleft()
        print(node.val)
        if node.left: queue.append(node.left)
        if node.right: queue.append(node.right)
```

## Time Complexity Cheat Sheet

| Operation | List | Dict | Set | Heap |
|-----------|------|------|-----|------|
| Access | O(1) | O(1) | N/A | O(1) |
| Search | O(n) | O(1) | O(1) | O(n) |
| Insert | O(1) amort. | O(1) | O(1) | O(log n) |
| Delete | O(n) | O(1) | O(1) | O(log n) |

## Getting Started

```bash
git clone https://github.com/sanikacentric/python_data_structures.git
cd python_data_structures
python "PYTHON DS"
```

## Topics

- Python Built-in Data Structures
- Algorithm Interview Preparation
- LeetCode Patterns
- Computer Science Fundamentals

## License

Open source — for educational purposes.
