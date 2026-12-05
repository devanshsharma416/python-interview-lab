# Coding Problems

Har problem: `coding/practice/` mein likh → `python3 run.py practice NN` → tick kar.
⭐ = sabse zyada pooche jaate hain. Time kam hai to pehle sirf ⭐ wale kar.

**Columns:** Try = khud try kiya · Solo = bina solution dekhe pass · Revisit = 2-3 din baad dobara bina dekhe pass

**Galti log:** jo galti hui wo Notes mein likh ("off-by-one", "edge case khaali list", "pattern nahi pehchana").

## 01. Arrays & Hashing  ·  `01_arrays_hashing.py`

| # | Problem | Kya karna hai | Try | Solo | Revisit | Notes |
|---|---|---|---|---|---|---|
| 1 | `two_sum` ⭐ | nums mein do numbers ke INDEX lautao jinka sum target ho (exactly ek jawab hai). | ⬜ | ⬜ | ⬜ | |
| 2 | `contains_duplicate` | Koi value do baar aati hai to True. | ⬜ | ⬜ | ⬜ | |
| 3 | `is_anagram` | Kya t, s ke letters ko rearrange karke bana hai? | ⬜ | ⬜ | ⬜ | |
| 4 | `group_anagrams` ⭐ | Anagrams ko groups mein rakho. Group ke andar input order, groups pehli occurrence ke order mein. | ⬜ | ⬜ | ⬜ | |
| 5 | `top_k_frequent` ⭐ | Sabse zyada baar aane wale k elements (frequency desc; tie pe chhota number pehle). | ⬜ | ⬜ | ⬜ | |
| 6 | `product_except_self` ⭐ | Har index pe baaki sab ka product, BINA division ke, O(n). | ⬜ | ⬜ | ⬜ | |
| 7 | `longest_consecutive` | Lagataar numbers ki sabse lambi sequence ki length (unsorted input, O(n) chahiye). | ⬜ | ⬜ | ⬜ | |
| 8 | `missing_number` | 0..n mein se ek number gayab hai, dhundho. | ⬜ | ⬜ | ⬜ | |
| 9 | `find_duplicates` | Jo values ek se zyada baar aati hain, unki sorted list. | ⬜ | ⬜ | ⬜ | |

## 02. Strings  ·  `02_strings.py`

| # | Problem | Kya karna hai | Try | Solo | Revisit | Notes |
|---|---|---|---|---|---|---|
| 10 | `reverse_words` | Words ka order ulta karo; extra spaces hatao. | ⬜ | ⬜ | ⬜ | |
| 11 | `is_palindrome` ⭐ | Sirf letters/digits dekho, case ignore karo. Palindrome hai? | ⬜ | ⬜ | ⬜ | |
| 12 | `first_unique_char` | Pehle non-repeating character ka index, nahi hai to -1. | ⬜ | ⬜ | ⬜ | |
| 13 | `compress` | Run-length encoding: "aaabcc" -> "a3b1c2". Khaali string -> "". | ⬜ | ⬜ | ⬜ | |
| 14 | `longest_common_prefix` | Sab words ka sabse lamba common prefix. | ⬜ | ⬜ | ⬜ | |
| 15 | `roman_to_int` | Roman numeral ko integer mein. Chhota symbol bade se pehle ho to minus (IV = 4). | ⬜ | ⬜ | ⬜ | |
| 16 | `is_rotation` | Kya b, a ka rotation hai? | ⬜ | ⬜ | ⬜ | |
| 17 | `count_vowels_consonants` | (vowels, consonants) count lautao; sirf letters gino, case ignore. | ⬜ | ⬜ | ⬜ | |
| 18 | `capitalize_words` | Har word ka pehla letter capital, baaki same (single spaces). | ⬜ | ⬜ | ⬜ | |

## 03. Two Pointers & Sliding Window  ·  `03_two_pointers_sliding_window.py`

