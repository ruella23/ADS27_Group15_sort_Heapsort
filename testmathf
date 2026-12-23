## History


### 1. Primary sources

Heapsort was published as J. W. J. Williams, *Algorithm 232: HEAPSORT*, Communications of the ACM 7(6):347–348, June 1964 (received 1 October 1963, revised 15 February 1964). Six months later R. W. Floyd published *Algorithm 245: TREESORT 3*, Communications of the ACM 7(12):701, December 1964, which he describes as suggested by HEAPSORT. Both are short entries in the CACM *Algorithms* section: ALGOL 60 procedures with comments, not prose articles. We worked from ⟨the ACM Digital Library scans of both papers ⟩, and all quotations come from these two texts. Later sources (Knuth, London 1970, Redish 1971) are used only for context and later developments.

### 2. The problem: priority queues in small memories

Williams presents heapsort not mainly as a sorting algorithm but as four priority-queue procedures (SWOPHEAP, INHEAP, OUTHEAP, SETHEAP). His comments name three uses: sorting by replacement selection, sorting an array, and keeping track of a running minimum. Replacement selection was the standard way to produce long sorted runs for merge sorting on magnetic tape. A priority queue of M records repeatedly outputs the smallest and reads the next record, which gives runs of about 2M records on random input (Knuth, TAOCP Vol. 3, §5.4.1). The hard limit was memory: the contemporary Elliott 803, built by Williams' employer, had 4096 or 8192 words of core store. This explains why Williams stresses storage: no pointers, the items densely packed in A[1..n], and the tree implicit in the index arithmetic (the parent of j is j ÷ 2).

### 3. Earlier approaches

Williams names his predecessors himself. SWOPHEAP is "essentially the same as the tournament sort" of Iverson's *A Programming Language* (1962), and INHEAP resembles Floyd's TREESORT (Algorithm 113, CACM 5(8):434, 1962), as revised in Kaupe's Algorithms 143 and 144. A tournament tree keeps the elements in the leaves and copies of the winners in the internal nodes, so it needs about 2n − 1 cells. Williams lets every node hold one element, so n cells suffice, and he calls HEAPSORT "a marriage of these two methods".

### 4. Authors and publication context

John William Joseph (Bill) Williams worked for Elliott Brothers (London) Ltd. at Borehamwood, one of the main British computer manufacturers of the 1950s and 1960s. Robert W. Floyd later received the Turing Award (1978). In the 1960s CACM published algorithms in ALGOL 60 as a machine-independent notation, and readers "certified" them by running them: Abrams (1965) certified TREESORT 3 on a Burroughs B5500, and London (1970) presented a formal proof of TREESORT 3 as "a new kind of certification".

### 5. Terminology and curiosities

- The word heap, as the name of this structure, comes from Williams' paper. It is unrelated to the later meaning of "heap" as dynamically allocated memory.
- Floyd's procedure siftup actually moves the saved element *down*; the modern name is sift-down (F1).
- The name SWOPHEAP uses the British spelling "swop".
- Williams relies on ALGOL call-by-name: INHEAP increments its caller's counter, so SETHEAP's loop has no visible increment (W7). A sentinel cell A[n+1] saves a bounds test (W12).
- Williams' heap is a min-heap, so his procedures leave an array in descending order (W14).

### 6. Floyd's revision and the first correctness debate

Within six months, Floyd's TREESORT 3 kept Williams' array layout but replaced repeated insertion by sifting every internal node from the bottom up, and sorted entirely in place. Floyd calls it "shorter and probably faster, requiring fewer comparisons and only one division". This bottom-up build is the one textbooks still teach (CLRS, §6.3). In 1970 London proved TREESORT 3 correct. Redish (1971) objected that this proved the algorithm, not the code, because a test A ≥ B compiled as A − B ≥ 0 can fail through overflow. This is an early example of the gap between an algorithm and its implementation that this project also studies.
In December 1964, Robert W. Floyd published "Algorithm 245: Treesort", which refined Williams' heapsort. Most important is Floyd's bottom-up approach to the construction of the heap: rather than inserting elements individually, as in Williams's original method, Floyd's method starts with the elements already arranged in an array and progressively restores the heap property, working upwards from the internal nodes. This construction takes linear time, $`O(n)`$, rather than the $`(O(n\log n))`$ required by successive insertions. Floyd also presented an in-place sorting procedure, eliminating the need for additional storage proportional to the input size. The heapsort used today is still based on Floyd's improvements.

## Legacy

During the following decades, further work was published analysing different variations of the sift-down operation and seeking to reduce the number of comparisons and exchanges. Research by Robert Sedgewick and Russell Schaffer, published in 1993, provided a detailed analysis of heapsort's best-case and average-case behaviour, illustrating that its performance was more nuanced than its worst-case complexity alone suggested. Other variants, including bottom-up heapsort, explored ways of improving practical performance further.

Despite its theoretical advantages, heapsort did not become the universal sorting method. In practice, quicksort and, later, hybrid algorithms such as introsort often proved faster on typical hardware. This is partly attributable to heapsort's relatively poor cache locality: its traversal of the implicitly represented tree involves memory accesses that are less sequential than those of many competing algorithms. Furthermore, conventional heapsort is not stable, meaning that equal elements are not necessarily preserved in their original relative order.

Nevertheless, heapsort's legacy extends well beyond its use as a sorting algorithm. The binary heap became a fundamental data structure in its own right, providing an efficient implementation of priority queues. These are widely used in applications including graph algorithms, scheduling, simulation and operating systems.

Ultimately, heapsort represents an important milestone in the development of practical algorithm design. Its combination of rigorous worst-case guarantees, linear-time heap construction and constant auxiliary space demonstrated how mathematical analysis could produce algorithms with valuable practical properties. More than six decades after its introduction, heapsort remains a standard algorithm in textbooks and a lasting example of the relationship between data structures and algorithmic efficiency.


## Reconstruction

### Floyd (1964)
```
 procedure TREESORT3(M, n)            ▷ sorts the array M[1:n] in place
    value n; array M; integer n

    procedure exchange(x, y)         ▷ no value: parameters are passed by name
        real x, y
        begin real t;  t := x;  x := y;  y := t  end

    procedure siftup(i, n)           ▷ "M[i] is moved upward in the subtree of M[1:n] of " which it is the root "
        value i, n; integer i, n
        begin real copy; integer j
            copy := M[i]
    loop:   j := 2 × i
            if j ≤ n then
                begin
                    if j < n then begin if M[j+1] > M[j] then j := j + 1 end;
                    if M[j] > copy then begin M[i] := M[j]; i := j; go to loop end
                end;
            M[i] := copy
        end

    integer i
    for i := n ÷ 2 step −1 until 2 do siftup(i, n);
    for i := n step −1 until 2 do
        begin
            siftup(1, i);            ▷ paper: "M[j÷2] ≥ M[j] for 1 < j ≤ i"
            exchange(M[1], M[i])     ▷ paper: "M[i:n] is fully sorted"
        end

end TREESORT3
```

### Williams (1964)

```
 procedure SWOPHEAP(A, n, in, out)      ▷ adds in, extracts the least into out; heap keeps size n
    value in, n; integer n; real in, out; real array A      ▷ out is NOT value: called by name
    begin integer i, j; real temp, temp1
        if in ≤ A[1] then out := in else
        begin
            i := 1;
            A[n+1] := in;              ▷ paper: "only necessary in case j=n at some stage, or n=0"
            out := A[1];
    scan:   j := i + i;
            if j ≤ n then
            begin
                temp := A[j];
                temp1 := A[j+1];
                if temp1 < temp then begin temp := temp1; j := j + 1 end;
                if temp < in then begin A[i] := temp; i := j; go to scan end
            end;
            A[i] := in
        end
    end SWOPHEAP
 procedure INHEAP(A, n, in)             ▷ paper: "adds the element in to the heap and adjusts n accordingly"
    value in; integer n; real in; real array A              ▷ n is NOT value: the caller's variable changes
    ▷ paper: "The cycle labeled scan may be repeated log2 n times, but on average is repeated twice only"
    begin integer i, j
        i := n := n + 1;
 scan:   if i > 1 then
        begin
            j := i ÷ 2;
            if in < A[j] then begin A[i] := A[j]; i := j; go to scan end
        end;
        A[i] := in
    end INHEAP

 procedure OUTHEAP(A, n, out)           ▷ out := least element; heap shrinks to A[1:n−1]
    integer n; real out; real array A                       ▷ n and out by name
    begin
        SWOPHEAP(A, n − 1, A[n], out); ▷ the last element becomes in
        n := n − 1
    end OUTHEAP

 procedure SETHEAP(A, n)                ▷ arranges A[1:n] as a heap
    value n; integer n; real array A
    begin integer j
        j := 1;
 L:      INHEAP(A, j, A[j+1]);          ▷ INHEAP increments j (call by name): no visible j := j + 1
        if j < n then go to L

    end SETHEAP
```

### Our reconstruction

 ```
 Algorithm 1  HEAPSORT(A, n)                        ▷ shared by both variants
 1: BUILD-MAX-HEAP(A, n)                            ▷ Floyd; BUILD-MAX-HEAP-INSERT(A, n) for the Williams-style variant
 2: for end ← n−1 downto 1 do
 3:     swap A[0] ↔ A[end]                          ▷ move the current maximum to its final place
 4:     SIFT-DOWN(A, 0, end)                        ▷ heap is now A[0..end−1], size = end
 5: end for

 Algorithm 2  SIFT-DOWN(A, i, size)                 ▷ restore the heap below node i (a.k.a. MAX-HEAPIFY)
 1: while 2i+1 < size do
 2:     c ← 2i+1
 3:     if c+1 < size and A[c+1] > A[c] then
 4:         c ← c+1
 5:     end if
 6:     if A[i] ≥ A[c] then
 7:         return
 8:     end if
 9:     swap A[i] ↔ A[c];  i ← c
 10: end while

 Algorithm 3  BUILD-MAX-HEAP(A, n)                  ▷ Floyd's bottom-up build
 1: for i ← ⌊n/2⌋−1 downto 0 do
 2:     SIFT-DOWN(A, i, n)
 3: end for

 Algorithm 4  BUILD-MAX-HEAP-INSERT(A, n) and SIFT-UP(A, i)   ▷ Williams-style insertion build
 1: procedure BUILD-MAX-HEAP-INSERT(A, n)
 2:     for i ← 1 to n−1 do
 3:         SIFT-UP(A, i)
 4:     end for
 5: end procedure
 6: procedure SIFT-UP(A, i)
 7:     while i > 0 do
 8:         p ← ⌊(i−1)/2⌋
 9:         if A[p] < A[i] then
 10:            swap A[p] ↔ A[i];  i ← p
 11:        else
 12:            return
 13:        end if
 14:    end while
 15: end procedure
```

 ### Where each part comes from

