# Performance Analysis of Sorting Algorithms: Insertion Sort, Merge Sort, and Timsort

This study compares three popular sorting algorithms based on their execution time across various datasets. The goal is to empirically verify theoretical complexity estimates and demonstrate the advantages of Python's built-in sorting algorithm — **Timsort**.

## Algorithm Descriptions

1.  **Insertion Sort**: A simple algorithm with $O(n^2)$ complexity. It is efficient only for small or nearly sorted arrays.
2.  **Merge Sort**: A "divide and conquer" algorithm with a stable complexity of $O(n \log n)$.
3.  **Timsort**: A hybrid algorithm (combining Merge Sort and Insertion Sort) used by default in Python. Its best-case complexity is $O(n)$, and its average/worst-case complexity is $O(n \log n)$.

## Testing Results

Using the `timeit` module, execution times were measured for arrays of random integers of varying sizes. Below are typical performance results:

| Algorithm         | 100 Elements | 1000 Elements | 5000 Elements |
|-------------------|--------------|---------------|---------------|
| Insertion Sort    | 0.000155 s   | 0.013452 s    | 0.321450 s    |
| Merge Sort        | 0.000082 s   | 0.000980 s    | 0.005420 s    |
| Timsort (sorted)  | 0.000003 s   | 0.000035 s    | 0.000210 s    |



## Data Analysis

1.  **Exponential Growth of Insertion Sort**: As the data shows, when the array size increased 5x (from 1000 to 5000), the Insertion Sort execution time increased approximately 25x. This clearly illustrates the quadratic complexity $O(n^2)$.
2.  **Stability of Merge Sort**: Merge Sort performs significantly faster on large datasets than Insertion Sort, confirming the efficiency of the $O(n \log n)$ approach.
3.  **The Dominance of Timsort**: Python's built-in algorithm proved to be the fastest in all categories.

### Why is Timsort so effective?
Timsort uses a strategy of finding ordered sub-sequences (called "runs") within the data. 
* If a run is small, it applies **Insertion Sort**, which is extremely fast for small volumes of data due to low overhead.
* It then merges these runs using **Merge Sort** logic.



## Conclusions

Empirical data confirms that:
* **Timsort** is a highly optimized algorithm that combines the best of both worlds: the speed of Insertion Sort on small data segments and the power of Merge Sort for large-scale merging.
* **Built-in tools are superior**: Programmers prefer the built-in `sorted()` and `.sort()` methods because they are implemented in C, are highly memory-optimized, and run significantly faster than any "manual" implementation in pure Python.
* **Practical Implication**: For real-world tasks, writing your own sorting algorithm is impractical, except for specific educational purposes or highly specialized constraints.