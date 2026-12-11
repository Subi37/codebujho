from .c_quizzes_and_errors import mcq
from .helpers import blk, step

CPP_MODULES_7_8 = [
    {
        "title": "STL Algorithms & Lambdas",
        "slug": "cpp-stl-algorithms-and-lambdas",
        "order": 7,
        "university_tags": "B.Sc CS, Diploma, MAKAUT 1st/2nd Sem",
        "description": "Leverage <algorithm> powerhouses: std::sort with custom comparators, binary_search/lower_bound, C++11 lambdas, and range-based for loops.",
        "topics": [
            {
                "title": "std::sort & Custom Comparators",
                "slug": "cpp-std-sort-and-custom-comparators",
                "content_type": "Lab Program",
                "order": 1,
                "meta_description": "Sort C++ vectors in O(N log N) using std::sort and custom descending comparators (greater<int> or lambda).",
                "code_snippet": (
                    "#include <iostream>\n"
                    "#include <vector>\n"
                    "#include <algorithm>\n"
                    "using namespace std;\n"
                    "\n"
                    "int main() {\n"
                    "    vector<int> v = {30, 10, 20};\n"
                    "    sort(v.begin(), v.end());\n"
                    "    cout << v[0] << \" \" << v[1] << \" \" << v[2] << endl;\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 7, "vector v holds unsorted {30, 10, 20} on the Heap.", [blk("0x5000", "v[0..2]", "[30, 10, 20]", "heap vector", capacity=3)], ""),
                        step(2, 8, "sort(v.begin(), v.end()) runs Introsort in O(N log N) -> rearranges Heap in-place to [10, 20, 30].", [blk("0x5000", "v[0..2]", "[10, 20, 30]", "heap vector", capacity=3)], ""),
                        step(3, 9, "Prints sorted elements: 10 20 30.", [blk("0x5000", "v[0..2]", "[10, 20, 30]", "heap vector", capacity=3)], "10 20 30"),
                    ]
                },
                "english_explanation": """
<h2>Blazing-Fast Sorting with <code>std::sort</code> &amp; Custom Comparators</h2>
<p>Instead of writing slow <code>O(N^2)</code> Bubble Sort loops, C++'s <strong><code>std::sort()</code></strong> (from <code>&lt;algorithm&gt;</code>) sorts arrays and vectors in guaranteed <strong><code>O(N log N)</code></strong> worst-case time using <strong>Introsort</strong>—a hybrid of Quicksort, Heapsort, and Insertion Sort.</p>
<h3>Real-Life Analogy: Automatic Library Organizer</h3>
<p>Hand <code>sort(v.begin(), v.end())</code> the start and end boundaries of your shelf, and it sorts everything cleanly in place. Want descending order or custom student-GPA sorting? Pass a third argument—either <code>greater&lt;int&gt;()</code> or a concise custom comparator returning <code>true</code> when element <code>a</code> should come <em>before</em> element <code>b</code>.</p>
<h3>Strict Weak Ordering Rule</h3>
<ul>
  <li>A custom comparator <code>bool cmp(int a, int b)</code> must return <code>false</code> when <code>a == b</code>! Using <code>&lt;=</code> instead of <code>&lt;</code> (or <code>&gt;=</code> instead of <code>&gt;</code>) violates strict weak ordering and can crash <code>std::sort</code> on equal elements!</li>
  <li>Works on plain C arrays too: <code>sort(arr, arr + n);</code>.</li>
</ul>
<h3>Common College Lab Mistakes</h3>
<ul>
  <li><strong>Forgetting <code>#include &lt;algorithm&gt;</code>:</strong> Always include <code>&lt;algorithm&gt;</code> for <code>sort</code>, <code>reverse</code>, <code>min</code>, and <code>max</code>.</li>
  <li><strong>Using <code>&lt;=</code> inside a comparator:</strong> Always use strict <code>&lt;</code> or <code>&gt;</code>.</li>
</ul>
""".strip(),
                "bengali_explanation": """
<p>সি-তে বাবল সর্ট বা সিলেকশন সর্ট লিখতে অনেক সময় এবং <code>O(N^2)</code> জটিলতা লাগত। সি++-এর <code>&lt;algorithm&gt;</code> হেডারের <strong><code>std::sort(v.begin(), v.end())</code></strong> মাত্র এক লাইনেই <strong><code>O(N log N)</code></strong> সময়ে ভেক্টর বা অ্যারে সাজিয়ে দেয় (ভেতরে এটি Quicksort, Heapsort ও Insertion Sort-এর হাইব্রিড Introsort ব্যবহার করে)। বড় থেকে ছোট সাজাতে চাইলে তৃতীয় আর্গুমেন্ট হিসেবে <code>greater&lt;int&gt;()</code> বা নিজের লেখা কাস্টম Comparator ফাংশন দেওয়া যায়। মনে রাখবে, কাস্টম কম্পারেটরে কখনোই <code>&lt;=</code> বা <code>&gt;=</code> ব্যবহার করবে না—সর্বদা <code>&lt;</code> বা <code>&gt;</code> লিখতে হয়, নাহলে সমান মানের ক্ষেত্রে ক্র্যাশ করতে পারে।</p>
""".strip(),
                "viva_questions": [
                    {"question": "Which sorting algorithm does C++ std::sort() use internally and what is its worst-case complexity?", "answer": "Introsort (a hybrid of Quicksort, Heapsort, and Insertion Sort), guaranteeing O(N log N) worst-case time."},
                    {"question": "How do you sort a vector in descending order with std::sort?", "answer": "Pass greater<int>() as the third argument: sort(v.begin(), v.end(), greater<int>());."},
                    {"question": "Why must a custom comparator return false when a == b?", "answer": "std::sort requires strict weak ordering; returning true for equal elements (like using <=) causes out-of-bounds undefined behavior."},
                ],
                "quiz_json": [
                    mcq("What is the worst-case time complexity of C++ std::sort()?", ["O(N^2)", "O(N log N)", "O(N)", "O(log N)"], 1, "Introsort falls back to Heapsort when recursion gets deep, ensuring O(N log N)."),
                    mcq("How do you sort int arr[5] using std::sort?", ["sort(arr, 5);", "sort(arr, arr + 5);", "arr.sort();", "sort(arr[0], arr[4]);"], 1, "Pass pointer range [arr, arr + n)."),
                    mcq("Which comparator bug violates strict weak ordering in std::sort?", ["return a > b;", "return a < b;", "return a <= b;", "greater<int>()"], 2, "<= returns true for equal elements, violating irreflexivity."),
                ],
            },
            {
                "title": "Binary Search (binary_search, lower_bound)",
                "slug": "cpp-stl-binary-search-lower-bound",
                "content_type": "Lab Program",
                "order": 2,
                "meta_description": "Perform O(log N) searches in sorted C++ vectors using binary_search() and lower_bound() from <algorithm>.",
                "code_snippet": (
                    "#include <iostream>\n"
                    "#include <vector>\n"
                    "#include <algorithm>\n"
                    "using namespace std;\n"
                    "\n"
                    "int main() {\n"
                    "    vector<int> v = {10, 20, 30, 40};\n"
                    "    bool found = binary_search(v.begin(), v.end(), 30);\n"
                    "    auto it = lower_bound(v.begin(), v.end(), 25);\n"
                    "    cout << \"found=\" << found << \" lb=\" << *it << endl;\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 7, "Sorted vector v = {10, 20, 30, 40} sits on the Heap.", [blk("0x5000", "v[0..3]", "[10, 20, 30, 40]", "heap vector", capacity=4)], ""),
                        step(2, 8, "binary_search(..., 30) halves range in O(log N) and returns found = true (1).", [blk("0x1000", "found", "true", "bool"), blk("0x5000", "v[0..3]", "[10, 20, 30, 40]", "heap vector", capacity=4)], ""),
                        step(3, 9, "lower_bound(..., 25) finds first element >= 25, pointing iterator `it` at 30.", [blk("0x1000", "found", "true", "bool"), blk("0x1008", "it", "-> 30", "iterator*"), blk("0x5000", "v[0..3]", "[10, 20, 30, 40]", "heap vector", capacity=4)], ""),
                        step(4, 10, "Prints found=1 lb=30.", [blk("0x1000", "found", "true", "bool"), blk("0x1008", "it", "-> 30", "iterator*")], "found=1 lb=30"),
                    ]
                },
                "english_explanation": """
<h2>Logarithmic Searches: <code>binary_search</code> &amp; <code>lower_bound</code></h2>
<p>Once an array or vector is sorted, scanning linearly in <code>O(N)</code> wastes time. The <code>&lt;algorithm&gt;</code> header provides built-in <code>O(log N)</code> binary-search helpers: <strong><code>binary_search()</code></strong> (returns <code>true</code>/<code>false</code>), <strong><code>lower_bound()</code></strong> (iterator to first element <code>&ge; key</code>), and <strong><code>upper_bound()</code></strong> (iterator to first element <code>&gt; key</code>).</p>
<h3>Real-Life Analogy: Flipping Open a Dictionary</h3>
<p>Looking up a word in an alphabetical dictionary means opening near the middle and discarding half the pages at every step—even across 1,000,000 entries, binary search takes at most 20 steps!</p>
<h3>Getting the Exact Index from <code>lower_bound</code></h3>
<ul>
  <li>Compute index via iterator subtraction: <code>int idx = lower_bound(v.begin(), v.end(), key) - v.begin();</code>.</li>
  <li>Count duplicates in a sorted array in <code>O(log N)</code>: <code>upper_bound(...) - lower_bound(...)</code>.</li>
</ul>
<h3>Common Exam &amp; Lab Mistakes</h3>
<ul>
  <li><strong>Calling <code>binary_search</code> on an unsorted vector:</strong> Gives completely wrong answers without warning! Always <code>sort()</code> first.</li>
  <li><strong>Dereferencing <code>*it</code> when all elements are smaller than key:</strong> If <code>key</code> exceeds every element, <code>lower_bound</code> returns <code>v.end()</code>—always check <code>if (it != v.end())</code> before reading <code>*it</code>!</li>
</ul>
""".strip(),
                "bengali_explanation": """
<p>সর্টেড বা সাজানো অ্যারেতে <code>O(log N)</code> সময়ে দ্রুত কোনো সংখ্যা খুঁজতে সি++-এর <code>&lt;algorithm&gt;</code> হেডারে রেডিমেড ফাংশন রয়েছে: <strong><code>binary_search()</code></strong> শুধু মানটি আছে কি না তা <code>true/false</code>-এ জানায়; আর <strong><code>lower_bound()</code></strong> দেয় প্রদত্ত মানের সমান বা তার ঠিক বড় প্রথম উপাদানটির ইটারেটর (যেমন ২৫ খুঁজলে ৩০-কে নির্দেশ করবে)। ইনডেক্স নম্বর বের করতে চাইলে <code>it - v.begin()</code> বিয়োগ করলেই চলে। তবে দুটি সতর্কতা মনে রাখবে: ১. ভেক্টরটি অবশ্যই আগে থেকেই <code>sort()</code> করা থাকতে হবে; এবং ২. <code>lower_bound</code> যদি <code>v.end()</code> রিটার্ন করে তবে <code>*it</code> প্রিন্ট করা যাবে না।</p>
""".strip(),
                "viva_questions": [
                    {"question": "What is the prerequisite before calling std::binary_search or std::lower_bound?", "answer": "The range [begin, end) must already be sorted in ascending order (or according to the same comparator)."},
                    {"question": "Distinguish between lower_bound(x) and upper_bound(x).", "answer": "lower_bound returns an iterator to the first element >= x; upper_bound returns an iterator to the first element strictly > x."},
                    {"question": "How do you convert the iterator returned by lower_bound on a vector into an integer index?", "answer": "Subtract v.begin(): int idx = it - v.begin();."},
                ],
                "quiz_json": [
                    mcq("For sorted v = {10, 20, 30, 40}, what value does *lower_bound(v.begin(), v.end(), 20) return?", ["10", "20", "30", "v.end()"], 1, "lower_bound finds the first element >= 20, which is 20 itself."),
                    mcq("For sorted v = {10, 20, 30, 40}, what does *upper_bound(v.begin(), v.end(), 20) return?", ["20", "30", "10", "40"], 1, "upper_bound finds the first element strictly > 20, which is 30."),
                    mcq("What happens if you run binary_search on an unsorted vector?", ["Sorts automatically", "Gives unreliable/wrong results", "Throws exception", "Runs in O(1)"], 1, "Binary search assumes sorted order."),
                ],
            },
            {
                "title": "Lambda Expressions & Captures",
                "slug": "cpp-lambda-expressions-and-captures",
                "content_type": "Concept",
                "order": 3,
                "meta_description": "Learn C++11 Lambda anonymous functions [capture](params){ body } with value vs reference captures.",
                "code_snippet": (
                    "#include <iostream>\n"
                    "using namespace std;\n"
                    "\n"
                    "int main() {\n"
                    "    int factor = 3;\n"
                    "    auto mult = [factor](int x) { return x * factor; };\n"
                    "    int res = mult(5);\n"
                    "    cout << \"res = \" << res << endl;\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 5, "int factor = 3 sits on the Stack at 0x1000.", [blk("0x1000", "factor", "3", "int")], ""),
                        step(2, 6, "Lambda `mult` captures a copy of factor (=3) inside its closure object at 0x1008.", [blk("0x1000", "factor", "3", "int"), blk("0x1008", "mult.factor", "3", "object")], ""),
                        step(3, 7, "Calling mult(5) computes 5 * 3 = 15 and stores it in res (0x1010).", [blk("0x1000", "factor", "3", "int"), blk("0x1008", "mult.factor", "3", "object"), blk("0x1010", "res", "15", "int")], ""),
                        step(4, 8, "Prints res = 15.", [blk("0x1000", "factor", "3", "int"), blk("0x1008", "mult.factor", "3", "object"), blk("0x1010", "res", "15", "int")], "res = 15"),
                    ]
                },
                "english_explanation": """
<h2>Inline Anonymous Functions: C++11 Lambdas &amp; Captures</h2>
<p>Suppose you need a quick custom rule inside <code>std::sort()</code> or a tiny helper callback used only once. Writing a separate named function far above <code>main()</code> clutters your code. C++11 introduced <strong>Lambda Expressions</strong>—anonymous inline functions written right where you need them using the syntax <strong><code>[capture](params) { body }</code></strong>.</p>
<h3>Real-Life Analogy: A Disposable Post-it Instruction Note</h3>
<p>Instead of publishing an official rulebook (a top-level named function), a lambda is a quick instruction note handed directly to <code>sort()</code>—and the square brackets <code>[...]</code> let that note snapshot nearby variables from <code>main()</code>!</p>
<h3>Understanding Capture Modes <code>[...]</code></h3>
<ul>
  <li><code>[]</code>: Captures nothing from the surrounding scope.</li>
  <li><code>[factor]</code> or <code>[=]</code>: Captures variables <strong>by value</strong> (creates a read-only copy inside the lambda closure object).</li>
  <li><code>[&amp;factor]</code> or <code>[&amp;]</code>: Captures variables <strong>by reference</strong> so the lambda can mutate the caller's RAM directly!</li>
</ul>
<h3>Common Exam &amp; Interview Mistakes</h3>
<ul>
  <li><strong>Modifying a by-value captured variable:</strong> Writing <code>[factor]() { factor++; }</code> fails to compile unless marked <code>mutable</code>—and even then it mutates only the lambda's internal copy! Use <code>[&amp;factor]</code> to mutate the original.</li>
  <li><strong>Dangling reference capture:</strong> Never store or return a lambda capturing local variables by <code>[&amp;]</code> after the enclosing function returns.</li>
</ul>
""".strip(),
                "bengali_explanation": """
<p>একটি ছোট ফাংশন শুধুমাত্র একবার ব্যবহার করার জন্য আলাদা নাম দিয়ে ফাংশন না লিখে C++11-এ <strong>Lambda Expression</strong> ব্যবহার করা যায়। এর গঠন হলো: <strong><code>[capture](parameters) { body }</code></strong>। এখানে বর্গাকার বন্ধনী <code>[...]</code>-এর কাজ হলো আশেপাশের লোকাল ভ্যারিয়েবলগুলোকে ল্যাম্বডার ভেতরে নিয়ে আসা। যেমন <code>[factor]</code> বা <code>[=]</code> লিখলে বাইরের ভ্যারিয়েবলের একটি কপি (By Value) ভেতরে আসে (যা পরিবর্তন করা যায় না), আর <code>[&amp;factor]</code> বা <code>[&amp;]</code> লিখলে আসল ঠিকানা (By Reference) আসে যাতে ভেতর থেকে মান বদলানো যায়। <code>std::sort()</code>-এ কাস্টম কম্পারেটর লিখতে ল্যাম্বডা সবচেয়ে বেশি ব্যবহৃত হয়।</p>
""".strip(),
                "viva_questions": [
                    {"question": "What are the three main parts of a C++ lambda expression?", "answer": "The capture clause [...], parameter list (...), and function body {...} (with optional -> return_type)."},
                    {"question": "Explain the difference between [=] and [&] capture clauses.", "answer": "[=] captures used outer variables by value (copies), whereas [&] captures them by reference (allowing direct mutation)."},
                    {"question": "Why does a lambda compile to a fast inline call?", "answer": "The compiler generates a unique unnamed functor (closure) class whose operator() can be inlined with zero function-pointer overhead."},
                ],
                "quiz_json": [
                    mcq("Which capture list captures all referenced outer variables by reference?", ["[]", "[=]", "[&]", "[*]"], 2, "[&] captures outer variables by reference."),
                    mcq("What happens in [x]() { x++; }; without mutable?", ["Increments outer x", "Compilation error (by-value capture is const)", "Increments copy", "Crash"], 1, "By-value captures are read-only unless marked mutable."),
                    mcq("Which keyword typically stores a lambda variable cleanly?", ["var", "auto", "lambda", "func"], 1, "Each lambda has a unique compiler-generated closure type best stored with auto."),
                ],
            },
            {
                "title": "Range-Based for Loops (& vs Copy)",
                "slug": "cpp-range-based-for-loop-ref-vs-copy",
                "content_type": "Concept",
                "order": 4,
                "meta_description": "Use C++11 range-based for loops (for (auto &x : v)) cleanly and see why missing & modifies only a temporary copy in RAM.",
                "code_snippet": (
                    "#include <iostream>\n"
                    "#include <vector>\n"
                    "using namespace std;\n"
                    "\n"
                    "int main() {\n"
                    "    vector<int> v = {2, 4, 6};\n"
                    "    for (int &x : v) { x *= 10; }\n"
                    "    cout << v[0] << \" \" << v[1] << \" \" << v[2] << endl;\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 6, "vector v holds {2, 4, 6} in Heap slots.", [blk("0x5000", "v[0]", "2", "heap vector"), blk("0x5004", "v[1]", "4", "heap vector"), blk("0x5008", "v[2]", "6", "heap vector")], ""),
                        step(2, 7, "x aliases v[0] (0x5000) via `&`, multiplying 2 * 10 = 20 in place.", [blk("0x5000", "v[0] (x)", "20", "heap vector"), blk("0x5004", "v[1]", "4", "heap vector"), blk("0x5008", "v[2]", "6", "heap vector")], ""),
                        step(3, 7, "x aliases v[1] (40) then v[2] (60), mutating the Heap elements directly!", [blk("0x5000", "v[0]", "20", "heap vector"), blk("0x5004", "v[1]", "40", "heap vector"), blk("0x5008", "v[2]", "60", "heap vector")], ""),
                        step(4, 8, "Prints 20 40 60.", [blk("0x5000", "v[0]", "20", "heap vector"), blk("0x5004", "v[1]", "40", "heap vector"), blk("0x5008", "v[2]", "60", "heap vector")], "20 40 60"),
                    ]
                },
                "english_explanation": """
<h2>Cleaner Iteration: Range-Based <code>for</code> Loops (Copy vs. <code>&amp;</code> Reference)</h2>
<p>C++11 introduced the <strong>range-based <code>for</code> loop</strong> (<code>for (auto x : container)</code>) to eliminate verbose index and iterator boilerplate while preventing off-by-one boundary bugs. Yet one tiny character—<strong><code>&amp;</code></strong>—makes the difference between editing the actual vector elements in RAM versus editing a disposable copy!</p>
<h3>Real-Life Analogy: Editing a Live Document vs. Editing a Printout</h3>
<p>Writing <code>for (int x : v)</code> hands you a fresh photocopy of each element; writing <code>x *= 10;</code> alters only the photocopy and leaves <code>v</code> unchanged! Writing <strong><code>for (int &amp;x : v)</code></strong> aliases each element in place, mutating <code>v</code> directly.</p>
<h3>Choosing the Right Loop Variable Form</h3>
<ul>
  <li><code>for (auto x : v)</code>: Copies each element (fine for <code>int</code>, slow for <code>string</code> or <code>vector</code>).</li>
  <li><code>for (const auto &amp;x : v)</code>: Zero-copy read-only access—best default for strings, pairs, and structs!</li>
  <li><code>for (auto &amp;x : v)</code>: Zero-copy read-write access for mutating elements in place.</li>
</ul>
<h3>Common College Lab Mistakes</h3>
<ul>
  <li><strong>Calling <code>v.push_back()</code> inside a range-based <code>for</code> loop over <code>v</code>:</strong> Modifying the container's structure while iterating invalidates its hidden iterators and causes undefined behavior!</li>
</ul>
""".strip(),
                "bengali_explanation": """
<p>C++11-এ ইনডেক্স বা ইটারেটর ছাড়াই ভেক্টর বা অ্যারে ঘোরার সবচেয়ে পরিষ্কার উপায় হলো <strong>Range-Based For Loop</strong>। যেমন <code>for (int &amp;x : v)</code>। এখানে একটি খুব গুরুত্বপূর্ণ বিষয় হলো <code>&amp;</code> চিহ্ন দেওয়া বনাম না দেওয়া: যদি শুধু <code>for (int x : v)</code> লেখো, তবে প্রতিবার ভেক্টরের মানের একটি কপি <code>x</code>-এ আসে—তাই ভেতরে <code>x *= 10</code> করলেও আসল ভেক্টর বদলায় না! কিন্তু <code>int &amp;x</code> লিখলে <code>x</code> সরাসরি মেমোরির মূল উপাদানকে নির্দেশ করে এবং ভেক্টরকে বদলে দেয়। আর শুধু পড়ার জন্য বড় অবজেক্টে <code>const auto &amp;x</code> ব্যবহার করা সবচেয়ে দ্রুত ও নিরাপদ।</p>
""".strip(),
                "viva_questions": [
                    {"question": "Why does for(int x : v) { x *= 10; } leave vector v unchanged?", "answer": "Because x receives a copy of each element; use a reference (int &x) to modify elements inside v."},
                    {"question": "When should you write for(const auto &s : names) instead of for(auto s : names)?", "answer": "Whenever elements are non-trivial (like std::string or structs) and read-only, to avoid expensive copying on every iteration."},
                    {"question": "Is it safe to call v.push_back() while looping over v with a range-based for loop?", "answer": "No! Reallocation during push_back invalidates the loop's internal begin/end iterators."},
                ],
                "quiz_json": [
                    mcq("After vector<int> v={2,4}; for(int x : v) x*=10; what is v[0]?", ["20", "2", "10", "Error"], 1, "Without &, x is a copy, so v[0] stays 2."),
                    mcq("Which range-for form avoids copying strings while preventing accidental edits?", ["for(string s : v)", "for(string &s : v)", "for(const auto &s : v)", "for(auto s : v)"], 2, "const auto & avoids copying and enforces read-only safety."),
                    mcq("What happens if you push_back into v inside for(auto x : v)?", ["Always safe", "Undefined behavior due to iterator invalidation", "Loops cleanly", "Doubles speed"], 1, "Range-for caches v.end(), which becomes invalid on reallocation."),
                ],
            },
        ],
    },
    {
        "title": "Exception Handling & C++ File Streams",
        "slug": "cpp-exceptions-and-fstream",
        "order": 8,
        "university_tags": "B.Sc CS, Diploma, MAKAUT 1st/2nd Sem",
        "description": "Handle runtime errors gracefully via try/catch/throw stack unwinding, custom exceptions, C++ fstream file I/O, and move semantics overview.",
        "topics": [
            {
                "title": "try, catch & throw Exception Stack Unwinding",
                "slug": "cpp-try-catch-throw-stack-unwinding",
                "content_type": "Concept",
                "order": 1,
                "meta_description": "Visualize C++ try, catch, and throw exception handling! Watch stack unwinding jump straight to the matching catch handler.",
                "code_snippet": (
                    "#include <iostream>\n"
                    "#include <stdexcept>\n"
                    "using namespace std;\n"
                    "\n"
                    "int divide(int a, int b) {\n"
                    "    if (b == 0) throw runtime_error(\"Divide by zero!\");\n"
                    "    return a / b;\n"
                    "}\n"
                    "\n"
                    "int main() {\n"
                    "    try {\n"
                    "        cout << divide(10, 0) << endl;\n"
                    "    } catch (const exception &e) {\n"
                    "        cout << \"Caught: \" << e.what() << endl;\n"
                    "    }\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 12, "Inside try block, main() calls divide(10, 0) pushing stack frame a=10, b=0.", [blk("0x1020", "divide::a", "10", "int"), blk("0x1024", "divide::b", "0", "int")], ""),
                        step(2, 6, "b == 0 is TRUE -> `throw` constructs runtime_error and unwinds divide()'s stack frame immediately!", [blk("0x1020", "divide frame", "unwound", "int"), blk("0x1040", "exception e", "\"Divide by zero!\"", "object")], "", "b == 0 (TRUE -> THROW)"),
                        step(3, 13, "Control jumps to matching catch(const exception &e) and prints Caught: Divide by zero!.", [blk("0x1040", "e.what()", "\"Divide by zero!\"", "object")], "Caught: Divide by zero!"),
                    ]
                },
                "english_explanation": """
<h2>Graceful Error Recovery: <code>try</code>, <code>catch</code> &amp; <code>throw</code></h2>
<p>In C, functions report failures via awkward return codes like <code>-1</code> or <code>NULL</code>, which programmers frequently forget to check. C++ introduces structured <strong>Exception Handling</strong> using three keywords—<strong><code>try</code></strong>, <strong><code>throw</code></strong>, and <strong><code>catch</code></strong>—separating normal business logic from error-recovery paths.</p>
<h3>Real-Life Analogy: Emergency Ejection &amp; Safety Net</h3>
<p>The <code>try</code> block is a monitored trapeze act; <code>throw</code> pulls the emergency cord the instant something goes wrong (like dividing by zero); and <code>catch</code> is the safety net below that catches the exception cleanly instead of letting the entire program crash!</p>
<h3>Stack Unwinding &amp; RAII</h3>
<ul>
  <li>When <code>throw</code> executes inside <code>divide()</code>, line 7 (<code>return a / b;</code>) is skipped completely!</li>
  <li>C++ performs <strong>Stack Unwinding</strong>: popping stack frames backward toward the matching <code>catch</code> block and automatically calling destructors of any local RAII objects (like <code>unique_ptr</code> or <code>vector</code>) along the way!</li>
  <li>Catch standard exceptions by <strong><code>const &amp;</code></strong> (<code>catch (const exception &amp;e)</code>) to avoid object slicing and copying.</li>
</ul>
<h3>Common Exam &amp; Viva Mistakes</h3>
<ul>
  <li><strong>Unhandled exceptions:</strong> Throwing an exception with no matching <code>catch</code> calls <code>std::terminate()</code> and aborts the program!</li>
  <li><strong>Putting <code>catch(...)</code> before specific handlers:</strong> The catch-all handler <code>catch(...)</code> must always come <em>last</em> after specific catch blocks.</li>
</ul>
""".strip(),
                "bengali_explanation": """
<p>প্রোগ্রাম চলাকালীন হঠাৎ কোনো ভুল (যেমন ০ দিয়ে ভাগ করা বা ফাইল না পাওয়া) ঘটলে যেন পুরো সফটওয়্যার ক্র্যাশ না করে, সেজন্য সি++-এ <strong>Exception Handling</strong> (<code>try</code>, <code>throw</code>, <code>catch</code>) ব্যবহৃত হয়। যে কোডে ভুল হতে পারে তা <code>try</code> ব্লকে রাখা হয়; কোনো সমস্যা হলে <code>throw</code> দিয়ে একটি এক্সেপশন ছোড়া হয় এবং সাথে সাথে প্রোগ্রাম বাকি লাইন বাদ দিয়ে (Stack Unwinding) নিচে থাকা <code>catch</code> ব্লকে চলে আসে। এখানে মনে রাখবে, সবসময় রেফারেন্স দিয়ে ক্যাচ করা (<code>const exception &amp;e</code>) উচিত যাতে অবজেক্ট স্লাইসিং না হয়। আর সব ধরনের এক্সেপশন ধরতে <code>catch(...)</code> সবসময় সবার শেষে রাখতে হয়।</p>
""".strip(),
                "viva_questions": [
                    {"question": "What is Stack Unwinding during C++ exception handling?", "answer": "The process of exiting function stack frames backward from throw toward the matching catch block while automatically invoking destructors of local objects."},
                    {"question": "Why should exceptions be caught by const reference (const exception &e) rather than by value?", "answer": "Catching by value can cause object slicing on derived exception classes and unnecessary copying."},
                    {"question": "What happens if an exception is thrown and no catch block matches its type?", "answer": "The runtime calls std::terminate(), immediately aborting the program."},
                ],
                "quiz_json": [
                    mcq("What happens when throw executes inside divide() before return a/b?", ["return still runs", "Stack unwinding jumps straight to matching catch, skipping return", "Program ignores throw", "Divides by 1"], 1, "throw immediately aborts the remaining function body and unwinds to catch."),
                    mcq("Where must the catch-all handler catch(...) be placed?", ["First", "Last, after all specific catch blocks", "Inside try", "Before throw"], 1, "Specific handlers must precede catch(...)."),
                    mcq("How should standard exceptions be caught to avoid object slicing?", ["By value", "By const reference (const exception &e)", "By pointer", "By int"], 1, "const reference preserves polymorphic what() messages."),
                ],
            },
            {
                "title": "Custom Exception Classes",
                "slug": "cpp-custom-exception-classes",
                "content_type": "Lab Program",
                "order": 2,
                "meta_description": "Create your own domain-specific C++ Exception class inheriting std::exception and override what() for clean lab error handling.",
                "code_snippet": (
                    "#include <iostream>\n"
                    "#include <exception>\n"
                    "using namespace std;\n"
                    "\n"
                    "class LowBal : public exception {\n"
                    "public:\n"
                    "    const char* what() const noexcept override {\n"
                    "        return \"Insufficient balance!\";\n"
                    "    }\n"
                    "};\n"
                    "\n"
                    "int main() {\n"
                    "    int bal = 100;\n"
                    "    try { if (bal < 500) throw LowBal(); }\n"
                    "    catch (const exception &e) { cout << e.what() << endl; }\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 13, "Allocate int bal = 100 at 0x1000.", [blk("0x1000", "bal", "100", "int")], ""),
                        step(2, 14, "Check bal < 500 (100 < 500 TRUE) -> throws LowBal exception object!", [blk("0x1000", "bal", "100", "int"), blk("0x1020", "LowBal obj", "vptr -> LowBal::what", "object")], "", "100 < 500 (TRUE -> THROW)"),
                        step(3, 15, "catch(const exception &e) binds polymorphically to LowBal and prints Insufficient balance!.", [blk("0x1000", "bal", "100", "int"), blk("0x1020", "e (LowBal)", "\"Insufficient balance!\"", "object")], "Insufficient balance!"),
                    ]
                },
                "english_explanation": """
<h2>Building Custom Exceptions by Inheriting <code>std::exception</code></h2>
<p>Throwing raw integers like <code>throw 404;</code> or raw strings gives callers very little context. In professional C++ and college OOP labs, you create meaningful custom exception classes—such as <code>LowBal</code> for a banking app—by inheriting publicly from <code>std::exception</code> (in <code>&lt;exception&gt;</code>) and overriding its virtual <code>what()</code> method.</p>
<h3>Real-Life Analogy: Custom Tagged Incident Reports</h3>
<p>Instead of shouting a vague error code, inheriting <code>std::exception</code> ensures every custom exception fits into a standard incident-report form (<code>const exception &amp;e</code>) while supplying its own clear message via <code>e.what()</code>.</p>
<h3>Understanding <code>const noexcept override</code> on <code>what()</code></h3>
<ul>
  <li><code>const char* what()</code> returns a C-style null-terminated error message.</li>
  <li><code>const</code> promises <code>what()</code> will not modify the exception object.</li>
  <li><code>noexcept</code> promises <code>what()</code> itself will NEVER throw another exception while reporting an error!</li>
</ul>
<h3>Common College Lab Mistakes</h3>
<ul>
  <li><strong>Catching base <code>exception</code> by value (<code>catch (exception e)</code>):</strong> Slices off <code>LowBal</code>'s <code>vptr</code>, printing a generic base message instead of <code>"Insufficient balance!"</code>! Always catch by <code>const exception &amp;e</code>.</li>
</ul>
""".strip(),
                "bengali_explanation": """
<p>শুধুমাত্র সাধারণ সংখ্যা থ্রো না করে সি++-এ <code>&lt;exception&gt;</code> হেডারের <code>std::exception</code> ক্লাসকে ইনহেরিট করে আমরা নিজস্ব Custom Exception ক্লাস (যেমন ব্যাংকের জন্য <code>LowBal</code>) বানাতে পারি। এর ভেতরে <code>what()</code> ভার্চুয়াল ফাংশনটিকে <code>const noexcept override</code> দিয়ে ওভাররাইড করে সুন্দর এরর মেসেজ রিটার্ন করা হয়। এর ফলে <code>main()</code>-এ প্যারেন্ট ক্লাস <code>catch (const exception &amp;e)</code> দিয়েই সেটি ধরা যায় এবং <code>e.what()</code> কল করলে পলিমরফিজমের কারণে আমাদের কাস্টম মেসেজটিই প্রিন্ট হয়। মনে রাখবে, কখনোই বাই-ভ্যালু ক্যাচ করবে না, নাহলে Object Slicing হবে।</p>
""".strip(),
                "viva_questions": [
                    {"question": "Which standard base class should custom C++ exception classes inherit from?", "answer": "std::exception (declared in <exception>), overriding its virtual what() method."},
                    {"question": "What does 'noexcept' mean on what() const noexcept override?", "answer": "It guarantees that calling what() will never throw an exception itself."},
                    {"question": "What is object slicing in a catch block?", "answer": "Catching a derived exception by value (catch(exception e)) strips away the derived class part and vtable binding, losing the custom what() message."},
                ],
                "quiz_json": [
                    mcq("Which method is overridden in subclasses of std::exception to return an error string?", ["message()", "what()", "error()", "str()"], 1, "std::exception defines virtual const char* what() const noexcept."),
                    mcq("Why is noexcept specified on what()?", ["Makes code compile in C", "Guarantees reporting the error will not throw another exception", "Enables pointers", "Allocates heap"], 1, "Error-reporting methods must not throw during stack unwinding."),
                    mcq("What happens if you write catch (exception e) instead of catch (const exception &e)?", ["Faster", "Object slicing loses LowBal's overridden what()", "Compile error", "Memory leak"], 1, "Always catch polymorphic exceptions by const reference."),
                ],
            },
            {
                "title": "File I/O with fstream (ifstream, ofstream)",
                "slug": "cpp-file-io-fstream-ifstream-ofstream",
                "content_type": "Lab Program",
                "order": 3,
                "meta_description": "Read and write files cleanly in C++ using ofstream and ifstream (<fstream>) with RAII automatic file closing.",
                "code_snippet": (
                    "#include <iostream>\n"
                    "#include <fstream>\n"
                    "using namespace std;\n"
                    "\n"
                    "int main() {\n"
                    "    ofstream fout(\"notes.txt\");\n"
                    "    fout << 42 << endl;\n"
                    "    fout.close();\n"
                    "    ifstream fin(\"notes.txt\");\n"
                    "    int num = 0;\n"
                    "    fin >> num;\n"
                    "    cout << \"File num=\" << num << endl;\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 6, "ofstream fout(\"notes.txt\") opens write stream at 0x8000.", [blk("0x8000", "fout (ofstream)", "notes.txt (w)", "fstream")], ""),
                        step(2, 7, "fout << 42 writes '42' to notes.txt buffer, then fout.close() flushes to disk.", [blk("0x8000", "fout (ofstream)", "flushed: 42", "fstream")], ""),
                        step(3, 9, "ifstream fin(\"notes.txt\") opens read stream at 0x8040.", [blk("0x8040", "fin (ifstream)", "notes.txt (r)", "fstream")], ""),
                        step(4, 11, "fin >> num reads 42 from disk into stack variable num (0x1000).", [blk("0x8040", "fin (ifstream)", "notes.txt (r)", "fstream"), blk("0x1000", "num", "42", "int")], ""),
                        step(5, 12, "Prints File num=42; fin auto-closes via RAII at return 0!", [blk("0x1000", "num", "42", "int")], "File num=42"),
                    ]
                },
                "english_explanation": """
<h2>Object-Oriented File Streams: <code>ofstream</code> &amp; <code>ifstream</code></h2>
<p>Remember how C file handling required managing raw <code>FILE *fp</code> pointers, <code>fprintf</code>, and remembering <code>fclose(fp)</code> on every exit path? C++ simplifies file I/O with stream classes in <strong><code>&lt;fstream&gt;</code></strong>: <strong><code>ofstream</code></strong> (Output File Stream for writing), <strong><code>ifstream</code></strong> (Input File Stream for reading), and <strong><code>fstream</code></strong> (both read and write).</p>
<h3>Real-Life Analogy: Using <code>cout</code> and <code>cin</code> on a Notebook</h3>
<p>Once you open <code>ofstream fout("notes.txt")</code>, writing to disk uses the exact same <code>&lt;&lt;</code> operator as <code>cout</code>! Similarly, reading with <code>ifstream fin("notes.txt")</code> uses the exact same <code>&gt;&gt;</code> and <code>getline()</code> functions as <code>cin</code>.</p>
<h3>RAII Auto-Close &amp; Open Modes</h3>
<ul>
  <li><strong>Automatic closing:</strong> Even if you omit <code>fin.close()</code> before <code>return 0;</code>, <code>ifstream</code>'s destructor closes the file automatically when leaving scope! (Explicitly calling <code>fout.close()</code> is still needed if you re-open the same file for reading right inside the same scope.)</li>
  <li><strong>Append mode:</strong> Use <code>ofstream fout("notes.txt", ios::app);</code> to append without erasing existing content.</li>
</ul>
<h3>Common College Lab Mistakes</h3>
<ul>
  <li><strong>Skipping <code>if (!fin.is_open())</code>:</strong> Always verify the file opened successfully before reading.</li>
  <li><strong>Using <code>while (!fin.eof())</code>:</strong> Causes the classic "reads last line twice" bug! Always loop on the read itself: <code>while (fin &gt;&gt; num)</code> or <code>while (getline(fin, line))</code>.</li>
</ul>
""".strip(),
                "bengali_explanation": """
<p>সি-তে ফাইলে কাজ করার জন্য <code>FILE *fp</code>, <code>fprintf()</code> এবং <code>fclose()</code> ব্যবহার করতে হতো। কিন্তু সি++-এ <code>&lt;fstream&gt;</code> হেডারে রয়েছে সহজ অবজেক্ট-ওরিয়েন্টেড স্ট্রিম: ফাইলে লেখার জন্য <strong><code>ofstream</code></strong> এবং ফাইল থেকে পড়ার জন্য <strong><code>ifstream</code></strong>। এর সবচেয়ে মজার দিক হলো, <code>cout</code> ও <code>cin</code>-এর মতোই <code>fout &lt;&lt; 42;</code> এবং <code>fin &gt;&gt; num;</code> লিখে কাজ করা যায়! এছাড়া RAII সুবিধার কারণে ফাংশন শেষে ডেস্ট্রাক্টর নিজেই ফাইল বন্ধ করে দেয় (তবে একই ফাংশনে লিখে আবার পড়তে চাইলে আগে <code>fout.close()</code> করা দরকার)। লুপে ফাইল পড়তে <code>!fin.eof()</code> না লিখে <code>while (fin &gt;&gt; num)</code> লেখা নিরাপদ।</p>
""".strip(),
                "viva_questions": [
                    {"question": "Name the three file stream classes provided by <fstream> in C++.", "answer": "ofstream (writing/output), ifstream (reading/input), and fstream (both reading and writing)."},
                    {"question": "Why is while (fin >> x) preferred over while (!fin.eof())?", "answer": "eof() only becomes true AFTER a failed read past the end, so while(!fin.eof()) processes the last value twice; while(fin >> x) stops cleanly on failure."},
                    {"question": "How do you open a file in append mode with ofstream?", "answer": "Pass ios::app as the second argument: ofstream fout(\"notes.txt\", ios::app);."},
                ],
                "quiz_json": [
                    mcq("Which class from <fstream> is used strictly for reading from a file?", ["ofstream", "ifstream", "ostream", "sstream"], 1, "ifstream stands for Input File Stream."),
                    mcq("Which flag opens an ofstream without erasing existing file contents?", ["ios::in", "ios::trunc", "ios::app", "ios::binary"], 2, "ios::app appends writes at the end of the file."),
                    mcq("Why does fout.close() matter before opening the same file with ifstream in main()?", ["Not needed", "Flushes written bytes to disk before reading", "Clears the file", "Deletes notes.txt"], 1, "Closing flushes buffered writes so ifstream sees the saved data."),
                ],
            },
            {
                "title": "Move Semantics (Lvalue vs Rvalue Overview)",
                "slug": "cpp-move-semantics-lvalue-rvalue",
                "content_type": "Concept",
                "order": 4,
                "meta_description": "Understand C++11 Lvalues vs Rvalues and Move Semantics (std::move) — transferring Heap ownership in O(1) instead of copying.",
                "code_snippet": (
                    "#include <iostream>\n"
                    "#include <string>\n"
                    "#include <utility>\n"
                    "using namespace std;\n"
                    "\n"
                    "int main() {\n"
                    "    string a = \"CodeXRayLab\";\n"
                    "    string b = std::move(a);\n"
                    "    cout << \"b=\" << b << \" a.size=\" << a.size() << endl;\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 7, "string a owns Heap buffer at 0x5000 containing \"CodeXRayLab\".", [blk("0x1000", "a.ptr", "0x5000", "string*", "0x5000"), blk("0x5000", "Heap buf", "\"CodeXRayLab\"", "heap object")], ""),
                        step(2, 8, "std::move(a) casts a to an rvalue so b STEALS pointer 0x5000 in O(1) without copying! a is left empty.", [blk("0x1000", "a (moved-from)", "empty", "std::string"), blk("0x1008", "b.ptr", "0x5000", "string*", "0x5000"), blk("0x5000", "Heap buf", "\"CodeXRayLab\"", "heap object")], ""),
                        step(3, 9, "Prints b=CodeXRayLab a.size=0.", [blk("0x1000", "a (moved-from)", "empty", "std::string"), blk("0x1008", "b.ptr", "0x5000", "string*", "0x5000"), blk("0x5000", "Heap buf", "\"CodeXRayLab\"", "heap object")], "b=CodeXRayLab a.size=0"),
                    ]
                },
                "english_explanation": """
<h2>Zero-Copy Performance: Lvalues, Rvalues &amp; <code>std::move</code></h2>
<p>Suppose <code>a</code> is a huge 10-million-element <code>std::vector</code> or long <code>std::string</code>, and you want to transfer its data into <code>b</code> when <code>a</code> is no longer needed. Deep-copying 10 million elements wastes massive RAM and CPU time. C++11 introduced <strong>Move Semantics</strong> (<code>&amp;&amp;</code> rvalue references and <code>std::move</code>), allowing <code>b</code> to simply <em>steal</em> <code>a</code>'s Heap pointer in <strong><code>O(1)</code> constant time</strong>!</p>
<h3>Real-Life Analogy: Copying a Heavy Filing Cabinet vs. Handing Over the Keys</h3>
<p>Copying makes a brand-new cabinet and duplicates every folder inside. Moving (<code>std::move(a)</code>) simply hands <code>b</code> the key to the existing Heap cabinet (<code>0x5000</code>) and sets <code>a</code>'s key to empty—instantaneous regardless of how huge the data is!</p>
<h3>Lvalue vs. Rvalue Quick Guide</h3>
<ul>
  <li><strong>Lvalue:</strong> An object with an identifiable RAM address that persists beyond a single expression (like variable <code>a</code>).</li>
  <li><strong>Rvalue:</strong> A temporary value about to expire (like <code>"Hello"</code> or <code>a + b</code>).</li>
  <li><strong><code>std::move(a)</code>:</strong> Doesn't move bytes itself—it casts lvalue <code>a</code> into an rvalue reference (<code>T&amp;&amp;</code>) so the move constructor can steal its Heap buffer!</li>
</ul>
<h3>Common Interview Mistakes</h3>
<ul>
  <li><strong>Reading a moved-from object assuming it keeps old data:</strong> After <code>std::move(a)</code>, <code>a</code> is in a valid but unspecified (typically empty) state—never rely on its old contents unless you reassign it first.</li>
</ul>
""".strip(),
                "bengali_explanation": """
<p>একটি বড় স্ট্রিং বা লক্ষ লক্ষ উপাদানের ভেক্টর অন্য ভ্যারিয়েবলে নিতে গিয়ে সাধারণ কপি (Copy) করলে অনেক RAM ও সময় নষ্ট হয়। C++11-এর <strong>Move Semantics (<code>std::move</code>)</strong> দিয়ে কপি না করেই মাত্র <code>O(1)</code> সময়ে Heap মেমোরির মালিকানা হস্তান্তর করা যায়! অনেকটা পুরো আলমারি ফটোকপি না করে শুধু চাবিটা আরেকজনকে দিয়ে দেওয়ার মতো। এখানে যে ভ্যারিয়েবলের স্থায়ী RAM ঠিকানা আছে তা হলো <strong>Lvalue</strong> (যেমন <code>a</code>), আর অস্থায়ী মান হলো <strong>Rvalue</strong>। <code>std::move(a)</code> চালালে <code>b</code> সরাসরি <code>a</code>-এর মেমোরি ঠিকানা (<code>0x5000</code>) নিয়ে নেয় এবং <code>a</code> খালি (Empty) হয়ে যায়। তাই মুভ করার পর <code>a</code>-এর পুরোনো মান আর আশা করা উচিত নয়।</p>
""".strip(),
                "viva_questions": [
                    {"question": "Distinguish between an lvalue and an rvalue in C++.", "answer": "An lvalue has an identifiable persistent memory address (e.g., a named variable), whereas an rvalue is a temporary expression without a persistent address (e.g., 5 or a+b)."},
                    {"question": "What does std::move(x) actually do at runtime?", "answer": "std::move itself only casts x to an rvalue reference (T&&) at compile time; the target's move constructor/assignment then steals x's Heap pointer in O(1)."},
                    {"question": "What state is a variable in after being passed to std::move()?", "answer": "A valid but unspecified state (typically empty for std::string and std::vector), safe to destroy or reassign."},
                ],
                "quiz_json": [
                    mcq("What is the time complexity of moving a 1,000,000-element std::vector with std::move?", ["O(N)", "O(N log N)", "O(1)", "O(N^2)"], 2, "Moving swaps/steals the internal Heap pointer in constant O(1) time."),
                    mcq("Which syntax denotes an rvalue reference parameter in C++11?", ["T*", "T&", "T&&", "const T"], 2, "Double ampersand T&& binds to rvalues."),
                    mcq("What happens to string a after string b = std::move(a);?", ["a still guarantees a full copy", "a transfers its Heap buffer to b and is left valid/empty", "Compile error", "Memory leak"], 1, "Ownership transfers to b cleanly."),
                ],
            },
        ],
    },
]
