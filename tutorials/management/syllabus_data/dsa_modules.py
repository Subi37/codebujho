from .c_quizzes_and_errors import mcq
from .helpers import blk, step

DSA_MODULES = [
    {
        "title": "Searching & Sorting Algorithms",
        "slug": "dsa-searching-and-sorting",
        "order": 1,
        "university_tags": "MAKAUT 1st/2nd Sem, B.Sc CS, Diploma",
        "description": "Master Bubble, Selection, and Insertion Sort alongside O(log N) Binary Search — complete with live custom-array sandbox testing.",
        "topics": [
            {
                "title": "Bubble Sort Visualized",
                "slug": "dsa-bubble-sort",
                "content_type": "Lab Program",
                "difficulty": "Easy",
                "is_interview_must": True,
                "order": 1,
                "meta_description": "Visualize Bubble Sort step by step in RAM! Watch adjacent swaps bubble the largest element to the end and test your own custom array.",
                "code_snippet": (
                    "#include <stdio.h>\n"
                    "\n"
                    "int main() {\n"
                    "    int a[4] = {40, 10, 30, 20}, i, j, t;\n"
                    "    for (i = 0; i < 3; i++) {\n"
                    "        for (j = 0; j < 3 - i; j++) {\n"
                    "            if (a[j] > a[j + 1]) {\n"
                    "                t = a[j]; a[j] = a[j + 1]; a[j + 1] = t;\n"
                    "            }\n"
                    "        }\n"
                    "    }\n"
                    "    printf(\"%d %d %d %d\\n\", a[0], a[1], a[2], a[3]);\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 4, "Initialize unsorted array a[4] = {40, 10, 30, 20} at 0x1000..0x100C.", [blk("0x1000", "a[0]", "40"), blk("0x1004", "a[1]", "10"), blk("0x1008", "a[2]", "30"), blk("0x100C", "a[3]", "20")], ""),
                        step(2, 8, "Pass 1 (j=0): 40 > 10 is TRUE -> swap a[0] and a[1].", [blk("0x1000", "a[0]", "10"), blk("0x1004", "a[1]", "40"), blk("0x1008", "a[2]", "30"), blk("0x100C", "a[3]", "20")], "", "40 > 10 (TRUE)"),
                        step(3, 8, "Pass 1 (j=1): 40 > 30 is TRUE -> swap a[1] and a[2].", [blk("0x1000", "a[0]", "10"), blk("0x1004", "a[1]", "30"), blk("0x1008", "a[2]", "40"), blk("0x100C", "a[3]", "20")], "", "40 > 30 (TRUE)"),
                        step(4, 8, "Pass 1 (j=2): 40 > 20 is TRUE -> swap a[2] and a[3]; 40 bubbles into final slot!", [blk("0x1000", "a[0]", "10"), blk("0x1004", "a[1]", "30"), blk("0x1008", "a[2]", "20"), blk("0x100C", "a[3]", "40")], "", "40 > 20 (TRUE)"),
                        step(5, 8, "Pass 2: 30 > 20 swaps a[1] and a[2] -> array is now sorted!", [blk("0x1000", "a[0]", "10"), blk("0x1004", "a[1]", "20"), blk("0x1008", "a[2]", "30"), blk("0x100C", "a[3]", "40")], "", "30 > 20 (TRUE)"),
                        step(6, 12, "printf() prints sorted array: 10 20 30 40.", [blk("0x1000", "a[0]", "10"), blk("0x1004", "a[1]", "20"), blk("0x1008", "a[2]", "30"), blk("0x100C", "a[3]", "40")], "10 20 30 40"),
                    ]
                },
                "english_explanation": """
<h2>Bubble Sort Algorithm: Adjacent Swaps in RAM</h2>
<p><strong>Bubble Sort</strong> is one of the simplest comparison-based sorting algorithms taught in introductory Data Structures courses. It repeatedly steps through the array, compares each pair of adjacent elements (<code>a[j]</code> and <code>a[j + 1]</code>), and swaps them whenever they are out of order—causing the largest unsorted value to "bubble up" to its rightful place at the end of each pass.</p>
<h3>Real-Life Analogy: Air Bubbles Rising in Water</h3>
<p>Just as the heaviest/largest bubble rises to the surface first, after Pass 1 the largest element sits permanently at the last index; after Pass 2 the second-largest sits right before it.</p>
<h3>Complexity &amp; Optimization</h3>
<ul>
  <li><strong>Time Complexity:</strong> Worst &amp; Average <code>O(N^2)</code>; Best Case <code>O(N)</code> if you add an early-exit <code>swapped</code> flag when a pass makes zero swaps!</li>
  <li><strong>Space Complexity:</strong> <code>O(1)</code> in-place (uses only one <code>temp</code> integer).</li>
  <li><strong>Stability:</strong> <strong>Stable</strong> (preserves relative order of equal values because it swaps only on strict <code>&gt;</code>).</li>
</ul>
<h3>Common Exam Mistakes</h3>
<ul>
  <li><strong>Looping <code>j &lt; n</code> instead of <code>j &lt; n - 1 - i</code>:</strong> Accessing <code>a[j + 1]</code> when <code>j == n - 1</code> causes an out-of-bounds buffer overflow!</li>
</ul>
""".strip(),
                "bengali_explanation": """
<p><strong>Bubble Sort</strong> হলো সবচেয়ে সহজ সর্টিং অ্যালগরিদমগুলোর একটি। এতে পাশাপাশি দুটি উপাদান <code>a[j]</code> এবং <code>a[j+1]</code> তুলনা করা হয়; বামের সংখ্যাটি বড় হলে তাদের অদল-বদল (Swap) করা হয়। এভাবে প্রথম পাসের পর সবচেয়ে বড় সংখ্যাটি বুদবুদের মতো ভেসে উঠে অ্যারের একদম শেষে বসে যায়। সাধারণ অবস্থায় এর সময় জটিলতা <code>O(N^2)</code> এবং অতিরিক্ত মেমোরি লাগে <code>O(1)</code>। তবে একটি <code>swapped</code> ফ্ল্যাগ রাখলে আগে থেকেই সাজানো অ্যারের ক্ষেত্রে এটি মাত্র <code>O(N)</code> সময়েই শেষ হয়ে যায়।</p>
""".strip(),
                "viva_questions": [
                    {"question": "What is the best-case time complexity of optimized Bubble Sort?", "answer": "O(N) when the array is already sorted and a 'swapped' flag exits early after the first pass with zero swaps."},
                    {"question": "Is Bubble Sort a stable and in-place sorting algorithm?", "answer": "Yes, it is both stable (strict '>' preserves equal-key order) and in-place using O(1) extra space."},
                    {"question": "Why does the inner loop bound shrink to n - 1 - i?", "answer": "Because after i passes, the last i elements are already in their final sorted positions, and n - 1 prevents accessing a[j + 1] out of bounds."},
                ],
                "quiz_json": [
                    mcq("After Pass 1 of Bubble Sort on {40, 10, 30, 20}, which element is guaranteed to be in its final position?", ["10 at index 0", "40 at index 3", "20 at index 1", "30 at index 2"], 1, "Pass 1 bubbles the maximum element (40) to the very end."),
                    mcq("What is the worst-case time complexity of Bubble Sort?", ["O(N)", "O(N log N)", "O(N^2)", "O(1)"], 2, "Nested loops make N*(N-1)/2 comparisons in the worst case."),
                    mcq("How do you achieve O(N) best-case complexity in Bubble Sort?", ["Use recursion", "Add a swapped boolean flag and break if a pass does 0 swaps", "Remove inner loop", "Use malloc"], 1, "Zero swaps means the array is already sorted."),
                ],
            },
            {
                "title": "Selection Sort Visualized",
                "slug": "dsa-selection-sort",
                "content_type": "Lab Program",
                "difficulty": "Easy",
                "is_interview_must": True,
                "order": 2,
                "meta_description": "Visualize Selection Sort in RAM! Watch min_idx track the smallest element and swap just once per pass; test custom arrays live.",
                "code_snippet": (
                    "#include <stdio.h>\n"
                    "\n"
                    "int main() {\n"
                    "    int a[4] = {29, 10, 14, 37}, i, j, min_idx, t;\n"
                    "    for (i = 0; i < 3; i++) {\n"
                    "        min_idx = i;\n"
                    "        for (j = i + 1; j < 4; j++) {\n"
                    "            if (a[j] < a[min_idx]) min_idx = j;\n"
                    "        }\n"
                    "        t = a[i]; a[i] = a[min_idx]; a[min_idx] = t;\n"
                    "    }\n"
                    "    printf(\"%d %d %d %d\\n\", a[0], a[1], a[2], a[3]);\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 4, "Unsorted array a[4] = {29, 10, 14, 37} at 0x1000..0x100C.", [blk("0x1000", "a[0]", "29"), blk("0x1004", "a[1]", "10"), blk("0x1008", "a[2]", "14"), blk("0x100C", "a[3]", "37")], ""),
                        step(2, 8, "Pass i=0: scans [1..3], finds smallest value 10 at min_idx=1.", [blk("0x1000", "a[0]", "29"), blk("0x1004", "a[1]", "10"), blk("0x1008", "a[2]", "14"), blk("0x100C", "a[3]", "37"), blk("0x1010", "min_idx", "1")], "10 < 29 (NEW MIN)"),
                        step(3, 10, "Swaps a[0] (29) with a[1] (10) -> 10 locked in index 0!", [blk("0x1000", "a[0]", "10"), blk("0x1004", "a[1]", "29"), blk("0x1008", "a[2]", "14"), blk("0x100C", "a[3]", "37")], ""),
                        step(4, 10, "Pass i=1: smallest in [1..3] is 14 at min_idx=2 -> swaps a[1] and a[2].", [blk("0x1000", "a[0]", "10"), blk("0x1004", "a[1]", "14"), blk("0x1008", "a[2]", "29"), blk("0x100C", "a[3]", "37")], ""),
                        step(5, 10, "Pass i=2: 29 < 37 stays put (min_idx=2) -> array fully sorted!", [blk("0x1000", "a[0]", "10"), blk("0x1004", "a[1]", "14"), blk("0x1008", "a[2]", "29"), blk("0x100C", "a[3]", "37")], ""),
                        step(6, 12, "printf() prints 10 14 29 37.", [blk("0x1000", "a[0]", "10"), blk("0x1004", "a[1]", "14"), blk("0x1008", "a[2]", "29"), blk("0x100C", "a[3]", "37")], "10 14 29 37"),
                    ]
                },
                "english_explanation": """
<h2>Selection Sort: Minimum-Write Sorting in RAM</h2>
<p><strong>Selection Sort</strong> divides the array into a growing sorted prefix on the left and an unsorted suffix on the right. On each pass <code>i</code>, it scans the unsorted portion to locate the index of the <strong>minimum element (<code>min_idx</code>)</strong> and performs at most <em>one single swap</em> to lock it into position <code>i</code>.</p>
<h3>Real-Life Analogy: Picking the Shortest Card First</h3>
<p>Instead of swapping adjacent cards constantly like Bubble Sort, you scan all remaining cards with your eyes, pick the smallest card once, and place it directly into the next sorted slot.</p>
<h3>Why Selection Sort Minimizes Memory Writes</h3>
<ul>
  <li><strong>At most <code>O(N)</code> swaps total:</strong> Ideal when writing to Flash/EEPROM memory is expensive!</li>
  <li><strong>Time Complexity:</strong> Always <code>O(N^2)</code> (best, average, and worst) because it still scans the remaining elements to prove which is smallest.</li>
  <li><strong>Stability:</strong> Standard array-swapping Selection Sort is <strong>NOT stable</strong> because a long-range swap can jump an element over an equal key.</li>
</ul>
""".strip(),
                "bengali_explanation": """
<p><strong>Selection Sort</strong> প্রতি ধাপে অ্যারের বাকি অংশ খুঁজে সবচেয়ে ছোট উপাদানের ইনডেক্স (<code>min_idx</code>) বের করে এবং মাত্র একবার সোয়াপ (Swap) করে সেটিকে সামনের সঠিক স্থানে বসায়। বাবল সর্টের মতো বারবার সোয়াপ না করে প্রতি পাসে সর্বোচ্চ ১টি সোয়াপ করার ফলে এতে মেমোরি রাইট সবচেয়ে কম হয় (মোট <code>O(N)</code> সোয়াপ)। তবে তুলনার সংখ্যা সবসময়ই সমান হওয়ায় এর Best, Average ও Worst-case সময় জটিলতা <code>O(N^2)</code> এবং এটি আনস্টেবল (Unstable) সর্টিং অ্যালগরিদম।</p>
""".strip(),
                "viva_questions": [
                    {"question": "What is the key advantage of Selection Sort over Bubble Sort?", "answer": "Selection Sort makes at most O(N) swaps total (1 per pass), whereas Bubble Sort can make O(N^2) swaps."},
                    {"question": "What is the best-case time complexity of Selection Sort?", "answer": "Still O(N^2), because it must scan remaining elements to confirm the minimum even if the array is already sorted."},
                    {"question": "Is standard Selection Sort stable?", "answer": "No, long-distance swaps can alter the relative order of equal keys."},
                ],
                "quiz_json": [
                    mcq("How many swaps at most does Selection Sort perform on an array of N elements?", ["N^2", "N - 1 (O(N))", "N log N", "2N"], 1, "Selection Sort performs at most 1 swap per outer pass."),
                    mcq("What is the best-case time complexity of Selection Sort?", ["O(1)", "O(N)", "O(N log N)", "O(N^2)"], 3, "It always scans the unsorted suffix to find min_idx."),
                    mcq("After Pass 1 of Selection Sort on {29, 10, 14, 37}, what sits at index 0?", ["29", "10", "14", "37"], 1, "Minimum element 10 swaps into index 0."),
                ],
            },
            {
                "title": "Insertion Sort Visualized",
                "slug": "dsa-insertion-sort",
                "content_type": "Lab Program",
                "difficulty": "Easy",
                "is_interview_must": True,
                "order": 3,
                "meta_description": "Visualize Insertion Sort shifting elements right and inserting key into sorted RAM slots; test custom arrays live.",
                "code_snippet": (
                    "#include <stdio.h>\n"
                    "\n"
                    "int main() {\n"
                    "    int a[4] = {12, 11, 13, 5}, i, j, key;\n"
                    "    for (i = 1; i < 4; i++) {\n"
                    "        key = a[i]; j = i - 1;\n"
                    "        while (j >= 0 && a[j] > key) {\n"
                    "            a[j + 1] = a[j]; j--;\n"
                    "        }\n"
                    "        a[j + 1] = key;\n"
                    "    }\n"
                    "    printf(\"%d %d %d %d\\n\", a[0], a[1], a[2], a[3]);\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 4, "Start with a[4] = {12, 11, 13, 5}; a[0] (12) is trivially sorted.", [blk("0x1000", "a[0]", "12"), blk("0x1004", "a[1]", "11"), blk("0x1008", "a[2]", "13"), blk("0x100C", "a[3]", "5")], ""),
                        step(2, 6, "i=1: pick key = 11. 12 > 11 so shift 12 right to a[1] and insert 11 at a[0].", [blk("0x1000", "a[0]", "11"), blk("0x1004", "a[1]", "12"), blk("0x1008", "a[2]", "13"), blk("0x100C", "a[3]", "5"), blk("0x1010", "key", "11")], "12 > 11 (SHIFT)"),
                        step(3, 6, "i=2: pick key = 13. 12 > 13 is FALSE -> 13 stays at a[2].", [blk("0x1000", "a[0]", "11"), blk("0x1004", "a[1]", "12"), blk("0x1008", "a[2]", "13"), blk("0x100C", "a[3]", "5"), blk("0x1010", "key", "13")], "12 > 13 (FALSE)"),
                        step(4, 8, "i=3: pick key = 5. Shift 13, 12, and 11 right by 1 slot each!", [blk("0x1000", "a[0]", "11"), blk("0x1004", "a[1]", "11"), blk("0x1008", "a[2]", "12"), blk("0x100C", "a[3]", "13"), blk("0x1010", "key", "5")], ""),
                        step(5, 10, "Insert key = 5 at a[0] -> array fully sorted!", [blk("0x1000", "a[0]", "5"), blk("0x1004", "a[1]", "11"), blk("0x1008", "a[2]", "12"), blk("0x100C", "a[3]", "13")], ""),
                        step(6, 12, "printf() prints 5 11 12 13.", [blk("0x1000", "a[0]", "5"), blk("0x1004", "a[1]", "11"), blk("0x1008", "a[2]", "12"), blk("0x100C", "a[3]", "13")], "5 11 12 13"),
                    ]
                },
                "english_explanation": """
<h2>Insertion Sort: Sorting Cards in Your Hand</h2>
<p><strong>Insertion Sort</strong> builds the sorted array one element at a time by taking the next unsorted element (<code>key = a[i]</code>), shifting larger elements in the sorted prefix one slot to the right, and dropping <code>key</code> into the opened slot. That is why real-world hybrid algorithms like C++ Introsort and Python's Timsort switch to Insertion Sort on small or nearly sorted subarrays!</p>
<h3>Real-Life Analogy: Sorting Playing Cards</h3>
<p>When someone deals you a new playing card, you slide bigger cards in your hand rightward and slip the new card straight into its sorted gap.</p>
<h3>Performance &amp; Properties</h3>
<ul>
  <li><strong>Best Case:</strong> <code>O(N)</code> on an already-sorted or nearly-sorted array (the <code>while</code> loop exits immediately!).</li>
  <li><strong>Worst / Average Case:</strong> <code>O(N^2)</code> on reverse-sorted input.</li>
  <li><strong>Stability &amp; Space:</strong> <strong>Stable</strong> and <strong>In-Place</strong> (<code>O(1)</code> extra memory).</li>
</ul>
""".strip(),
                "bengali_explanation": """
<p>তাস খেলার সময় হাতে নতুন তাস এলে আমরা যেমন বড় তাসগুলো ডানে সরিয়ে মাঝখানে ঠিক জায়গায় নতুন তাসটি বসিয়ে দিই, <strong>Insertion Sort</strong> ঠিক সেভাবেই কাজ করে! এটি <code>key = a[i]</code> ধরে বামের সাজানো অংশের বড় সংখ্যাগুলো ডানে সরায় এবং ফাঁকা জায়গায় <code>key</code> বসিয়ে দেয়। প্রায় সাজানো বা ছোট অ্যারের জন্য এটি দারুণ দ্রুত—Best Case সময় মাত্র <code>O(N)</code>! আর Worst Case-এ <code>O(N^2)</code> সময় ও <code>O(1)</code> জায়গা লাগে। এটি স্টেবল সর্টিং অ্যালগরিদম।</p>
""".strip(),
                "viva_questions": [
                    {"question": "Why does std::sort (Introsort) use Insertion Sort for tiny subarrays?", "answer": "Insertion Sort has tiny constant factors, great CPU cache locality, and runs in O(N) on nearly sorted data."},
                    {"question": "What is the best-case time complexity of Insertion Sort?", "answer": "O(N) when the input array is already sorted, since the inner while loop never shifts elements."},
                    {"question": "Is Insertion Sort stable and adaptive?", "answer": "Yes! It is both stable (only shifts on strict >) and adaptive (faster on nearly sorted inputs)."},
                ],
                "quiz_json": [
                    mcq("Which sorting algorithm runs in O(N) best-case time and is used inside hybrid Introsort for small ranges?", ["Selection Sort", "Insertion Sort", "Heap Sort", "Merge Sort"], 1, "Insertion Sort excels on small or nearly sorted arrays."),
                    mcq("When does Insertion Sort hit its O(N^2) worst-case?", ["Already sorted", "Reverse-sorted array", "All equal elements", "Empty array"], 1, "Every new element must shift all prior elements right."),
                    mcq("Is Insertion Sort stable?", ["Yes", "No", "Only for floats", "Only recursively"], 0, "Strict > preserves the relative order of equal items."),
                ],
            },
            {
                "title": "Binary Search Algorithm",
                "slug": "dsa-binary-search",
                "content_type": "Lab Program",
                "difficulty": "Easy",
                "is_interview_must": True,
                "order": 4,
                "meta_description": "Visualize O(log N) Binary Search with low, mid, and high pointers in RAM! Test custom sorted arrays and targets live.",
                "code_snippet": (
                    "#include <stdio.h>\n"
                    "\n"
                    "int main() {\n"
                    "    int a[5] = {5, 12, 23, 45, 89}, target = 23;\n"
                    "    int low = 0, high = 4, mid, found = -1;\n"
                    "    while (low <= high) {\n"
                    "        mid = low + (high - low) / 2;\n"
                    "        if (a[mid] == target) { found = mid; break; }\n"
                    "        else if (a[mid] < target) low = mid + 1;\n"
                    "        else high = mid - 1;\n"
                    "    }\n"
                    "    printf(\"Found at %d\\n\", found);\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 5, "Sorted array {5, 12, 23, 45, 89}; low=0, high=4, target=23.", [blk("0x1000", "a[0..4]", "5,12,23,45,89"), blk("0x1014", "low", "0"), blk("0x1018", "high", "4"), blk("0x101C", "found", "-1")], ""),
                        step(2, 7, "mid = 0 + (4-0)/2 = 2 -> check a[2] (23) == 23 -> MATCH!", [blk("0x1000", "a[2]", "23"), blk("0x1014", "low", "0"), blk("0x1018", "high", "4"), blk("0x1020", "mid", "2"), blk("0x101C", "found", "2")], "", "a[2] == 23 (TRUE)"),
                        step(3, 12, "printf() prints Found at 2.", [blk("0x101C", "found", "2")], "Found at 2"),
                    ]
                },
                "english_explanation": """
<h2>Divide &amp; Conquer in <code>O(log N)</code>: Binary Search</h2>
<p><strong>Binary Search</strong> searches a <strong>sorted</strong> array by repeatedly checking the middle element <code>mid</code> and discarding half of the remaining search range in a single comparison. Even across 1 billion sorted integers, Binary Search needs at most <strong>30 comparisons</strong>!</p>
<h3>Why <code>mid = low + (high - low) / 2</code> Beats <code>(low + high) / 2</code></h3>
<p>If <code>low</code> and <code>high</code> are large integers near <code>INT_MAX</code> (2.14 billion), adding <code>low + high</code> overflows a 32-bit signed <code>int</code> into a negative number! Writing <code>low + (high - low) / 2</code> computes the exact same midpoint with zero overflow risk.</p>
<h3>Common Interview Mistakes</h3>
<ul>
  <li><strong>Using <code>low &lt; high</code> instead of <code>low &lt;= high</code>:</strong> Skips checking the final single-element interval when <code>low == high</code>!</li>
  <li><strong>Running Binary Search on an unsorted array:</strong> Fails unpredictably; always ensure sorted order first.</li>
</ul>
""".strip(),
                "bengali_explanation": """
<p><strong>Binary Search</strong> হলো সাজানো (Sorted) অ্যারেতে মাত্র <code>O(log N)</code> সময়ে কোনো সংখ্যা খোঁজার সবচেয়ে দ্রুত পদ্ধতি। এটি প্রতিবার মাঝখানের ইনডেক্স <code>mid</code> চেক করে: সংখ্যাটি <code>a[mid]</code>-এর চেয়ে ছোট হলে ডানের অর্ধেক বাদ দিয়ে <code>high = mid - 1</code> করে, আর বড় হলে বামের অর্ধেক বাদ দিয়ে <code>low = mid + 1</code> করে। ইন্টিজার ওভারফ্লো (Overflow) আটকাতে সবসময় <code>mid = low + (high - low) / 2;</code> সূত্র ব্যবহার করা উচিত এবং লুপে <code>low &lt;= high</code> শর্ত লিখতে হয়।</p>
""".strip(),
                "viva_questions": [
                    {"question": "Why should you write mid = low + (high - low) / 2 instead of (low + high) / 2?", "answer": "To prevent signed integer overflow when low + high exceeds INT_MAX."},
                    {"question": "What is the time and space complexity of iterative Binary Search?", "answer": "Time is O(log N) and space is O(1) (recursive Binary Search uses O(log N) call stack space)."},
                    {"question": "What happens if Binary Search is run on an unsorted array?", "answer": "It can discard the half containing the target and falsely report 'not found'."},
                ],
                "quiz_json": [
                    mcq("In worst case, how many comparisons does Binary Search need on 1,024 sorted elements?", ["512", "100", "~10 (log2 1024)", "1024"], 2, "2^10 = 1024, so at most ~10-11 halving steps."),
                    mcq("Why is (low + high) / 2 risky on large arrays?", ["Syntax error", "Can overflow 32-bit int", "Returns float", "Skips mid"], 1, "low + high can exceed 2^31 - 1."),
                    mcq("Which condition is mandatory for standard Binary Search?", ["Input must be sorted", "Input must have unique values", "Size must be even", "Must use recursion"], 0, "Sorted order is mandatory."),
                ],
            },
        ],
    },
    {
        "title": "Linked Lists & Pointer Chains",
        "slug": "dsa-linked-lists-pointer-chains",
        "order": 2,
        "university_tags": "MAKAUT 1st/2nd Sem, B.Sc CS",
        "description": "See nodes linked via next pointers on the Heap, insert at head/tail, reverse links with 3 pointers, and detect cycles.",
        "topics": [
            {
                "title": "Singly Linked List Traversal",
                "slug": "dsa-singly-linked-list-traversal",
                "content_type": "Concept",
                "difficulty": "Easy",
                "is_interview_must": True,
                "order": 1,
                "meta_description": "Visualize Singly Linked List nodes on the Heap connected by next pointers! Trace head -> n1 -> n2 -> NULL in RAM.",
                "code_snippet": (
                    "#include <stdio.h>\n"
                    "#include <stdlib.h>\n"
                    "\n"
                    "struct Node { int data; struct Node *next; };\n"
                    "\n"
                    "int main() {\n"
                    "    struct Node n2 = {20, NULL}, n1 = {10, &n2};\n"
                    "    struct Node *cur = &n1;\n"
                    "    while (cur != NULL) {\n"
                    "        printf(\"%d -> \", cur->data);\n"
                    "        cur = cur->next;\n"
                    "    }\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 7, "Node n1 (10) at 0x1000 points to n2 (20) at 0x1010, whose next is NULL.", [blk("0x1000", "n1.data=10", "next:0x1010", "Node*", "0x1010"), blk("0x1010", "n2.data=20", "next:NULL", "Node")], ""),
                        step(2, 8, "cur (0x1020) starts at head &n1 (0x1000).", [blk("0x1020", "cur", "0x1000", "Node*", "0x1000"), blk("0x1000", "n1.data=10", "next:0x1010", "Node*", "0x1010"), blk("0x1010", "n2.data=20", "next:NULL", "Node")], ""),
                        step(3, 10, "cur!=NULL (TRUE): prints 10 -> and cur advances via cur->next to 0x1010.", [blk("0x1020", "cur", "0x1010", "Node*", "0x1010"), blk("0x1000", "n1.data=10", "next:0x1010", "Node*", "0x1010"), blk("0x1010", "n2.data=20", "next:NULL", "Node")], "10 -> ", "cur != NULL (TRUE)"),
                        step(4, 10, "Prints 20 -> and cur becomes NULL -> loop exits!", [blk("0x1020", "cur", "NULL", "Node*"), blk("0x1000", "n1.data=10", "next:0x1010", "Node*", "0x1010"), blk("0x1010", "n2.data=20", "next:NULL", "Node")], "10 -> 20 -> ", "cur != NULL (FALSE)"),
                    ]
                },
                "english_explanation": """
<h2>Non-Contiguous Chains: Singly Linked List Traversal</h2>
<p>Arrays require contiguous RAM—making middle insertion slow (<code>O(N)</code> shifts) and resizing costly. A <strong>Singly Linked List</strong> scatters <code>Node</code> structs anywhere in RAM and links each node to the next via a <code>next</code> pointer, ending with <code>NULL</code>.</p>
<h3>Array vs. Linked List Trade-Offs</h3>
<ul>
  <li><strong>Random access:</strong> Arrays win (<code>O(1)</code>); Linked Lists need <code>O(N)</code> traversal from <code>head</code>.</li>
  <li><strong>Head insertion/deletion:</strong> Linked Lists win (<code>O(1)</code> pointer update without shifting!).</li>
</ul>
<h3>Common Interview Mistake</h3>
<ul>
  <li><strong>Advancing <code>head</code> directly instead of using a temporary pointer <code>cur = head</code>:</strong> Moving <code>head = head-&gt;next</code> loses the start of your list permanently!</li>
</ul>
""".strip(),
                "bengali_explanation": """
<p>অ্যারের মতো পাশাপাশি জায়গা না নিয়ে RAM-এর যেকোনো ফাঁকা জায়গায় নোড (Node) তৈরি করে তাদের <code>next</code> পয়েন্টার দিয়ে শিকলের মতো যুক্ত রাখাকে <strong>Singly Linked List</strong> বলে। প্রতিটি নোডে দুটি অংশ থাকে: <code>data</code> এবং পরের নোডের ঠিকানা <code>next</code> (একদম শেষ নোডের <code>next</code> হয় <code>NULL</code>)। ট্রাভার্স করার সময় কখনোই মূল <code>head</code> পয়েন্টার সরানো উচিত নয়—বরং একটি অস্থায়ী পয়েন্টার <code>cur = head</code> নিয়ে <code>cur = cur-&gt;next</code> করে এগোতে হয়।</p>
""".strip(),
                "viva_questions": [
                    {"question": "Why should you traverse with a temporary pointer cur = head rather than moving head itself?", "answer": "Moving head overwrites the only reference to the start of the list, losing earlier nodes."},
                    {"question": "What is the time complexity to access the k-th node in a singly linked list vs an array?", "answer": "O(k) / O(N) in a linked list vs O(1) in an array."},
                    {"question": "What marks the end of a singly linked list?", "answer": "The last node's next pointer is set to NULL (or nullptr in C++)."},
                ],
                "quiz_json": [
                    mcq("What is the time complexity to insert a new node at the beginning of a singly linked list?", ["O(N)", "O(log N)", "O(1)", "O(N^2)"], 2, "Pointing newNode->next = head and updating head takes constant O(1) time."),
                    mcq("How do you move cur to the next node during traversal?", ["cur++;", "cur = cur->next;", "cur = &next;", "*cur++;"], 1, "Nodes are non-contiguous, so follow cur->next."),
                    mcq("What happens if you traverse using head = head->next directly?", ["Faster code", "You lose the reference to the start of the list", "Frees nodes", "Compile error"], 1, "Always preserve head with a temporary pointer."),
                ],
            },
            {
                "title": "Insert Node at Head & Tail",
                "slug": "dsa-linked-list-insert",
                "content_type": "Lab Program",
                "difficulty": "Medium",
                "is_interview_must": True,
                "order": 2,
                "meta_description": "Visualize Linked List Head Insertion (O(1)) in RAM! See newNode->next = head before updating head.",
                "code_snippet": (
                    "#include <stdio.h>\n"
                    "#include <stdlib.h>\n"
                    "\n"
                    "struct Node { int data; struct Node *next; };\n"
                    "\n"
                    "int main() {\n"
                    "    struct Node n1 = {20, NULL}, *head = &n1;\n"
                    "    struct Node *nw = (struct Node*)malloc(sizeof(struct Node));\n"
                    "    nw->data = 10; nw->next = head;\n"
                    "    head = nw;\n"
                    "    printf(\"head=%d next=%d\\n\", head->data, head->next->data);\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 7, "head (0x1000) points to existing node n1 (data=20) at 0x1010.", [blk("0x1000", "head", "0x1010", "Node*", "0x1010"), blk("0x1010", "n1 (20)", "next:NULL", "Node")], ""),
                        step(2, 9, "Allocate nw at Heap 0x5000, set nw->data=10, and link nw->next = head (0x1010) FIRST!", [blk("0x1000", "head", "0x1010", "Node*", "0x1010"), blk("0x1008", "nw", "0x5000", "Node*", "0x5000"), blk("0x5000", "nw (10)", "next:0x1010", "heap Node", "0x1010"), blk("0x1010", "n1 (20)", "next:NULL", "Node")], ""),
                        step(3, 10, "Update head = nw (0x5000): new list is 10 -> 20 -> NULL!", [blk("0x1000", "head", "0x5000", "Node*", "0x5000"), blk("0x5000", "nw (10)", "next:0x1010", "heap Node", "0x1010"), blk("0x1010", "n1 (20)", "next:NULL", "Node")], "head=10 next=20"),
                    ]
                },
                "english_explanation": """
<h2>Pointer Link Order: Inserting Nodes into a Linked List</h2>
<p>Inserting a node at the head of a linked list takes just <strong><code>O(1)</code></strong> time, yet getting the pointer assignment order backward creates an instant infinite self-loop! Always link <strong><code>nw-&gt;next = head;</code> BEFORE updating <code>head = nw;</code></strong>.</p>
<h3>Head vs. Tail Insertion</h3>
<ul>
  <li><strong>Head Insertion:</strong> <code>O(1)</code> always (even if the list has 10 million nodes).</li>
  <li><strong>Tail Insertion:</strong> <code>O(N)</code> if you only track <code>head</code> (must walk to the last node), or <code>O(1)</code> if you also maintain a <code>tail</code> pointer!</li>
</ul>
""".strip(),
                "bengali_explanation": """
<p>লিঙ্কড লিস্টের শুরুতে (Head-এ) নতুন একটি নোড বসাতে মাত্র <code>O(1)</code> সময় লাগে। তবে পয়েন্টার যুক্ত করার ক্রম খুব সাবধানে করতে হয়: প্রথমে <code>nw-&gt;next = head;</code> লিখে নতুন নোডকে পুরোনো লিস্টের সাথে জুড়তে হবে, এবং তারপর <code>head = nw;</code> করে নতুন নোডকে হেড বানাতে হবে! উল্টো করলে পুরোনো লিস্টের ঠিকানা হারিয়ে যাবে। আর শেষে (Tail) যোগ করতে হলে শুধু <code>head</code> থাকলে <code>O(N)</code> সময় লাগে, কিন্তু <code>tail</code> পয়েন্টার রাখলে <code>O(1)</code> সময়েই করা যায়।</p>
""".strip(),
                "viva_questions": [
                    {"question": "Why must nw->next = head run before head = nw?", "answer": "Updating head first loses the address of the existing first node; nw->next = head preserves the chain."},
                    {"question": "How can you make tail insertion O(1) instead of O(N)?", "answer": "Maintain a separate tail pointer pointing to the last node."},
                    {"question": "What special edge case must be handled when inserting at the tail of an empty list?", "answer": "When head == NULL, both head and tail must be set to the new node."},
                ],
                "quiz_json": [
                    mcq("What happens if you write head = nw; BEFORE nw->next = head;?", ["Works cleanly", "Self-loop / loses rest of list", "Swaps nodes", "Sorts list"], 1, "nw->next would point to nw itself, losing the rest of the list!"),
                    mcq("With only a head pointer, what is the time complexity of inserting at the tail?", ["O(1)", "O(log N)", "O(N)", "O(N^2)"], 2, "You must traverse all N nodes to find the last node."),
                    mcq("With both head and tail pointers maintained, tail insertion takes:", ["O(N)", "O(1)", "O(log N)", "O(N^2)"], 1, "tail->next = nw; tail = nw; runs in O(1)."),
                ],
            },
            {
                "title": "Reverse a Linked List (3 Pointers)",
                "slug": "dsa-reverse-linked-list",
                "content_type": "Lab Program",
                "difficulty": "Medium",
                "is_interview_must": True,
                "order": 3,
                "meta_description": "Master the #1 Linked List interview question: reversing pointers in-place using prev, cur, and next in O(N) time and O(1) space!",
                "code_snippet": (
                    "#include <stdio.h>\n"
                    "\n"
                    "struct Node { int d; struct Node *next; };\n"
                    "int main() {\n"
                    "    struct Node n2 = {2, NULL}, n1 = {1, &n2};\n"
                    "    struct Node *prev = NULL, *cur = &n1, *nxt = NULL;\n"
                    "    while (cur != NULL) {\n"
                    "        nxt = cur->next;\n"
                    "        cur->next = prev;\n"
                    "        prev = cur; cur = nxt;\n"
                    "    }\n"
                    "    printf(\"New head=%d\\n\", prev->d);\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 6, "Initial pointers: prev=NULL, cur=n1 (0x1000 -> n2 at 0x1010).", [blk("0x1020", "prev", "NULL", "Node*"), blk("0x1028", "cur", "0x1000", "Node*", "0x1000"), blk("0x1000", "n1 (1)", "next:0x1010", "Node*", "0x1010"), blk("0x1010", "n2 (2)", "next:NULL", "Node")], ""),
                        step(2, 9, "Step 1: save nxt=0x1010, flip n1->next = NULL (prev!), advance prev=0x1000, cur=0x1010.", [blk("0x1020", "prev", "0x1000", "Node*", "0x1000"), blk("0x1028", "cur", "0x1010", "Node*", "0x1010"), blk("0x1000", "n1 (1)", "next:NULL", "Node"), blk("0x1010", "n2 (2)", "next:NULL", "Node")], ""),
                        step(3, 9, "Step 2: save nxt=NULL, flip n2->next = n1 (0x1000!), advance prev=0x1010, cur=NULL.", [blk("0x1020", "prev", "0x1010", "Node*", "0x1010"), blk("0x1028", "cur", "NULL", "Node*"), blk("0x1010", "n2 (2)", "next:0x1000", "Node", "0x1000"), blk("0x1000", "n1 (1)", "next:NULL", "Node")], ""),
                        step(4, 12, "cur==NULL exits loop! prev (0x1010) is the new head -> prints New head=2.", [blk("0x1020", "prev (head)", "0x1010", "Node*", "0x1010"), blk("0x1010", "n2 (2)", "next:0x1000", "Node", "0x1000"), blk("0x1000", "n1 (1)", "next:NULL", "Node")], "New head=2"),
                    ]
                },
                "english_explanation": """
<h2>The #1 Interview Classic: Reversing a Linked List In-Place</h2>
<p>Reversing a singly linked list using only <code>O(1)</code> extra memory is asked in nearly every campus placement interview. The trick is maintaining <strong>three pointers</strong>—<code>prev</code>, <code>cur</code>, and <code>nxt</code>—so flipping <code>cur-&gt;next = prev;</code> never drops the link to the remaining list!</p>
<h3>The 4-Line Dance Inside Every Iteration</h3>
<ul>
  <li><code>nxt = cur-&gt;next;</code> (save the rest of the chain before cutting it!)</li>
  <li><code>cur-&gt;next = prev;</code> (reverse the arrow backward)</li>
  <li><code>prev = cur; cur = nxt;</code> (slide both pointers forward one node)</li>
</ul>
<p>When <code>cur</code> reaches <code>NULL</code>, <code>prev</code> points directly to the brand-new head.</p>
""".strip(),
                "bengali_explanation": """
<p>ইন্টারভিউতে সবচেয়ে বেশি আসা প্রশ্নগুলোর একটি হলো কোনো অতিরিক্ত অ্যারে না নিয়ে মাত্র <code>O(1)</code> স্পেসে একটি লিঙ্কড লিস্ট উল্টে দেওয়া (Reverse)। এর জন্য তিনটি পয়েন্টার ব্যবহার করা হয়: <code>prev</code>, <code>cur</code> এবং <code>nxt</code>। প্রতি ধাপে প্রথমে <code>nxt = cur-&gt;next;</code> দিয়ে পরের নোডের ঠিকানা সেভ করে রাখা হয়, তারপর <code>cur-&gt;next = prev;</code> দিয়ে তীরটি পেছনের দিকে ঘুরিয়ে দেওয়া হয় এবং শেষে <code>prev = cur; cur = nxt;</code> করে এগিয়ে যাওয়া হয়। সবশেষে <code>cur</code> যখন <code>NULL</code> হয়, তখন <code>prev</code>-ই হয় নতুন হেড!</p>
""".strip(),
                "viva_questions": [
                    {"question": "Why is the third pointer nxt needed before executing cur->next = prev?", "answer": "Because overwriting cur->next breaks the link to the remaining nodes; nxt saves that address first."},
                    {"question": "What are the time and space complexities of iterative 3-pointer list reversal?", "answer": "Time is O(N) and extra space is O(1)."},
                    {"question": "Which pointer becomes the new head once the while (cur != NULL) loop finishes?", "answer": "prev points to the new head (the former last node)."},
                ],
                "quiz_json": [
                    mcq("In 3-pointer linked list reversal, which pointer holds the new head after the loop?", ["cur", "nxt", "prev", "NULL"], 2, "cur becomes NULL and prev stops at the last node (new head)."),
                    mcq("What is the extra space complexity of iterative 3-pointer reversal?", ["O(N)", "O(log N)", "O(1)", "O(N^2)"], 2, "Only 3 fixed pointers are used."),
                    mcq("Which line must execute BEFORE cur->next = prev;?", ["prev = cur;", "nxt = cur->next;", "cur = nxt;", "free(cur);"], 1, "Save cur->next in nxt first so the chain isn't lost."),
                ],
            },
            {
                "title": "Cycle Detection (Slow & Fast Pointers)",
                "slug": "dsa-linked-list-cycle-detection",
                "content_type": "Concept",
                "difficulty": "Medium",
                "is_interview_must": True,
                "order": 4,
                "meta_description": "Visualize Floyd's Tortoise and Hare Cycle Detection in a Linked List using slow (+1) and fast (+2) pointers in O(1) RAM.",
                "code_snippet": (
                    "#include <stdio.h>\n"
                    "\n"
                    "struct Node { int d; struct Node *next; };\n"
                    "int main() {\n"
                    "    struct Node n2 = {2, NULL}, n1 = {1, &n2};\n"
                    "    n2.next = &n1; // Cycle!\n"
                    "    struct Node *slow = &n1, *fast = &n1;\n"
                    "    while (fast && fast->next) {\n"
                    "        slow = slow->next; fast = fast->next->next;\n"
                    "        if (slow == fast) { printf(\"Cycle!\\n\"); break; }\n"
                    "    }\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 7, "n1 -> n2 -> n1 forms a loop! Both slow and fast start at n1 (0x1000).", [blk("0x1020", "slow", "0x1000", "Node*", "0x1000"), blk("0x1028", "fast", "0x1000", "Node*", "0x1000"), blk("0x1000", "n1 (1)", "next:0x1010", "Node*", "0x1010"), blk("0x1010", "n2 (2)", "next:0x1000", "Node", "0x1000")], ""),
                        step(2, 9, "Iter 1: slow moves +1 to n2 (0x1010); fast moves +2 (n1->n2->n1) back to 0x1000.", [blk("0x1020", "slow", "0x1010", "Node*", "0x1010"), blk("0x1028", "fast", "0x1000", "Node*", "0x1000"), blk("0x1000", "n1 (1)", "next:0x1010", "Node*", "0x1010"), blk("0x1010", "n2 (2)", "next:0x1000", "Node", "0x1000")], ""),
                        step(3, 10, "Iter 2: slow moves +1 to n1 (0x1000); fast moves +2 to n1 (0x1000). slow == fast -> Cycle detected!", [blk("0x1020", "slow", "0x1000", "Node*", "0x1000"), blk("0x1028", "fast", "0x1000", "Node*", "0x1000"), blk("0x1000", "n1 (1)", "next:0x1010", "Node*", "0x1010"), blk("0x1010", "n2 (2)", "next:0x1000", "Node", "0x1000")], "Cycle!", "slow == fast (TRUE)"),
                    ]
                },
                "english_explanation": """
<h2>Floyd's Tortoise &amp; Hare: Cycle Detection in <code>O(1)</code> Space</h2>
<p>If a linked list accidentally contains a cycle, a normal <code>while (cur != NULL)</code> loop spins forever! <strong>Floyd's Cycle Detection Algorithm</strong> uses a <strong>slow pointer</strong> (moves 1 step) and a <strong>fast pointer</strong> (moves 2 steps). If a loop exists, the fast runner inevitably laps and meets the slow runner inside the cycle—detecting cycles in <code>O(N)</code> time and <code>O(1)</code> extra memory without needing a Hash Set!</p>
<h3>Why Guard <code>while (fast &amp;&amp; fast-&gt;next)</code></h3>
<p>Because <code>fast</code> jumps two nodes (<code>fast-&gt;next-&gt;next</code>), checking both <code>fast != NULL</code> and <code>fast-&gt;next != NULL</code> prevents dereferencing <code>NULL-&gt;next</code> on acyclic even- or odd-length lists!</p>
""".strip(),
                "bengali_explanation": """
<p>লিঙ্কড লিস্টের ভেতরে কোনো লুপ বা সাইকেল (Cycle) থাকলে সাধারণ ট্রাভার্সাল অসীম লুপে আটকে যায়। অতিরিক্ত কোনো মেমোরি বা Hash Set না নিয়েই সাইকেল ধরার সেরা পদ্ধতি হলো <strong>Floyd's Tortoise &amp; Hare (Slow &amp; Fast Pointer)</strong> অ্যালগরিদম। এখানে <code>slow</code> পয়েন্টার ১ ঘর করে এগোয় এবং <code>fast</code> পয়েন্টার ২ ঘর করে এগোয়। যদি লিস্টে সাইকেল থাকে, তবে দ্রুতগতির পয়েন্টারটি ঘুরতে ঘুরতে অবশ্যই একসময় স্লো পয়েন্টারের সাথে একই নোডে দেখা করবে (<code>slow == fast</code>)! আর সাইকেল না থাকলে <code>fast</code> সবার আগে <code>NULL</code>-এ পৌঁছে থেমে যাবে।</p>
""".strip(),
                "viva_questions": [
                    {"question": "Why are two guards (fast != NULL && fast->next != NULL) required in Floyd's loop?", "answer": "Because fast advances two hops via fast->next->next, so both fast and fast->next must be non-NULL to avoid a NULL segfault."},
                    {"question": "What are the time and space complexities of Floyd's Cycle Detection?", "answer": "O(N) time and O(1) extra space (vs O(N) space for a Hash Set)."},
                    {"question": "Bonus: How can you also find the middle node of a linked list in one pass?", "answer": "Use the exact same slow (+1) and fast (+2) pointers: when fast reaches the end, slow sits at the middle node!"},
                ],
                "quiz_json": [
                    mcq("In Floyd's algorithm, if slow moves 1 step and fast moves 2 steps, what happens when a cycle exists?", ["fast hits NULL", "slow and fast eventually meet at the same node", "O(N^2) crash", "Only works for even length"], 1, "Because relative speed is 1 node/step, fast cannot jump over slow without landing on it."),
                    mcq("What is the space complexity of Floyd's cycle detection?", ["O(N)", "O(log N)", "O(1)", "O(N^2)"], 2, "Uses only two pointers."),
                    mcq("Why check fast != NULL before fast->next != NULL?", ["Order doesn't matter", "Short-circuit prevents reading fast->next when fast is NULL", "Faster", "Required by C++ only"], 1, "Short-circuit && protects against NULL dereference."),
                ],
            },
        ],
    },
    {
        "title": "Stacks, Queues & Array Patterns",
        "slug": "dsa-stacks-queues-array-patterns",
        "order": 3,
        "university_tags": "MAKAUT 1st/2nd Sem, B.Sc CS, Diploma",
        "description": "Solve interview classics with RAM clarity: Balanced Parentheses Stack, Circular Queue modulo arithmetic, Two Pointers, and Merging.",
        "topics": [
            {
                "title": "Valid Parentheses Using Stack",
                "slug": "dsa-valid-parentheses-stack",
                "content_type": "Lab Program",
                "difficulty": "Easy",
                "is_interview_must": True,
                "order": 1,
                "meta_description": "Solve Valid Parentheses in C++ using std::stack! Trace push/pop bracket matching in RAM step-by-step.",
                "code_snippet": (
                    "#include <iostream>\n"
                    "#include <stack>\n"
                    "using namespace std;\n"
                    "\n"
                    "int main() {\n"
                    "    string s = \"([)]\";\n"
                    "    stack<char> st;\n"
                    "    bool ok = true;\n"
                    "    for (char c : s) {\n"
                    "        if (c == '(' || c == '[') st.push(c);\n"
                    "        else if ((c == ')' && st.top() == '(') || (c == ']' && st.top() == '[')) st.pop();\n"
                    "        else { ok = false; break; }\n"
                    "    }\n"
                    "    cout << (ok && st.empty() ? \"Valid\" : \"Invalid\") << endl;\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 10, "c='(': push '(' onto Stack.", [blk("0x5000", "st", "['(']", "STL stack")], ""),
                        step(2, 10, "c='[': push '[' onto Stack (top='[').", [blk("0x5000", "st", "['(', '[']", "STL stack")], ""),
                        step(3, 12, "c=')': top is '[', NOT '(' -> mismatch! Sets ok=false and breaks.", [blk("0x1000", "ok", "false", "bool"), blk("0x5000", "st", "['(', '[']", "STL stack")], "", "top == '(' (FALSE)"),
                        step(4, 14, "Prints Invalid.", [blk("0x1000", "ok", "false", "bool")], "Invalid"),
                    ]
                },
                "english_explanation": """
<h2>Balanced Brackets: Valid Parentheses Using a Stack</h2>
<p>Compilers, JSON parsers, and code editors validate nested brackets <code>({[]})</code> in <strong><code>O(N)</code></strong> time using a <strong>LIFO Stack</strong>. Every opening bracket gets pushed onto the stack; every closing bracket must match the <em>most recently opened</em> bracket sitting at <code>st.top()</code>!</p>
<h3>Two Edge Cases Tested in Interviews</h3>
<ul>
  <li><strong>Closing bracket when stack is empty (e.g. <code>")"</code>):</strong> Always check <code>!st.empty()</code> BEFORE reading <code>st.top()</code>!</li>
  <li><strong>Leftover opening brackets at the end (e.g. <code>"(()"</code>):</strong> The loop finishes without mismatches, yet <code>st.empty()</code> is false—so return <code>ok &amp;&amp; st.empty()</code>!</li>
</ul>
""".strip(),
                "bengali_explanation": """
<p>কম্পাইলার বা কোড এডিটরে ব্র্যাকেটগুলো <code>({[]})</code> সঠিকভাবে বন্ধ হয়েছে কি না তা <strong>LIFO Stack</strong> দিয়ে মাত্র <code>O(N)</code> সময়ে যাচাই করা হয়। নিয়মটি খুব সোজা: কোনো ওপেনিং ব্র্যাকেট এলে স্ট্যাকে <code>push()</code> করো, আর ক্লোজিং ব্র্যাকেট এলে দেখো স্ট্যাকের একদম ওপরে (<code>st.top()</code>) তার জোড়া ওপেনিং ব্র্যাকেটটি আছে কি না—মিললে <code>pop()</code> করো, না মিললে Invalid! দুটি বিশেষ কেস মনে রাখবে: স্ট্যাক খালি অবস্থায় <code>top()</code> পড়া যাবে না, এবং লুপ শেষে <code>st.empty()</code> সত্য হতে হবে।</p>
""".strip(),
                "viva_questions": [
                    {"question": "Why is a Stack ideal for matching nested parentheses?", "answer": "Because the most recently opened bracket must be closed first, matching LIFO behavior."},
                    {"question": "What happens on input \"(()\" if you forget to check st.empty() at the end?", "answer": "You would falsely report \"Valid\" because no mismatch occurred during the loop even though an unclosed '(' remains."},
                    {"question": "What are the time and space complexities?", "answer": "O(N) time and O(N) worst-case stack space."},
                ],
                "quiz_json": [
                    mcq("For input \"([)]\", why does Valid Parentheses fail at index 2 (')')?", ["Stack is empty", "Top of stack is '[', which does not match ')'", "Too many brackets", "Syntax error"], 1, "LIFO requires the inner '[' to close before the outer '('."),
                    mcq("What must be checked at the end of the loop for input \"(((\"", ["st.size() == 3", "st.empty() must be true", "st.top() == ')'", "Nothing"], 1, "Unclosed brackets remain on the stack, so st.empty() is false."),
                    mcq("Before calling st.top() on a closing bracket, you must check:", ["st.size() > 1", "!st.empty()", "st.full()", "ok == false"], 1, "Calling top() on an empty stack causes undefined behavior."),
                ],
            },
            {
                "title": "Circular Queue & Modulo Wrapping",
                "slug": "dsa-circular-queue",
                "content_type": "Concept",
                "difficulty": "Medium",
                "is_interview_must": True,
                "order": 2,
                "meta_description": "Visualize Circular Queue index wrapping ((rear + 1) % CAP) in RAM! Solve linear queue wasted-slot problems cleanly.",
                "code_snippet": (
                    "#include <stdio.h>\n"
                    "#define CAP 3\n"
                    "\n"
                    "int main() {\n"
                    "    int q[CAP] = {10, 20, 0}, front = 1, rear = 1;\n"
                    "    // Enqueue 30 by wrapping rear via % CAP\n"
                    "    rear = (rear + 1) % CAP;\n"
                    "    q[rear] = 30;\n"
                    "    rear = (rear + 1) % CAP;\n"
                    "    q[rear] = 40; // Wraps back to index 0!\n"
                    "    printf(\"q[0]=%d q[2]=%d\\n\", q[0], q[2]);\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 5, "Array q[3] has front=1, rear=1 (index 0 was dequeued earlier and is free!).", [blk("0x1000", "q[0] (free)", "10"), blk("0x1004", "q[1]", "20"), blk("0x1008", "q[2]", "0"), blk("0x100C", "rear", "1")], ""),
                        step(2, 8, "rear = (1 + 1) % 3 = 2 -> stores 30 at q[2] (0x1008).", [blk("0x1000", "q[0] (free)", "10"), blk("0x1004", "q[1]", "20"), blk("0x1008", "q[2]", "30"), blk("0x100C", "rear", "2")], ""),
                        step(3, 10, "rear = (2 + 1) % 3 = 0 -> wraps around cleanly to reuse q[0] (0x1000) for 40!", [blk("0x1000", "q[0]", "40"), blk("0x1004", "q[1]", "20"), blk("0x1008", "q[2]", "30"), blk("0x100C", "rear", "0")], "q[0]=40 q[2]=30"),
                    ]
                },
                "english_explanation": """
<h2>Reusing Freed Array Slots: Circular Queue Modulo Arithmetic</h2>
<p>In a naive linear array queue, after dequeuing from the front, <code>front</code> moves right and leaves empty slots behind—causing a "Queue Full" false alarm even when RAM slots at index <code>0</code> are empty! A <strong>Circular Queue</strong> treats the array as a ring using <strong><code>(index + 1) % CAP</code></strong> so <code>rear</code> wraps right back around to index <code>0</code>.</p>
<h3>Full vs. Empty Check</h3>
<ul>
  <li>Maintain a <code>count</code> variable (<code>count == 0</code> empty, <code>count == CAP</code> full), OR check <code>(rear + 1) % CAP == front</code> (reserving 1 sentinel gap slot).</li>
</ul>
""".strip(),
                "bengali_explanation": """
<p>সাধারণ লিনিয়ার কিউতে (Linear Queue) সামনে থেকে ডেটা ডিলিট করার পরও <code>rear</code> শেষে পৌঁছে গেলে নতুন ডেটা ঢোকানো যায় না, যদিও সামনের ঘরগুলো ফাঁকা পড়ে থাকে! এই সমস্যা দূর করতে <strong>Circular Queue</strong> অ্যারেটিকে একটি বৃত্তের মতো ব্যবহার করে। এখানে পয়েন্টার বাড়াতে সরাসরি <code>rear++</code> না লিখে <strong><code>rear = (rear + 1) % CAP;</code></strong> লেখা হয়—ফলে শেষ ইনডেক্সের পর পয়েন্টারটি আবার <code>0</code> নম্বর ঘরে ফিরে এসে খালি জায়গা ব্যবহার করতে পারে।</p>
""".strip(),
                "viva_questions": [
                    {"question": "What drawback of a linear array queue does a Circular Queue solve?", "answer": "It prevents wasted empty slots left behind after dequeues by wrapping rear back to index 0 via modulo arithmetic."},
                    {"question": "What is the wrap-around formula for advancing front or rear in a circular queue of capacity CAP?", "answer": "index = (index + 1) % CAP."},
                    {"question": "How do you distinguish an empty vs full circular queue?", "answer": "Either track an explicit element count variable, or check (rear + 1) % CAP == front (leaving 1 slot empty)."},
                ],
                "quiz_json": [
                    mcq("For CAP = 5 and rear = 4, what is (rear + 1) % CAP?", ["5", "0", "1", "4"], 1, "5 % 5 wraps cleanly back to index 0."),
                    mcq("What condition detects a full circular queue (using 1 sentinel slot)?", ["rear == CAP", "front == rear", "(rear + 1) % CAP == front", "front == 0"], 2, "If advancing rear by 1 hits front, the ring is full."),
                    mcq("What is the time complexity of Circular Queue enqueue and dequeue?", ["O(N)", "O(1)", "O(log N)", "O(N^2)"], 1, "Modulo index math takes O(1) time."),
                ],
            },
            {
                "title": "Two-Pointer Technique (Pair Sum)",
                "slug": "dsa-two-pointer-pair-sum",
                "content_type": "Lab Program",
                "difficulty": "Medium",
                "is_interview_must": True,
                "order": 3,
                "meta_description": "Solve Sorted Two-Sum in O(N) time and O(1) space using left and right Two Pointers in RAM!",
                "code_snippet": (
                    "#include <stdio.h>\n"
                    "\n"
                    "int main() {\n"
                    "    int a[4] = {2, 7, 11, 15}, target = 18;\n"
                    "    int l = 0, r = 3;\n"
                    "    while (l < r) {\n"
                    "        int sum = a[l] + a[r];\n"
                    "        if (sum == target) { printf(\"%d+%d=18\\n\", a[l], a[r]); break; }\n"
                    "        else if (sum < target) l++;\n"
                    "        else r--;\n"
                    "    }\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 5, "Sorted array {2, 7, 11, 15}; l=0 (val 2), r=3 (val 15), target=18.", [blk("0x1000", "a[0..3]", "2, 7, 11, 15"), blk("0x1010", "l", "0"), blk("0x1014", "r", "3")], ""),
                        step(2, 9, "sum = 2 + 15 = 17 < 18 -> too small! Move l++ to index 1.", [blk("0x1000", "a[0..3]", "2, 7, 11, 15"), blk("0x1010", "l", "1"), blk("0x1014", "r", "3")], "", "17 < 18 (l++)"),
                        step(3, 8, "sum = a[1] (7) + a[3] (15) = 22 > 18 -> too big! Move r-- to index 2.", [blk("0x1000", "a[0..3]", "2, 7, 11, 15"), blk("0x1010", "l", "1"), blk("0x1014", "r", "2")], "", "22 > 18 (r--)"),
                        step(4, 8, "sum = a[1] (7) + a[2] (11) = 18 == 18 -> MATCH! Prints 7+11=18.", [blk("0x1000", "a[0..3]", "2, 7, 11, 15"), blk("0x1010", "l", "1"), blk("0x1014", "r", "2")], "7+11=18", "18 == 18 (TRUE)"),
                    ]
                },
                "english_explanation": """
<h2>From <code>O(N^2)</code> to <code>O(N)</code>: The Two-Pointer Technique</h2>
<p>Brute-force Pair Sum checks every pair <code>(i, j)</code> in <code>O(N^2)</code> time. On a <strong>sorted</strong> array, placing one index at the far left (<code>l = 0</code>) and one at the far right (<code>r = n - 1</code>) finds the target pair in a single <strong><code>O(N)</code></strong> pass with <code>O(1)</code> space! If <code>a[l] + a[r] &lt; target</code>, only <code>l++</code> can raise the sum; if <code>&gt; target</code>, only <code>r--</code> can lower it.</p>
""".strip(),
                "bengali_explanation": """
<p>সর্টেড অ্যারেতে নির্দিষ্ট যোগফলের (<code>target</code>) দুটি সংখ্যা খুঁজতে গেলে দুটি নেস্টেড লুপ চালিয়ে <code>O(N^2)</code> সময় লাগে। কিন্তু <strong>Two-Pointer Technique</strong> ব্যবহার করলে বাম প্রান্তে <code>l = 0</code> এবং ডান প্রান্তে <code>r = n - 1</code> রেখে মাত্র <strong><code>O(N)</code></strong> সময়ে ও <code>O(1)</code> স্পেসে উত্তর মেলে! যোগফল ছোট হলে <code>l++</code> করে মান বাড়ানো হয়, আর বড় হলে <code>r--</code> করে কমানো হয়।</p>
""".strip(),
                "viva_questions": [
                    {"question": "Why does the Two-Pointer Pair Sum algorithm require a sorted array?", "answer": "Sorted order guarantees that incrementing l increases the sum and decrementing r decreases the sum."},
                    {"question": "What are the time and space complexities of Two-Pointer Pair Sum?", "answer": "O(N) time and O(1) space (assuming input is already sorted)."},
                    {"question": "Why use while (l < r) rather than while (l <= r)?", "answer": "A valid pair requires two distinct indices; l == r would reuse the same element twice."},
                ],
                "quiz_json": [
                    mcq("For sorted {2, 7, 11, 15} and target = 18, if sum = 2 + 15 = 17, which pointer moves?", ["r--", "l++", "Both", "Stop"], 1, "Sum is too small, so advance left pointer l++ to increase it."),
                    mcq("What is the time complexity of Two-Pointer search on a sorted array?", ["O(N^2)", "O(N)", "O(log N)", "O(1)"], 1, "l and r together make at most N steps."),
                    mcq("Why must l < r hold instead of l <= r?", ["Avoids overflow", "Prevents pairing an element with itself", "Required by C", "Faster"], 1, "Two distinct elements require l < r."),
                ],
            },
            {
                "title": "Merge Two Sorted Arrays",
                "slug": "dsa-merge-two-sorted-arrays",
                "content_type": "Lab Program",
                "difficulty": "Medium",
                "is_interview_must": True,
                "order": 4,
                "meta_description": "Visualize the core Merge Step of Merge Sort! Combine two sorted arrays into one sorted array in O(N + M) time.",
                "code_snippet": (
                    "#include <stdio.h>\n"
                    "\n"
                    "int main() {\n"
                    "    int a[2] = {10, 30}, b[2] = {20, 40}, c[4];\n"
                    "    int i = 0, j = 0, k = 0;\n"
                    "    while (i < 2 && j < 2) c[k++] = (a[i] < b[j]) ? a[i++] : b[j++];\n"
                    "    while (i < 2) c[k++] = a[i++];\n"
                    "    while (j < 2) c[k++] = b[j++];\n"
                    "    printf(\"%d %d %d %d\\n\", c[0], c[1], c[2], c[3]);\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 4, "Two sorted inputs: a={10,30}, b={20,40}; output c[4] empty.", [blk("0x1000", "a[0..1]", "10, 30"), blk("0x1008", "b[0..1]", "20, 40"), blk("0x1010", "c[0..3]", "?,?,?,?")], ""),
                        step(2, 6, "Compare 10 < 20 -> c[0]=10; then 30 < 20 FALSE -> c[1]=20; then 30 < 40 -> c[2]=30.", [blk("0x1000", "a", "10, 30"), blk("0x1008", "b", "20, 40"), blk("0x1010", "c[0..3]", "10,20,30,?")], ""),
                        step(3, 8, "Remaining tail loop copies b[1]=40 into c[3] -> c = {10, 20, 30, 40}.", [blk("0x1010", "c[0..3]", "10,20,30,40")], "10 20 30 40"),
                    ]
                },
                "english_explanation": """
<h2>The Engine Behind Merge Sort: Merging Two Sorted Arrays in <code>O(N + M)</code></h2>
<p>Concatenating two sorted arrays and re-sorting wastes <code>O((N+M) log(N+M))</code> work. Using two read cursors (<code>i</code> for <code>a</code>, <code>j</code> for <code>b</code>) and one write cursor (<code>k</code> for <code>c</code>), you always pick the smaller front element and copy any leftover tail—achieving linear <strong><code>O(N + M)</code></strong> time! This exact merge step powers <code>O(N log N)</code> Merge Sort.</p>
""".strip(),
                "bengali_explanation": """
<p>দুটি আলাদা সাজানো অ্যারে <code>a</code> এবং <code>b</code>-কে একসাথে করে একটি নতুন সাজানো অ্যারে <code>c</code> বানানোর সবচেয়ে দ্রুত উপায় (<code>O(N + M)</code>) হলো টু-পয়েন্টার মার্জ! প্রতিটি ধাপে <code>a[i]</code> ও <code>b[j]</code>-এর মধ্যে ছোটটি <code>c[k]</code>-তে বসানো হয় এবং শেষে যে অ্যারের উপাদান বাকি থাকে তা কপি করা হয়। এটিই Merge Sort অ্যালগরিদমের মূল ভিত্তি।</p>
""".strip(),
                "viva_questions": [
                    {"question": "What is the time complexity of merging two sorted arrays of sizes N and M?", "answer": "O(N + M), because each element is inspected and copied exactly once."},
                    {"question": "Why are the two trailing while loops needed after while (i < N && j < M)?", "answer": "When one array finishes first, the remaining sorted elements of the other array must still be copied into c."},
                    {"question": "Which O(N log N) sorting algorithm is built directly on top of this merge procedure?", "answer": "Merge Sort (Divide and Conquer, stable sorting)."},
                ],
                "quiz_json": [
                    mcq("What is the time complexity to merge two sorted arrays of sizes N and M?", ["O(N * M)", "O(N + M)", "O(N log N)", "O(1)"], 1, "Each element is copied exactly once in linear time."),
                    mcq("Why is Merge Sort stable?", ["Uses random pivots", "Picking <= from left subarray on ties preserves original order", "In-place", "Uses Stack"], 1, "Choosing the left element on equality keeps equal keys in order."),
                    mcq("When a={10,30} finishes before b={20,40}, what copies 40 into c?", ["First while loop", "Trailing while(j < 2) loop", "Bubble sort", "Ignored"], 1, "The trailing loop drains whichever array still has remaining items."),
                ],
            },
        ],
    },
    {
        "title": "Trees & Graph Traversals (BFS / DFS)",
        "slug": "dsa-trees-and-graphs-bfs-dfs",
        "order": 4,
        "university_tags": "B.Sc CS, MAKAUT 1st/2nd Sem",
        "description": "Visualize Binary Search Trees (BST), Inorder/Preorder/Postorder traversals, Queue-based BFS, and Stack/Recursion DFS.",
        "topics": [
            {
                "title": "Binary Search Tree (BST) Insertion & Search",
                "slug": "dsa-bst-insertion-search",
                "content_type": "Concept",
                "difficulty": "Medium",
                "is_interview_must": True,
                "order": 1,
                "meta_description": "Visualize Binary Search Tree (left < root < right) pointers in RAM and O(log N) balanced search!",
                "code_snippet": (
                    "#include <stdio.h>\n"
                    "\n"
                    "struct Node { int v; struct Node *left, *right; };\n"
                    "int search(struct Node *r, int k) {\n"
                    "    if (!r) return 0;\n"
                    "    if (r->v == k) return 1;\n"
                    "    return (k < r->v) ? search(r->left, k) : search(r->right, k);\n"
                    "}\n"
                    "int main() {\n"
                    "    struct Node l = {10, NULL, NULL}, rt = {20, &l, NULL};\n"
                    "    printf(\"Found=%d\\n\", search(&rt, 10));\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 10, "Root rt (20) at 0x1000 links left pointer to child l (10) at 0x1020.", [blk("0x1000", "root (20)", "L:0x1020", "Node*", "0x1020"), blk("0x1020", "left (10)", "L:NULL R:NULL", "Node")], ""),
                        step(2, 7, "search(20, 10): 10 < 20 -> goes left to 0x1020!", [blk("0x1000", "root (20)", "L:0x1020", "Node*", "0x1020"), blk("0x1020", "left (10)", "L:NULL R:NULL", "Node")], "", "10 < 20 (GO LEFT)"),
                        step(3, 6, "r->v == 10 matches at 0x1020 -> returns 1! Prints Found=1.", [blk("0x1000", "root (20)", "L:0x1020", "Node*", "0x1020"), blk("0x1020", "left (10)", "MATCH!", "Node")], "Found=1"),
                    ]
                },
                "english_explanation": """
<h2>Hierarchical Search: Binary Search Tree (BST)</h2>
<p>A <strong>Binary Search Tree (BST)</strong> maintains a strict ordering rule at every node: <strong>all values in the left subtree are smaller than the node, and all values in the right subtree are larger</strong>. Just like Binary Search on arrays, every comparison discards an entire subtree—achieving <code>O(log N)</code> search on balanced trees (or <code>O(N)</code> worst case if skewed like a linked list).</p>
""".strip(),
                "bengali_explanation": """
<p><strong>Binary Search Tree (BST)</strong> হলো এমন একটি বাইনারি ট্রি যেখানে প্রতিটি নোডের বাম দিকের সাব-ট্রিতে ছোট মান এবং ডান দিকের সাব-ট্রিতে বড় মান থাকে। ফলে কোনো সংখ্যা খুঁজতে গেলে প্রতি ধাপে অর্ধেক ট্রি বাদ পড়ে যায়—সুষম (Balanced) ট্রিতে সময় লাগে মাত্র <code>O(log N)</code>, তবে একদিকে ঝুঁকে পড়লে (Skewed) <code>O(N)</code> সময় লাগতে পারে।</p>
""".strip(),
                "viva_questions": [
                    {"question": "What is the defining invariant of a Binary Search Tree?", "answer": "For every node, all keys in its left subtree are smaller and all keys in its right subtree are larger."},
                    {"question": "What is the worst-case search complexity in an unbalanced (skewed) BST?", "answer": "O(N), when elements are inserted in sorted order forming a single straight chain."},
                    {"question": "What does an Inorder traversal of a BST always produce?", "answer": "Keys in strictly sorted ascending order."},
                ],
                "quiz_json": [
                    mcq("Which traversal prints all elements of a BST in sorted ascending order?", ["Preorder", "Inorder (Left-Root-Right)", "Postorder", "Level Order"], 1, "Inorder visits smaller left subtree, root, then larger right subtree."),
                    mcq("What is the worst-case height of an unbalanced BST with N nodes?", ["log N", "N", "1", "N/2"], 1, "Inserting sorted keys creates a skewed chain of height N."),
                    mcq("When searching k=10 starting at root 20, which child pointer does BST follow?", ["right", "left", "parent", "both"], 1, "10 < 20 moves left."),
                ],
            },
            {
                "title": "Tree Traversals (Inorder, Preorder, Postorder)",
                "slug": "dsa-tree-traversals",
                "content_type": "Lab Program",
                "difficulty": "Medium",
                "is_interview_must": True,
                "order": 2,
                "meta_description": "Visualize Recursive Inorder (L-Root-R) Tree Traversal on the Call Stack in RAM!",
                "code_snippet": (
                    "#include <stdio.h>\n"
                    "\n"
                    "struct Node { int v; struct Node *l, *r; };\n"
                    "void inorder(struct Node *n) {\n"
                    "    if (!n) return;\n"
                    "    inorder(n->l); printf(\"%d \", n->v); inorder(n->r);\n"
                    "}\n"
                    "int main() {\n"
                    "    struct Node l={10,NULL,NULL}, r={30,NULL,NULL}, rt={20,&l,&r};\n"
                    "    inorder(&rt);\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 10, "inorder(20) pushes root onto Call Stack and recurses left to 10.", [blk("0x1000", "stack::n", "20 (root)"), blk("0x1020", "left", "10"), blk("0x1040", "right", "30")], ""),
                        step(2, 6, "inorder(10) hits NULL left, prints 10, hits NULL right, unwinds back to 20 -> prints 20!", [blk("0x1000", "stack::n", "20 (root)")], "10 20 "),
                        step(3, 6, "Recurses right to 30 and prints 30 -> final Inorder: 10 20 30.", [blk("0x1040", "stack::n", "30")], "10 20 30 "),
                    ]
                },
                "english_explanation": """
<h2>Depth-First Tree Traversals: Preorder, Inorder &amp; Postorder</h2>
<p>Unlike linear arrays, a tree branches two ways at every node, giving three classic recursive DFS traversal orders based on when the root is visited:</p>
<ul>
  <li><strong>Preorder (Root &rarr; Left &rarr; Right):</strong> Used to clone/serialize a tree.</li>
  <li><strong>Inorder (Left &rarr; Root &rarr; Right):</strong> Produces sorted output on a Binary Search Tree!</li>
  <li><strong>Postorder (Left &rarr; Right &rarr; Root):</strong> Used to safely <code>free</code>/<code>delete</code> tree nodes bottom-up!</li>
</ul>
""".strip(),
                "bengali_explanation": """
<p>বাইনারি ট্রি ঘোরার তিনটি প্রধান রিকার্সিভ পদ্ধতি আছে: <strong>Preorder</strong> (আগে Root, তারপর Left ও Right), <strong>Inorder</strong> (আগে Left, মাঝে Root, শেষে Right—যা BST-তে ছোট থেকে বড় সাজানো আউটপুট দেয়!), এবং <strong>Postorder</strong> (শেষে Root—যা ট্রি মেমোরি থেকে ডিলিট করতে কাজে লাগে)। প্রতিটি নোড মাত্র একবার ভিজিট হওয়ায় সময় লাগে <code>O(N)</code>।</p>
""".strip(),
                "viva_questions": [
                    {"question": "Which tree traversal order is safest when freeing all nodes of a binary tree?", "answer": "Postorder (Left-Right-Root), because children are freed before the parent node holding their pointers."},
                    {"question": "What are the time and space complexities of recursive tree traversal?", "answer": "O(N) time and O(H) auxiliary call stack space (where H is tree height: O(log N) balanced, O(N) skewed)."},
                    {"question": "How do you remember Pre, In, and Post order?", "answer": "They describe where the Root sits: Pre = Root first, In = Root middle, Post = Root last."},
                ],
                "quiz_json": [
                    mcq("For root=20 with left=10 and right=30, what does Postorder print?", ["20 10 30", "10 20 30", "10 30 20", "30 20 10"], 2, "Postorder visits Left (10), Right (30), then Root (20)."),
                    mcq("Which traversal is used to clone or reconstruct a prefix expression?", ["Inorder", "Preorder", "Postorder", "BFS"], 1, "Preorder visits Root first."),
                    mcq("What is the time complexity to traverse N tree nodes?", ["O(log N)", "O(N)", "O(N log N)", "O(N^2)"], 1, "Each of the N nodes is visited once."),
                ],
            },
            {
                "title": "Breadth-First Search (BFS) with Queue",
                "slug": "dsa-bfs-graph-traversal",
                "content_type": "Lab Program",
                "difficulty": "Hard",
                "is_interview_must": True,
                "order": 3,
                "meta_description": "Visualize Breadth-First Search (BFS) level-by-level traversal using a FIFO Queue and visited array in RAM!",
                "code_snippet": (
                    "#include <iostream>\n"
                    "#include <queue>\n"
                    "#include <vector>\n"
                    "using namespace std;\n"
                    "\n"
                    "int main() {\n"
                    "    vector<int> adj[3] = {{1, 2}, {}, {}};\n"
                    "    bool vis[3] = {true, false, false};\n"
                    "    queue<int> q; q.push(0);\n"
                    "    while (!q.empty()) {\n"
                    "        int u = q.front(); q.pop(); cout << u << \" \";\n"
                    "        for (int v : adj[u]) if (!vis[v]) { vis[v]=true; q.push(v); }\n"
                    "    }\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 9, "Start at node 0: mark vis[0]=true and push 0 into FIFO Queue.", [blk("0x1000", "vis[0..2]", "[1, 0, 0]"), blk("0x5000", "q", "[0]", "STL queue")], ""),
                        step(2, 12, "Pop u=0 (prints 0), mark neighbors 1 and 2 visited and push into queue -> q=[1, 2].", [blk("0x1000", "vis[0..2]", "[1, 1, 1]"), blk("0x5000", "q", "[1, 2]", "STL queue")], "0 "),
                        step(3, 11, "Pop 1 then 2 in FIFO order -> level-order traversal complete: 0 1 2.", [blk("0x1000", "vis[0..2]", "[1, 1, 1]"), blk("0x5000", "q", "[]", "STL queue")], "0 1 2 "),
                    ]
                },
                "english_explanation": """
<h2>Shortest Unweighted Paths: Breadth-First Search (BFS)</h2>
<p><strong>Breadth-First Search (BFS)</strong> explores a graph or tree strictly <strong>level by level</strong>—visiting all neighbors at distance 1 before distance 2—using a <strong>FIFO <code>std::queue</code></strong> and a <code>visited</code> array so cyclic edges never cause infinite loops. In unweighted graphs, BFS automatically guarantees finding the <strong>shortest path</strong> in <code>O(V + E)</code> time!</p>
<h3>Common Interview Mistake</h3>
<ul>
  <li><strong>Marking <code>vis[v] = true</code> when popping instead of when pushing:</strong> Pushing duplicates of the same neighbor before popping explodes memory and slows down dense graphs! Always mark <code>vis[v] = true</code> the instant you push <code>v</code> into the queue.</li>
</ul>
""".strip(),
                "bengali_explanation": """
<p>গ্রাফ বা ট্রির প্রতিটি স্তর (Level-by-Level) অনুযায়ী কাছের নোডগুলো আগে ভিজিট করার পদ্ধতি হলো <strong>Breadth-First Search (BFS)</strong>। এর জন্য একটি <strong>FIFO Queue</strong> এবং একটি <code>visited</code> অ্যারে লাগে। আনওয়েটেড (Unweighted) গ্রাফে সবচেয়ে কম দূরত্বে পৌঁছানোর রাস্তা বের করতে BFS ব্যবহৃত হয়, এবং এর সময় জটিলতা হলো <code>O(V + E)</code>। মনে রাখবে, কোনো নোড কিউতে <code>push()</code> করার সাথে সাথেই তাকে <code>visited = true</code> করে দিতে হয়, নাহলে একই নোড একাধিকবার কিউতে ঢুকে পড়বে।</p>
""".strip(),
                "viva_questions": [
                    {"question": "Which data structure powers BFS and what is its time complexity on an adjacency list?", "answer": "A FIFO Queue; time complexity is O(V + E) where V is vertices and E is edges."},
                    {"question": "Why should vis[v] = true be set when pushing into the queue rather than when popping?", "answer": "To prevent the same unvisited neighbor from being pushed multiple times by different parents."},
                    {"question": "What major problem does BFS solve automatically on unweighted graphs?", "answer": "Single-source shortest path (minimum number of edges)."},
                ],
                "quiz_json": [
                    mcq("Which data structure does BFS use?", ["Stack", "FIFO Queue", "Priority Queue", "Binary Heap"], 1, "BFS visits level-by-level using a FIFO queue."),
                    mcq("What is the time complexity of BFS using an adjacency list?", ["O(V * E)", "O(V + E)", "O(V^2)", "O(log V)"], 1, "Each vertex and edge is processed once."),
                    mcq("When should you mark vis[neighbor] = true in BFS?", ["Right when pushing neighbor into queue", "After program exits", "Only on leaf nodes", "Never"], 0, "Marking at push prevents duplicate queue entries."),
                ],
            },
            {
                "title": "Depth-First Search (DFS) & Recursion",
                "slug": "dsa-dfs-graph-traversal",
                "content_type": "Lab Program",
                "difficulty": "Hard",
                "is_interview_must": True,
                "order": 4,
                "meta_description": "Visualize Depth-First Search (DFS) recursive exploration on an adjacency list in RAM, plus cycle and connected-component uses.",
                "code_snippet": (
                    "#include <iostream>\n"
                    "#include <vector>\n"
                    "using namespace std;\n"
                    "\n"
                    "void dfs(int u, vector<int> adj[], bool vis[]) {\n"
                    "    vis[u] = true; cout << u << \" \";\n"
                    "    for (int v : adj[u]) if (!vis[v]) dfs(v, adj, vis);\n"
                    "}\n"
                    "int main() {\n"
                    "    vector<int> adj[3] = {{1}, {2}, {}};\n"
                    "    bool vis[3] = {false};\n"
                    "    dfs(0, adj, vis);\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 12, "main() starts dfs(0) -> vis=[1,0,0], prints 0, dives deep into neighbor 1.", [blk("0x1000", "vis[0..2]", "[1, 0, 0]"), blk("0x1020", "stack::u", "0")], "0 "),
                        step(2, 7, "dfs(1) marks vis[1]=1, prints 1, dives deep into neighbor 2.", [blk("0x1000", "vis[0..2]", "[1, 1, 0]"), blk("0x1030", "stack::u", "1")], "0 1 "),
                        step(3, 6, "dfs(2) marks vis[2]=1, prints 2, and unwinds the Call Stack back to main().", [blk("0x1000", "vis[0..2]", "[1, 1, 1]"), blk("0x1040", "stack::u", "2")], "0 1 2 "),
                    ]
                },
                "english_explanation": """
<h2>Deep Exploration: Depth-First Search (DFS)</h2>
<p><strong>Depth-First Search (DFS)</strong> plunges as deep as possible down one path before backtracking—powered either by the CPU's <strong>Recursion Call Stack</strong> or an explicit <strong>LIFO <code>std::stack</code></strong>. Running in <code>O(V + E)</code> time, DFS is the backbone of topological sorting, cycle detection, connected components, and maze/backtracking problems.</p>
""".strip(),
                "bengali_explanation": """
<p>একটি পথ ধরে শেষ প্রান্ত পর্যন্ত গভীরভাবে গিয়ে তারপর ফিরে এসে (Backtrack) অন্য পথ খোঁজার অ্যালগরিদম হলো <strong>Depth-First Search (DFS)</strong>। এটি সাধারণত রিকার্সন (Call Stack) অথবা <code>std::stack</code> দিয়ে লেখা হয় এবং <code>O(V + E)</code> সময়ে কাজ করে। গ্রাফের কানেক্টেড কম্পোনেন্ট গোনা, সাইকেল খোঁজা বা টপোলজিক্যাল সর্টিংয়ের মতো গুরুত্বপূর্ণ ইন্টারভিউ সমস্যার জন্য DFS অপরিহার্য।</p>
""".strip(),
                "viva_questions": [
                    {"question": "Which data structure underlies Depth-First Search (DFS)?", "answer": "A LIFO Stack (either the implicit recursion Call Stack or an explicit std::stack)."},
                    {"question": "Name three classic graph problems solved using DFS.", "answer": "Connected components, cycle detection, and Topological Sort (DAG ordering)."},
                    {"question": "What is the time complexity of DFS on a graph with V vertices and E edges?", "answer": "O(V + E) using an adjacency list."},
                ],
                "quiz_json": [
                    mcq("Which structure manages backtracking in recursive DFS?", ["FIFO Queue", "Call Stack (LIFO)", "Min-Heap", "Hash Set"], 1, "Recursive calls push and unwind via the Call Stack."),
                    mcq("For path 0 -> 1 -> 2, in what order does recursive dfs(0) print nodes?", ["2 1 0", "0 1 2", "0 2 1", "1 0 2"], 1, "Pre-visit printing outputs 0, then dives to 1, then 2."),
                    mcq("What is the time complexity of DFS on an adjacency list?", ["O(V + E)", "O(V^2)", "O(E log V)", "O(1)"], 0, "Each vertex and edge is explored once."),
                ],
            },
        ],
    },
]