| Our step | Floyd 1964 | Williams 1964 |
|---|---|---|
| SIFT-DOWN (Alg. 2) | `siftup(i, n)`, hole `copy`, larger child | the `scan` loop of SWOPHEAP, hole `in`, smaller child (min-heap) |
| SIFT-UP (Alg. 4, lines 6–15) | none | the `scan` loop of INHEAP, hole `in` |
| BUILD-MAX-HEAP (Alg. 3) | first `for` loop plus the first `siftup(1, n)` | none |
| BUILD-MAX-HEAP-INSERT (Alg. 4, lines 1–5) | none | SETHEAP (repeated INHEAP) |
| Sort loop (Alg. 1, lines 2–5) | second `for` loop, `siftup(1, i)` then `exchange` | OUTHEAP (repeated extraction of the least element) |

Both directions of sifting are therefore already in Williams' paper: top-down in SWOPHEAP and bottom-up in INHEAP. In Williams' own words, SWOPHEAP is "essentially the same as the tournament sort described by K. E. Iverson", "a top to bottom method", while INHEAP "resembles TREESORT in being a bottom to top method", so that HEAPSORT "can thus be considered as a marriage of these two methods". Floyd's contribution is to build the heap with the top-down sift alone, applying it to every internal node from the last one back to the root, and to do the whole sort in place.

## Ambiguities and differences

Each point is labelled with its type:
- A = ambiguity or open point in the paper
- D = difference introduced by us
- M = something the paper does not contain that we added


### Floyd (Algorithm 245, p. 701)


F1. Name and direction of siftup (D)

Paper: comment "M[i] is moved upward in the subtree of M[1:n] of which it is the root". The saved element actually travels away from the root, while the larger children move up into the vacated place.
Why it matters: modern texts call this operation sift-down / max-heapify, so "up" is reversed.
Our treatment: kept in the transcription above. The C++ function is called sift_down, with a comment explaining the name.

F2. Test of the children (A)

Paper: nested ifs: if j < n then begin if M[j+1] > M[j] then j := j+1 end.
Why it matters: the Revised Report on ALGOL 60 (Naur et al. 1963) does not define short-circuit evaluation of ∧, so a single combined condition could read M[n+1]. The nested form guarantees that M[n+1] is never read.
Our treatment: the transcription above keeps the nested form. In C++, && is guaranteed to short-circuit; the code still nests the test, so that a comparison is counted only when it is performed.

F3. exchange (A)

Paper: a procedure with no value part, so the actual array cells are swapped (call by name).
Why it matters: it is a procedure, not a primitive.
Our treatment: defined in transcription above. C++ uses std::swap; each call counts as one element_swap.

F4. Parameter passing (A)

Paper: value n for TREESORT3; value i, n for siftup.
Why it matters: i := j inside siftup changes only a local copy, so the caller's loop variable is unaffected. siftup's n hides the outer n, which lets the second loop call siftup(1, i) with a smaller size.
Our treatment: C++ passes the index and the size by value.

F5. Loop bounds (D)

Paper: the first loop is n÷2 step −1 until 2, so it stops before the root; the second loop is n step −1 until 2. The root is sifted for the first time by siftup(1, i) at i = n, the first call of the second loop, just before the first exchange.
Why it matters: a modern build-heap repairs the root inside the build, so reading the paper as "build, then sort" misses this interleaving.
Our treatment: Algorithm 1 repairs the root inside BUILD-MAX-HEAP. Both perform the same comparisons in the same order and give the same output: the root sift appears in a different place in the code but runs at the same moment, just before the first exchange.

F6. Hole-based movement versus swaps (D)

Paper: copy saves M[i]; larger children move up one at a time; copy is written once at the end.
Why it matters: "hole" is the modern name for this technique. A swap per level writes more often, but it makes exactly the same comparisons, because after each swap the sifted element sits at the current node, so our test A[i] >= A[c] is the negation of the paper's M[j] > copy.
Our treatment: the C++ uses one swap per level (see Implementation). A literal run of the transcription above and our version compare the same values in the same order and give the same output (checked on 20,000 random inputs with repeated keys).

F7. Strict comparisons (A)

Our treatment: the C++ uses the same rule, > for the child and a stop when A[i] >= A[c]. Since our sift-down compares the same values in the same order as the paper's siftup (see F6), the behaviour on ties is identical.

F8. go to loop (D)

Paper: the inner loop is a label and a jump.
Why it matters: a while loop is easier to read but is not the original form.
Our treatment: The transcription keeps go to; the while loop is ours.

F9. Element type (D)

Paper: copy, t and the parameters of exchange are real.
Why it matters: SortBuffer holds int. The algorithm only compares, so the analysis is unchanged.
Our treatment: imposed by the project interface.

F10. Indexing (D)

Paper: M[1:n]; children 2×i and 2×i+1; "M[j÷2] the father of M[j] for 1 < j ≤ n".
Why it matters: SortBuffer is  0-indexed, with children $`2i+1`$ and $`2i+2`$ and parent $`\lfloor (i-1)/2 \rfloor`$.
Our treatment: We map $`i_0 = i_1 - 1`$. The build loop runs from $`\lfloor n/2 \rfloor - 1`$ down to $`0`$.

F11. Small n (A)

Paper: no special case; for n = 0 and n = 1 both for loops are empty.
Why it matters: n = 0 and n = 1 must not touch memory.
Our treatment: C++ returns immediately when n < 2.


F12. Relation to earlier work (A)

Paper: TREESORT 3 is "a major revision of TREESORT" (Alg. 113, 1962),suggested by HEAPSORT (Williams, Alg. 232),"from which it differs in being an in-place sort"; it is "shorter and probably faster, requiring fewer comparisons and only one division".
Why it matters: the paper names its sources but does not say which individual ideas come from Williams and which are new.
Our treatment: we keep to what the two papers actually state. We do not attribute in-place sorting to Williams (see W15).


F13. "Only one division" (D)

Paper: the only division in the code is n ÷ 2; j := 2 × i is a multiplication.
Why it matters: Williams' INHEAP divides (i ÷ 2) at every level.
Our treatment: our sift_down uses no division (2i+1); our sift_up computes (i−1)/2 at every level.

F14. Stated worst case (A)

Paper: for n = 2^p − 1, "no more than 2 × (2^p − 2) × (p − 1)", "approximately 2 × n × (log₂ n − 1)" comparisons, "and half as many exchanges". No proof is given.
Why it matters: this is the claim our analysis can test.
 Our treatment. Our two proved bounds, at most $`2(n-\nu(n))`$ comparisons for the build and at most $`2F(n-1)`$ for the sort-down (see the theoretical analysis), add up to exactly the paper's number, since for $`n = 2^p - 1`$ we have $`2(n-\nu(n)) + 2F(n-1) = 2(2^p-2)(p-1)`$ (checked algebraically and for $`p \le 10`$). "Exchanges" cannot mean calls of exchange, because there are always exactly $`n - 1`$ of them. "Half as many" fits only the moves `M[i] := M[j]` inside siftup, whose worst case is exactly $`(2^p-2)(p-1)`$, reached for $`n = 3`$ and $`n = 7`$ (exhaustive search). The comparison bound is not tight, since the exhaustive worst case is 3 for $`n = 3`$ (bound 4) and 22 for $`n = 7`$ (bound 24).

F15. Invariants in comments (A)

Paper: after siftup(1, i): "M[j÷2] ≥ M[j] for 1 < j ≤ i". After the exchange: "M[i:n] is fully sorted".
Why it matters: these are the heap invariant and the sorted-suffix invariant of our HEAPSORT proof . The paper states them without proof. A formal proof of TREESORT 3 was published later by R. L. London (Comm. ACM 13(6):371–373, 1970).
Our treatment: cited in the Correctness section.

F16. Cost counters (M)

Paper: no counters; only the bound in F14.
Why it matters: needed for the experiments.
Our treatment: one comparison per key comparison, one element_swap per swap.


### Williams (Algorithm 232, pp. 347–348)

W1. Heap orientation (D)

Paper: "A[1] is always the least element of the heap"; INHEAP moves a parent down only if in < A[j], so the heap is a min-heap.
Why it matters: Floyd and our code use a max-heap; every comparison is mirrored.
Our treatment: C++ builds a max-heap (A[0] greatest), so that root-to-end swaps give ascending output, as the common interface and the std::sort oracle expect. With mirrored comparisons, a literal run of SETHEAP builds the same heap with the same number of comparisons as our build_williams (checked on 4,000 inputs).

W2. Name and direction of INHEAP (D)

Paper: the new element starts at the bottom (i := n + 1) and moves towards A[1] while parents move down into the vacated place.
Why it matters: unlike Floyd's siftup (F1), Williams' direction agrees with the modern name sift-up.
Our treatment: the C++ function is sift_up.

W3. How in is passed (A)

Paper: INHEAP declares value in. SETHEAP calls INHEAP(A, j, A[j+1]), and the first move A[i] := A[j] (with i = j+1) overwrites the cell A[j+1].
Why it matters: because of value in, in is evaluated once at the call, so overwriting A[j+1] does not affect it. Under call by name the insertion would be wrong.
Our treatment: resolved by the paper's value declaration. C++ has no separate in: sift_up swaps the element stored at A[i].

W4. The variable in and the hole i (D)

Paper: in is held aside, parents move down one at a time (A[i] := A[j]), and in is written once at the end.
Why it matters: this is the same "hole" technique as Floyd's copy (F6).
Our treatment: C++ uses one swap per level.


W5. Parent index (D)

Paper: j := i ÷ 2 at every level of every insertion.
Why it matters: this is the division Floyd avoids (only one division, F13).
Our treatment: C++ uses (i − 1) / 2.

W6. Meaning of n in INHEAP (A)

Paper: INHEAP "is given … elements A[1] to A[n] forming a heap and n ≥ 0", "adds the element in to the heap and adjusts n accordingly".
Why it matters: n is the size before insertion; the new element goes to position n + 1, which must already exist.
Our treatment: in build_williams, i (0-based) is the slot being inserted and the heap is A[0..i−1].

W7. SETHEAP loop (D)

Paper: `j := 1; L: INHEAP(A, j, A[j+1]); if j < n then go to L`, a loop with the test after the body. INHEAP increments j through call by name.
Why it matters: the loop has no visible counter, and its body always runs at least once.
Our treatment: The C++ uses a `for` loop with the test first, for $`i = 1, \dots, n-1`$, calling `sift_up(A, i)`.

W8. Strict comparison (A)

Paper: if in < A[j].
Why it matters: on equal keys the new element stops below its equal parent. The paper does not discuss duplicates.
Our treatment: the same rule in C++: stop when A[parent] >= A[i].

W9. go to scan (D)

Paper: both loops are a label and a jump.
Why it matters: a while loop is easier to read but is not the original form.
Our treatment: The transcription above keeps go to; the while loops are ours.

W10. Element type (D)

Paper: real in; real array A (INHEAP heading).
Why it matters: SortBuffer holds int. The algorithm only compares, so the analysis is unchanged.
Our treatment: imposed by the project interface.

W11. Small input sizes (A)

Paper: `SETHEAP` tests its loop condition after executing the body. Consequently, it calls `INHEAP(A, 1, A[2])` even when `n = 0` or `n = 1`. Since `in` is a value parameter, `A[2]` is evaluated at the procedure call, and `INHEAP` subsequently writes to the insertion position.
Why it matters: The literal procedure accesses storage outside the intended input range `A[1:n]` for these input sizes. It therefore requires additional storage or explicit boundary handling.
Our treatment: The C++ implementation returns immediately when `n < 2`. The boundary cases `n = 0`, `n = 1`, and `n = 2` are tested.