| # | Problem | Kya karna hai | Try | Solo | Revisit | Notes |
|---|---|---|---|---|---|---|
| 19 | `two_sum_sorted` | SORTED nums mein do numbers ke index (0-based) jinka sum target ho. O(1) extra space. | ⬜ | ⬜ | ⬜ | |
| 20 | `remove_duplicates_sorted` | Sorted list se IN-PLACE duplicates hatao; unique count k lautao (nums[:k] unique hon). | ⬜ | ⬜ | ⬜ | |
| 21 | `move_zeros` | Saare 0 ko end mein le jao IN-PLACE, baaki ka order same. Kuch return mat karo. | ⬜ | ⬜ | ⬜ | |
| 22 | `is_subsequence` | Kya s, t ka subsequence hai (order same, beech mein gap allowed)? | ⬜ | ⬜ | ⬜ | |
| 23 | `max_profit` | Ek baar kharido, baad mein ek baar becho. Max profit (loss ho to 0). | ⬜ | ⬜ | ⬜ | |
| 24 | `max_sum_subarray_k` | Size k ke subarray ka maximum sum (fixed sliding window). | ⬜ | ⬜ | ⬜ | |
| 25 | `longest_unique_substring` ⭐ | Bina repeat characters wale sabse lambe substring ki length (variable sliding window). | ⬜ | ⬜ | ⬜ | |
| 26 | `longest_k_distinct` | At most k distinct characters wale sabse lambe substring ki length. | ⬜ | ⬜ | ⬜ | |
| 27 | `max_area` | Container with most water: do lines chuno jo sabse zyada paani rakhein. | ⬜ | ⬜ | ⬜ | |
| 28 | `three_sum` ⭐ | Saare unique triplets jinka sum 0 ho (har triplet sorted, list bhi sorted). | ⬜ | ⬜ | ⬜ | |

## 04. Stack & Queue  ·  `04_stack_queue.py`

| # | Problem | Kya karna hai | Try | Solo | Revisit | Notes |
|---|---|---|---|---|---|---|
| 29 | `valid_parentheses` ⭐ | (), [], {} sahi order mein khule-band hain? | ⬜ | ⬜ | ⬜ | |
| 30 | `MinStack` ⭐ | Stack jisme push, pop, top, get_min sab O(1). | ⬜ | ⬜ | ⬜ | |
| 31 | `QueueWithStacks` | Do stacks se FIFO queue. Amortized O(1). | ⬜ | ⬜ | ⬜ | |
| 32 | `daily_temperatures` | Har din ke liye kitne din baad garam din aayega (nahi to 0). Monotonic stack. | ⬜ | ⬜ | ⬜ | |
| 33 | `eval_rpn` | Reverse Polish notation evaluate karo (+ - * /, division 0 ki taraf truncate). | ⬜ | ⬜ | ⬜ | |
| 34 | `recent_counter` | Har ping time t ke liye, [t-window, t] mein kitne pings aaye (pings increasing hain). | ⬜ | ⬜ | ⬜ | |

## 05. Linked List  ·  `05_linked_list.py`

