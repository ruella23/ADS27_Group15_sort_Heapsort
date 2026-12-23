## ADS27 - Group 15 - Sort - Heapsort

#### Compilation commands
Testing:
 `g++ -Wall -Wextra -Werror -g -O2 -fsanitize=address,undefined SortBuffer.hpp heapsort.hpp srcheapsort.cpp srcSortBuffer.cpp testing.cpp -o test_heapsort`
`./test_heapsort`
Benching:
`g++ -Wall -Wextra -Werror -g -O2 SortBuffer.hpp heapsort.hpp srcheapsort.cpp srcSortBuffer.cpp benchmark.cpp -o bench_heapsort`
`./bench_heapsort`


The tested input families are:

- **Random inputs:** arrays generated using `std::rand()`, with two fixed seeds (12345 and 67890) to make the tests reproducible.
- **Uniform inputs:** arrays in which every element has the same value. These test the behaviour when all keys are equal.
- **Ascending inputs:** non-decreasing arrays, used to examine the behaviour of the insertion-based build.
- **Descending inputs:** non-increasing arrays, which already satisfy the max-heap property.
- **Inputs with duplicates:** arrays whose values are drawn from a small range, increasing the frequency of equal keys.
- **Extreme values:** arrays containing `INT_MIN`, `INT_MAX`, and intermediate integer values, testing comparisons across the available integer range.

The tested sizes are $n = 0, 1, 2, 3, 7, 8, 9, 15, 16, 17, 100, 1000, 10000$. In particular, sizes immediately below, at, and above powers of two are included because they produce different heap shapes and exercise changes in tree height.

Additional exhaustive tests enumerate every permutation of the integers $0,\ldots,n-1$, for each $1 \leq n \leq 8$. Both implementations are tested against every permutation, providing coverage of all possible relative key orderings for these small input sizes.


#### Effort division

- Irene Ruella : testing.cpp; history, testing and results sections in report.md
- Romina Pedram Rad: heapsort code , theoretical analysis (model,correctness proofs, cost analysis).
- Sarina Pedram Rad: History; Reconstruction and ambiguities .