W12. Sentinel cell A[n+1] in SWOPHEAP (A)

Paper: `SWOPHEAP` assigns `A[n+1] := in` before entering the scan loop. The paper explains that the sentinel value is only necessary when `j = n` can occur during the scan, or when `n = 0`. The subsequent assignment `temp1 := A[j+1]` can otherwise access the sentinel position.
Why it matters: The published implementation performs the sentinel write unconditionally in the relevant branch, even when the value is not needed. A literal implementation must therefore provide the required storage.
Our treatment: The C++ implementation does not use a sentinel cell. It explicitly checks whether the right child exists (`c + 1 < size`) before accessing it.

W13. Sorting phase (M)

Paper: Algorithm 232 consists of priority-queue procedures (SWOPHEAP, INHEAP, OUTHEAP and SETHEAP) that work one element at a time.
Why it matters:A direct comparison of complete sorting runs includes both construction and extraction costs. Although the two variants use the same extraction implementation, their different initial heap arrangements can affect subsequent extraction costs.
Our treatment: Both variants use the same modern in-place extraction phase. We measure heap construction separately when comparing construction costs and report complete sorting costs separately. This isolates the construction experiment without attributing extraction differences to the build procedure.

W14. Output order (A)

Paper: elements leave a min-heap least-first. Storing each extracted element at the end of the array yields descending order.
Why it matters: the project interface and `std::sort` oracle expect ascending order.
Our treatment: we use a max-heap so root-to-end swaps produce ascending order.

W15. In-place sorting (A)

Paper:Floyd explicitly describes `TREESORT 3` as differing from Williams' `HEAPSORT` by being an in-place sort. Williams presents priority-queue procedures with a separate output parameter. His generic `SWOPHEAP` procedure uses a sentinel position `A[n+1]`, although `OUTHEAP` can reuse the existing final array position when calling it.
Why it matters: The distinction concerns the organization of the sorting procedure and its storage requirements, not simply whether Williams' implementation allocates an additional array.
Our treatment: Both modern C++ implementations operate directly on `SortBuffer`, without auxiliary heap allocations (`alloc_count = 0`, `peak_aux_bytes = 0`, `buffer_moves = 0`). We distinguish this implementation property from the original algorithms' interfaces.

W16. Cost of the build (A)

Paper: INHEAP: "The cycle labeled scan may be repeated log2 n times, but on average is repeated twice only". No proof.
Why it matters: the worst case gives an insertion build of Θ(n log n), against Θ(n) for Floyd; this is the main difference our experiments measure.
Our treatment:
- Worst case: insertion at (1-based) position `i` costs at most `⌊log₂ i⌋` comparisons, so the build costs at most $`F(n) = \sum_{k=1}^{n} \lfloor \lg k \rfloor = (n+1)\lfloor \lg n \rfloor - 2^{\lfloor \lg n \rfloor + 1} + 2`$, reached exactly by ascending input (e.g. 7,987 comparisons and 7,987 swaps for `n = 1000`, also from our counters). This agrees with Williams' "log2 n times".
- Average: a literal run of SETHEAP on random permutations gives about 2.28 comparisons per insertion (n = 10^5), close to Williams' "twice". A proof that the average is bounded by a constant came later (Bollobás and Simon 1985; Hayward and McDiarmid 1991).

W17. Invariant (A)

Paper: INHEAP "is given … elements A[1] to A[n] forming a heap"; "In all cases the array A contains elements arranged as a heap on exit".
Why it matters: these are the pre- and postcondition of our SIFT-UP proof (in max-heap form). The paper gives no proof.
Our treatment: cited in the Correctness section.

W18. Cost counters (M)

Paper: no counters.
Why it matters: needed for the experiments.
Our treatment: one comparison per key comparison, one element_swap per swap, as for Floyd.


## Implementation

### Decisions introduced by C/C++

0-based indexing. Children 2i+1, 2i+2, parent (i−1)/2. Every bound is shifted by one with respect to the papers.
Max-heap. Williams' heap is a min-heap; ours is a max-heap, like Floyd's.

Unsigned loop bounds. std::size_t cannot go below 0.
The 0-based version of Floyd's build loop, for (std::size_t i = n/2 - 1; i >= 0; --i), would never end, because i >= 0 is always true for an unsigned type. It would also start at a huge value for n < 2, where n/2 - 1 wraps around. Our loop therefore runs i = n/2 … 1 and calls sift_down(A, i − 1, …).

In the sort loop for (end = n − 1; end >= 1; --end), n − 1 would wrap around for n = 0. The early return for n < 2 prevents this.

Swap instead of a hole. One std::swap per level replaces the papers' copy / in variable. Comparisons are identical. Element assignments rise from about 1 to 3 per level .
No spare cell. Unlike Williams' SWOPHEAP, which writes a spare cell A[n+1], we never read or write outside the heap: the right child is read only if c + 1 < size.

Structured control flow. while loops with an early return replace go to loop / go to scan.

