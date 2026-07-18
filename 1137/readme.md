# N-th Tribonacci Number

## Problem Statement

The Tribonacci sequence is defined as:

- T₀ = 0
- T₁ = 1
- T₂ = 1

For n ≥ 0:

```
T(n + 3) = T(n) + T(n + 1) + T(n + 2)
```

Given an integer `n`, return the value of `Tₙ`.

---

## Approach

This solution uses an **iterative Dynamic Programming** approach with **constant space optimization**.

Instead of storing the entire Tribonacci sequence, we maintain only the last three computed values:

- `first` → T₀
- `second` → T₁
- `third` → T₂

For every iteration:

1. Compute the next Tribonacci number.
2. Shift the previous values.
3. Continue until the nth term is reached.

---

## Algorithm

1. Handle the base cases:
   - If `n == 0`, return `0`
   - If `n == 1` or `n == 2`, return `1`
2. Initialize:
   ```python
   first = 0
   second = 1
   third = 1
   ```
3. Iterate from `3` to `n`.
4. Compute:
   ```python
   next_number = first + second + third
   ```
5. Update:
   ```python
   first = second
   second = third
   third = next_number
   ```
6. Return `third`.

---

## Python Solution

```python
class Solution:
    def tribonacci(self, n: int) -> int:
        if n == 0:
            return 0
        elif n == 1 or n == 2:
            return 1

        first = 0
        second = 1
        third = 1

        for i in range(3, n + 1):
            next_number = first + second + third
            first = second
            second = third
            third = next_number

        return third
```

---

## Example

**Input**

```
n = 4
```

**Output**

```
4
```

**Explanation**

```
T0 = 0
T1 = 1
T2 = 1
T3 = 2
T4 = 4
```

---

## Complexity Analysis

- **Time Complexity:** `O(n)`
- **Space Complexity:** `O(1)`

---

## Concepts Used

- Dynamic Programming
- Iteration
- Space Optimization
- Mathematical Sequences



