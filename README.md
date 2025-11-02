#  Problem 1 — Prefix Sum (Cumulative Sum)

##  Problem Statement
Given an array of integers, compute the prefix sum (also called the cumulative sum) **in-place**,  
where each element at index `i` becomes the sum of all elements from index `0` to `i`.

### Example
```python
Input:  [1, 2, 3, 4, 5]
Output: [1, 3, 6, 10, 15]
```

---
## Approach 1 — Iterative (In-Place)
We iterate through the array from left to right, maintaining a running sum (pre_sum).
At each index i, we add the current value to the running sum and update the same index.

```python
def prefix_sum(array):
    if len(array) < 2:
        return array
    pre_sum = 0
    for idx in range(len(array)):
        pre_sum += array[idx]
        array[idx] = pre_sum
    return array
```
---

## Test Cases

| Input | Output |
|--------|--------|
| `[1, 2, 3, 4, 5, 6]` | `[1, 3, 6, 10, 15]` |
| `[1, -2, 0, 4, 5]` | `[1, -1, -1, 3, 8]` |
| `[-1, -2, -3, -4]` | `[-1, -3, -6, -10]` |
| `[10]` | `[10]` |
| `[0, 0, 0, 0]` | `[0, 0, 0, 0]` |
| `[]` | `[]` |

---

## Edge Cases

```
- Empty array → return []
- Single element array → return same array
- Handles negative numbers correctly
- Works in-place (no extra memory)
```

---

##  Time & Space Complexity
- **Time Complexity:** O(n) — each element is visited once.
- **Space Complexity:** O(1) — done in-place without extra list.

---