| # | Problem | Kya karna hai | Try | Solo | Revisit | Notes |
|---|---|---|---|---|---|---|
| 35 | `reverse_list` ⭐ | Linked list ulti karo, naya head lautao. (Iterative, O(1) space) | ⬜ | ⬜ | ⬜ | |
| 36 | `has_cycle` ⭐ | List mein cycle hai? (Floyd's tortoise & hare: slow 1 step, fast 2 step) | ⬜ | ⬜ | ⬜ | |
| 37 | `merge_two_sorted` ⭐ | Do sorted lists ko ek sorted list mein merge karo. | ⬜ | ⬜ | ⬜ | |
| 38 | `middle_node` | Beech ka node (even length pe doosra middle). | ⬜ | ⬜ | ⬜ | |
| 39 | `remove_nth_from_end` | End se n-th node hatao, head lautao. (One pass: fast ko n aage bhejo) | ⬜ | ⬜ | ⬜ | |
| 40 | `is_palindrome_list` | Linked list palindrome hai? | ⬜ | ⬜ | ⬜ | |

## 06. Recursion, DP, Backtracking  ·  `06_recursion_dp_backtracking.py`

| # | Problem | Kya karna hai | Try | Solo | Revisit | Notes |
|---|---|---|---|---|---|---|
| 41 | `fib` | n-th Fibonacci (fib(0)=0, fib(1)=1), O(n) time, O(1) space. | ⬜ | ⬜ | ⬜ | |
| 42 | `climb_stairs` | 1 ya 2 step leke n seedhiyan chadhne ke kitne tareeke? | ⬜ | ⬜ | ⬜ | |
| 43 | `coin_change` ⭐ | amount banane ke liye minimum coins (infinite supply). Na ban sake to -1. | ⬜ | ⬜ | ⬜ | |
| 44 | `max_subarray` ⭐ | Lagataar subarray ka maximum sum (Kadane's algorithm). | ⬜ | ⬜ | ⬜ | |
| 45 | `house_robber` | Lagataar do ghar nahi loot sakte. Max kitna? | ⬜ | ⬜ | ⬜ | |
| 46 | `longest_common_subsequence` | Do strings ke longest common subsequence ki length (top-down memo). | ⬜ | ⬜ | ⬜ | |
| 47 | `subsets` ⭐ | Saare subsets (power set). Output order: neeche test jaisa (backtracking). | ⬜ | ⬜ | ⬜ | |
| 48 | `permutations` | Saare permutations. | ⬜ | ⬜ | ⬜ | |
| 49 | `flatten` ⭐ | Kitni bhi depth ki nested list flat karo (recursion). | ⬜ | ⬜ | ⬜ | |
| 50 | `power` | x^n, O(log n) (fast exponentiation). n negative bhi ho sakta hai. | ⬜ | ⬜ | ⬜ | |

## 07. Sorting & Searching  ·  `07_sorting_searching.py`

| # | Problem | Kya karna hai | Try | Solo | Revisit | Notes |
|---|---|---|---|---|---|---|
| 51 | `binary_search` ⭐ | Sorted list mein target ka index, nahi to -1. O(log n). | ⬜ | ⬜ | ⬜ | |
| 52 | `first_occurrence` | Sorted list (duplicates ke saath) mein target ki PEHLI position, nahi to -1. | ⬜ | ⬜ | ⬜ | |
| 53 | `search_rotated` ⭐ | Rotated sorted array (unique values) mein target ka index. O(log n). | ⬜ | ⬜ | ⬜ | |
| 54 | `sqrt_int` | floor(sqrt(x)) bina math.sqrt ke ("answer pe binary search"). | ⬜ | ⬜ | ⬜ | |
| 55 | `merge_sorted_arrays` | Do sorted lists merge karke nayi sorted list (sorted() mat use karo). | ⬜ | ⬜ | ⬜ | |
| 56 | `merge_sort` | Merge sort khud likho (naya list lautao). O(n log n), stable. | ⬜ | ⬜ | ⬜ | |
| 57 | `quick_sort` | Quick sort (simple, naya list). Average O(n log n), worst O(n^2). | ⬜ | ⬜ | ⬜ | |
| 58 | `merge_intervals` ⭐ | Overlapping intervals merge karo. | ⬜ | ⬜ | ⬜ | |
| 59 | `kth_largest` ⭐ | k-th largest element. O(n log k) min-heap of size k. | ⬜ | ⬜ | ⬜ | |
| 60 | `sort_by_frequency` | Characters ko frequency desc se sort karo; same frequency pe alphabetical. | ⬜ | ⬜ | ⬜ | |

## 08. Trees & Graphs  ·  `08_trees_graphs.py`

| # | Problem | Kya karna hai | Try | Solo | Revisit | Notes |
|---|---|---|---|---|---|---|
| 61 | `max_depth` | Tree ki maximum depth (root se sabse door leaf tak nodes). | ⬜ | ⬜ | ⬜ | |
| 62 | `inorder` | Inorder traversal (left, root, right) ITERATIVELY (stack se). | ⬜ | ⬜ | ⬜ | |
| 63 | `level_order` ⭐ | Level by level values (BFS). | ⬜ | ⬜ | ⬜ | |
| 64 | `is_valid_bst` ⭐ | Valid binary search tree hai? (har node apni allowed range mein) | ⬜ | ⬜ | ⬜ | |
| 65 | `invert_tree` | Tree ko mirror karo (left-right swap), root lautao. | ⬜ | ⬜ | ⬜ | |
| 66 | `lowest_common_ancestor_bst` | BST mein p aur q (values) ka lowest common ancestor ki value. | ⬜ | ⬜ | ⬜ | |
| 67 | `num_islands` ⭐ | "1" = land, "0" = paani. Kitne islands (4-direction connected)? Grid modify kar sakte ho. | ⬜ | ⬜ | ⬜ | |
| 68 | `shortest_path` | Undirected unweighted graph mein start se end tak shortest path ki length (edges), na ho to -1. | ⬜ | ⬜ | ⬜ | |
| 69 | `can_finish` | Courses (a, b) = a se pehle b. Sab courses complete ho sakte hain? (cycle detection, topological sort) | ⬜ | ⬜ | ⬜ | |

## 09. Python Implementations (LRU, decorators, generators...)  ·  `09_python_implementations.py`

| # | Problem | Kya karna hai | Try | Solo | Revisit | Notes |
|---|---|---|---|---|---|---|
| 70 | `LRUCache` ⭐ | Fixed capacity cache; full hone pe least-recently-used item hatao. get/put O(1). | ⬜ | ⬜ | ⬜ | |
| 71 | `retry` ⭐ | Decorator factory: fail hone pe `times` baar tak try kare; phir aakhri exception raise. | ⬜ | ⬜ | ⬜ | |
| 72 | `memoize` | Decorator jo results cache kare (positional args ke liye), lru_cache use kiye bina. | ⬜ | ⬜ | ⬜ | |
| 73 | `Timer` ⭐ | Context manager: `with Timer() as t:` ke baad t.elapsed (seconds) mile. | ⬜ | ⬜ | ⬜ | |
| 74 | `batched` ⭐ | Generator: iterable ko `size` ke chunks (lists) mein do; aakhri chhota ho sakta hai. | ⬜ | ⬜ | ⬜ | |
| 75 | `fib_gen` | Infinite Fibonacci generator: 0, 1, 1, 2, 3, ... | ⬜ | ⬜ | ⬜ | |
| 76 | `MyRange` | range jaisa iterable (start, stop, step>0), jo baar-baar iterate ho sake. | ⬜ | ⬜ | ⬜ | |
| 77 | `flatten_dict` ⭐ | Nested dict ko flat karo, keys dot se jodo. | ⬜ | ⬜ | ⬜ | |
| 78 | `deep_get` | "a.b.c" path se nested value nikalo; beech mein kuch missing ho to default. | ⬜ | ⬜ | ⬜ | |
| 79 | `merge_counts` | Kai dicts merge karo, same key ki values JODO. | ⬜ | ⬜ | ⬜ | |
| 80 | `top_words` | Text ke top n words (lowercase, sirf letters/apostrophe), count desc, tie pe alphabetical. | ⬜ | ⬜ | ⬜ | |
| 81 | `chunk_string` | String ko fixed size tukdon mein todo. | ⬜ | ⬜ | ⬜ | |
| 82 | `Singleton` | Sirf ek hi instance bane, chahe kitni baar Singleton() call karo. | ⬜ | ⬜ | ⬜ | |

**Total: 82 problems.**