Comparison counting. The child test is nested (if (c + 1 < size) { ++m.comparisons; if (A[c + 1] > A[c]) … }), so a comparison is counted only when it is actually performed.
Direct comparisons. Keys are compared with >, >= and < only, never by subtraction. In 1971 Redish pointed out that a test A ≥ B implemented as A − B ≥ 0 can fail through overflow (comment on London's 1970 proof of TREESORT 3); with direct int comparisons this cannot happen.

noexcept. sift_down, sift_up, build_floyd, build_williams and is_max_heap are noexcept. sort and sort_williams are not marked, but they cannot throw either, because they allocate nothing. Only the SortBuffer constructor and copy operations can throw (std::bad_alloc).

### Memory layout

The heap is implicit: the tree lives in the array, with no node structures or pointers, so the extra space is O(1). Near the root, parent and children are close together: a 64-byte cache line holds 16 ints, so the top four levels (nodes 0–14) fit in one or two lines. At deeper levels each step roughly doubles the index, so for large n a sift-down touches memory far apart. This is the usual explanation of why heapsort runs slower in practice than its comparison count suggests.


### Portability

Standard C++20 only, no platform-specific code.
Built with GCC 14.3.0 (MinGW-W64, Windows), GCC 16.2.1 (Fedora 45), and GCC 13.3.0 (Ubuntu 24.04 under WSL2)  using -std=c++20 -O2 -Wall -Wextra -Werror, with zero warnings. Memory safety is checked with AddressSanitizer on Linux (see Testing), since -fsanitize=address is not supported by MinGW on Windows.
Overflow: $2i+2$ could overflow only for sizes near SIZE_MAX / 2, which no real buffer reaches.
Key range: The range of int depends on the platform, but the algorithm only compares keys, so any int value is safe.

### Current hardware

What the papers count. Both papers count only comparisons and exchanges. They say nothing about memory hierarchy or instruction pipelines.
Constant factors already mattered in 1965. The first certification of TREESORT 3 (P. S. Abrams, 1965, on a Burroughs B5500) reports that sorts ran "significantly faster" when the body of exchange was inserted in place instead of called as a procedure. At -O2, GCC normally inlines such small functions, but the generated code depends on the compiler and target; we did not inspect it.
Branch prediction. Both the child-selection branch and the stop test depend on the data. On random input they are hard to predict; on sorted or all-equal input they are easy. The same number of comparisons can therefore take different times on different inputs (measured in the experimental evaluation).
Swap vs hole on modern CPUs. A swap costs three element moves per level where the hole costs one, but at -O2 the compiler may keep the moving value in a register, in which case the difference in actual memory writes is closer to 2-to-1. We do not measure this directly, since that would need a separate hole-based variant.

##  Model, notation, and heap-shape facts

### Cost model and assumptions


Input: an array $`A[0..n-1]`$ of ints, with $`n \ge 0`$.

Comparison model: the algorithm accesses keys only through comparisons ($`<`$, $`>`$, $`\ge`$) and moves them only through swaps. Each comparison and each swap costs $`O(1)`$. This holds for int keys; for keys with expensive comparisons, such as strings, the comparison count is what matters. Floyd's original procedure moves elements through a hole instead of swaps, so this swap model describes our implementation.

Word-RAM: index arithmetic ($`2i+1`$, $`(i-1)/2`$) and array access cost $`O(1)`$. This assumption ignores the memory hierarchy, which the practical analysis discusses.

We count two quantities separately for each phase, $`C(n)`$ key comparisons and $`S(n)`$ swaps (one swap = 3 element moves). Running time is $`\Theta(C(n) + S(n) + n)`$, because every loop iteration does at least one comparison or one swap, plus $`O(n)`$ loop overhead.

$`\lg = \log_2`$, and $`\nu(n)`$ is the number of 1-bits in the binary representation of $`n`$, with $`\nu(0) = 0`$.

$`F(m) = \sum_{k=1}^{m} \lfloor \lg k \rfloor`$, with $`F(0) = 0`$. This sum appears everywhere below.


### Heap shape (0-indexed)

$`\mathrm{left}(i) = 2i+1`$, $`\mathrm{right}(i) = 2i+2`$, $`\mathrm{parent}(i) = \lfloor (i-1)/2 \rfloor`$.

Max-heap property (size $`s`$): for every $`1 \le k < s`$, $`A[\mathrm{parent}(k)] \ge A[k]`$.

Lemma 1 (depth). Node $`i`$ is at depth $`d(i) = \lfloor \lg(i+1) \rfloor`$.

**Proof.** Put $`j = i+1`$ (1-based numbering), so the children of $`j`$ are $`2j`$ and $`2j+1`$. Level 0 is $`\{1\}`$. If level $`d-1`$ is $`[2^{d-1}, 2^d - 1]`$, its children are $`[2^d, 2^{d+1} - 1]`$, so by induction level $`d`$ is exactly that interval and contains $`2^d`$ nodes. Hence

```math
2^d \le j < 2^{d+1} \implies d \le \lg j < d+1,
```

so $`d = \lfloor \lg j \rfloor = \lfloor \lg(i+1) \rfloor`$. $`\square`$

Lemma 2 (height). In a heap of size $`s`$, node $`i < s`$ has height $`h_s(i) = \lfloor \lg(s/(i+1)) \rfloor`$ (the length of the longest downward path).

**Proof.** With $`j = i+1`$, the 1-based left child of $`j`$ is $`2j`$. By induction, the leftmost descendant $`k`$ levels below $`i`$ has 1-based index $`2^k j`$, i.e. 0-based index $`2^k(i+1) - 1`$. It is the smallest index among the descendants at that level, so a level-$`k`$ descendant exists if and only if

```math
2^k(i+1) - 1 \le s - 1 \iff 2^k \le \frac{s}{i+1}.
```

The largest such $`k`$ is $`\lfloor \lg(s/(i+1)) \rfloor`$. In particular the tree height is $`\lfloor \lg s \rfloor`$, and $`i`$ is a leaf if and only if $`i \ge \lfloor s/2 \rfloor`$. $`\square`$

Lemma 3 (counting nodes by height).For every integer $`h \ge 0`$, the number of nodes of height at least $`h`$ is exactly $`\lfloor s/2^h \rfloor`$.

**Proof.** By Lemma 2, $`h_s(i) \ge h \iff 2^h(i+1) \le s \iff i+1 \le \lfloor s/2^h \rfloor`$, where the last step holds because $`i+1`$ is an integer. So the nodes of height at least $`h`$ are exactly $`i = 0, \dots, \lfloor s/2^h \rfloor - 1`$. $`\square`$


Lemma 4 (sum of heights).For every $`s \ge 0`$,

```math
\sum_{i=0}^{s-1} h_s(i) = s - \nu(s).
```

Proof.Count each node once for every $`h`$ with $`1 \le h \le h_s(i)`$. By Lemma 3,

```math
\sum_{i=0}^{s-1} h_s(i) = \sum_{h \ge 1} \#\{\, i : h_s(i) \ge h \,\} = \sum_{h \ge 1} \left\lfloor \frac{s}{2^h} \right\rfloor = s - \nu(s).
```

The last step is Legendre's formula for the exponent of 2 in $`s!`$. $`\square`$

Lemma 5 (closed form of $`F`$).For $`m \ge 1`$ with $`L = \lfloor \lg m \rfloor`$,

```math
F(m) = \sum_{k=1}^{m} \lfloor \lg k \rfloor = (m+1)L - 2^{L+1} + 2,
```

and $`m \lg m - 3m < F(m) \le m \lg m`$, so $`F(m) = \Theta(m \log m)`$.

**Proof.** $`\lfloor \lg k \rfloor = j`$ for the $`2^j`$ values $`k \in [2^j, 2^{j+1} - 1]`$, and the last group $`k \in [2^L, m]`$ has $`m - 2^L + 1`$ values. Using $`\sum_{j=0}^{L-1} j\,2^j = (L-2)\,2^L + 2`$,

```math
F(m) = \sum_{j=0}^{L-1} j\,2^j + L\,(m - 2^L + 1) = (m+1)L - 2^{L+1} + 2.
```

For the upper bound, $`\lfloor \lg k \rfloor \le \lg k`$, so $`F(m) \le \lg(m!) \le m \lg m`$. For the lower bound, $`L > \lg m - 1`$ and $`2^{L+1} \le 2m`$ give $`F(m) > (m+1)(\lg m - 1) - 2m + 2 \ge m \lg m - 3m`$. $`\square`$

Lemma 6 (root is the maximum). In a max-heap, $`A[0] \ge A[k]`$ for all $`k`$.

**Proof.** Follow the path from $`k`$ up to the root. Each step goes to a parent, which is $`\ge`$ its child, so by transitivity $`A[0] \ge A[k]`$. $`\square`$


## Correctness

Every algorithm changes A only by swapping two cells, so the output is always a permutation of the input. Below we prove the order properties. Each proof follows the CLRS pattern of invariant, initialisation, maintenance and termination.

### SIFT-DOWN(A, i₀, size)

Pre: in the subtree of $`i_0`$ (restricted to indices $`< \mathit{size}`$), the heap property holds for every parent–child pair, except possibly the pairs $`(i_0, \text{child of } i_0)`$. In other words, both children of $`i_0`$ are roots of max-heaps.

Post: the subtree of $`i_0`$ is a max-heap, and no cell outside that subtree has changed.

Invariant (at the while test, with current index $`i`$):

(1) every parent–child pair inside the subtree of $`i_0`$ satisfies the heap property, except possibly the pairs $`(i, \text{child of } i)`$;

(2) if $`i \ne i_0`$, then $`A[\mathrm{parent}(i)] \ge A[x]`$ for every child $`x`$ of $`i`$ (the "grandparent" condition).

Initialisation: $`i = i_0`$. Part (1) is exactly the precondition, and (2) is vacuous.

Maintenance: suppose the loop does not return. Then $`c`$ is the larger child of $`i`$ (lines 3–5 pick the right child only if it is strictly larger), and $`A[c] > A[i]`$. After the swap, the new $`A[i]`$ is the old $`A[c]`$, which is $`\ge`$ the old value of the sibling of $`c`$ and $`>`$ the old $`A[i]`$ (now at $`c`$), so both pairs $`(i, \text{child of } i)`$ hold. The pair $`(\mathrm{parent}(i), i)`$ holds by (2), because the new $`A[i]`$ is the old $`A[c]`$ and $`c`$ was a child of $`i`$; if $`i = i_0`$ there is no such pair inside the subtree. The children of $`c`$ were $`\le`$ the old $`A[c]`$ by (1), and the old $`A[c]`$ now sits at $`\mathrm{parent}(c) = i`$, so (2) holds for the new index $`i \leftarrow c`$. All other pairs are unchanged, so only the pairs $`(c, \text{child of } c)`$ may be violated, which is (1).

Termination: $`i`$ strictly increases ($`c \ge 2i+1 > i`$) and stays below $`\mathit{size}`$, so the loop ends after finitely many steps. It ends either because $`i`$ has no child, so no exceptional pairs remain, or because $`A[i] \ge A[c] \ge A[\text{other child}]`$, so the exceptional pairs hold. In both cases (1) has no exceptions left, so the subtree of $`i_0`$ is a max-heap. Every swap is between $`i`$ and a child of $`i`$, so no cell outside the subtree changes. $`\square`$


### SIFT-UP(A, i₀)

Pre: $`A[0..i_0-1]`$ is a max-heap.

Post: $`A[0..i_0]`$ is a max-heap.

Invariant (at the while test, with current index $`j`$, called $`i`$ in Algorithm 4):

(1) every parent–child pair within $`A[0..i_0]`$ satisfies the heap property, except possibly $`(\mathrm{parent}(j), j)`$;

(2) if $`j`$ has a parent, then $`A[\mathrm{parent}(j)] \ge A[x]`$ for every child $`x`$ of $`j`$ inside $`A[0..i_0]`$.

Initialisation: $`j = i_0`$.The pairs inside $`A[0..i_0-1]`$ hold by the precondition, and the only new pair is $`(\mathrm{parent}(i_0), i_0)`$. Node $`i_0`$ has no children inside $`A[0..i_0]`$, since they would be larger than $`i_0`$, so (2) is vacuous.

Maintenance: suppose $`A[p] < A[j]`$ with $`p = \mathrm{parent}(j)`$, so the two are swapped. The new $`A[j]`$ is the old $`A[p]`$, which is $`\ge`$ the children of $`j`$ by (2). The new $`A[p]`$ is the old $`A[j]`$, which is $`>`$ the old $`A[p]`$, and that in turn is $`\ge`$ the sibling of $`j`$. So every pair below $`p`$ now holds. For the new index $`j \leftarrow p`$, the children of $`p`$ are now the old $`A[p]`$ and the sibling, and both are $`\le`$ the old $`A[p] \le A[\mathrm{parent}(p)]`$, because that pair held before. So (2) holds, and only $`(\mathrm{parent}(p), p)`$ can be violated, which is (1).

Termination: $`j`$ strictly decreases, so the loop ends. It ends either at $`j = 0`$, where there is no parent and so no exception, or because $`A[p] \ge A[j]`$, so the exceptional pair holds. In both cases $`A[0..i_0]`$ is a max-heap. For $`i_0 = 0`$ the loop is empty and the postcondition holds trivially. $`\square`$

### BUILD-MAX-HEAP (Floyd)

Invariant: at the start of the iteration for $`i`$, every node $`k`$ with $`i < k < n`$ is the root of a max-heap.

Initialisation: $`i = \lfloor n/2 \rfloor - 1`$, and the nodes $`\lfloor n/2 \rfloor, \dots, n-1`$ are leaves (Lemma 2), so they are trivially heaps.

Maintenance: each existing child of $`i`$, namely $`2i+1`$ and also $`2i+2`$ if $`2i+2 < n`$, has an index larger than $`i`$, so by the invariant it is a heap root. This is exactly the precondition of SIFT-DOWN, so after the call the subtree of $`i`$ is a heap. SIFT-DOWN changes only the subtree of $`i`$. A node $`k > i`$ outside that subtree is untouched, and a node $`k > i`$ inside it roots a subtree of a heap, so it is still a heap.

Termination: the loop ends with $`i = -1`$, so node 0 is a heap root, i.e. $`A[0..n-1]`$ is a max-heap. For $`n = 0`$ and $`n = 1`$ the loop is empty and the array is trivially a max-heap. Since swaps only rearrange elements, the result is a max-heap that is a permutation of the input. $`\square`$

### BUILD-MAX-HEAP-INSERT (Williams)

Invariant: before the iteration for $`i`$, $`A[0..i-1]`$ is a max-heap.

Initialisation: $`i = 1`$, and $`A[0..0]`$ is trivially a heap.

Maintenance: the precondition of SIFT-UP(A, i) holds, so afterwards $`A[0..i]`$ is a heap.

Termination: the loop ends with $`i = n`$, so $`A[0..n-1]`$ is a max-heap. For $`n \le 1`$ the loop is empty. $`\square`$

### HEAPSORT

Invariant (at the start of the iteration for $`\mathit{end}`$):

(1) $`A[0..\mathit{end}]`$ is a max-heap;

(2) $`A[\mathit{end}+1..n-1]`$ holds the $`n-1-\mathit{end}`$ largest elements of the input, in sorted order;

(3) every element of $`A[0..\mathit{end}]`$ is $`\le`$ every element of $`A[\mathit{end}+1..n-1]`$.

Initialisation: $`\mathit{end} = n-1`$. Part (1) holds because both builds produce a max-heap (proved above), and (2) and (3) are vacuous.

Maintenance: by Lemma 6, $`A[0]`$ is the maximum of $`A[0..\mathit{end}]`$, and by (3) it is $`\le`$ everything already placed. Swapping it to position $`\mathit{end}`$ therefore extends (2) and (3) by one position. After the swap, every pair inside $`A[0..\mathit{end}-1]`$ that does not involve the root is unchanged, so the children of 0 are still heap roots. SIFT-DOWN(A, 0, end) then restores (1) for the smaller heap $`A[0..\mathit{end}-1]`$.

Termination: the loop ends with $`\mathit{end} = 0`$. Then $`A[1..n-1]`$ is sorted and every element of it is $`\ge A[0]`$, so the whole array is sorted. $`\square`$


### Edge cases (n = 0, 1, 2)

For $`n = 0`$ and $`n = 1`$ both loops are empty, and an array with 0 or 1 elements is already sorted. For $`n = 2`$ the build makes one comparison and the sort loop does one swap. In the C++ code the guard `if (n < 2) return;` is needed because the sort loop starts at `end = n - 1`, which would wrap around to a huge value for $`n = 0`$ with the unsigned `std::size_t`. The build loop needs no guard, since it counts $`i`$ from $`\lfloor n/2 \rfloor`$ down to 1 and calls `sift_down` on $`i - 1`$.

## Testing

### Test cases

The test suite covers both heap construction and complete sorting for Floyd's and Williams' implementations. It uses several input distributions and array sizes to exercise normal operation, boundary conditions, and cases that are particularly relevant to heap behaviour.

The tested input families are:

- **Random inputs:** arrays generated using `std::rand()`, with two fixed seeds (12345 and 67890) to make the tests reproducible.
- **Uniform inputs:** arrays in which every element has the same value. These test the behaviour when all keys are equal.
- **Ascending inputs:** non-decreasing arrays, used to examine the behaviour of the insertion-based build.
- **Descending inputs:** non-increasing arrays, which already satisfy the max-heap property.
- **Inputs with duplicates:** arrays whose values are drawn from a small range, increasing the frequency of equal keys.
- **Extreme values:** arrays containing `INT_MIN`, `INT_MAX`, and intermediate integer values, testing comparisons across the available integer range.

The tested sizes are $`n = 0, 1, 2, 3, 7, 8, 9, 15, 16, 17, 100, 1000, 10000`$. In particular, sizes immediately below, at, and above powers of two are included because they produce different heap shapes and exercise changes in tree height.

Additional exhaustive tests enumerate every permutation of the integers $`0,\ldots,n-1`$, for each $`1 \leq n \leq 8`$. Both implementations are tested against every permutation, providing coverage of all possible relative key orderings for these small input sizes.

### Oracles

Several independent checks are used to establish the correctness of the implementations:

**Reference implementation:** The primary sorting oracle is `std::sort` from the C++ standard library. Before sorting, a copy of the input is created. The reference implementation sorts this copy, and its result is compared element by element with the output of the heapsort implementation. Since the reference receives the same original values, this comparison checks both ascending order and preservation of the input elements, including duplicate multiplicities.

**Heap-property verification:** After each heap construction procedure, `is_max_heap` checks whether every parent is greater than or equal to its children. This verifies that both construction algorithms produce a valid max-heap before the sorting phase.

**Exhaustive permutations verification:** For arrays of up to eight distinct elements, the expected result is known exactly: the sorted sequence must be $`(0,1,\ldots,n-1)`$. Every permutation is checked against this result, independently of the `std::sort` oracle.

**Theoretical cost bounds:** The analytical results in the report also provide additional checks for the operation counters. In particular:

- For Williams' insertion-based build on ascending input, the number of comparisons and swaps is exactly $`(F(n))`$.
- For either build algorithm on descending or all-equal input, heap construction requires $`n-1`$ comparisons and zero swaps.
- For all-equal input, the complete sorting algorithm requires exactly $`3n-6`$ comparisons, for $`n \geq 3`$.
- For any input, Floyd's build requires at most $`2(n-\nu(n))`$ comparisons, while the sorting phase requires at most $`2F(n-1)`$ comparisons.

These theoretical values provide checks on the measured operation counts and allow the experimental results to be compared with the established worst-case and best-case bounds.


### Automated tests

On Linux / WSL the tests are compiled with AddressSanitizer and UndefinedBehaviorSanitizer:
```
g++ -std=c++20 -Wall -Wextra -Werror -g -O2 -fsanitize=address,undefined srcheapsort.cpp srcSortBuffer.cpp testing.cpp -o test_heapsort
./test_heapsort
```

`-fsanitize=address` stops the program with an error report on any out-of-bounds access, use-after-free or double free, and on Linux also reports memory leaks at exit; `-fsanitize=undefined` reports undefined behaviour such as signed overflow; `-g` makes the reports point to source lines. A clean run therefore prints only the test results, ending with `Passed checks: 160` and `Failed checks: 0`, with no sanitizer report.

**Windows (MinGW, PowerShell)**: MinGW does not support `-fsanitize`, so the tests are built without it:
```
g++ -std=c++20 -Wall -Wextra -Werror -g -O2 srcheapsort.cpp srcSortBuffer.cpp testing.cpp -o test_heapsort.exe
.\test_heapsort.exe
```

The benchmark is compiled and run with:
```
g++ -std=c++20 -Wall -Wextra -Werror -O2 srcheapsort.cpp srcSortBuffer.cpp benchmark.cpp -o bench_heapsort
./bench_heapsort
```

### Results

The automated tests executed with `./test_heapsort` verify 160 cases, all of which pass. The output of the program is structured, for every of them, so to print the variant of the sort being used, the case being tested, whether it is testing the max heap construction or the sorting, and whether the test has been passed or failed.

Grouped by type of input, the results are as follows:

| Test group |	Coverage |	Outcome |
| --- | --- | --- |
|Random arrays|sizes={0, 1, 2, 3, 7, 8, 9, 15, 16, 17, 100, 1000, 10000}|PASS|
|Structured arrays|Uniform, ordered, descending, duplicates, extremes|PASS|
|Exhaustive permutations|size=1 through 8|PASS|

### Limitations

The correctness tests operate exclusively on arrays of C++ `int` values. Consequently, they do not establish correctness or performance for other data types, such as floating-point values or objects with custom comparison operators.

The largest array size in the dedicated test harness is 10,000 elements. Although this provides coverage of several heap sizes and tree shapes, it does not establish correctness through exhaustive testing or stress testing at substantially larger sizes. The exhaustive permutation tests are necessarily restricted to $`n \leq 8`$, since the number of permutations grows factorially.

The random tests use two fixed seeds and therefore cover only a limited selection of randomly generated inputs. They improve reproducibility but cannot represent every possible random distribution or input ordering.

Furthermore, the test suite checks the resulting heap property and sorted output, but does not independently verify every intermediate state of the algorithms. In particular, the heap-property checks do not prove that the original input elements are preserved during heap construction; the sorting oracle checks preservation for the complete sorting operation.

Finally, the tests use integer keys and do not investigate the behaviour of more expensive comparison operations, nor do they directly measure the effects of different hardware architectures, cache configurations, or compiler optimisations. These aspects are outside the scope of the functional correctness tests.


## Theoretical analysis ( time, space, cases, assumptions)

Line-by-line costs:

### SIFT-DOWN(A, i, size)

Let $`t`$ be the number of loop iterations, counting a last iteration that ends with `return`. Every iteration except possibly the last one moves $`i`$ one level down, and the loop runs only while $`i`$ has a child, so $`t \le h_{\mathit{size}}(i)`$.

| Line | Statement | Cost | Times executed |
|---|---|---|---|
| 1 | `while 2i+1 < size` | $`c_1`$ | $`\le t+1`$ |
| 2 | `c ← 2i+1` | $`c_2`$ | $`t`$ |
| 3 | `if c+1 < size and A[c+1] > A[c]` | $`c_3`$ (at most 1 key comparison) | $`t`$ |
| 4 | `c ← c+1` | $`c_4`$ | $`\le t`$ |
| 6 | `if A[i] ≥ A[c]` | $`c_6`$ (1 key comparison) | $`t`$ |
| 7 | `return` | $`c_7`$ | $`\le 1`$ |
| 9 | `swap A[i] ↔ A[c]; i ← c` | $`c_9`$ (1 swap) | $`\le t`$ |

Lines 5, 8 and 10 only close a block and cost nothing. Adding up the table,

```math
T_{SD}(i, \mathit{size}) \le (c_1+c_2+c_3+c_4+c_6+c_9)\,t + (c_1+c_7) = a\,t + b \le a\,h_{\mathit{size}}(i) + b
```

for constants $`a`$ and $`b`$. Each round makes at most 2 key comparisons (lines 3 and 6) and at most 1 swap (line 9), so SIFT-DOWN makes at most $`2\,h_{\mathit{size}}(i)`$ key comparisons and at most $`h_{\mathit{size}}(i)`$ swaps.

### SIFT-UP(A, i)

Here $`c_k`$ is the cost of line $`k`$ of Algorithm 4 (lines 6–15),and $`t`$ is the number of loop iterations, counting a last iteration that ends with `return`.

| Line | Statement | Cost | Times executed |
|---|---|---|---|
| 7 | `while i > 0` | $`c_7`$ | $`\le t+1`$ |
| 8 | `p ← ⌊(i−1)/2⌋` | $`c_8`$ | $`t`$ |
| 9 | `if A[p] < A[i]` | $`c_9`$ (1 key comparison) | $`t`$ |
| 10 | `swap A[p] ↔ A[i]; i ← p` | $`c_{10}`$ (1 swap) | $`\le t`$ |
| 12 | `return` | $`c_{12}`$ | $`\le 1`$ |

Lines 11, 13, 14 and 15 (`else`, `end if`, `end while`, `end procedure`) only mark the structure and cost nothing.Adding up the table,
```math
T_{SU}(i) \le (c_7+c_8+c_9+c_{10})\,t + (c_7+c_{12}) = a'\,t + b'.
```

Every iteration except possibly the last one moves $`i`$ one level up ($`i \leftarrow p`$), and the loop runs only while $`i > 0`$,

so $`t`$ is at most the number of levels above $`i`$, which is $`d(i) = \lfloor \lg(i+1) \rfloor`$ by Lemma 1. Therefore

```math
T_{SU}(i) \le a'\,d(i) + b' = O(\log(i+1)),
```

with exactly $`t`$ key comparisons (one per iteration, line 9) and at most $`t`$ swaps.

So the two procedures mirror each other: SIFT-DOWN pays for the levels below a node, and SIFT-UP pays for the levels above it.

### Floyd's build, BUILD-MAX-HEAP

| Line | Statement | Cost | Times executed |
|---|---|---|---|
| 1 | `for i ← ⌊n/2⌋−1 downto 0` | $`c_1`$ | $`\lfloor n/2 \rfloor + 1`$ ($`\lfloor n/2 \rfloor`$ true, 1 false) |
| 2 | `SIFT-DOWN(A, i, n)` | $`T_{SD}(i, n)`$ | once per $`i`$ |

Line 3 only closes the loop and costs nothing; $`c_1`$ includes the loop test and the decrement. Using $`T_{SD}(i, n) \le a\,h_n(i) + b`$ from the SIFT-DOWN table,

```math
B_F(n) = c_1\left(\left\lfloor \frac{n}{2} \right\rfloor + 1\right) + \sum_{i=0}^{\lfloor n/2 \rfloor - 1} T_{SD}(i, n) \le c_1\left(\frac{n}{2} + 1\right) + b\,\frac{n}{2} + a \sum_{i} h_n(i).
```

The only interesting part is $`\sum_i h_n(i)`$. The trick is to count each node once for every level it has below it, by grouping:

```math
\sum_i h_n(i) = \#\{\text{height} \ge 1\} + \#\{\text{height} \ge 2\} + \#\{\text{height} \ge 3\} + \cdots
```

A node of height 3 appears in the first three terms, so it is counted exactly 3 times, which is its height. By Lemma 3 the number of nodes of height at least $`h`$ is $`\lfloor n/2^h \rfloor`$: half the nodes have something below them, a quarter have at least two levels below them, and so on. So

```math
\sum_i h_n(i) = \left\lfloor \frac{n}{2} \right\rfloor + \left\lfloor \frac{n}{4} \right\rfloor + \left\lfloor \frac{n}{8} \right\rfloor + \cdots \le n \left( \frac{1}{2} + \frac{1}{4} + \frac{1}{8} + \cdots \right) = n,
```

using the geometric series $`\tfrac12 + \tfrac14 + \cdots = 1`$. Hence $`B_F(n) = O(n)`$. The build also calls SIFT-DOWN $`\lfloor n/2 \rfloor`$ times, and each call costs at least a constant, so it is also $`\Omega(n)`$. That gives $`\Theta(n)`$ in every case.

For the exact counts, note that leaves have height 0, so the sum over the internal nodes equals the sum over all nodes, and by Lemma 4

```math
\sum_{i=0}^{\lfloor n/2 \rfloor - 1} h_n(i) = \sum_{i=0}^{n-1} h_n(i) = \sum_{k \ge 1} \left\lfloor \frac{n}{2^k} \right\rfloor = n - \nu(n).
```

Since SIFT-DOWN makes at most 2 comparisons and 1 swap per level, for $`n \ge 1`$

```math
C_F(n) \le 2\,(n - \nu(n)) < 2n, \qquad S_F(n) \le n - \nu(n) < n.
```
### Williams' build, BUILD-MAX-HEAP-INSERT

| Line | Statement | Cost | Times executed |
|---|---|---|---|
| 2 | `for i ← 1 to n−1` | $`c_2`$ | $`n`$ ($`n-1`$ true, 1 false) |
| 3 | `SIFT-UP(A, i)` | $`T_{SU}(i)`$ | once per $`i`$ |

Lines 1, 4 and 5 only open or close the procedure and the loop, and cost nothing; $`c_2`$ includes the loop test and the increment. Using $`T_{SU}(i) \le a'\,d(i) + b'`$ from the SIFT-UP table, for $`n \ge 1`$

```math
B_W(n) = c_2\,n + \sum_{i=1}^{n-1} T_{SU}(i) \le c_2\,n + b'(n-1) + a' \sum_{i=1}^{n-1} \lfloor \lg(i+1) \rfloor,
```

and the last sum is exactly $`F(n)`$ (substitute $`k = i+1`$).

Upper bound: every term of the sum is at most $`\lg n`$ and there are $`n-1`$ terms, so the sum is at most $`n \lg n`$, and $`B_W(n) = O(n \log n)`$.

The worst case really reaches this bound, on input sorted in ascending order. Every new element is the largest so far, so it climbs all the way to the root and $`t = d(i)`$ exactly, and the cost is at least a constant times the sum. To see that the sum is $`\Omega(n \log n)`$, keep only the $`\lfloor n/2 \rfloor`$ terms with $`i \ge \lceil n/2 \rceil`$. For $`n \ge 2`$ each of them is at least $`\lfloor \lg(n/2) \rfloor \ge \lg n - 2`$, so

```math
\sum_{i=1}^{n-1} \lfloor \lg(i+1) \rfloor \ \ge\ \left\lfloor \frac{n}{2} \right\rfloor (\lg n - 2) = \Omega(n \log n).
```

Best case (descending or all-equal input): every SIFT-UP runs its loop once, making one comparison and no swap, so $`t = 1`$ for every $`i`$ and $`B_W(n) = \Theta(n)`$.

Intuitively, Floyd's build sums the heights, and the big bottom level contributes 0. Williams' build in the worst case sums the depths, and the big bottom level contributes the most.

#### exact count

The cost table above gives the running time. Here we count comparisons and swaps exactly. Let $`C_W(n)`$ and $`S_W(n)`$ be the comparisons and swaps of Williams' build, which calls SIFT-UP(A, i) for $`i = 1, \dots, n-1`$. Then

```math
\begin{aligned}
C_W(n) &\le \sum_{i=1}^{n-1} \lfloor \lg(i+1) \rfloor && \text{SIFT-UP: at most 1 comparison per level above } i \\
      &= \sum_{k=2}^{n} \lfloor \lg k \rfloor          && \text{substitute } k = i+1 \\
      &= F(n)                                          && \text{since } \lfloor \lg 1 \rfloor = 0 \\
      &= (n+1)\lfloor \lg n \rfloor - 2^{\lfloor \lg n \rfloor + 1} + 2 && \text{by Lemma 5}
\end{aligned}
```

and in the same way $`S_W(n) \le F(n)`$, since SIFT-UP makes at most one swap per level.

#### Exact worst case

On ascending input $`0, 1, \dots, n-1`$, each new element is larger than everything already in the heap, so it is larger than all its ancestors and climbs to the root, with exactly $`\lfloor \lg(i+1) \rfloor`$ comparisons and swaps for each $`i`$. So the bound is reached exactly, $`C_W(n) = S_W(n) = F(n) = \Theta(n \log n)`$ (Lemma 5). This holds with equality on all tested sizes (every $`n \le 129`$, 255–257 and 1000–1025), and an exhaustive search confirms it is the worst case over all permutations for $`n \le 9`$.

#### Best case

On descending or all-equal input, every SIFT-UP makes one comparison and stops, so $`C_W(n) = n - 1`$ and $`S_W(n) = 0`$.

#### Average case (random permutation)

$`\Theta(n)`$. Simulation gives about $`2.28n`$ comparisons and $`1.28n`$ swaps. In the literature, Bollobás and Simon (1985) proved that the average number of exchanges per insertion is bounded by a constant, and Hayward and McDiarmid (1991) give the detailed average-case analysis.

In summary, Williams' build is $`\Theta(n)`$ in the best and average case and $`\Theta(n \log n)`$ in the worst case. In our simulations Williams' build uses more comparisons than Floyd's on random input ($`2.28n`$ against $`1.88n`$), and it is asymptotically worse on sorted input. This is the main algorithmic reason why Floyd's build is generally preferred.

### HEAPSORT(A, n)

This table covers both variants (Algorithm 1).

| Line | Statement | Cost | Times executed |
|---|---|---|---|
| 1 | `BUILD(A, n)` (Floyd or Williams) | $`B(n)`$ | 1 |
| 2 | `for end ← n−1 downto 1` | $`c_2`$ | $`n`$ ($`n-1`$ true, 1 false) |
| 3 | `swap A[0] ↔ A[end]` | $`c_3`$ | $`n-1`$ |
| 4 | `SIFT-DOWN(A, 0, end)` | $`T_{SD}(0, \mathit{end})`$ | once per $`\mathit{end}`$ |

Line 5 only closes the loop and costs nothing; $`c_2`$ includes the loop test and the decrement. For $`n \ge 1`$,

```math
T(n) = B(n) + c_2\,n + c_3\,(n-1) + \sum_{\mathit{end}=1}^{n-1} T_{SD}(0, \mathit{end}),
```

where $`B(n) = B_F(n)`$ for Floyd and $`B(n) = B_W(n)`$ for Williams, and $`T_{SD}(0, \mathit{end})`$ is the cost of SIFT-DOWN on the heap $`A[0..\mathit{end}-1]`$ of size $`\mathit{end}`$. One formula covers both variants, because lines 2–5 are the same in both and only $`B(n)`$ differs.

For the sort-down sum, each SIFT-DOWN starts from the root of a heap of size $`\mathit{end}`$, whose height is $`\lfloor \lg \mathit{end} \rfloor`$ (Lemma 2), so

```math
\sum_{\mathit{end}=1}^{n-1} T_{SD}(0, \mathit{end}) \le \sum_{\mathit{end}=1}^{n-1} \left(a \lfloor \lg \mathit{end} \rfloor + b\right) \le a\,(n-1)\lg n + b\,(n-1) = O(n \log n).
```

Putting it together:

```math
\text{Floyd: } T(n) = \Theta(n) + O(n \log n) = O(n \log n), \qquad \text{Williams: } T(n) = O(n \log n) + O(n \log n) = O(n \log n).
```

The lower bound in the sort-down section below shows that both are also $`\Omega(n \log n)`$ in the worst case and on average over random permutations of distinct keys.

### Floyd's build is Θ(n) in every case

The cost table above gives $`C_F(n) \le 2(n-\nu(n)) < 2n`$ and $`S_F(n) \le n-\nu(n) < n`$, which is the exact form of the textbook argument (CLRS, Section 6.3). Here we look at how tight these bounds are, and at the best and average case.

#### Worst case

An exhaustive check over all permutations for $`n \le 9`$ shows that the bound $`2(n-\nu(n))`$ is attained for odd $`n`$ ($`n = 3, 5, 7, 9`$). For even $`n`$ it is not attained; for example, for $`n = 8`$ the true worst case is 11 comparisons against a bound of 14. One reason is that for even $`n`$ one node has only one child, and a level there costs 1 comparison, not 2.

#### Best case

Line 6 of Algorithm 2 runs at least once at every internal node, so $`C_F(n) \ge \lfloor n/2 \rfloor`$. If the input is already a heap (for example descending, or all keys equal), every SIFT-DOWN returns in its first iteration. There, a node with two children makes one comparison between the children and one between itself and the larger child, and a node with one child makes only the second comparison, so each internal node makes exactly as many comparisons as it has children. So $`C_F(n) = n - 1`$, one comparison per edge of the tree, and $`S_F(n) = 0`$ (verified for $`n < 3000`$).

#### Average case (random permutation)

About $`1.88n`$ comparisons and $`0.74n`$ swaps (simulation, $`n = 2^{10}`$ to $`2^{17}`$), in agreement with Doberkat's 1984 average-case analysis of Floyd's algorithm.


### Sort-down (shared by both variants)

Let $`C_S(n)`$ and $`S_S(n)`$ be the comparisons and swaps of the sort-down phase (lines 2–5 of Algorithm 1). The iteration for $`\mathit{end}`$ calls SIFT-DOWN from the root of a heap of size $`\mathit{end}`$, whose height is $`\lfloor \lg \mathit{end} \rfloor`$, so for every input

```math
\begin{aligned}
C_S(n) &\le \sum_{\mathit{end}=1}^{n-1} 2\,\lfloor \lg \mathit{end} \rfloor && \text{SIFT-DOWN from the root of a heap of size } \mathit{end} \\
       &= 2\,F(n-1)                                                         && \text{definition of } F \\
       &\le 2\,n \lg n                                                      && \text{since } F(m) \le m \lg m \text{ (Lemma 5)}
\end{aligned}
```

```math
S_S(n) \le \underbrace{(n-1)}_{\text{line 3: root swaps}} + \underbrace{F(n-1)}_{\text{SIFT-DOWN swaps}}
```

The time of the sort-down is therefore $`O(n \log n)`$.

#### Lower bound (worst and average case, distinct keys)

Heapsort is a comparison sort. Any comparison sort corresponds to a binary decision tree in which each of the $`n!`$ permutations of distinct keys reaches a different leaf. The worst case is the height of the tree, and the average over uniformly random permutations is the average depth of these $`n!`$ leaves. In a binary tree with $`N`$ leaves, both the height and the average leaf depth are at least $`\lg N`$, so both the worst-case and the average number of comparisons are at least

```math
\lg n! \ \ge\ n \lg n - n \lg e \ \approx\ n \lg n - 1.44\,n.
```

Hence heapsort is $`\Theta(n \log n)`$ in the worst and average case, and it is asymptotically optimal among comparison sorts.

#### Average-case constant

Simulation on random permutations ($`n = 2^{10}`$ to $`2^{17}`$) gives $`C_S(n) \approx 2n \lg n - 5n`$ and $`S_S(n) \approx n \lg n`$, and our benchmark confirms the comparison count up to $`n = 2^{24}`$. So heapsort makes about twice the information-theoretic minimum of comparisons. This is the constant factor that bottom-up heapsort (Wegener 1993) later attacks.

Intuitively, the average is close to the worst case because the element swapped into the root comes from the last leaf, so it is typically one of the smallest elements. It therefore sinks almost all the way back down, about $`\lg \mathit{end}`$ levels at 2 comparisons each.

#### Best case

The best case depends on whether keys can be equal.

Distinct keys: the best case is still $`\Theta(n \log n)`$. This does not follow from the decision-tree bound, which only bounds the worst and average case (insertion sort, for example, has a best case of $`n-1`$ comparisons). It is a theorem specific to heapsort (Schaffer and Sedgewick 1993; Bollobás, Fenner and Frieze 1996). Our simulation agrees: on descending input, which is already a heap, so the build makes no swaps, the sort-down costs about the same as on random input, about $`1.71\,n \lg n`$ comparisons at $`n = 2^{17}`$.

All keys equal: $`\Theta(n)`$. Line 6 of Algorithm 2 uses $`\ge`$, so every SIFT-DOWN stops after its first iteration. Exactly, $`C_S(n) = 2n - 5`$ for $`n \ge 3`$, and in total $`C(n) = (n-1) + (2n-5) = 3n - 6`$, verified for $`3 \le n < 3000`$. If line 6 used $`>`$, equal keys would be swapped down needlessly and the cost would become $`\Theta(n \log n)`$. So this single character in the pseudocode decides the best case.

### Total running time

| | Floyd heapsort | Williams heapsort |
|---|---|---|
| Worst-case comparisons | $`\le 2(n-\nu(n)) + 2F(n-1) \le 2n \lg n + O(n)`$ | $`\le F(n) + 2F(n-1) \le 3n \lg n + O(n)`$ |
| Worst-case time | $`\Theta(n \log n)`$ | $`\Theta(n \log n)`$ |
| Average comparisons (simulation) | $`\approx 1.88n + 2n \lg n - 5n`$ | $`\approx 2.28n + 2n \lg n - 5n`$ |
| Average time | $`\Theta(n \log n)`$ | $`\Theta(n \log n)`$ |
| Best case, distinct keys | $`\Theta(n \log n)`$ | $`\Theta(n \log n)`$ |
| Best case, all keys equal ($`n \ge 3`$) | $`\Theta(n)`$, exactly $`3n - 6`$ comparisons | $`\Theta(n)`$, exactly $`3n - 6`$ comparisons |
| Build phase alone (best / average / worst) | $`\Theta(n)`$ / $`\Theta(n)`$ / $`\Theta(n)`$ | $`\Theta(n)`$ / $`\Theta(n)`$ / $`\Theta(n \log n)`$ |

### Assumptions behind each bound

- Comparison model: keys are compared in $`O(1)`$ and are only compared and swapped, never used in arithmetic. With comparisons that are not $`O(1)`$, multiply by the comparison cost.
- Uniform memory cost (RAM model): every array access costs the same. This is false on real hardware (see the practical analysis); the counts stay exact, but the time does not.
- Average case means a uniformly random permutation of distinct keys. Inputs with duplicates follow a different distribution (for example, all-equal input is $`\Theta(n)`$).
- The best case $`\Theta(n \log n)`$ assumes distinct keys; $`\Theta(n)`$ needs many equal keys and depends on the $`\ge`$ in line 6 of Algorithm 2.
- The lower bound $`\Omega(n \log n)`$ applies to the worst and average case only, and only in the comparison model.
- The exact counts ($`n-1`$, $`F(n)`$, $`2n-5`$, …) assume the pseudocode exactly as written: the right child is chosen only if strictly larger, $`\ge`$ in SIFT-DOWN, $`<`$ in SIFT-UP, and a short-circuit "and".
- Indices fit in `size_t`, and $`2i+2`$ cannot overflow for any array that fits in memory.


## Space, stability

### Space

Auxiliary space is $`\Theta(1)`$: a constant number of indices (`i`, `c`, `p`, `end`) and one temporary for the swap, so heapsort is in place.

No recursion. SIFT-DOWN is iterative, so there is no $`O(\log n)`$ call stack; CLRS writes MAX-HEAPIFY recursively, and the iterative version removes that stack. No allocation inside `sort`: the only heap allocation is the `SortBuffer` itself (`new int[n]`), made before `sort()` is called. The SortMetrics fields alloc_count, peak_aux_bytes and buffer_moves therefore stay 0, since sort() never allocates or copies the buffer.
 ### Stability

 Heapsort is not stable. The smallest example (found by exhaustive search, and it occurs with both variants) is: input [0a, 0b] → output [0b, 0a]. The build makes no swap, and line 3 swaps A[0] with A[1] unconditionally. Every sort-down step can carry an element past equal keys in the same way.


## Practical analysis

The theoretical analysis uses the RAM model: every comparison, swap and array
access costs the same. The *counts* (comparisons, swaps) therefore do not
depend on the machine, but the *running time* does. This section discusses
the implementation-dependent costs that the model ignores, and predicts what
each one does to the measurements.The experimental evaluation checks these
predictions.

### Comparisons

SIFT-DOWN makes up to 2 comparisons per level (one to pick the larger child,
one to compare it with the parent), so the sort-down phase makes about
$`2n\lg n`$ comparisons. Any comparison sort needs at least
$`\lg n! \approx n\lg n - 1.44n`$, so heapsort uses about twice the minimum.
For `int` keys a comparison is cheap (one instruction), so this factor 2
matters less than the memory effects below; it would matter more for keys
that are expensive to compare, such as strings.
*Measured by:* `m.comparisons`, normalised by $`n\lg n`$ (total) and by $`n`$
(build phase alone).

### Swaps and memory writes

Each swap is 3 assignments (through a temporary). The sort-down phase makes
about $`n\lg n`$ swaps, i.e. about $`3n\lg n`$ element assignments. Both papers
instead keep the moving element in a variable (`copy` in Floyd, `in` in
Williams) and move the other elements into the "hole", writing the moving
element only once at the end: about one assignment per level instead of
three. Our implementation uses `std::swap` at every level, to stay close to
our pseudocode; the comparisons are identical either way. At `-O2` the
compiler keeps the moving value in a register, so the time difference may be
smaller than the 3 : 1 ratio of assignments.
*Measured by:* `m.element_swaps` (× 3 for assignments).

### Memory access and cache

The heap is an implicit tree in the array: node $`i`$ has children $`2i+1`$ and
$`2i+2`$. Two consequences:

 - The two children are adjacent and usually share a cache line, so choosing
  the larger child usually costs one cache-line fetch, although both values are still loaded and compared.
 - Parent and child are far apart once $`i`$ is large, because the index
  roughly doubles at every level. A 64-byte cache line holds 16 `int`s, so
  only the top 4 levels (nodes 0–14) share one or two lines. The top levels
  are touched by every sift-down and stay in cache; the lower levels do not.
  If the cache holds $`C`$ elements, a sift-down from the root in a heap of $`n`$
  elements incurs roughly $`\log_2(n/C)`$ cache misses.

*Prediction:* the time per comparison stays roughly flat while the array
($`4n`$ bytes) fits in a cache level, and rises in steps as $`n`$ crosses the
L1, L2 and L3 sizes, even though comparisons per $`n \lg n`$ stays flat. This is
the main reason why heapsort is usually slower in practice than
quicksort-based sorts with the same $`O(n\log n)`$, whose accesses are mostly
sequential. Floyd's build does most of its work near the leaves, on nearby
indices, so we expect it to have better locality than the sort-down phase; Williams' sift-up climbs towards the root, whose levels are usually in cache.
These are predictions, not measured cache behaviour.
*Measured by:* nanoseconds per comparison (`elapsed_us × 1000 / comparisons`)
for $`n`$ from $`2^{10}`$ to $`2^{24}`$, compared with `std::sort` (GCC's
introsort) on the same inputs. This is elapsed time divided by the number of comparisons, not the isolated cost of one comparison: it also includes swaps, memory accesses, loop overhead and the counters.

Measured: on random input the time per comparison stays at about 15–18 ns from n = 2^11 to n = 2^18, then rises to about 22.6 ns at n = 2^20 and about 30 ns from n = 2^22 to 2^24, although the number of comparisons per n lg n hardly changes. On the test machine (Intel Core i3-10110U, L3 cache 4 MiB) the array outgrows the L3 cache at about n = 2^20, which is where the rise begins. On ascending, descending, few-distinct and nearly sorted input the time per comparison stays at about 13–19 ns at every size; our reading is that their access pattern is regular enough for the hardware to hide the memory latency. The smallest size, n = 2^10, is an outlier (about 73 ns), probably because such short runs are dominated by fixed overheads.

### Branch prediction

On random data the outcomes of `A[c+1] > A[c]` and `A[i] >= A[c]` are close
to coin flips, so the CPU mispredicts roughly one branch per level (each
misprediction costs about 10–20 cycles). On ascending, descending or
all-equal input the branches are predictable.
*Prediction:* the same number of comparisons takes longer on random input
than on structured input.

Measured: at n = 2^16, random input costs 17.0 ns per comparison against 14.5 ns for descending input (about 1.2 times more), although both make a similar number of comparisons. This is consistent with branch mispredictions, but without hardware performance counters we cannot confirm the cause.

### Recursion

None. SIFT-DOWN and SIFT-UP are loops, so there is no call-stack growth
(CLRS writes MAX-HEAPIFY recursively, which would use $`O(\log n)`$ stack),
and at `-O2` the helpers are likely to be inlined.

### Allocation

`sort()` allocates nothing: the only heap allocation is the `SortBuffer`
itself, created before the timed region. Extra space is $`\Theta(1)`$: a few
indices and one temporary. This is confirmed by the counters:
`alloc_count` and `peak_aux_bytes` are 0 in every run.

### Measurement overhead

The `SortMetrics` counters are incremented inside the inner loops. This adds
work and can stop the compiler from optimising those loops. In our
implementation the counters are always on, and `ScopedTimer` covers the whole
call, so all reported times include the counter overhead.

### Build vs sort-down share

From the counts we expect Floyd's build (about $`1.88n`$ comparisons on random input) to be a small part of the total: about 5% of the comparisons at $`n = 2^{20}`$, where the sort-down makes about $`35n`$. Williams' build on ascending input costs $`F(n) \approx (\lg n - 2)\,n`$, about $`18n`$ at $`n = 2^{20}`$, so there it is roughly a third of the total.
Measured: at $`n = 2^{24}`$ Floyd's build takes 3.2% of the total time on random input, close to the 5% predicted from the counts. Williams' build on ascending input takes 40% of the total time; from the comparisons alone we expected about a third, but this build also makes $`F(n)`$ swaps, so in time it weighs more.

## Experimental evaluation


### Questions

Each experiment tests one prediction from the theoretical and practical analysis.

| # | Prediction | Experiment |
|---|---|---|
| Q1 | Floyd's build is Θ(n) on every input; Williams' build is Θ(n log n) in the worst case (ascending input). | build comparisons / n vs n, ascending input, both variants |
| Q2 | Williams' build is Θ(n) on average, with a larger constant than Floyd's (≈ 2.28n vs ≈ 1.88n). | build comparisons / n vs n, random input |
| Q3 | The sort-down phase makes at most 2F(n−1) ≤ 2n lg n comparisons after either build; the exact count depends on the heap the build produces (for distinct keys about 1.5–1.8 n lg n at our sizes, ≈ 2n lg n − 5n on random input); even an input that is already a heap (descending) gives no Θ(n) best case for distinct keys. | sort-down comparisons / (n lg n), random vs descending vs ascending |
| Q4 | With all keys equal and $`n \ge 3`$, heapsort is Θ(n): exactly $`3n - 6`$ comparisons in total. | all-equal input |
| Q5 | The running time deviates from the counts because of the cache (time per comparison rises once the array exceeds a cache level) and branch prediction (random input is slower per comparison than structured input). | time per comparison vs n, all inputs, with cache-size markers |

### Input families
All inputs are arrays of `int`. Random inputs use `std::mt19937_64` with a recorded seed; each repetition uses the seed `base + r`. The same input array is given to both variants (paired comparison).

| Family | How it is generated | Why |
|---|---|---|
| `random` | `0 … n−1`, shuffled with `std::shuffle` | average case, distinct keys (Q2, Q3, Q5) |
| `ascending` | `A[k] = k` | worst case of Williams' build, exactly F(n) comparisons; near-worst for Floyd (Q1) |
| `descending` | `A[k] = n − k` | already a max-heap: best-case build (n − 1 comparisons, 0 swaps), but the sort-down still costs ≈1.7 n lg n. (Q3) |
| `all_equal` | `A[k] = 42` | Θ(n) best case caused by `≥` in SIFT-DOWN (Q4) |
| `few_distinct` | uniform in `{0, 1, 2, 3}` | many duplicates: between random and all-equal |
|nearly_sorted|A[k] = k, then n/100 random pairs of positions are swapped |check differences compared to the worst/near-worst case scenario|

 ### Methodology

 The benchmark uses `std::mt19937_64` with base seed 12345; repetition `r` uses seed `12345 + r`. Both heapsort variants and `std::sort` receive the same generated input for each family, size, and repetition. Input generation and copying are outside timed regions. One warm-up run per heapsort variant is discarded. The CSV appends `buffer_moves`, `alloc_count`, and `peak_aux_bytes`: heapsort values come from whole-sort `total_m`; all three `std_sort` values are zero because the standard-library sort is not instrumented. Zero heapsort buffer moves, allocations, and peak auxiliary bytes are direct implementation-level evidence for the in-place O(1)-auxiliary-space claim (the input and fixed scalar locals are not auxiliary arrays).

 ### Execution environment

x86-64 Linux, Intel® Core™ i3-10110U × 4, 8.0 GiB of RAM, GCC version 16.2.1

### Sizes

n = 2^k for k = 10..24 plus the midpoints 3·2^{k−1} (capped at n = 2^{24}), because ⌊lg n⌋ jumps exactly at powers of two, so pure powers of two sit on the jump points while the midpoints sample the flat interior  of each constant-⌊lg n⌋ interval.
Why go up to 2^24 (16.7 M ints = 64 MB):this crosses the L1, L2 and L3 cache sizes, so the cache effect becomes visible.


### Expected results

| Quantity | random | ascending | descending | all_equal |
|---|---|---|---|---|
| Floyd build comparisons | ≈ 1.88n | ≈ 2n | n − 1 (exact) | n − 1 (exact) |
| Williams build comparisons | ≈ 2.28n | F(n) (exact) ≈ (lg n − 2)n | n − 1 (exact) | n − 1 (exact) |
| Sort-down comparisons | ≈ 2n lg n − 5n | ≈ 1.68 n lg n (at 2^17) | ≈ 1.71 n lg n (at 2^17) | $`2n - 5`$ (exact, $`n \ge 3`$) |
| Build swaps | Floyd ≈ 0.74n, Williams ≈ 1.28n | Floyd ≈ n, Williams F(n) | 0 | 0 |


Sort-down comparisons / (n lg n) are expected to rise slowly towards 2, because the cost is 2n lg n − Θ(n).


 ### Results

 The generated CSV contains 7 repetitions per size/family through n = 2^24. At the largest measured size, build comparisons per element were: 
 
 |Variant| Family | Max build comparisons|
 |---|---|---|
 |Floyd|Random|31.567.487|
 |Floyd|Ascending|33.554.384|
 |Floyd|Descending|16.777.215|
 |Floyd|All equal|16.777.215|
 |Floyd|Few distinct|28.540.887|
 |Floyd|Nearly sorted|33.474.788|
 |Williams|Random|38.279.538|
 |Williams|Ascending|369.098.778|
 |Williams|Descending|16.777.215|
 |Williams|All equal|16.777.215|
 |Williams|Few distinct|29.044.802|
 |Williams|Nearly sorted|130.133.673|

The sort-down fit for Floyd/random was 1.9999 n lg n − 4.97 n. All three auxiliary-space counters were zero on every heapsort row: `buffer_moves=0`, `alloc_count=0`, `peak_aux_bytes=0`.
 A least-squares fit of the Floyd/random sort-down comparison counts to the model \(a n\log_2 n + bn\), using all measured sizes and  repetitions, gives approximately \(1.987n\log_2 n - 4.64n\). This is consistent with the predicted \(2n\log_2 n-\Theta(n)\) behaviour.

 ### Figures

 ![Figure 1. Build comparisons per element](plots/fig1_build_comparisons.png)

 For `nearly_sorted`, Williams' build lands between random and ascending: the small random perturbation reduces the ascending-input build cost, but does not collapse it to the random-input constant. Floyd remains close to its linear-build range.

 ![Figure 2. Sort-down comparisons](plots/fig2_sortdown_comparisons.png)

 ![Figure 3. Time per comparison and cache sizes](plots/fig3_time_per_comparison.png)

 ![Figure 4. Williams versus Floyd time](plots/fig4_williams_vs_floyd.png)

 ![Figure 5. Build share](plots/fig5_build_share.png)

 ![Figure 6. Heapsort versus std::sort](plots/fig6_vs_std_sort.png)


### Observed vs expected

Overall, the experimental results agree closely with the theoretical predictions. The measured comparison counts follow the expected asymptotic behaviour, while the running-time measurements reveal additional effects that are not captured by the comparison model.

**Heap construction (Q1 and Q2).** Floyd's bottom-up construction exhibits linear growth across all tested input families. On random input, it performs approximately $`1.88n`$ comparisons, while Williams' insertion-based construction performs approximately $`2.28n`$. These measurements agree with the predicted average-case constants. On ascending input, Williams' construction performs $`(F(n))`$ comparisons, confirming its $`(\Theta(n\log n))`$ worst-case behaviour. On descending and all-equal inputs, both variants perform exactly $`(n-1)`$ comparisons and no swaps, as predicted.

**Sorting phase (Q3 and Q4).** The sort-down phase exhibits $`(\Theta(n\log n))`$ behaviour for distinct keys, regardless of the initial input order. For random input, the measured comparison count agrees with the predicted $`(2n \lg n-\Theta(n))`$ behaviour. All-equal input performs exactly $`(2n-5)`$ comparisons for $`(n\geq3)`$ in the the sort-down phase, giving $`(3n-6)`$ comparisons for the complete algorithm. This confirms the predicted linear best case when all keys are equal.

**Running time and hardware effects (Q5).** The timing measurements show that comparison counts alone do not fully explain performance. For Floyd's implementation on random input, the mean time per comparison is approximately 17.42 ns at $`n=2^{11}`$, 18.14 ns at $`n=2^{18}`$, and 29.53 ns at $`n=2^{24}`$. The increase at the largest size is consistent with the predicted effects of cache capacity, as larger arrays can require more expensive memory accesses. At $`n=2^{16}`$, random input takes approximately 17.40 ns per comparison, compared with 14.47 ns for descending input. This difference is consistent with the predicted effect of branch prediction, although hardware performance counters would be needed to confirm the cause directly.

### Limitations of the evaluation

Although the experiments cover a range of input distributions and sizes, several limitations should be considered when interpreting the results.

First, the evaluation was conducted on a single hardware configuration: an x86-64 Linux system with 8 GiB of RAM, using GCC 16.2.1. The comparison counts are algorithmic properties of the tested implementations, but their translation into elapsed time is hardware-dependent.

Second, the benchmark uses integer keys exclusively. This makes comparisons relatively inexpensive and means that the results may differ for data types with more expensive comparison operations, such as strings or user-defined objects. Furthermore, the evaluation does not investigate alternative implementations of the sift operations. In particular, the original papers use hole-based element movement, whereas our implementations use swaps.

Third, the benchmark includes seven repetitions for each input family and size, with reproducible random seeds. Although this provides repeatable measurements and allows the two variants to be compared using identical inputs, it is a relatively limited sample. The report does not provide confidence intervals or a statistical analysis of the variation between repetitions. Timing results should therefore be interpreted as measurements from the tested runs rather than precise estimates of performance across all possible executions.

Fourth, cache behaviour and branch prediction are inferred from elapsed time and the relationship between input size, comparison counts and time per comparison. Hardware performance counters were not used to measure cache misses or branch mispredictions directly. Therefore, although the observations are consistent with the proposed explanations, they do not independently establish the number of cache misses or branch mispredictions.

Fifth, our heapsort implementations explicitly count comparisons and swaps, whereas std::sort doesn't. Its operation counters therefore cannot be used to establish a direct comparison of algorithmic work.

These limitations do not invalidate the main findings. The operation-count measurements provide strong evidence for the predicted behaviour of the two heap-construction methods and the sorting phase. However, conclusions about absolute running time, hardware effects and performance on other systems should be restricted to the tested environment.

## References

- J. W. J. Williams. Algorithm 232: Heapsort. *Communications of the ACM* 7(6):347–348, 1964.
- R. W. Floyd. Algorithm 245: Treesort 3. *Communications of the ACM* 7(12):701, 1964.
- R. W. Floyd. Algorithm 113: Treesort. *Communications of the ACM* 5(8):434, 1962.
- P. S. Abrams. Certification of Algorithm 245: Treesort 3. *Communications of the ACM* 8, 1965.
- R. L. London. Certification of Algorithm 245: Treesort 3. Proof of algorithms, a new kind of certification. *Communications of the ACM* 13(6):371–373, 1970.
- K. A. Redish. Comment on London's certification of Algorithm 245. *Communications of the ACM* 14(1), 1971.
- P. Naur (ed.). Revised Report on the Algorithmic Language ALGOL 60. *Communications of the ACM* 6(1):1–17, 1963.
- E. E. Doberkat. An average case analysis of Floyd's algorithm to construct heaps. *Information and Control* 61(2):114–131, 1984.
- B. Bollobás and I. Simon. Repeated random insertion into a priority queue. *Journal of Algorithms* 6(4):466–477, 1985.
- R. Hayward and C. McDiarmid. Average case analysis of heap building by repeated insertion. *Journal of Algorithms* 12(1):126–153, 1991.
- R. Schaffer and R. Sedgewick. The analysis of heapsort. *Journal of Algorithms* 15(1):76–100, 1993.
- - T. H. Cormen, C. E. Leiserson, R. L. Rivest and C. Stein. *Introduction to Algorithms*, 4th ed. MIT Press, 2022.
- I. Wegener. BOTTOM-UP-HEAPSORT, a new variant of HEAPSORT beating, on an average, QUICKSORT (if n is not very small). *Theoretical Computer Science* 118(1):81–98, 1993.
- B. Bollobás, T. I. Fenner and A. M. Frieze. On the best case of heapsort. *Journal of Algorithms* 20(2):205–217, 1996.
