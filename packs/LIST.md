# Problems

538 packs: the Top Interview 150 and 388 other popular free problems. None were checked against the live site (`"checked": false`).

| # | Problem | Largest input | References | Growth |
|---|---|---|---|---|
| 1 | Two Sum | 10,000 numbers | Hash map (O(n)), Try every pair (O(n^2)) | measured |
| 2 | Add Two Numbers | 100 digits | Digit by digit (O(n)), Walk to each digit (O(n^2)) | measured |
| 3 | Longest Substring Without Repeating Characters | 50,000 characters | Last index map (O(n)), Extend every start (O(n * alphabet^2)) | measured |
| 4 | Median of Two Sorted Arrays | 1,000 numbers | Binary search a cut (O(log n)), Merge both (O(m + n)) | measured |
| 5 | Longest Palindromic Substring | 1,000 characters | Manacher (O(n)), Test every substring (O(n^3)) | measured |
| 6 | Zigzag Conversion | 1,000 characters | Append to rows (O(n)), Draw the grid (O(n * rows)) | measured |
| 7 | Reverse Integer | 1,463,847,412 value | Pop and push digits (O(log x)), Digit list and powers (O(d^2)) | not measured: The input is a single number. |
| 8 | String to Integer (atoi) | 200 characters | One pass (O(n)), Match every prefix (O(n^2)) | not measured: The input is at most 200 characters. |
| 9 | Palindrome Number | 2,147,447,412 value | Reverse half (O(digits)), Digit lists (O(digits^2)) | not measured: The input is a single number of at most 10 digits. |
| 10 | Regular Expression Matching | 20 characters | One DP row (O(m * n)), Try every use of a star (O(n^stars)) | measured |
| 11 | Container With Most Water | 99,999 walls | Two pointers (O(n)), Try every pair (O(n^2)) | measured |
| 12 | Integer to Roman | 3,999 value | Greedy divmod (O(1)), Write ones, replace (O(num)) | not measured: The input is a single number up to 3999. |
| 13 | Roman to Integer | 3,999 characters | Subtract smaller (O(n)), Generate numerals (O(value * n)) | not measured: The input is at most 15 characters. |
| 14 | Longest Common Prefix | 200 strings | Column by column (O(total characters)), Test each length (O(total * length)) | measured |
| 15 | 3Sum | 1,000 numbers | Sort, two pointers (O(n^2)), Try every triple (O(n^3)) | measured |
| 16 | 3Sum Closest | 500 numbers | Sort, two pointers (O(n^2)), Try every triple (O(n^3)) | measured |
| 17 | Letter Combinations of a Phone Number | 4 digits | Extend by one digit (O(4^n * n)), Generate all words (O(26^n * n)) | not measured: The input is at most 4 digits. |
| 18 | 4Sum | 200 numbers | Sort, two pointers (O(n^3)), Try every four (O(n^4)) | measured |
| 19 | Remove Nth Node From End of List | 30 nodes | Two pointers (O(n)), Count from each node (O(n^2)) | not measured: The list has at most 30 nodes. |
| 20 | Valid Parentheses | 10,000 brackets | Stack (O(n)), Remove pairs (O(n^2)) | measured |
| 21 | Merge Two Sorted Lists | 50 nodes | Relink smaller (O(m + n)), Insert one by one (O(m * n)) | measured |
| 22 | Generate Parentheses | 8 pairs | Valid prefixes only (O(4^n / sqrt(n))), Test all strings (O(4^n * n)) | measured |
| 23 | Merge k Sorted Lists | 10,000 lists | Merge in pairs (O(N log k)), Scan all heads (O(N * k)) | measured |
| 24 | Swap Nodes in Pairs | 100 nodes | Relink each pair (O(n)), Rebuild for every pair (O(n^2)) | not measured: The input is at most 100 nodes. |
| 25 | Reverse Nodes in k-Group | 5,000 nodes | Reverse in place (O(n)), Rebuild per group (O(n^2 / k)) | measured |
| 26 | Remove Duplicates from Sorted Array | 30,000 numbers | Write pointer (O(n)), Search kept values (O(n * distinct)) | measured |
| 27 | Remove Element | 100 numbers | Write pointer (O(n)), Shift after each match (O(n^2)) | measured |
| 28 | Find the Index of the First Occurrence in a String | 10,000 characters | KMP (O(n + m)), Compare every start (O(n * m)) | measured |
| 29 | Divide Two Integers | 2,147,483,647 quotient | Subtract shifted copies (O(log^2 n)), Subtract one at a time (O(dividend / divisor)) | measured |
| 30 | Substring with Concatenation of All Words | 10,000 characters | Window per offset (O(n * L)), Recount every start (O(n * k)) | measured |
| 31 | Next Permutation | 100 numbers | Swap, reverse the tail (O(n)), Try every permutation (O(n! * n)) | measured |
| 32 | Longest Valid Parentheses | 30,000 brackets | Count from both sides (O(n)), Extend every start (O(n^2)) | measured |
| 33 | Search in Rotated Sorted Array | 5,000 numbers | Binary search (O(log n)), Linear scan (O(n)) | measured |
| 34 | Find First and Last Position of Element in Sorted Array | 100,000 numbers | Two binary searches (O(log n)), Scan the array (O(n)) | measured |
| 35 | Search Insert Position | 10,000 numbers | Binary search (O(log n)), Linear scan (O(n)) | measured |
| 36 | Valid Sudoku | 81 cells | One pass with a set (O(81)), Compare cell pairs (O(81^2)) | not measured: The board is always 9 by 9. |
| 37 | Sudoku Solver | 81 cells | Fill the tightest cell (O(9^empty)), Fill cell by cell (O(9^empty)) | not measured: The board is always 9 by 9. |
| 38 | Count and Say | 30 steps | Group equal digits (O(answer)), Cut digits off the front (O(answer^2)) | not measured: n is at most 30. |
| 39 | Combination Sum | 40 target | Pruned search (O(k^(T / min))), Try every order (O(k^(T / min)), all orders) | not measured: The number of combinations does not follow a simple formula. |
| 40 | Combination Sum II | 15 numbers | Sort and backtrack (O(2^n)), Test every subset (O(n * 2^n)) | not measured: The number of combinations does not follow a simple formula. |
| 41 | First Missing Positive | 100,000 numbers | Place each value (O(n)), Search for 1, 2, 3 (O(n^2)) | measured |
| 42 | Trapping Rain Water | 20,000 bars | Two pointers (O(n)), Scan both sides (O(n^2)) | measured |
| 43 | Multiply Strings | 200 digits | Digit array (O(m * n)), Add text again and again (O(m * n)) | measured |
| 44 | Wildcard Matching | 1,000 characters | Return to the last star (O(m * n)), Try every length (O(n^stars)) | measured |
| 45 | Jump Game II | 10,000 numbers | Greedy levels (O(n)), DP over jumps (O(n^2)) | measured |
| 46 | Permutations | 6 numbers | Swap in place (O(n * n!)), Try every order (O(n^n * n)) | measured |
| 47 | Permutations II | 7 numbers | Backtrack over counts (O(n * n!)), All orders in a set (O(n * n!)) | not measured: The input is at most 8 numbers. |
| 48 | Rotate Image | 400 cells | Transpose, reverse (O(cells)), Second matrix (O(cells)) | measured |
| 49 | Group Anagrams | 10,000 words | Letter count key (O(n * L)), Compare with each group (O(n^2 * L log L)) | measured |
| 50 | Pow(x, n) | 2,147,483,647 exponent | Repeated squaring (O(log n)), Multiply n times (O(n)) | measured |
| 51 | N-Queens | 8 n | Backtrack with bitmasks (O(n!)), Check every order (O(n! * n)) | not measured: The number of boards does not follow a simple formula. |
| 52 | N-Queens II | 9 queens | Bitmasks (O(n!), pruned), Check permutations (O(n! * n)) | measured |
| 53 | Maximum Subarray | 100,000 numbers | Kadane on a copy (O(n)), Sum from every start (O(n^2)) | measured |
| 54 | Spiral Matrix | 100 cells | Shrinking borders (O(m * n)), Peel and rotate (O(m * n * (m + n))) | not measured: The matrix has at most 100 cells. |
| 55 | Jump Game | 10,000 numbers | Farthest reach (O(n)), Mark reachable (O(n^2)) | measured |
| 56 | Merge Intervals | 10,000 intervals | Sort, extend last (O(n log n)), Merge against all (O(n^2)) | measured |
| 57 | Insert Interval | 10,000 intervals | Copy, merge, copy (O(n)), Merge all pairs (O(n^2)) | measured |
| 58 | Length of Last Word | 9,990 characters | Scan from the end (O(last word)), Scan everything (O(n)) | measured |
| 59 | Spiral Matrix II | 16 rows | Walk and turn (O(n^2)), Rotate and add a row (O(n^3)) | not measured: n is at most 20. |
| 60 | Permutation Sequence | 9 n | Factorial base (O(n^2)), Step through the orders (O(k * n)) | not measured: n is at most 9. |
| 61 | Rotate List | 500 nodes | Close and cut (O(n)), One step at a time (O(n * k)) | measured |
| 62 | Unique Paths | 9 rows | One combination (O(min(m, n))), Recursion (O(2^(m + n))) | not measured: The answer must fit in 32 bits, which keeps both sides small. |
| 63 | Unique Paths II | 100 rows | One DP row (O(m * n)), Plain recursion (O(2^(m + n))) | measured |
| 64 | Minimum Path Sum | 200 rows | One DP row (O(m * n)), Plain recursion (O(2^(m + n))) | measured |
| 65 | Valid Number | 20 characters | One pass with flags (O(n)), Try every split (O(n^2)) | not measured: The input is at most 20 characters. |
| 66 | Plus One | 100 digits | Carry the nines (O(trailing nines)), Rescan for nines (O(n^2)) | measured |
| 67 | Add Binary | 10,000 digits | Carry, reverse once (O(n)), Recompute each carry (O(n^2)) | measured |
| 68 | Text Justification | 300 words | Greedy with divmod (O(total characters)), Add one space at a time (O(lines * width^2)) | measured |
| 69 | Sqrt(x) | 2,147,483,647 value | Binary search (O(log x)), Count up (O(sqrt(x))) | measured |
| 70 | Climbing Stairs | 45 steps | Two variables (O(n)), Plain recursion (O(1.62^n)) | measured |
| 71 | Simplify Path | 2,800 characters | Stack of folders (O(n)), Rebuild the path (O(n^2)) | measured |
| 72 | Edit Distance | 500 characters | One DP row (O(m * n)), Plain recursion (O(3^(m + n))) | measured |
| 73 | Set Matrix Zeroes | 40,000 cells | Markers in place (O(m * n)), Clear per zero (O(m * n * (m + n))) | measured |
| 74 | Search a 2D Matrix | 10,000 cells | Binary search (O(log(m * n))), Check every cell (O(m * n)) | measured |
| 75 | Sort Colors | 300 numbers | Three pointers (O(n)), Bubble sort (O(n^2)) | measured |
| 76 | Minimum Window Substring | 100,000 characters | Sliding window (O(m + n)), Restart the count (O(n^2)) | measured |
| 77 | Combinations | 20 numbers | Backtrack early (O(k * C(n, k))), Build all subsets (O(2^n * n)) | measured |
| 78 | Subsets | 10 numbers | Backtrack (O(n * 2^n)), Grow and remove repeats (O(n^2 * 2^n)) | not measured: The input is at most 10 numbers. |
| 79 | Word Search | 25 cells | Backtrack in place (O(cells * 3^L)), Keep partial paths (O(cells * 3^L)) | not measured: The board is at most 6 by 6. |
| 80 | Remove Duplicates from Sorted Array II | 30,000 numbers | Look two back (O(n)), Count kept values (O(n^2)) | measured |
| 81 | Search in Rotated Sorted Array II | 5,000 numbers | Binary search (O(log n)), Linear scan (O(n)) | measured |
| 82 | Remove Duplicates from Sorted List II | 300 nodes | Skip equal runs (O(n)), Count every value (O(n^2)) | measured |
| 83 | Remove Duplicates from Sorted List | 200 nodes | Skip equal nodes (O(n)), Search kept values (O(n^2)) | measured |
| 84 | Largest Rectangle in Histogram | 100,000 bars | Rising stack (O(n)), Extend every start (O(n^2)) | measured |
| 85 | Maximal Rectangle | 40,000 cells | Histogram stack (O(m * n)), Extend from every corner (O(m^2 * n^2)) | measured |
| 86 | Partition List | 200 nodes | Two lists (O(n)), Bubble values left (O(n^2)) | measured |
| 88 | Merge Sorted Array | 100 numbers | Fill from the back (O(m + n)), Shift and insert (O(m * n)) | measured |
| 89 | Gray Code | 16 bits | XOR formula (O(2^n)), Search a path (O(4^n)) | measured |
| 90 | Subsets II | 10 numbers | Extend the newest (O(n * 2^n)), Build all, use a set (O(n * 2^n)) | not measured: The input is at most 10 numbers. |
| 91 | Decode Ways | 100 digits | Last two counts (O(n)), Plain recursion (O(1.62^n)) | measured |
| 92 | Reverse Linked List II | 500 nodes | One pass (O(n)), Swap from both ends (O(n^2)) | measured |
| 93 | Restore IP Addresses | 12 characters | Three dots (O(1)), Try every three places (O(n^3 * n)) | not measured: An address has at most 12 digits. |
| 94 | Binary Tree Inorder Traversal | 100 nodes | Stack (O(n)), Join lists (O(n * h)) | measured |
| 95 | Unique Binary Search Trees II | 7 n | Share subtrees (O(answers)), Insert every order (O(n * n!)) | not measured: n is at most 8. |
| 96 | Unique Binary Search Trees | 19 n | Catalan formula (O(n)), Try every root (O(3^n)) | measured |
| 97 | Interleaving String | 100 characters | One DP row (O(m * n)), Plain recursion (O(2^(m + n))) | measured |
| 98 | Validate Binary Search Tree | 10,000 nodes | Allowed range (O(n)), Check both subtrees (O(n * h)) | measured |
| 99 | Recover Binary Search Tree | 950 nodes | Morris walk (O(n)), List and bubble sort (O(n^2)) | measured |
| 100 | Same Tree | 100 nodes | Walk together (O(n)), Compare strings (O(n * h)) | measured |
| 101 | Symmetric Tree | 511 nodes | Mirrored pairs (O(n)), Build a mirror (O(n)) | measured |
| 102 | Binary Tree Level Order Traversal | 2,000 nodes | Breadth-first (O(n)), Collect each depth (O(n * h)) | measured |
| 103 | Binary Tree Zigzag Level Order Traversal | 2,000 nodes | Breadth-first (O(n)), Collect each depth (O(n * h)) | measured |
| 104 | Maximum Depth of Binary Tree | 10,000 nodes | Depth-first (O(n)), Search each depth (O(n * h)) | measured |
| 105 | Construct Binary Tree from Preorder and Inorder Traversal | 3,000 nodes | Position map (O(n)), Search and slice (O(n^2)) | measured |
| 106 | Construct Binary Tree from Inorder and Postorder Traversal | 3,000 nodes | Position map (O(n)), Search and slice (O(n^2)) | measured |
| 107 | Binary Tree Level Order Traversal II | 2,000 nodes | Level by level (O(n)), Collect each depth (O(n * h)) | measured |
| 108 | Convert Sorted Array to Binary Search Tree | 10,000 nodes | Indexes only (O(n)), Copy slices (O(n log n)) | measured |
| 109 | Convert Sorted List to Binary Search Tree | 20,000 nodes | Build in order (O(n)), Walk to every middle (O(n log n)) | measured |
| 110 | Balanced Binary Tree | 5,000 nodes | Compute the height once (O(n)), Measure height every time (O(n log n)) | measured |
| 111 | Minimum Depth of Binary Tree | 100,000 nodes | Breadth first (O(n)), Save every path (O(n * h)) | measured |
| 112 | Path Sum | 5,000 nodes | Subtract going down (O(n)), Save every path (O(n * h)) | measured |
| 113 | Path Sum II | 5,000 nodes | One shared path (O(n * h)), Copy every path (O(n * h)) | measured |
| 114 | Flatten Binary Tree to Linked List | 2,000 nodes | Move right subtrees (O(n)), Join preorder lists (O(n^2)) | measured |
| 115 | Distinct Subsequences | 800 characters | One DP row (O(m * n)), Use or skip each letter (O(2^m)) | measured |
| 116 | Populating Next Right Pointers in Each Node | 4,095 nodes | Use the level above (O(n)), Collect each depth (O(n log n)) | measured |
| 117 | Populating Next Right Pointers in Each Node II | 6,000 nodes | Follow next pointers (O(n)), Collect each depth (O(n * h)) | measured |
| 118 | Pascal's Triangle | 30 rows | Row from the row above (O(n^2)), Compute every value (O(n^3)) | measured |
| 119 | Pascal's Triangle II | 33 row | From the value before (O(k)), Recursion per value (O(2^n)) | measured |
| 120 | Triangle | 200 rows | Collapse rows (O(n^2)), Plain recursion (O(2^n)) | measured |
| 121 | Best Time to Buy and Sell Stock | 100,000 prices | Lowest so far (O(n)), Try every pair (O(n^2)) | measured |
| 122 | Best Time to Buy and Sell Stock II | 30,000 prices | Add every rise (O(n)), DP over buy days (O(n^2)) | measured |
| 123 | Best Time to Buy and Sell Stock III | 100,000 prices | Four values (O(n)), Split every day (O(n^2)) | measured |
| 124 | Binary Tree Maximum Path Sum | 30,000 nodes | One recursion (O(n)), Recompute paths (O(n * h)) | measured |
| 125 | Valid Palindrome | 199,998 characters | Two pointers (O(n)), Find letters by counting (O(n^2)) | measured |
| 126 | Word Ladder II | 200 words | Levels with parents (O(n * L^2 + output)), Search whole paths (O(paths * n * L)) | not measured: The number of shortest paths does not follow a simple formula. |
| 127 | Word Ladder | 5,000 words | Search from both ends (O(N * L^2)), Compare whole list (O(N^2 * L)) | measured |
| 128 | Longest Consecutive Sequence | 100,000 numbers | Set lookups (O(n)), Search the list (O(n^2)) | measured |
| 129 | Sum Root to Leaf Numbers | 1,000 nodes | Carry the number (O(n)), Save path strings (O(n * h)) | measured |
| 130 | Surrounded Regions | 40,000 cells | Start at the border (O(m * n)), Search from every O (O((m * n)^2)) | measured |
| 131 | Palindrome Partitioning | 13 characters | Backtrack with a table (O(n * 2^n)), Try every set of cuts (O(n * 2^n)) | not measured: The input is at most 16 characters. |
| 132 | Palindrome Partitioning II | 1,200 characters | Expand every center (O(n^2)), Try every prefix (O(n * 2^n)) | measured |
| 133 | Clone Graph | 100 nodes | Map of copies (O(V + E)), Search a pair list (O(V * E)) | measured |
| 134 | Gas Station | 100,000 stations | Restart when empty (O(n)), Try every start (O(n^2)) | measured |
| 135 | Candy | 20,000 children | Two passes (O(n)), Repeat until stable (O(n^2)) | measured |
| 136 | Single Number | 29,999 numbers | XOR (O(n)), Count every value (O(n^2)) | measured |
| 137 | Single Number II | 29,999 numbers | Bits modulo 3 (O(n)), Count every value (O(n^2)) | measured |
| 138 | Copy List with Random Pointer | 1,000 nodes | Weave copies (O(n)), Search a list (O(n^2)) | measured |
| 139 | Word Break | 300 characters | DP over ends (O(n * M^2)), Plain recursion (O(2^n)) | measured |
| 140 | Word Break II | 20 characters | Remember each start (O(n + output)), Try every set of cuts (O(n * 2^n)) | measured |
| 141 | Linked List Cycle | 10,000 nodes | Slow and fast (O(n)), Search visited list (O(n^2)) | measured |
| 142 | Linked List Cycle II | 10,000 nodes | Slow and fast (O(n)), Search visited nodes (O(n^2)) | measured |
| 143 | Reorder List | 50,000 nodes | Split, reverse, weave (O(n)), Move the last node (O(n^2)) | measured |
| 144 | Binary Tree Preorder Traversal | 100 nodes | Stack (O(n)), Join lists (O(n * h)) | not measured: The input is at most 100 nodes. |
| 145 | Binary Tree Postorder Traversal | 100 nodes | Reversed walk (O(n)), Join lists (O(n * h)) | not measured: The input is at most 100 nodes. |
| 146 | LRU Cache | 79,000 calls | Map and linked list (O(1) per call), Ordered list (O(capacity) per call) | measured |
| 147 | Insertion Sort List | 2,300 nodes | Insertion sort (O(n^2)), Bubble sort (O(n^2)) | measured |
| 148 | Sort List | 25,000 nodes | Merge sort (O(n log n)), Insertion sort (O(n^2)) | measured |
| 149 | Max Points on a Line | 300 points | Count slopes (O(n^2)), Check every line (O(n^3)) | measured |
| 150 | Evaluate Reverse Polish Notation | 9,997 tokens | Stack (O(n)), Replace and restart (O(n^2)) | measured |
| 151 | Reverse Words in a String | 9,999 characters | Split and join (O(n)), Split for every word (O(n * words)) | measured |
| 152 | Maximum Product Subarray | 20,000 numbers | Track max and min (O(n)), Multiply from every start (O(n^2)) | measured |
| 153 | Find Minimum in Rotated Sorted Array | 5,000 numbers | Binary search (O(log n)), Scan the array (O(n)) | measured |
| 154 | Find Minimum in Rotated Sorted Array II | 5,000 numbers | Binary search (O(log n)), Scan every value (O(n)) | measured |
| 155 | Min Stack | 30,000 calls | Minimum with each value (O(1) per call), Scan for minimum (O(n) per call) | measured |
| 160 | Intersection of Two Linked Lists | 30,000 nodes | Two walkers switch (O(m + n)), Check every pair (O(m * n)) | measured |
| 162 | Find Peak Element | 1,000 numbers | Binary search (O(log n)), Walk to the peak (O(n)) | measured |
| 165 | Compare Version Numbers | 500 characters | Read number by number (O(m + n)), Split again for every part (O(n^2)) | measured |
| 167 | Two Sum II - Input Array Is Sorted | 29,999 numbers | Two pointers (O(n)), Try every pair (O(n^2)) | measured |
| 168 | Excel Sheet Column Title | 2,147,483,647 column | Base 26 digits (O(log n)), Count through all titles (O(n)) | measured |
| 169 | Majority Element | 50,000 numbers | Voting (O(n)), Count each value (O(n^2)) | measured |
| 171 | Excel Sheet Column Number | 300 characters | Read as base 26 (O(n)), Count through all titles (O(answer)) | not measured: The input is at most 7 letters. |
| 172 | Factorial Trailing Zeroes | 10,000 value | Count fives (O(log n)), Compute the factorial (O(n^2 log n)) | measured |
| 173 | Binary Search Tree Iterator | 50,000 nodes | Left spine stack (O(1) per call), Scan the tree (O(n) per call) | measured |
| 179 | Largest Number | 100 numbers | Sort by joined order (O(n log n)), Bubble sort (O(n^2)) | measured |
| 187 | Repeated DNA Sequences | 100,000 characters | Set of windows (O(n)), Search the rest (O(n^2)) | measured |
| 188 | Best Time to Buy and Sell Stock IV | 1,000 prices | Values per trade (O(n * k)), Try every buy day (O(n^2 * k)) | measured |
| 189 | Rotate Array | 100,000 numbers | Three reversals (O(n)), Shift k times (O(n * k)) | measured |
| 190 | Reverse Bits | 2,147,483,646 value | Swap halves (O(1)), Through a string (O(32)) | not measured: The input is a single 32-bit number. |
| 191 | Number of 1 Bits | 1,073,741,824 value | Remove lowest bit (O(set bits)), Test 32 positions (O(32)) | not measured: The input is a single 32-bit number. |
| 198 | House Robber | 100 houses | Two variables (O(n)), Plain recursion (O(1.62^n)) | measured |
| 199 | Binary Tree Right Side View | 100 nodes | Right side first (O(n)), Collect each depth (O(n * h)) | measured |
| 200 | Number of Islands | 69,000 cells | Flood fill (O(m * n)), Search a visited list (O((m * n)^2)) | measured |
| 201 | Bitwise AND of Numbers Range | 1,073,741,823 numbers in range | Common prefix (O(log n)), AND everything (O(n)) | measured |
| 202 | Happy Number | 2,147,483,647 value | Cycle detection (O(log n)), Fixed 1000 rounds (O(log n)) | not measured: The input is a single number. |
| 203 | Remove Linked List Elements | 10,000 nodes | Unlink in one pass (O(n)), Restart after each removal (O(n^2)) | measured |
| 204 | Count Primes | 4,700,000 n | Sieve (O(n log log n)), Trial division (O(n * sqrt(n))) | measured |
| 205 | Isomorphic Strings | 50,000 characters | Two maps (O(n)), Check every pair (O(n^2)) | measured |
| 206 | Reverse Linked List | 4,000 nodes | Flip each pointer (O(n)), Insert at the front (O(n^2)) | measured |
| 207 | Course Schedule | 2,000 courses | In-degrees (O(V + E)), Rescan pairs (O(V * E)) | measured |
| 208 | Implement Trie (Prefix Tree) | 16,000 calls | Nested dictionaries (O(L) per call), Scan the word list (O(N * L) per call) | measured |
| 209 | Minimum Size Subarray Sum | 100,000 numbers | Shrinking window (O(n)), Extend every start (O(n^2)) | measured |
| 210 | Course Schedule II | 2,000 courses | In-degrees (O(V + E)), Rescan pairs (O(V * E)) | measured |
| 211 | Design Add and Search Words Data Structure | 10,000 calls | Trie (O(L) per call), Compare every word (O(N * L) per call) | measured |
| 212 | Word Search II | 1,000 words | Trie with pruning (O(total characters + cells * 4^L)), Search per word (O(words * cells * 3^L)) | measured |
| 213 | House Robber II | 100 houses | Two passes (O(n)), Plain recursion (O(1.62^n)) | measured |
| 215 | Kth Largest Element in an Array | 100,000 numbers | Quickselect (O(n) average), Remove the maximum (O(n * k)) | measured |
| 216 | Combination Sum III | 5 numbers to pick | Stop when too large (O(C(9, k))), Try every sequence (O(9^k)) | not measured: There are only nine digits to pick from. |
| 217 | Contains Duplicate | 100,000 numbers | Set (O(n)), Compare every pair (O(n^2)) | measured |
| 219 | Contains Duplicate II | 100,000 numbers | Last index map (O(n)), Check next k (O(n * k)) | measured |
| 221 | Maximal Square | 90,000 cells | DP on corners (O(m * n)), Grow each square (O((m * n)^2)) | measured |
| 222 | Count Complete Tree Nodes | 50,000 nodes | Perfect subtrees (O(log^2 n)), Visit every node (O(n)) | measured |
| 224 | Basic Calculator | 299,994 characters | Stack of totals (O(n)), Rebuild the string (O(n^2)) | measured |
| 225 | Implement Stack using Queues | 99 calls | One rotated queue (O(n)), Two queues (O(n)) | not measured: There are at most 100 calls. |
| 226 | Invert Binary Tree | 100 nodes | Swap children (O(n)), Collect each depth (O(n * h)) | measured |
| 227 | Basic Calculator II | 300,000 characters | Hold the last product (O(n)), Replace three tokens (O(n^2)) | measured |
| 228 | Summary Ranges | 20 numbers | One pass (O(n)), Search neighbours (O(n^2)) | not measured: The list has at most 20 numbers. |
| 229 | Majority Element II | 50,000 numbers | Two candidates (O(n)), Count every value (O(n^2)) | measured |
| 230 | Kth Smallest Element in a BST | 10,000 nodes | Stop at k (O(h + k)), Remove minimum k times (O(n * k)) | measured |
| 231 | Power of Two | 2,147,483,647 value | One bit test (O(1)), Multiply by two (O(log n)) | not measured: The input is a single number. |
| 232 | Implement Queue using Stacks | 99 calls | Move only when empty (O(1) per call), Move for each push (O(n) per call) | not measured: There are at most 100 calls. |
| 234 | Palindrome Linked List | 100,000 nodes | Reverse the second half (O(n)), Walk to each mirror (O(n^2)) | measured |
| 235 | Lowest Common Ancestor of a Binary Search Tree | 100,000 nodes | Walk down to the split (O(h)), Search the whole tree (O(n)) | measured |
| 236 | Lowest Common Ancestor of a Binary Tree | 3,000 nodes | One recursion (O(n)), Search every subtree (O(n * h)) | measured |
| 237 | Delete Node in a Linked List | 1,000 nodes | Copy the next node (O(1)), Shift every value (O(n)) | measured |
| 238 | Product of Array Except Self | 99,999 numbers | Prefix and suffix (O(n)), Multiply the others (O(n^2)) | measured |
| 239 | Sliding Window Maximum | 100,000 numbers | Falling deque (O(n)), Maximum of every window (O(n * k)) | measured |
| 240 | Search a 2D Matrix II | 90,000 cells | Staircase walk (O(m + n)), Check every cell (O(m * n)) | measured |
| 241 | Different Ways to Add Parentheses | 10 numbers | Remember each part (O(answers)), Split without memory (O(n * answers)) | not measured: The expression has at most 10 numbers. |
| 242 | Valid Anagram | 50,000 letters | Count letters (O(n)), Cross off letters (O(n^2)) | measured |
| 257 | Binary Tree Paths | 100 nodes | One shared path (O(n * h)), Return lists of paths (O(n * h)) | measured |
| 258 | Add Digits | 2,147,483,647 value | Remainder by 9 (O(1)), Sum the digits (O(log n)) | not measured: The input is a single number. |
| 260 | Single Number III | 30,000 numbers | XOR and split by a bit (O(n)), Count every value (O(n^2)) | measured |
| 263 | Ugly Number | 2,147,483,647 value | Divide out 2, 3, 5 (O(log n)), Factor fully (O(sqrt(n))) | not measured: The input is a single number. |
| 264 | Ugly Number II | 1,690 n | Three pointers (O(n)), Test every number (O(answer)) | measured |
| 268 | Missing Number | 10,000 numbers | Compare the sums (O(n)), Search every number (O(n^2)) | measured |
| 273 | Integer to English Words | 1,999,999,999 value | Three digits at a time (O(log n)), Subtract one unit at a time (O(sum of leading digits)) | not measured: The input is a single number. |
| 274 | H-Index | 5,000 papers | Count by citations (O(n)), Test every h (O(n^2)) | measured |
| 278 | First Bad Version | 2,147,483,647 versions | Binary search (O(log n)), Check one by one (O(n)) | measured |
| 279 | Perfect Squares | 10,000 n | Number theory (O(sqrt(n))), DP over all numbers (O(n * sqrt(n))) | measured |
| 283 | Move Zeroes | 10,000 numbers | Swap into the next slot (O(n)), Bubble zeros right (O(n^2)) | measured |
| 287 | Find the Duplicate Number | 100,000 numbers | Cycle detection (O(n)), Compare every pair (O(n^2)) | measured |
| 289 | Game of Life | 625 cells | Second bit (O(m * n)), List of live cells (O((m * n)^2)) | measured |
| 290 | Word Pattern | 300 words | Two maps (O(n)), Compare every pair (O(n^2)) | measured |
| 292 | Nim Game | 2,147,483,647 stones | Multiple of 4 (O(1)), DP over every heap (O(n)) | measured |
| 295 | Find Median from Data Stream | 25,000 numbers | Two heaps (O(log n) per add), Sort for each median (O(n log n) per median) | measured |
| 297 | Serialize and Deserialize Binary Tree | 10,000 nodes | Text and an iterator (O(n)), Remove the first item (O(n^2)) | measured |
| 299 | Bulls and Cows | 1,000 digits | One balance per digit (O(n)), Remove from a list (O(n^2)) | measured |
| 300 | Longest Increasing Subsequence | 2,500 numbers | Smallest tails (O(n log n)), DP over earlier (O(n^2)) | measured |
| 301 | Remove Invalid Parentheses | 14 characters | Remove only what is needed (O(2^n)), Test every subset (O(n * 2^n)) | not measured: The input is at most 25 characters. |
| 303 | Range Sum Query - Immutable | 10,000 calls | Prefix sums (O(1) per call), Add the range each time (O(n) per call) | measured |
| 304 | Range Sum Query 2D - Immutable | 10,000 calls | 2D prefix sums (O(1) per call), Add every cell each time (O(m * n) per call) | measured |
| 309 | Best Time to Buy and Sell Stock with Cooldown | 5,000 days | Three states (O(n)), Try all choices (O(1.75^n)) | measured |
| 310 | Minimum Height Trees | 20,000 nodes | Peel the leaves (O(n)), Measure every height (O(n^2)) | measured |
| 312 | Burst Balloons | 160 balloons | Last balloon DP (O(n^3)), Try every first balloon (O(n!)) | measured |
| 315 | Count of Smaller Numbers After Self | 100,000 numbers | Merge sort count (O(n log n)), Compare every pair (O(n^2)) | measured |
| 316 | Remove Duplicate Letters | 10,000 letters | Greedy stack (O(n)), Pick the smallest letter (O(n * alphabet)) | measured |
| 322 | Coin Change | 10,000 amount | Bottom-up DP (O(amount * coins)), Plain recursion (O(coins^amount)) | measured |
| 326 | Power of Three | 1,162,261,467 value | Divide 3^19 (O(1)), Multiply by three (O(log n)) | not measured: The input is a single number. |
| 328 | Odd Even Linked List | 10,000 nodes | Relink in one pass (O(n)), Walk from the head (O(n^2)) | measured |
| 329 | Longest Increasing Path in a Matrix | 10,000 cells | Peel in order (O(m * n)), Search without memory (O(4^side)) | measured |
| 332 | Reconstruct Itinerary | 299 tickets | Hierholzer (O(E log E)), Backtrack (O(n!)) | measured |
| 334 | Increasing Triplet Subsequence | 500,000 numbers | Two smallest values (O(n)), Look left and right (O(n^2)) | measured |
| 337 | House Robber III | 8,191 nodes | Two values per node (O(n)), Recursion without memory (O(n^1.7)) | measured |
| 338 | Counting Bits | 100,000 n | Reuse half the number (O(n)), Count bits each time (O(n log n)) | measured |
| 341 | Flatten Nested List Iterator | 500 items | Stack of items (O(1) per call), Walk from the start (O(n) per call) | measured |
| 342 | Power of Four | 1,073,741,824 value | Bit test (O(1)), Multiply by four (O(log n)) | not measured: The input is a single number. |
| 343 | Integer Break | 58 n | Use threes (O(log n)), Try every first part (O(2^n)) | measured |
| 344 | Reverse String | 100,000 characters | Swap from both ends (O(n)), Shift the last to its place (O(n^2)) | measured |
| 345 | Reverse Vowels of a String | 300,000 characters | Two pointers (O(n)), Take from a reversed list (O(n^2)) | measured |
| 347 | Top K Frequent Elements | 100,000 numbers | Buckets by count (O(n)), Count with full scans (O(n * distinct)) | measured |
| 349 | Intersection of Two Arrays | 1,000 numbers | Two sets (O(m + n)), Search the other list (O(m * n)) | measured |
| 350 | Intersection of Two Arrays II | 340 numbers | Count one list (O(m + n)), Remove from a copy (O(m * n)) | measured |
| 367 | Valid Perfect Square | 2,147,483,647 value | Binary search (O(log n)), Try every root (O(sqrt(n))) | measured |
| 368 | Largest Divisible Subset | 1,000 numbers | Sort, DP with links (O(n^2)), Take or skip (O(2^n)) | measured |
| 371 | Sum of Two Integers | 1,000 value | XOR and carry (O(1)), One unit at a time (O(|b|)) | measured |
| 373 | Find K Pairs with Smallest Sums | 10,000 numbers | Heap of next pairs (O(k log k)), Sort every pair (O(m * n * log(m * n))) | measured |
| 374 | Guess Number Higher or Lower | 2,147,483,647 n | Binary search (O(log n)), Guess in order (O(n)) | measured |
| 377 | Combination Sum IV | 1,000 target | DP over totals (O(target * n)), Plain recursion (O(1.7^target)) | measured |
| 378 | Kth Smallest Element in a Sorted Matrix | 90,000 cells | Binary search the value (O(n log(max - min))), Remove the minimum k times (O(n^2 * k)) | measured |
| 380 | Insert Delete GetRandom O(1) | 100,000 calls | List plus map (O(1) per call), Plain list (O(n) per call) | measured |
| 383 | Ransom Note | 100,000 letters | Count letters (O(m + n)), Remove from a list (O(m * n)) | measured |
| 386 | Lexicographical Numbers | 50,000 n | Step to the next (O(n)), Insert each number (O(n^2)) | measured |
| 387 | First Unique Character in a String | 100,000 letters | Count letters (O(n)), Compare every pair (O(n^2)) | measured |
| 389 | Find the Difference | 1,000 letters | XOR all letters (O(n)), Count with full scans (O(n^2)) | measured |
| 392 | Is Subsequence | 10,000 characters | One walk (O(n)), Common subsequence table (O(m * n)) | measured |
| 394 | Decode String | 30 characters | Stack of parts (O(output)), Replace the innermost (O(output * depth)) | not measured: The input is at most 30 characters. |
| 399 | Evaluate Division | 20 equations | Union-find (O(E + Q)), Rescan equations (O(Q * V * E)) | not measured: There are at most 20 equations. |
| 402 | Remove K Digits | 100,000 digits | Rising stack (O(n)), Remove one digit, k times (O(n * k)) | measured |
| 404 | Sum of Left Leaves | 1,000 nodes | Tell each child its side (O(n)), Save path texts (O(n * h)) | measured |
| 406 | Queue Reconstruction by Height | 2,000 people | Tallest first (O(n^2)), Pick who fits next (O(n^3)) | measured |
| 409 | Longest Palindrome | 2,000 letters | Count pairs (O(n)), Remove from a list (O(n * alphabet)) | measured |
| 410 | Split Array Largest Sum | 1,000 numbers | Binary search the sum (O(n log(sum))), DP over the last cut (O(n^2 * k)) | measured |
| 412 | Fizz Buzz | 10,000 n | Test 15, 3, 5 (O(n)), Search lists of multiples (O(n^2)) | measured |
| 413 | Arithmetic Slices | 5,000 numbers | Count slices ending here (O(n)), Extend every start (O(n^2)) | measured |
| 414 | Third Maximum Number | 10,000 numbers | Keep three values (O(n)), Search, then sort (O(n^2)) | measured |
| 415 | Add Strings | 10,000 digits | Add from the right (O(n)), Recompute every carry (O(n^2)) | measured |
| 416 | Partition Equal Subset Sum | 200 numbers | Bitset of sums (O(n * sum)), Take or skip (O(2^n)) | measured |
| 417 | Pacific Atlantic Water Flow | 16,000 cells | Climb from both oceans (O(m * n)), Flow from every cell (O((m * n)^2)) | measured |
| 424 | Longest Repeating Character Replacement | 100,000 characters | Sliding window (O(n)), Extend every start (O(n^2)) | measured |
| 427 | Construct Quad Tree | 4,096 cells | Merge equal leaves (O(cells)), Copy and scan (O(cells * log(cells))) | measured |
| 429 | N-ary Tree Level Order Traversal | 10,000 nodes | Level by level (O(n)), Collect each depth (O(n * h)) | measured |
| 430 | Flatten a Multilevel Doubly Linked List | 1,000 nodes | Splice child lists (O(n)), Join lists of nodes (O(n^2)) | measured |
| 433 | Minimum Genetic Mutation | 10 genes | Breadth-first (O(B * L)), Try every path (O(B!)) | not measured: The bank holds at most 10 genes. |
| 435 | Non-overlapping Intervals | 25,000 intervals | Sort by end (O(n log n)), Longest chain DP (O(n^2)) | measured |
| 437 | Path Sum III | 1,000 nodes | Prefix sums on the path (O(n)), Search from every node (O(n * h)) | measured |
| 438 | Find All Anagrams in a String | 30,000 characters | Fixed window counts (O(n)), Sort every window (O(n * m log m)) | measured |
| 441 | Arranging Coins | 2,147,483,647 coins | Square root formula (O(1)), Build row by row (O(sqrt(n))) | measured |
| 442 | Find All Duplicates in an Array | 100,000 numbers | Mark by sign (O(n)), Compare with earlier ones (O(n^2)) | measured |
| 443 | String Compression | 2,000 characters | Read and write pointers (O(n)), Shift after every run (O(n^2)) | measured |
| 445 | Add Two Numbers II | 100 digits | Two stacks (O(m + n)), Walk to each digit (O(n^2)) | not measured: The input is at most 100 digits. |
| 448 | Find All Numbers Disappeared in an Array | 100,000 numbers | Mark by sign (O(n)), Search every number (O(n^2)) | measured |
| 450 | Delete Node in a BST | 10,000 nodes | Move the left subtree (O(h)), Rebuild the tree (O(n)) | measured |
| 451 | Sort Characters By Frequency | 500,000 characters | Count and write blocks (O(n)), Take the most common (O(n * alphabet)) | measured |
| 452 | Minimum Number of Arrows to Burst Balloons | 85,000 balloons | Sort by end (O(n log n)), Rescan after each shot (O(n^2)) | measured |
| 454 | 4Sum II | 200 numbers | Count sums of two (O(n^2)), Try all four (O(n^4)) | measured |
| 455 | Assign Cookies | 30,000 children | Sort both (O(n log n)), Search for every cookie (O(m * n)) | measured |
| 459 | Repeated Substring Pattern | 10,000 characters | KMP failure table (O(n)), Try every block length (O(n^2)) | measured |
| 461 | Hamming Distance | 1,073,741,824 value | XOR and clear bits (O(set bits)), Compare binary texts (O(32)) | not measured: The input is a single number. |
| 463 | Island Perimeter | 10,000 cells | Count shared sides (O(m * n)), Search a list of cells (O((m * n)^2)) | measured |
| 476 | Number Complement | 2,147,483,646 value | XOR with a mask (O(1)), Flip the binary text (O(log n)) | not measured: The input is a single number. |
| 485 | Max Consecutive Ones | 100,000 numbers | Running count (O(n)), Extend every start (O(n^2)) | measured |
| 494 | Target Sum | 20 numbers | Count subset sums (O(n * sum)), Try both signs (O(2^n)) | measured |
| 496 | Next Greater Element I | 770 numbers | Stack and map (O(m + n)), Find and scan right (O(m * n)) | measured |
| 498 | Diagonal Traverse | 10,000 cells | Walk the diagonals (O(m * n)), Scan for each diagonal (O(m * n * (m + n))) | measured |
| 501 | Find Mode in Binary Search Tree | 10,000 nodes | In-order runs (O(n)), Count every value (O(n^2)) | measured |
| 502 | IPO | 51,000 projects | Sort and heap (O(n log n)), Scan every pick (O(n * k)) | measured |
| 503 | Next Greater Element II | 10,000 numbers | Stack, read twice (O(n)), Look around the circle (O(n^2)) | measured |
| 506 | Relative Ranks | 10,000 athletes | Sort the indexes (O(n log n)), Count higher scores (O(n^2)) | measured |
| 507 | Perfect Number | 100,000,000 value | Divisors in pairs (O(sqrt(n))), Test every number (O(n)) | measured |
| 509 | Fibonacci Number | 22 n | Two variables (O(n)), Plain recursion (O(1.62^n)) | not measured: n is at most 30. |
| 513 | Find Bottom Left Tree Value | 7,300 nodes | Breadth first (O(n)), Collect each depth (O(n * h)) | measured |
| 515 | Find Largest Value in Each Tree Row | 7,300 nodes | One maximum per depth (O(n)), Collect each depth (O(n * h)) | measured |
| 516 | Longest Palindromic Subsequence | 800 characters | One DP row (O(n^2)), Recursion on both ends (O(2^n)) | measured |
| 518 | Coin Change II | 5,000 amount | One coin at a time (O(amount * coins)), Recursion (O(amount^coins)) | measured |
| 520 | Detect Capital | 100 characters | Count capitals (O(n)), Compare every pair (O(n^2)) | measured |
| 523 | Continuous Subarray Sum | 100,000 numbers | Prefix remainders (O(n)), Sum from every start (O(n^2)) | measured |
| 525 | Contiguous Array | 100,000 numbers | First place of a balance (O(n)), Extend every start (O(n^2)) | measured |
| 530 | Minimum Absolute Difference in BST | 9,999 nodes | Inorder neighbours (O(n)), Compare every pair (O(n^2)) | measured |
| 532 | K-diff Pairs in an Array | 10,000 numbers | Count values (O(n)), Collect pairs in a set (O(n^2)) | measured |
| 538 | Convert BST to Greater Tree | 10,000 nodes | Running sum from the right (O(n)), Sum greater values (O(n^2)) | measured |
| 540 | Single Element in a Sorted Array | 99,999 numbers | Binary search on pairs (O(log n)), XOR everything (O(n)) | measured |
| 542 | 01 Matrix | 10,000 cells | Breadth first from zeros (O(m * n)), Check every zero (O((m * n)^2)) | measured |
| 543 | Diameter of Binary Tree | 10,000 nodes | Return depth, keep best (O(n)), Measure depth every time (O(n * h)) | measured |
| 547 | Number of Provinces | 40,000 cells | Depth first (O(n^2)), Spread the smallest label (O(n^3)) | measured |
| 557 | Reverse Words in a String III | 38,000 characters | Split, reverse, join (O(n)), Add to the front (O(n^2)) | measured |
| 559 | Maximum Depth of N-ary Tree | 10,000 nodes | Count the levels (O(n)), Copy every path (O(n * h)) | measured |
| 560 | Subarray Sum Equals K | 20,000 numbers | Prefix sums in a map (O(n)), Sum from every start (O(n^2)) | measured |
| 561 | Array Partition | 20,000 numbers | Counting sort (O(n + range)), Remove the two smallest (O(n^2)) | measured |
| 566 | Reshape the Matrix | 10,000 cells | Flatten and cut (O(m * n)), Remove from the front (O((m * n)^2)) | measured |
| 567 | Permutation in String | 10,000 characters | Fixed window counts (O(n)), Sort every window (O(n * m log m)) | measured |
| 572 | Subtree of Another Tree | 2,000 nodes | Text and KMP (O(m + n)), Compare at every node (O(m * n)) | measured |
| 575 | Distribute Candies | 10,000 candies | Set of kinds (O(n)), Search a list (O(n^2)) | measured |
| 581 | Shortest Unsorted Continuous Subarray | 10,000 numbers | Running max and min (O(n)), Compare every pair (O(n^2)) | measured |
| 583 | Delete Operation for Two Strings | 500 characters | One DP row (O(m * n)), Delete from either word (O(2^(m + n))) | measured |
| 589 | N-ary Tree Preorder Traversal | 10,000 nodes | Stack (O(n)), Join lists (O(n * h)) | measured |
| 590 | N-ary Tree Postorder Traversal | 10,000 nodes | Reversed walk (O(n)), Join lists (O(n * h)) | measured |
| 594 | Longest Harmonious Subsequence | 20,000 numbers | Count values (O(n)), Scan for each value (O(n^2)) | measured |
| 605 | Can Place Flowers | 20,000 places | Greedy from the left (O(n)), Rescan for each flower (O(n^2)) | measured |
| 606 | Construct String from Binary Tree | 10,000 nodes | Collect and join once (O(n)), Copy pieces at every node (O(n * h)) | measured |
| 617 | Merge Two Binary Trees | 2,000 nodes | Add into the first tree (O(min(m, n))), Map of path texts (O((m + n) * h)) | measured |
| 621 | Task Scheduler | 10,000 tasks | Formula (O(n)), Simulate every interval (O(time * 26 log 26)) | measured |
| 622 | Design Circular Queue | 3,000 calls | Ring buffer (O(1) per call), Copy a list each time (O(k) per call) | measured |
| 628 | Maximum Product of Three Numbers | 10,000 numbers | Largest three, smallest two (O(n)), Try every triple (O(n^3)) | measured |
| 633 | Sum of Square Numbers | 2,147,483,644 c | Two pointers (O(sqrt(c))), Try every pair (O(c)) | measured |
| 637 | Average of Levels in Binary Tree | 6,900 nodes | Breadth-first (O(n)), Collect each depth (O(n * h)) | measured |
| 643 | Maximum Average Subarray I | 100,000 numbers | Slide the window sum (O(n)), Sum every window (O(n * k)) | measured |
| 645 | Set Mismatch | 10,000 numbers | Mark by sign (O(n)), Count every number (O(n^2)) | measured |
| 647 | Palindromic Substrings | 1,000 characters | Manacher (O(n)), Test every substring (O(n^3)) | measured |
| 653 | Two Sum IV - Input is a BST | 3,000 nodes | Set (O(n)), Compare every pair (O(n^2)) | measured |
| 654 | Maximum Binary Tree | 1,000 numbers | Falling stack (O(n)), Find maximum and slice (O(n^2)) | measured |
| 657 | Robot Return to Origin | 20,000 moves | Count directions (O(n)), Count for every move (O(n^2)) | measured |
| 658 | Find K Closest Elements | 10,000 numbers | Binary search the window (O(log(n - k) + k)), Take the closest k times (O(n * k)) | measured |
| 662 | Maximum Width of Binary Tree | 3,000 nodes | Number each position (O(n)), Path text per node (O(n * h)) | measured |
| 670 | Maximum Swap | 98,765,432 value | Last place of each digit (O(d)), Try every swap (O(d^3)) | not measured: The input is a single number. |
| 673 | Number of Longest Increasing Subsequence | 2,000 numbers | Fenwick tree (O(n log n)), DP over earlier values (O(n^2)) | measured |
| 678 | Valid Parenthesis String | 100 characters | Lowest and highest open (O(n)), Try all three meanings (O(3^stars)) | measured |
| 680 | Valid Palindrome II | 100,000 characters | Skip on a mismatch (O(n)), Remove each letter (O(n^2)) | measured |
| 682 | Baseball Game | 1,000 operations | Stack of scores (O(n)), Rebuild for each cancel (O(n^2)) | measured |
| 684 | Redundant Connection | 1,000 nodes | Union-find (O(n * a(n))), Search for a path (O(n^2)) | measured |
| 692 | Top K Frequent Words | 500 words | Count and sort (O(n + d log d)), Count with full scans (O(n * d)) | measured |
| 695 | Max Area of Island | 2,500 cells | Flood fill once (O(m * n)), Fill from every cell (O((m * n)^2)) | measured |
| 700 | Search in a Binary Search Tree | 5,000 nodes | Go left or right (O(h)), Search the whole tree (O(n)) | measured |
| 701 | Insert into a Binary Search Tree | 10,000 nodes | Walk to the empty place (O(h)), Rebuild the tree (O(n)) | measured |
| 703 | Kth Largest Element in a Stream | 10,000 calls | Heap of k values (O(log k) per call), Sort after every add (O(n log n) per call) | measured |
| 704 | Binary Search | 10,000 numbers | Binary search (O(log n)), Linear scan (O(n)) | measured |
| 705 | Design HashSet | 10,000 calls | Buckets (O(1) per call), One plain list (O(n) per call) | measured |
| 706 | Design HashMap | 10,000 calls | Buckets (O(1) per call), One list of pairs (O(n) per call) | measured |
| 707 | Design Linked List | 2,000 calls | Doubly linked (O(min(i, n - i)) per call), Singly linked (O(n) per call) | measured |
| 709 | To Lower Case | 100 characters | Convert and join once (O(n)), Search the alphabet (O(26 * n)) | measured |
| 713 | Subarray Product Less Than K | 30,000 numbers | Shrinking window (O(n)), Multiply from every start (O(n^2)) | measured |
| 714 | Best Time to Buy and Sell Stock with Transaction Fee | 50,000 days | Two states (O(n)), Try every buy day (O(n^2)) | measured |
| 718 | Maximum Length of Repeated Subarray | 800 numbers | One DP row (O(m * n)), Extend every pair (O(m * n * min(m, n))) | measured |
| 721 | Accounts Merge | 1,000 accounts | Union-find (O(total * log)), Merge until stable (O(n^2 * emails)) | measured |
| 724 | Find Pivot Index | 10,000 numbers | Running left sum (O(n)), Sum both sides (O(n^2)) | measured |
| 729 | My Calendar I | 1,000 calls | Binary search (O(log n) per call), Check every booking (O(n) per call) | measured |
| 733 | Flood Fill | 2,500 cells | Depth first (O(m * n)), Scan until stable (O(m * n * (m + n))) | measured |
| 735 | Asteroid Collision | 10,000 asteroids | Stack (O(n)), Find one, start again (O(n^2)) | measured |
| 739 | Daily Temperatures | 100,000 days | Stack of waiting days (O(n)), Scan forward (O(n^2)) | measured |
| 740 | Delete and Earn | 10,000 numbers | House robber on values (O(n + max)), Take or skip (O(1.62^distinct * n)) | measured |
| 743 | Network Delay Time | 77 nodes | Dijkstra (O(E log V)), Bellman-Ford (O(V * E)) | measured |
| 744 | Find Smallest Letter Greater Than Target | 10,000 letters | Binary search (O(log n)), Linear scan (O(n)) | measured |
| 746 | Min Cost Climbing Stairs | 1,000 steps | Last two costs (O(n)), Plain recursion (O(1.62^n)) | measured |
| 752 | Open the Lock | 500 dead ends | Search from both ends (O(codes)), One-sided search (O(codes * dead ends)) | not measured: There are always 10,000 codes to search. |
| 763 | Partition Labels | 500 characters | Last place of each letter (O(n)), Test every cut (O(n^2)) | measured |
| 766 | Toeplitz Matrix | 400 cells | Compare upper left (O(m * n)), Compare whole diagonals (O((m * n)^2)) | not measured: The matrix is at most 20 by 20. |
| 767 | Reorganize String | 500 letters | Fill even places first (O(n)), Recount for every letter (O(n^2)) | measured |
| 771 | Jewels and Stones | 50 stones | Set of jewels (O(m + n)), Compare every pair (O(m * n)) | not measured: The input is at most 50 characters. |
| 784 | Letter Case Permutation | 12 characters | Extend every word (O(n * 2^n)), Try both cases (O(n * 2^n)) | not measured: The input is at most 12 characters. |
| 785 | Is Graph Bipartite? | 100 nodes | Color with two colors (O(V + E)), Try every split (O(2^V * E)) | measured |
| 787 | Cheapest Flights Within K Stops | 80 cities | Bellman-Ford (O(k * E)), Try every route (O(2^n * E)) | measured |
| 791 | Custom Sort String | 200 letters | Count letters (O(n)), Bubble sort (O(n^2)) | not measured: The input is at most 200 characters. |
| 796 | Rotate String | 100 characters | KMP on the doubled text (O(n)), Try every shift (O(n^2)) | measured |
| 797 | All Paths From Source to Target | 12 nodes | One shared path (O(n * 2^n)), Test every subset (O(n * 2^n)) | not measured: The input is at most 15 nodes. |
| 802 | Find Eventual Safe States | 10,000 nodes | Color search (O(V + E)), Rescan until stable (O(V * (V + E))) | measured |
| 804 | Unique Morse Code Words | 100 words | Set of translations (O(total characters)), Compare every pair (O(n^2 * L)) | measured |
| 819 | Most Common Word | 1,000 characters | Split and count (O(n)), Count with full scans (O(n^2)) | measured |
| 827 | Making A Large Island | 32,000 cells | Label islands (O(n^2)), Try every zero (O(n^4)) | measured |
| 832 | Flipping an Image | 400 cells | Swap and invert in place (O(n^2)), Insert at the front (O(n^3)) | not measured: The image is at most 20 by 20. |
| 841 | Keys and Rooms | 1,000 rooms | Depth first (O(V + E)), Rescan all rooms (O(V * (V + E))) | measured |
| 844 | Backspace String Compare | 200 characters | Compare from the end (O(m + n)), Look ahead for each letter (O(n^2)) | measured |
| 846 | Hand of Straights | 10,000 cards | Count, smallest first (O(n log n)), Remove from a list (O(n^2)) | measured |
| 852 | Peak Index in a Mountain Array | 100,000 numbers | Binary search the slope (O(log n)), Walk to the top (O(n)) | measured |
| 853 | Car Fleet | 100,000 cars | Sort by position (O(n log n)), Compare every pair (O(n^2)) | measured |
| 860 | Lemonade Change | 100,000 customers | Count the bills (O(n)), Replay every customer (O(n^2)) | measured |
| 863 | All Nodes Distance K in Binary Tree | 500 nodes | Parent links and search (O(n)), Compare every path (O(n * h)) | measured |
| 867 | Transpose Matrix | 14,400 cells | Read column by column (O(m * n)), Rebuild rows every time (O(m * n * (m + n))) | measured |
| 872 | Leaf-Similar Trees | 200 nodes | Two leaf generators (O(m + n)), Join leaf lists (O(n * h)) | measured |
| 875 | Koko Eating Bananas | 10,000 piles | Binary search the speed (O(n log(max pile))), Try every speed (O(n * max pile)) | measured |
| 876 | Middle of the Linked List | 100 nodes | Slow and fast (O(n)), Count from every node (O(n^2)) | measured |
| 881 | Boats to Save People | 50,000 people | Sort, pair the ends (O(n log n)), Search the best partner (O(n^2)) | measured |
| 884 | Uncommon Words from Two Sentences | 200 characters | Count all words (O(m + n)), Count with full scans (O((m + n)^2)) | measured |
| 896 | Monotonic Array | 100,000 numbers | One pass, two flags (O(n)), Compare every pair (O(n^2)) | measured |
| 901 | Online Stock Span | 10,000 calls | Stack of spans (O(1) per call), Walk back every time (O(n) per call) | measured |
| 904 | Fruit Into Baskets | 100,000 trees | Sliding window (O(n)), Extend every start (O(n^2)) | measured |
| 905 | Sort Array By Parity | 5,000 numbers | Swap evens forward (O(n)), Bubble evens forward (O(n^2)) | measured |
| 907 | Sum of Subarray Minimums | 30,000 numbers | Stack of ranges (O(n)), Extend every start (O(n^2)) | measured |
| 909 | Snakes and Ladders | 400 squares | Breadth-first (O(squares)), Relax until stable (O(squares^2)) | measured |
| 912 | Sort an Array | 20,000 numbers | Merge sort (O(n log n)), Bubble sort (O(n^2)) | measured |
| 918 | Maximum Sum Circular Subarray | 30,000 numbers | Maximum and minimum (O(n)), Sum around the circle (O(n^2)) | measured |
| 921 | Minimum Add to Make Parentheses Valid | 1,000 brackets | Count unmatched (O(n)), Remove pairs (O(n^2)) | measured |
| 929 | Unique Email Addresses | 100 emails | Normalize into a set (O(total characters)), Search a list (O(n^2 * L)) | not measured: The input is at most 100 addresses. |
| 930 | Binary Subarrays With Sum | 30,000 numbers | Two sliding windows (O(n)), Sum from every start (O(n^2)) | measured |
| 931 | Minimum Falling Path Sum | 10,000 cells | Row by row (O(n^2)), Try all three choices (O(3^n * n)) | measured |
| 933 | Number of Recent Calls | 10,000 calls | Queue (O(1) per call), Count every call (O(n) per call) | measured |
| 937 | Reorder Data in Log Files | 100 logs | One sort with a key (O(n log n * L)), Insert into place (O(n^2 * L)) | measured |
| 938 | Range Sum of BST | 20,000 nodes | Skip outside branches (O(h + matches)), Visit every node (O(n)) | measured |
| 941 | Valid Mountain Array | 10,000 numbers | Walk up, then down (O(n)), Test every top (O(n^2)) | measured |
| 946 | Validate Stack Sequences | 1,000 numbers | Simulate the stack (O(n)), Check the order of all (O(n^2)) | measured |
| 947 | Most Stones Removed with Same Row or Column | 1,000 stones | Union-find (O(n * a(n))), Compare with every stone (O(n^2)) | measured |
| 953 | Verifying an Alien Dictionary | 100 words | Compare neighbors (O(total characters)), Compare every pair (O(n^2 * L * 26)) | measured |
| 973 | K Closest Points to Origin | 10,000 points | Quickselect (O(n)), Take the nearest k times (O(n * k)) | measured |
| 974 | Subarray Sums Divisible by K | 30,000 numbers | Count remainders (O(n + k)), Sum from every start (O(n^2)) | measured |
| 977 | Squares of a Sorted Array | 10,000 numbers | Two pointers (O(n)), Insertion sort (O(n^2)) | measured |
| 981 | Time Based Key-Value Store | 100,000 calls | Binary search per key (O(log n) per call), Scan all entries (O(n) per call) | measured |
| 983 | Minimum Cost For Tickets | 365 days | Queues of valid tickets (O(n)), Try all three tickets (O(1.26^n)) | measured |
| 986 | Interval List Intersections | 1,000 intervals | Two pointers (O(m + n)), Compare every pair (O(m * n)) | measured |
| 987 | Vertical Order Traversal of a Binary Tree | 1,000 nodes | Sort all nodes (O(n log n)), Walk for every column (O(n * width)) | measured |
| 992 | Subarrays with K Different Integers | 20,000 numbers | Two sliding windows (O(n)), Extend with a set (O(n^2)) | measured |
| 994 | Rotting Oranges | 100 cells | Breadth first (O(m * n)), Scan every minute (O((m * n)^2)) | not measured: The grid has at most 100 cells. |
| 997 | Find the Town Judge | 700 people | Count trust (O(n + E)), Check every person (O(n * E)) | measured |
| 1002 | Find Common Characters | 100 words | Smallest counts (O(total characters)), Remove shared letters (O(n * L^2)) | measured |
| 1004 | Max Consecutive Ones III | 100,000 numbers | Sliding window (O(n)), Extend every start (O(n^2)) | measured |
| 1008 | Construct Binary Search Tree from Preorder Traversal | 100 numbers | Upper limit per subtree (O(n)), Split the list (O(n^2)) | measured |
| 1011 | Capacity To Ship Packages Within D Days | 50,000 packages | Binary search the load (O(n log(sum))), Try every load (O(n * sum)) | measured |
| 1020 | Number of Enclaves | 65,000 cells | Sink border land (O(m * n)), Search from every cell (O((m * n)^2)) | measured |
| 1021 | Remove Outermost Parentheses | 100,000 brackets | Track the depth (O(n)), Measure depth every time (O(n^2)) | measured |
| 1025 | Divisor Game | 1,000 n | Even or odd (O(1)), DP over all numbers (O(n^2)) | measured |
| 1026 | Maximum Difference Between Node and Ancestor | 5,000 nodes | Pass down min and max (O(n)), Compare with all below (O(n * h)) | measured |
| 1046 | Last Stone Weight | 30 stones | Heap (O(n log n)), Sort every time (O(n^2 log n)) | not measured: The input is at most 30 stones. |
| 1047 | Remove All Adjacent Duplicates In String | 100,000 characters | Stack (O(n)), Cut one pair, start again (O(n^2)) | measured |
| 1048 | Longest String Chain | 1,000 words | Remove a letter, look up (O(n * L^2)), Compare every pair (O(n^2 * L)) | measured |
| 1051 | Height Checker | 100 students | Counting sort (O(n + 100)), Bubble sort (O(n^2)) | not measured: The input is at most 100 students. |
| 1071 | Greatest Common Divisor of Strings | 1,000 characters | Prefix of gcd length (O(m + n)), Test every prefix (O(min(m, n) * (m + n))) | not measured: Python joins and compares texts this short in almost no time. |
| 1089 | Duplicate Zeros | 10,000 numbers | Write from the back (O(n)), Shift for every zero (O(n^2)) | measured |
| 1091 | Shortest Path in Binary Matrix | 10,000 cells | Breadth first (O(n^2)), Improve until stable (O(m * n * (m + n))) | measured |
| 1108 | Defanging an IP Address | 15 characters | One replace (O(n)), Add one by one (O(n^2)) | not measured: An address has at most 15 characters. |
| 1110 | Delete Nodes And Return Forest | 810 nodes | Cut on the way up (O(n)), Search for each value (O(n * d)) | measured |
| 1122 | Relative Sort Array | 1,000 numbers | Counting sort (O(n + 1000)), Bubble sort by position (O(n^2 * distinct)) | measured |
| 1137 | N-th Tribonacci Number | 37 n | Three variables (O(n)), Plain recursion (O(1.84^n)) | measured |
| 1143 | Longest Common Subsequence | 800 characters | One DP row (O(m * n)), Plain recursion (O(2^(m + n))) | measured |
| 1155 | Number of Dice Rolls With Target Sum | 30 dice | Sliding window DP (O(n * target)), Try every roll (O(k^n)) | measured |
| 1161 | Maximum Level Sum of a Binary Tree | 7,300 nodes | Breadth first (O(n)), Sum each depth (O(n * h)) | measured |
| 1207 | Unique Number of Occurrences | 1,000 numbers | Set of counts (O(n)), Count with full scans (O(n^2)) | measured |
| 1209 | Remove All Adjacent Duplicates in String II | 100,000 characters | Stack with counts (O(n)), Cut one group, start again (O(n^2)) | measured |
| 1221 | Split a String in Balanced Strings | 1,000 characters | Count zero balances (O(n)), Count every prefix (O(n^2)) | measured |
| 1235 | Maximum Profit in Job Scheduling | 45,000 jobs | Sort, binary search (O(n log n)), Scan earlier jobs (O(n^2)) | measured |
| 1248 | Count Number of Nice Subarrays | 50,000 numbers | Count prefixes (O(n)), Count from every start (O(n^2)) | measured |
| 1249 | Minimum Remove to Make Valid Parentheses | 100,000 characters | Stack of open brackets (O(n)), Remove one, scan again (O(n^2)) | measured |
| 1268 | Search Suggestions System | 1,000 products | Sort and binary search (O(n log n + L log n)), Filter for every prefix (O(L * n log n)) | measured |
| 1277 | Count Square Submatrices with All Ones | 90,000 cells | Largest square here (O(m * n)), Grow every square (O((m * n)^2)) | measured |
| 1281 | Subtract the Product and Sum of Digits of an Integer | 99,999 value | One pass over digits (O(log n)), Cut digits off a text (O(d^2)) | not measured: The input is a single number. |
| 1283 | Find the Smallest Divisor Given a Threshold | 40,000 numbers | Binary search the divisor (O(n log(max))), Try every divisor (O(n * max)) | measured |
| 1290 | Convert Binary Number in a Linked List to Integer | 30 nodes | Shift and add (O(n)), Count the nodes after (O(n^2)) | not measured: The input is at most 30 nodes. |
| 1295 | Find Numbers with Even Number of Digits | 500 numbers | Count digits by division (O(n log(max))), Count up to each number (O(n * max)) | measured |
| 1299 | Replace Elements with Greatest Element on Right Side | 10,000 numbers | Scan from the right (O(n)), Maximum of every rest (O(n^2)) | measured |
| 1302 | Deepest Leaves Sum | 7,300 nodes | Breadth first (O(n)), Collect each depth (O(n * h)) | measured |
| 1337 | The K Weakest Rows in a Matrix | 10,000 cells | Binary search each row (O(m log n + m log k)), Count all rows k times (O(k * m * n)) | measured |
| 1342 | Number of Steps to Reduce a Number to Zero | 983,039 value | Count the bits (O(1)), Simulate every step (O(log n)) | not measured: The input is a single number. |
| 1346 | Check If N and Its Double Exist | 500 numbers | Set (O(n)), Compare every pair (O(n^2)) | measured |
| 1347 | Minimum Number of Steps to Make Two Strings Anagram | 50,000 letters | Count letters (O(n)), Remove from a list (O(n^2)) | measured |
| 1351 | Count Negative Numbers in a Sorted Matrix | 10,000 cells | Staircase walk (O(m + n)), Check every cell (O(m * n)) | measured |
| 1358 | Number of Substrings Containing All Three Characters | 50,000 characters | Last place of each letter (O(n)), Extend every start (O(n^2)) | measured |
| 1365 | How Many Numbers Are Smaller Than the Current Number | 500 numbers | Counts and prefix sums (O(n + 100)), Compare every pair (O(n^2)) | measured |
| 1422 | Maximum Score After Splitting a String | 500 characters | Move the cut (O(n)), Count both sides (O(n^2)) | measured |
| 1423 | Maximum Points You Can Obtain from Cards | 100,000 cards | Swap left for right (O(k)), Try left or right (O(2^k)) | measured |
| 1431 | Kids With the Greatest Number of Candies | 100 kids | Find the maximum once (O(n)), Compare with all others (O(n^2)) | not measured: The input is at most 100 numbers. |
| 1448 | Count Good Nodes in Binary Tree | 100,000 nodes | Pass the maximum down (O(n)), Copy the path (O(n * h)) | measured |
| 1456 | Maximum Number of Vowels in a Substring of Given Length | 100,000 characters | Slide a fixed window (O(n)), Count every window (O(n * k)) | measured |
| 1464 | Maximum Product of Two Elements in an Array | 500 numbers | Track the two largest (O(n)), Try every pair (O(n^2)) | measured |
| 1470 | Shuffle the Array | 500 pairs | Take one from each half (O(n)), Shift into place (O(n^2)) | measured |
| 1480 | Running Sum of 1d Array | 1,000 numbers | Running total (O(n)), Sum from the start (O(n^2)) | measured |
| 1482 | Minimum Number of Days to Make m Bouquets | 27,000 flowers | Binary search the day (O(n log(max))), Test every day (O(n * days)) | measured |
| 1491 | Average Salary Excluding the Minimum and Maximum Salary | 100 salaries | One pass (O(n)), Compare every pair (O(n^2)) | not measured: The input is at most 100 salaries. |
| 1492 | The kth Factor of n | 1,000 value | Factors in pairs (O(sqrt(n))), Test every number (O(n)) | measured |
| 1493 | Longest Subarray of 1's After Deleting One Element | 100,000 numbers | Sliding window (O(n)), Remove each and count (O(n^2)) | measured |
| 1512 | Number of Good Pairs | 84 numbers | Count earlier copies (O(n)), Compare every pair (O(n^2)) | measured |
| 1514 | Path with Maximum Probability | 10,000 nodes | Dijkstra (O(E log V)), Bellman-Ford (O(V * E)) | measured |
| 1523 | Count Odd Numbers in an Interval Range | 1,000,000,000 numbers in the range | Formula (O(1)), Test every number (O(high - low)) | measured |
| 1528 | Shuffle String | 100 characters | Write to its place (O(n)), Search the index list (O(n^2)) | measured |
| 1539 | Kth Missing Positive Number | 1,000 numbers | Binary search the gaps (O(log n)), Count up and search (O((n + k) * n)) | measured |
| 1544 | Make The String Great | 100 characters | Stack (O(n)), Cut one pair, start again (O(n^2)) | not measured: The input is at most 100 characters. |
| 1550 | Three Consecutive Odds | 1,000 numbers | Count the current run (O(n)), Test every three (O(3 * n)) | measured |
| 1572 | Matrix Diagonal Sum | 10,000 cells | Two cells per row (O(n)), Check every cell (O(n^2)) | measured |
| 1584 | Min Cost to Connect All Points | 630 points | Prim with an array (O(n^2)), Scan every pair (O(n^3)) | measured |
| 1603 | Design Parking System | 1,000 calls | Three counters (O(1) per call), List of parked cars (O(n) per call) | measured |
| 1614 | Maximum Nesting Depth of the Parentheses | 100 characters | Running depth (O(n)), Count before each place (O(n^2)) | not measured: The input is at most 100 characters. |
| 1631 | Path With Minimum Effort | 10,000 cells | Dijkstra (O(m * n log(m * n))), Improve until stable (O(m * n * (m + n))) | measured |
| 1657 | Determine if Two Strings Are Close | 100,000 letters | Compare the counts (O(n)), Count every position (O(n^2)) | measured |
| 1662 | Check If Two String Arrays are Equivalent | 1,000 characters | Two letter generators (O(n)), Find each letter by position (O(n^2)) | measured |
| 1672 | Richest Customer Wealth | 2,500 cells | Largest row sum (O(m * n)), Compare all customers (O(m^2 * n)) | measured |
| 1679 | Max Number of K-Sum Pairs | 100,000 numbers | Count waiting partners (O(n)), Search for a partner (O(n^2)) | measured |
| 1704 | Determine if String Halves Are Alike | 1,000 characters | One balance (O(n)), Cancel vowels by cutting (O(n^2)) | measured |
| 1710 | Maximum Units on a Truck | 850 box types | Buckets by units (O(n + 1000)), Remove the best type (O(n^2)) | measured |
| 1721 | Swapping Nodes in a Linked List | 100,000 nodes | Two pointers (O(n)), Count from every node (O(n^2)) | measured |
| 1732 | Find the Highest Altitude | 100 points | Running height (O(n)), Sum every prefix (O(n^2)) | not measured: The input is at most 100 numbers. |
| 1752 | Check if Array Is Sorted and Rotated | 100 numbers | Count the drops (O(n)), Test every rotation (O(n^2)) | measured |
| 1768 | Merge Strings Alternately | 100 characters | Collect and join once (O(m + n)), Add to the front (O((m + n)^2)) | not measured: The input is at most 100 characters per word. |
| 1791 | Find Center of Star Graph | 100,000 nodes | First two edges (O(1)), Count every edge (O(n)) | measured |
| 1822 | Sign of the Product of an Array | 1,000 numbers | Flip a sign (O(n)), Multiply everything (O(n^2)) | measured |
| 1832 | Check if the Sentence Is Pangram | 1,000 characters | Set of letters (O(n)), Scan for each letter (O(26 * n)) | measured |
| 1903 | Largest Odd Number in String | 100,000 digits | Find the last odd digit (O(n)), Cut digits off the end (O(n^2)) | measured |
| 1910 | Remove All Occurrences of a Substring | 1,000 characters | Stack with KMP (O(n + m)), Cut and start again (O(n^2 * m)) | measured |
| 1920 | Build Array from Permutation | 1,000 numbers | Two values in one cell (O(n)), Copy the output each time (O(n^2)) | measured |
| 1929 | Concatenation of Array | 1,000 numbers | Join once (O(n)), Add one by one (O(n^2)) | measured |
| 1930 | Unique Length-3 Palindromic Subsequences | 100,000 characters | First and last places (O(26 * n)), Match around each middle (O(n^2 * 26)) | measured |
| 1971 | Find if Path Exists in Graph | 200,000 nodes | Depth first (O(V + E)), Scan until stable (O(V * E)) | measured |
| 2000 | Reverse Prefix of Word | 250 characters | Reverse a slice (O(n)), Add to the front (O(n^2)) | not measured: The input is at most 250 characters. |
| 2011 | Final Value of Variable After Performing Operations | 100 operations | Read the middle character (O(n)), Remove from the front (O(n^2)) | not measured: The input is at most 100 operations. |
| 2095 | Delete the Middle Node of a Linked List | 100,000 nodes | Slow and fast (O(n)), Shift every value (O(n^2)) | measured |
| 2108 | Find First Palindromic String in the Array | 100 words | Two pointers per word (O(total characters)), Build every reversed word (O(total * L)) | measured |
| 2114 | Maximum Number of Words Found in Sentences | 100 sentences | Count spaces (O(total characters)), Cut words off the front (O(n * L^2)) | measured |
| 2130 | Maximum Twin Sum of a Linked List | 100,000 nodes | Reverse the second half (O(n)), Walk to each twin (O(n^2)) | measured |
| 2149 | Rearrange Array Elements by Sign | 200,000 numbers | Write to even and odd places (O(n)), Pull the next sign forward (O(n^2)) | measured |
| 2215 | Find the Difference of Two Arrays | 1,000 numbers | Two sets (O(m + n)), Search the other list (O(m * n)) | measured |
| 2352 | Equal Row and Column Pairs | 40,000 cells | Count rows as keys (O(n^2)), Compare every pair (O(n^3)) | measured |
| 2390 | Removing Stars From a String | 100,000 characters | Stack (O(n)), Cut out each star (O(n^2)) | measured |
| 2418 | Sort the People | 1,000 people | Sort pairs once (O(n log n)), Bubble sort both (O(n^2)) | measured |
| 3110 | Score of a String | 100 characters | Add neighbor differences (O(n)), Cut the first letter (O(n^2)) | not measured: The input is at most 100 characters. |
