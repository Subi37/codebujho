from .c_quizzes_and_errors import mcq
from .helpers import blk, step

CPP_MODULES_5_6 = [
    {
        "title": "STL Containers — Vector, String & Pair",
        "slug": "cpp-stl-vector-string-pair",
        "order": 5,
        "university_tags": "MAKAUT 1st/2nd Sem, B.Sc CS, Diploma",
        "description": "See std::vector resize its Heap buffer (capacity 1 -> 2 -> 4) live in RAM, compare std::string vs char[], pair records, and iterators.",
        "topics": [
            {
                "title": "std::vector Dynamic Resizing & Capacity",
                "slug": "cpp-std-vector-dynamic-resizing",
                "content_type": "Concept",
                "order": 1,
                "meta_description": "Visualize C++ std::vector push_back() in RAM! Watch capacity double (1 -> 2 -> 4) via Heap reallocation and pointer updates.",
                "code_snippet": (
                    "#include <iostream>\n"
                    "#include <vector>\n"
                    "using namespace std;\n"
                    "\n"
                    "int main() {\n"
                    "    vector<int> v;\n"
                    "    v.push_back(10);\n"
                    "    v.push_back(20);\n"
                    "    v.push_back(30);\n"
                    "    cout << \"size=\" << v.size() << \" cap=\" << v.capacity() << endl;\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 6, "Empty vector<int> v sits on the Stack (size=0, capacity=0, data=nullptr).", [blk("0x1000", "v.data", "nullptr", "vector*"), blk("0x1008", "v.size", "0", "int", capacity=0)], ""),
                        step(2, 7, "push_back(10): allocates 1-slot Heap buffer at 0x5000 (size=1, capacity=1).", [blk("0x1000", "v.data", "0x5000", "vector*", "0x5000", capacity=1), blk("0x5000", "heap [10]", "10", "heap vector", capacity=1)], ""),
                        step(3, 8, "push_back(20): buffer full! Allocates new 2-slot buffer at 0x5020 (capacity doubles 1 -> 2), copies 10, frees 0x5000.", [blk("0x1000", "v.data", "0x5020", "vector*", "0x5020", capacity=2), blk("0x5020", "heap [10, 20]", "10, 20", "heap vector", capacity=2)], ""),
                        step(4, 9, "push_back(30): buffer full again! Doubles capacity 2 -> 4 at 0x5060, copies [10, 20], appends 30 (size=3, cap=4).", [blk("0x1000", "v.data", "0x5060", "vector*", "0x5060", capacity=4), blk("0x5060", "heap [10,20,30,_]", "10, 20, 30", "heap vector", capacity=4)], ""),
                        step(5, 10, "Prints size=3 cap=4.", [blk("0x1000", "v.data", "0x5060", "vector*", "0x5060", capacity=4), blk("0x5060", "heap [10,20,30,_]", "10, 20, 30", "heap vector", capacity=4)], "size=3 cap=4"),
                    ]
                },
                "english_explanation": """
<h2>Inside <code>std::vector</code>: Size, Capacity &amp; Heap Reallocation</h2>
<p>In C, arrays are fixed-size—once you declare <code>int a[3]</code>, you cannot add a fourth element without manually calling <code>realloc()</code>. C++'s <strong><code>std::vector&lt;T&gt;</code></strong> (from <code>&lt;vector&gt;</code>) gives you a dynamic, self-resizing contiguous array on the Heap while keeping <code>O(1)</code> random access via <code>v[i]</code>.</p>
<h3>Real-Life Analogy: Moving to a Twice-As-Large Apartment</h3>
<p>When a 1-room apartment fills up, moving into a 2-room unit costs a copy—and when that fills, moving into a 4-room unit costs another copy. By <strong>doubling capacity</strong> (<code>1 &rarr; 2 &rarr; 4 &rarr; 8</code>) instead of growing by 1 slot each time, <code>push_back()</code> achieves amortized <code>O(1)</code> speed!</p>
<h3><code>size()</code> vs. <code>capacity()</code> in RAM</h3>
<ul>
  <li><strong><code>v.size()</code>:</strong> Exact count of active elements currently stored (<code>3</code>).</li>
  <li><strong><code>v.capacity()</code>:</strong> Total contiguous slots currently reserved in the Heap buffer (<code>4</code>).</li>
  <li><strong><code>v.reserve(N)</code>:</strong> Pre-allocates capacity for <code>N</code> items upfront so zero reallocations happen inside loops.</li>
</ul>
<h3>Common Exam &amp; Interview Mistakes</h3>
<ul>
  <li><strong>Holding raw pointers/iterators across <code>push_back()</code>:</strong> Whenever capacity doubles and <code>v.data</code> jumps from <code>0x5020</code> to <code>0x5060</code>, old pointers into <code>0x5020</code> become dangling!</li>
  <li><strong>Passing <code>vector&lt;int&gt; v</code> by value to functions:</strong> Copies the entire Heap buffer! Pass <code>const vector&lt;int&gt; &amp;v</code> (or <code>vector&lt;int&gt; &amp;v</code>) instead.</li>
</ul>
<p>Notice in our RAM Memory X-Ray View how the Stack header <code>v</code> stays tiny (just pointer, size, and capacity) while the actual elements grow seamlessly across contiguous Heap blocks—making <code>std::vector</code> the default container recommended across modern C++ and competitive programming.</p>
""".strip(),
                "bengali_explanation": """
<p>সি-এর সাধারণ অ্যারের আকার স্থির থাকে, কিন্তু সি++ STL-এর <strong><code>std::vector</code></strong> হলো একটি ডাইনামিক অ্যারে যা প্রয়োজন অনুযায়ী নিজেই বড় হয়ে যায়! এখানে দুটি গুরুত্বপূর্ণ মান আছে: <strong><code>size()</code></strong> (বর্তমানে কয়টি উপাদান আছে) এবং <strong><code>capacity()</code></strong> (Heap-এ মোট কতগুলো জায়গা রিজার্ভ করা আছে)। যখন ভেক্টর ভরে যায় এবং নতুন <code>push_back()</code> করা হয়, তখন ভেক্টর সাধারণত তার ক্যাপাসিটি দ্বিগুণ করে (যেমন <code>1 &rarr; 2 &rarr; 4</code>), Heap-এ নতুন বড় জায়গা নেয়, পুরোনো ডেটা কপি করে এবং আগের ব্লকটি মুক্ত করে দেয়। ফাংশনে ভেক্টর পাঠানোর সময় কপি হওয়া আটকাতে সবসময় রেফারেন্স (<code>&amp;v</code>) ব্যবহার করা উচিত।</p>
""".strip(),
                "viva_questions": [
                    {"question": "What is the difference between v.size() and v.capacity() in std::vector?", "answer": "size() is the number of elements currently stored, while capacity() is the total allocated Heap slots before reallocation is needed."},
                    {"question": "Why does std::vector double its capacity on growth rather than adding 1 slot?", "answer": "Geometric growth (e.g., 2x) makes push_back() amortized O(1) instead of O(N) per insertion."},
                    {"question": "How can you avoid repeated Heap reallocations when you already know you will insert 1000 items?", "answer": "Call v.reserve(1000) beforehand to allocate sufficient capacity upfront."},
                ],
                "quiz_json": [
                    mcq("Why is push_back() amortized O(1) in std::vector?", ["Uses linked list", "Doubles capacity geometrically on overflow", "Never reallocates", "Stored on Stack"], 1, "Exponential capacity growth spreads copy costs across many O(1) insertions."),
                    mcq("How do you pass a vector<int> to a read-only helper function without copying Heap elements?", ["vector<int> v", "const vector<int> &v", "vector<int>* v[]", "auto v"], 1, "const reference avoids copying the entire underlying Heap array."),
                    mcq("After pushing 3 ints into an initially empty doubling vector, what are size() and capacity()?", ["size=3, cap=3", "size=3, cap=4", "size=4, cap=4", "size=3, cap=2"], 1, "Capacity grows 0 -> 1 -> 2 -> 4 while 3 elements are stored."),
                ],
            },
            {
                "title": "std::string vs C-Style char[]",
                "slug": "cpp-std-string-vs-c-char-array",
                "content_type": "Lab Program",
                "order": 2,
                "meta_description": "Compare C++ std::string against C char[] arrays! See concatenation (+), length(), safe comparison (==), and dynamic RAM growth.",
                "code_snippet": (
                    "#include <iostream>\n"
                    "#include <string>\n"
                    "using namespace std;\n"
                    "\n"
                    "int main() {\n"
                    "    string s = \"Code\";\n"
                    "    s += \"XRay\";\n"
                    "    cout << s << \" len=\" << s.length() << endl;\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 6, "string s = \"Code\" allocates a managed string object holding \"Code\" (len=4).", [blk("0x1000", "s", "\"Code\"", "std::string")], ""),
                        step(2, 7, "s += \"XRay\" safely grows buffer and appends \"XRay\" (no manual strcat/overflow risk!).", [blk("0x1000", "s", "\"CodeXRay\"", "std::string")], ""),
                        step(3, 8, "Prints CodeXRay len=8.", [blk("0x1000", "s", "\"CodeXRay\"", "std::string")], "CodeXRay len=8"),
                    ]
                },
                "english_explanation": """
<h2>Safe Text Manipulation: <code>std::string</code> vs. C-Style <code>char[]</code></h2>
<p>Working with C-style strings (<code>char s[20]</code>) requires constant vigilance: forgetting space for <code>'\0'</code> crashes, <code>strcat()</code> overflows buffers, and <code>s1 == s2</code> compares RAM addresses instead of letters! C++'s <strong><code>std::string</code></strong> (from <code>&lt;string&gt;</code>) wraps dynamic character storage inside an easy-to-use class that grows automatically and cleans up its own memory.</p>
<h3>Real-Life Analogy: Expandable Binder vs. Fixed-Slot Envelope</h3>
<p>A C <code>char[10]</code> buffer is a rigid envelope—shoving 15 letters inside tears it open (Buffer Overflow). A <code>std::string</code> is an expandable binder that adds pages automatically whenever you run <code>s += "XRay";</code>.</p>
<h3>Why College Students Love <code>std::string</code></h3>
<ul>
  <li><strong>Clean operators:</strong> Concatenate with <code>+</code> / <code>+=</code>, copy with <code>=</code>, and compare text directly with <code>==</code> or <code>&lt;</code>!</li>
  <li><strong>O(1) length:</strong> <code>s.length()</code> (or <code>s.size()</code>) returns the stored length in constant <code>O(1)</code> time—unlike C's <code>strlen()</code> which scans linearly in <code>O(N)</code>!</li>
  <li><strong>C interoperability:</strong> Need a C-style <code>const char*</code>? Call <code>s.c_str()</code> anytime.</li>
</ul>
<h3>Common College Lab Mistakes</h3>
<ul>
  <li><strong>Mixing <code>cin &gt;&gt; x;</code> and <code>getline(cin, s);</code>:</strong> Leaving a stray newline in the input buffer causes <code>getline</code> to read an empty string! Flush the newline with <code>cin.ignore();</code> first.</li>
</ul>
<p>Moreover, modern C++ compilers apply <strong>Small String Optimization (SSO)</strong>, storing short strings directly inside the stack object itself without even needing a separate Heap allocation—giving you both safety and peak speed in exams and coding contests.</p>
""".strip(),
                "bengali_explanation": """
<p>সি-তে <code>char[]</code> দিয়ে স্ট্রিং নিয়ে কাজ করার সময় বাফার ওভারফ্লো বা <code>'\0'</code> ভুলে যাওয়ার বড় ঝুঁকি থাকে, আর <code>==</code> দিয়ে তুলনা করাও যায় না। সি++-এর <strong><code>std::string</code></strong> (<code>&lt;string&gt;</code> হেডারে) এই সব ঝামেলা দূর করে। এখানে <code>s += "XRay";</code> লিখলেই স্ট্রিং নিজে থেকেই বড় হয়ে জোড়া লেগে যায়, <code>s1 == s2</code> দিয়ে টেক্সট তুলনা করা যায় এবং <code>s.length()</code> মুহূর্তেই (O(1) সময়ে) দৈর্ঘ্য বলে দেয়। পাশাপাশি মেমোরি পরিষ্কার করার কাজও এটি স্বয়ংক্রিয়ভাবে করে। তবে মনে রাখবে, <code>cin &gt;&gt; x;</code>-এর পর পুরো লাইন পড়তে <code>getline(cin, s);</code> ব্যবহার করলে মাঝে <code>cin.ignore();</code> দিতে হয়।</p>
""".strip(),
                "viva_questions": [
                    {"question": "What is the time complexity of s.length() in std::string vs strlen(cstr) in C?", "answer": "s.length() is O(1) because std::string caches its size, whereas strlen() is O(N) scanning up to '\\0'."},
                    {"question": "Why should you call cin.ignore() before getline(cin, s) after using cin >> n?", "answer": "Because cin >> n leaves the trailing '\\n' in the input stream, which getline() would otherwise read immediately as an empty line."},
                    {"question": "How do you convert a C++ std::string into a C-style const char*?", "answer": "By calling s.c_str()."},
                ],
                "quiz_json": [
                    mcq("What does s1 == s2 compare for two std::string objects?", ["Their RAM addresses", "Their actual character contents lexicographically", "Only lengths", "Compile error"], 1, "std::string overloads == to compare characters safely."),
                    mcq("What is the time complexity of std::string::length()?", ["O(N)", "O(1)", "O(log N)", "O(N^2)"], 1, "std::string stores its current length internally."),
                    mcq("Which header must be included for std::string and std::getline?", ["<cstring>", "<string>", "<stdio.h>", "<sstream>"], 1, "Include <string> for std::string."),
                ],
            },
            {
                "title": "std::pair & Structured Sorting",
                "slug": "cpp-std-pair-and-structured-sorting",
                "content_type": "Lab Program",
                "order": 3,
                "meta_description": "Use C++ std::pair<T1, T2> from <utility> to bundle two values in RAM, sort records lexicographically, and unpack with structured bindings.",
                "code_snippet": (
                    "#include <iostream>\n"
                    "#include <utility>\n"
                    "using namespace std;\n"
                    "\n"
                    "int main() {\n"
                    "    pair<int, string> stu = {101, \"Riya\"};\n"
                    "    stu.first = 102;\n"
                    "    cout << stu.first << \" -> \" << stu.second << endl;\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 6, "pair<int, string> stu allocates .first=101 (0x1000) and .second=\"Riya\" (0x1008) together.", [blk("0x1000", "stu.first", "101", "int"), blk("0x1008", "stu.second", "\"Riya\"", "string")], ""),
                        step(2, 7, "stu.first = 102 updates the first member at 0x1000.", [blk("0x1000", "stu.first", "102", "int"), blk("0x1008", "stu.second", "\"Riya\"", "string")], ""),
                        step(3, 8, "Prints 102 -> Riya.", [blk("0x1000", "stu.first", "102", "int"), blk("0x1008", "stu.second", "\"Riya\"", "string")], "102 -> Riya"),
                    ]
                },
                "english_explanation": """
<h2>Bundling Two Values Effortlessly with <code>std::pair</code></h2>
<p>Often in college algorithms and competitive programming you want to group two related values together—such as a student's roll number and name, an <code>(x, y)</code> grid coordinate, or a graph edge <code>(weight, node)</code>—without defining a brand-new <code>struct</code> every time. C++ provides <strong><code>std::pair&lt;T1, T2&gt;</code></strong> in <code>&lt;utility&gt;</code> specifically for this purpose.</p>
<h3>Real-Life Analogy: A Two-Pocket Keychain Tag</h3>
<p>Instead of inventing a custom blueprint for every quick 2-item label, <code>std::pair</code> gives you two ready-made pockets named <strong><code>.first</code></strong> and <strong><code>.second</code></strong> sitting side by side in RAM.</p>
<h3>Built-In Comparison &amp; C++17 Unpacking</h3>
<ul>
  <li><strong>Lexicographical comparison for free:</strong> Comparing <code>p1 &lt; p2</code> checks <code>p1.first &lt; p2.first</code> first; if tied, it automatically breaks ties using <code>p1.second &lt; p2.second</code>! That makes sorting a <code>vector&lt;pair&lt;int, string&gt;&gt;</code> effortless.</li>
  <li><strong>Creation helpers:</strong> Initialize via brace list <code>{101, "Riya"}</code> or <code>make_pair(101, "Riya")</code>.</li>
  <li><strong>C++17 Structured Bindings:</strong> Unpack cleanly with <code>auto [roll, name] = stu;</code>.</li>
</ul>
<h3>Common College Lab Mistakes</h3>
<ul>
  <li><strong>Confusing <code>.first()</code> with <code>.first</code>:</strong> <code>first</code> and <code>second</code> are public data members, NOT functions—never add parentheses <code>()</code>!</li>
  <li><strong>Needing 3+ fields:</strong> For 3 or more heterogeneous fields, use <code>std::tuple</code> or a named <code>struct</code> instead of nesting <code>pair&lt;int, pair&lt;int, int&gt;&gt;</code> excessively.</li>
</ul>
""".strip(),
                "bengali_explanation": """
<p>প্রতিবার নতুন <code>struct</code> না বানিয়ে দুটি ভিন্ন ধরনের ডেটাকে (যেমন রোল ও নাম, বা গ্রাফের নোড ও দূরত্ব) একসাথে রাখতে সি++-এ <strong><code>std::pair</code></strong> (<code>&lt;utility&gt;</code> হেডারে) ব্যবহার করা হয়। এর দুটি অংশ থাকে: <code>.first</code> এবং <code>.second</code>—মনে রাখবে এগুলো ফাংশন নয়, তাই এদের শেষে ব্র্যাকেট <code>()</code> বসে না। <code>std::pair</code>-এর সবচেয়ে বড় সুবিধা হলো এটি আগে থেকেই তুলনা করা যায়: দুটি পেয়ার তুলনা করলে কম্পাইলার প্রথমে <code>.first</code> মিলিয়ে দেখে, এবং সমান হলে <code>.second</code> দিয়ে তুলনা করে। ফলে <code>vector&lt;pair&gt;</code> খুব সহজেই <code>sort()</code> করা যায়।</p>
""".strip(),
                "viva_questions": [
                    {"question": "What are the member names used to access the two elements of std::pair?", "answer": ".first and .second (public member variables, not member functions)."},
                    {"question": "How does std::pair compare two pairs using the < operator?", "answer": "Lexicographically: it compares .first first, and only compares .second if the .first values are equal."},
                    {"question": "Which header defines std::pair?", "answer": "<utility> (though it is also implicitly pulled in by headers like <map> and <vector>)."},
                ],
                "quiz_json": [
                    mcq("How do you read the second element of pair<int, string> p?", ["p.second()", "p.second", "p[1]", "p->second"], 1, "first and second are public member fields without parentheses."),
                    mcq("Given pair<int,int> a={2,5}, b={2,3}; what is b < a?", ["false", "true", "Compile error", "0"], 1, "first elements tie at 2, so 3 < 5 breaks the tie -> true."),
                    mcq("Which C++17 feature unpacks pair<int, string> p directly into variables?", ["auto [id, name] = p;", "unpack(p);", "split(p);", "tie_only(p);"], 0, "Structured bindings (auto [a, b] = p) unpack pairs cleanly."),
                ],
            },
            {
                "title": "Iterators (begin, end, auto)",
                "slug": "cpp-stl-iterators-begin-end-auto",
                "content_type": "Concept",
                "order": 4,
                "meta_description": "Visualize C++ STL Iterators (begin(), end(), auto) acting like generalized smart pointers across vectors, sets, and maps.",
                "code_snippet": (
                    "#include <iostream>\n"
                    "#include <vector>\n"
                    "using namespace std;\n"
                    "\n"
                    "int main() {\n"
                    "    vector<int> v = {10, 20, 30};\n"
                    "    auto it = v.begin();\n"
                    "    it++;\n"
                    "    cout << \"*it = \" << *it << endl;\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 6, "vector v stores {10, 20, 30} on the Heap at 0x5000, 0x5004, 0x5008.", [blk("0x5000", "v[0]", "10", "heap vector"), blk("0x5004", "v[1]", "20", "heap vector"), blk("0x5008", "v[2]", "30", "heap vector")], ""),
                        step(2, 7, "auto it = v.begin() points iterator `it` (0x1000) to the first element v[0] at 0x5000.", [blk("0x1000", "it", "0x5000", "iterator*", "0x5000"), blk("0x5000", "v[0]", "10", "heap vector"), blk("0x5004", "v[1]", "20", "heap vector"), blk("0x5008", "v[2]", "30", "heap vector")], ""),
                        step(3, 8, "it++ advances the iterator to the next element v[1] at 0x5004.", [blk("0x1000", "it", "0x5004", "iterator*", "0x5004"), blk("0x5000", "v[0]", "10", "heap vector"), blk("0x5004", "v[1]", "20", "heap vector"), blk("0x5008", "v[2]", "30", "heap vector")], ""),
                        step(4, 9, "*it dereferences 0x5004 and prints *it = 20.", [blk("0x1000", "it", "0x5004", "iterator*", "0x5004"), blk("0x5000", "v[0]", "10", "heap vector"), blk("0x5004", "v[1]", "20", "heap vector"), blk("0x5008", "v[2]", "30", "heap vector")], "*it = 20"),
                    ]
                },
                "english_explanation": """
<h2>STL Iterators: The Bridge Connecting Containers &amp; Algorithms</h2>
<p>A <code>vector</code> lives contiguously in RAM, whereas a <code>std::set</code> or <code>std::map</code> stores nodes scattered across Heap tree branches! How can generic STL algorithms like <code>find()</code> or <code>reverse()</code> work uniformly across completely different memory layouts? Through <strong>Iterators</strong>—generalized pointer-like objects that expose <code>*it</code> (dereference) and <code>++it</code> (advance to next item).</p>
<h3>Real-Life Analogy: A Bookmark Moving Page by Page</h3>
<p>Even if a book's chapters are printed sequentially (<code>vector</code>) or linked via footnotes (<code>set</code>/<code>list</code>), a bookmark (<code>it</code>) always supports two simple actions: read the current page (<code>*it</code>) and flip to the next page (<code>it++</code>).</p>
<h3>Understanding <code>begin()</code>, <code>end()</code> &amp; <code>auto</code></h3>
<ul>
  <li><strong><code>v.begin()</code>:</strong> Points directly to the <em>first</em> element (<code>0x5000</code>).</li>
  <li><strong><code>v.end()</code>:</strong> Points <em>one past</em> the last element (sentinel boundary, NOT the last element itself!). Never dereference <code>*v.end()</code>!</li>
  <li><strong><code>auto</code> type deduction:</strong> Instead of typing verbose <code>vector&lt;int&gt;::iterator it</code>, C++11's <code>auto it = v.begin();</code> lets the compiler deduce the exact iterator type cleanly.</li>
</ul>
<h3>Common College Exam Mistakes</h3>
<ul>
  <li><strong>Dereferencing <code>v.end()</code>:</strong> Calling <code>*v.end()</code> reads past the container's end and triggers undefined behavior; use <code>v.back()</code> or <code>*(v.end() - 1)</code> for the last item.</li>
  <li><strong>Using <code>it + 2</code> on <code>std::set</code> / <code>std::list</code>:</strong> Only Random-Access iterators (<code>vector</code>, <code>deque</code>, <code>array</code>) support <code>it + n</code>; bidirectional iterators (<code>set</code>, <code>map</code>) only support <code>++it</code> / <code>--it</code>.</li>
</ul>
""".strip(),
                "bengali_explanation": """
<p>সি++ STL-এ <code>vector</code>-এর উপাদানগুলো পাশাপাশি থাকে, কিন্তু <code>set</code> বা <code>map</code>-এর উপাদান মেমোরির বিভিন্ন জায়গায় ছড়ানো থাকে। তবুও সব কন্টেইনারে একইভাবে লুপ ও অ্যালগরিদম চালানোর জন্য <strong>Iterator</strong> ব্যবহৃত হয়—যা অনেকটা স্মার্ট পয়েন্টারের মতো কাজ করে। এখানে <code>v.begin()</code> প্রথম উপাদানটিকে নির্দেশ করে, আর <code>v.end()</code> একদম শেষ উপাদানের <strong>এক ঘর পরের</strong> কাল্পনিক অবস্থান নির্দেশ করে—তাই কখনোই <code>*v.end()</code> লেখা উচিত নয়! এছাড়া C++11-এর <code>auto</code> কিওয়ার্ড ব্যবহার করলে লম্বা ইটারেটর টাইপ না লিখেই সহজে <code>auto it = v.begin();</code> লেখা যায় এবং <code>it++</code> করে পরের উপাদানে যাওয়া যায়।</p>
""".strip(),
                "viva_questions": [
                    {"question": "What does v.end() point to in C++ STL containers?", "answer": "It points to a past-the-end sentinel position right after the last valid element—never dereference *v.end()."},
                    {"question": "How does C++11's 'auto' keyword help with STL iterators?", "answer": "auto automatically deduces verbose iterator types like std::map<string, int>::iterator at compile time."},
                    {"question": "Why does it + 2 work on vector iterators but fail on set or map iterators?", "answer": "Vector provides Random-Access iterators (contiguous RAM), whereas set/map trees only provide Bidirectional iterators supporting ++ and --."},
                ],
                "quiz_json": [
                    mcq("What does *v.begin() return for vector<int> v = {10, 20, 30};?", ["0x5000", "10", "30", "Undefined"], 1, "v.begin() points to the first element (10)."),
                    mcq("Why is dereferencing *v.end() invalid?", ["end() points to v[0]", "end() is one-past-the-last element sentinel", "end() is private", "end() returns int"], 1, "end() marks the exclusive stopping boundary [begin, end)."),
                    mcq("Which STL containers support random-access arithmetic like it + 3?", ["std::set and std::map", "std::vector and std::deque", "std::list only", "std::stack"], 1, "Contiguous/indexed containers provide random-access iterators."),
                ],
            },
        ],
    },
    {
        "title": "STL Associative & Adapter Containers",
        "slug": "cpp-stl-stack-queue-map-set",
        "order": 6,
        "university_tags": "MAKAUT 1st/2nd Sem, B.Sc CS",
        "description": "Use ready-made STL data structures: stack (LIFO), queue (FIFO), map/unordered_map key-value lookup, unique sorted set, and priority_queue.",
        "topics": [
            {
                "title": "std::stack & std::queue Execution",
                "slug": "cpp-std-stack-and-queue",
                "content_type": "Lab Program",
                "order": 1,
                "meta_description": "Visualize C++ std::stack (LIFO) and std::queue (FIFO) operations (push, pop, top, front) in RAM without manual pointer boilerplate.",
                "code_snippet": (
                    "#include <iostream>\n"
                    "#include <stack>\n"
                    "#include <queue>\n"
                    "using namespace std;\n"
                    "\n"
                    "int main() {\n"
                    "    stack<int> st;\n"
                    "    st.push(10); st.push(20);\n"
                    "    queue<int> q;\n"
                    "    q.push(10); q.push(20);\n"
                    "    cout << \"top=\" << st.top() << \" front=\" << q.front() << endl;\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 8, "st.push(10) then st.push(20): LIFO stack places 20 on top of 10.", [blk("0x5000", "st [10, 20]", "top=20", "STL stack")], ""),
                        step(2, 10, "q.push(10) then q.push(20): FIFO queue puts 10 at front and 20 at back.", [blk("0x5000", "st [10, 20]", "top=20", "STL stack"), blk("0x5040", "q [10, 20]", "front=10", "STL queue")], ""),
                        step(3, 11, "st.top() returns 20 while q.front() returns 10 -> prints top=20 front=10.", [blk("0x5000", "st [10, 20]", "top=20", "STL stack"), blk("0x5040", "q [10, 20]", "front=10", "STL queue")], "top=20 front=10"),
                    ]
                },
                "english_explanation": """
<h2>LIFO &amp; FIFO Made Effortless: <code>std::stack</code> and <code>std::queue</code></h2>
<p>In C data structures labs, you write dozens of lines of array/linked-list boilerplate to implement a Stack or Queue. C++'s STL provides battle-tested container adapters <strong><code>std::stack&lt;T&gt;</code></strong> (<code>&lt;stack&gt;</code>) and <strong><code>std::queue&lt;T&gt;</code></strong> (<code>&lt;queue&gt;</code>) that deliver <code>O(1)</code> push and pop operations in three lines of code.</p>
<h3>Real-Life Analogy: Stack of Plates vs. Ticket Line</h3>
<p>A <strong>stack</strong> follows <strong>LIFO (Last-In, First-Out)</strong>—like washing plates stacked vertically, where the last plate placed on top (<code>20</code>) is the first removed via <code>st.top()</code> and <code>st.pop()</code>. A <strong>queue</strong> follows <strong>FIFO (First-In, First-Out)</strong>—like a movie ticket line where the first person arriving (<code>10</code>) is served first at <code>q.front()</code>.</p>
<h3>Essential Methods to Memorize</h3>
<ul>
  <li><strong>Stack:</strong> <code>push(x)</code>, <code>pop()</code> (returns <code>void</code>!), <code>top()</code>, <code>empty()</code>, <code>size()</code>.</li>
  <li><strong>Queue:</strong> <code>push(x)</code>, <code>pop()</code> (removes front, returns <code>void</code>!), <code>front()</code>, <code>back()</code>, <code>empty()</code>.</li>
</ul>
<h3>Common College Lab Mistakes</h3>
<ul>
  <li><strong>Trying <code>int x = st.pop();</code>:</strong> Unlike Java/Python, C++ <code>pop()</code> returns <code>void</code>! Always read <code>st.top()</code> (or <code>q.front()</code>) <em>before</em> calling <code>pop()</code>.</li>
  <li><strong>Popping an empty container:</strong> Calling <code>top()</code>, <code>front()</code>, or <code>pop()</code> when <code>empty()</code> is true causes undefined behavior/crash!</li>
</ul>
""".strip(),
                "bengali_explanation": """
<p>সি-তে স্ট্যাক ও কিউ বানাতে অনেক লম্বা কোড লিখতে হয়, কিন্তু সি++ STL-এ <code>&lt;stack&gt;</code> এবং <code>&lt;queue&gt;</code> হেডার ব্যবহার করে খুব সহজেই এগুলো বানানো যায়। <strong>Stack</strong> চলে <strong>LIFO</strong> (Last-In, First-Out) নিয়মে—অর্থাৎ সবার শেষে যেটি ঢুকেছে (<code>20</code>), সবার আগে সেটি <code>st.top()</code> দিয়ে বের হবে। আর <strong>Queue</strong> চলে <strong>FIFO</strong> (First-In, First-Out) নিয়মে—অর্থাৎ প্রথমে যেটি ঢুকেছে (<code>10</code>), সেটি <code>q.front()</code>-এ থাকবে। একটি গুরুত্বপূর্ণ নিয়ম মনে রাখবে: সি++-এ <code>pop()</code> ফাংশনটি কোনো মান রিটার্ন করে না (<code>void</code>), তাই উপাদানটি পড়তে হলে অবশ্যই <code>pop()</code> করার আগে <code>top()</code> বা <code>front()</code> কল করতে হবে এবং খালি অবস্থায় পপ করা যাবে না।</p>
""".strip(),
                "viva_questions": [
                    {"question": "Why doesn't st.pop() return the popped element in C++ STL?", "answer": "For exception safety (if copying the returned value threw an exception after removing it from the stack, the element would be lost), so C++ separates top() and pop()."},
                    {"question": "Which underlying container do std::stack and std::queue wrap by default?", "answer": "std::deque (Double-Ended Queue) by default."},
                    {"question": "Name one classic algorithm powered by std::stack and one by std::queue.", "answer": "DFS (Depth-First Search) / balanced parentheses use stack; BFS (Breadth-First Search) uses queue."},
                ],
                "quiz_json": [
                    mcq("If you push 10 then 20 into stack<int> st and queue<int> q, what are st.top() and q.front()?", ["top=10, front=20", "top=20, front=10", "Both 20", "Both 10"], 1, "Stack is LIFO (20 on top); Queue is FIFO (10 at front)."),
                    mcq("What is the return type of std::stack::pop() in C++?", ["T", "bool", "void", "T&"], 2, "pop() removes the top element and returns void; read top() first."),
                    mcq("Which data structure underlies Breadth-First Search (BFS)?", ["stack", "queue", "set", "union"], 1, "BFS explores level-by-level using a FIFO queue."),
                ],
            },
            {
                "title": "std::map & Unordered Map Lookup",
                "slug": "cpp-std-map-and-unordered-map",
                "content_type": "Concept",
                "order": 2,
                "meta_description": "Compare C++ std::map (Red-Black Tree, O(log N) sorted) vs std::unordered_map (Hash Table, O(1)) with key-value RAM visualization.",
                "code_snippet": (
                    "#include <iostream>\n"
                    "#include <map>\n"
                    "using namespace std;\n"
                    "\n"
                    "int main() {\n"
                    "    map<string, int> marks;\n"
                    "    marks[\"Amit\"] = 88;\n"
                    "    marks[\"Bina\"] = 95;\n"
                    "    cout << \"Bina=\" << marks[\"Bina\"] << endl;\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 6, "Empty std::map<string, int> allocates root RB-tree sentinel on Stack.", [blk("0x1000", "marks.size", "0", "std::map")], ""),
                        step(2, 7, "marks[\"Amit\"] = 88 inserts key-value node (\"Amit\" -> 88) on Heap at 0x5000.", [blk("0x5000", "node[\"Amit\"]", "88", "heap map")], ""),
                        step(3, 8, "marks[\"Bina\"] = 95 inserts sorted node (\"Bina\" -> 95) at 0x5030.", [blk("0x5000", "node[\"Amit\"]", "88", "heap map"), blk("0x5030", "node[\"Bina\"]", "95", "heap map")], ""),
                        step(4, 9, "Lookup marks[\"Bina\"] finds 95 in O(log N) and prints Bina=95.", [blk("0x5000", "node[\"Amit\"]", "88", "heap map"), blk("0x5030", "node[\"Bina\"]", "95", "heap map")], "Bina=95"),
                    ]
                },
                "english_explanation": """
<h2>Key-Value Dictionaries: <code>std::map</code> vs. <code>std::unordered_map</code></h2>
<p>What if you want to look up a student's marks directly by their name (<code>marks["Bina"]</code>) instead of an integer array index? C++ provides two associative dictionary containers: <strong><code>std::map</code></strong> (<code>&lt;map&gt;</code>) and <strong><code>std::unordered_map</code></strong> (<code>&lt;unordered_map&gt;</code>), letting you map any unique key to a value cleanly.</p>
<h3>Real-Life Analogy: Alphabetical Index vs. Numbered Hash Cubbies</h3>
<p><code>std::map</code> keeps keys strictly sorted alphabetically using a balanced <strong>Red-Black Tree</strong>, guaranteeing <code>O(log N)</code> lookup. <code>std::unordered_map</code> places keys into a <strong>Hash Table</strong>—ignoring order so lookups run in average <code>O(1)</code> constant time!</p>
<h3>Side-by-Side Comparison for Interviews</h3>
<ul>
  <li><strong><code>std::map</code>:</strong> Sorted keys; Red-Black Tree; <code>O(log N)</code> insert/find/erase; supports <code>lower_bound()</code>.</li>
  <li><strong><code>std::unordered_map</code>:</strong> Unsorted keys; Hash Table; <code>O(1)</code> average insert/find/erase (worst case <code>O(N)</code> on hash collisions).</li>
</ul>
<h3>Common Exam &amp; Lab Traps</h3>
<ul>
  <li><strong>Accidental insertion via <code>marks["Unknown"]</code>:</strong> Using <code>[]</code> to check if a missing key exists actually <em>creates</em> a new entry initialized to <code>0</code>! Use <code>marks.find(key) != marks.end()</code> or <code>marks.count(key)</code> (C++20 <code>contains()</code>) for read-only checks.</li>
</ul>
""".strip(),
                "bengali_explanation": """
<p>অ্যারেতে শুধু সংখ্যা (0, 1, 2) দিয়ে ডেটা রাখা যায়, কিন্তু নামের (যেমন <code>"Bina"</code>) বিপরীতে নম্বর সেভ করতে হলে সি++-এ <strong><code>std::map</code></strong> বা <strong><code>std::unordered_map</code></strong> ব্যবহার করা হয়। এদের মধ্যে মূল পার্থক্য হলো: <code>std::map</code> ভেতরে ভেতরে একটি ব্যালেন্সড বাইনারি সার্চ ট্রি (Red-Black Tree) ব্যবহার করে সব Key ছোট থেকে বড় সাজিয়ে রাখে এবং <code>O(log N)</code> সময়ে ডেটা খুঁজে দেয়। অন্যদিকে, <code>std::unordered_map</code> হ্যাশ টেবিল (Hash Table) ব্যবহার করে এবং সাজিয়ে না রাখলেও গড়ে মাত্র <code>O(1)</code> সময়ে ডেটা খুঁজে দেয়! মনে রাখবে, কোনো Key আছে কি না চেক করতে <code>[]</code> ব্যবহার করলে সেটি না থাকলে শূন্য মান দিয়ে তৈরি হয়ে যায়—তাই চেক করার জন্য <code>find()</code> ব্যবহার করা নিরাপদ।</p>
""".strip(),
                "viva_questions": [
                    {"question": "What internal data structures power std::map and std::unordered_map?", "answer": "std::map uses a self-balancing Red-Black Tree (O(log N)), while std::unordered_map uses a Hash Table (O(1) average)."},
                    {"question": "What happens if you execute cout << m[\"missing\"]; on a map<string, int>?", "answer": "Operator[] inserts a new entry with key \"missing\" and default value 0! Use m.find(\"missing\") instead for read-only lookups."},
                    {"question": "When would you choose std::map over std::unordered_map?", "answer": "When you need keys kept in sorted order, range queries (lower_bound), or guaranteed worst-case O(log N) performance without hash collision attacks."},
                ],
                "quiz_json": [
                    mcq("What is the average lookup complexity of std::unordered_map?", ["O(N)", "O(log N)", "O(1)", "O(N log N)"], 2, "Hash tables achieve O(1) average lookup."),
                    mcq("What side effect occurs when checking if(m[\"xyz\"] == 0) on an absent key?", ["Throws exception", "Inserts \"xyz\" -> 0 into the map!", "Returns false safely", "Compile error"], 1, "map::operator[] default-constructs missing keys."),
                    mcq("Which property is guaranteed by std::map when iterating over its entries?", ["Insertion order", "Sorted ascending order of keys", "Reverse order", "Random hash order"], 1, "Red-Black Tree maintains keys in sorted ascending order."),
                ],
            },
            {
                "title": "std::set & Duplicate Removal",
                "slug": "cpp-std-set-duplicate-removal",
                "content_type": "Lab Program",
                "order": 3,
                "meta_description": "Automatically deduplicate and sort numbers in C++ using std::set from <set> and trace balanced tree insertions.",
                "code_snippet": (
                    "#include <iostream>\n"
                    "#include <set>\n"
                    "using namespace std;\n"
                    "\n"
                    "int main() {\n"
                    "    set<int> s;\n"
                    "    s.insert(30); s.insert(10); s.insert(30);\n"
                    "    for (int x : s) cout << x << \" \";\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 7, "s.insert(30) and s.insert(10) store sorted unique nodes [10, 30] in RB-Tree.", [blk("0x5000", "node 10", "10", "heap set"), blk("0x5020", "node 30", "30", "heap set")], ""),
                        step(2, 7, "s.insert(30) sees 30 already exists in the set -> duplicate ignored! size stays 2.", [blk("0x5000", "node 10", "10", "heap set"), blk("0x5020", "node 30", "30", "heap set")], ""),
                        step(3, 8, "In-order traversal prints sorted unique elements: 10 30.", [blk("0x5000", "node 10", "10", "heap set"), blk("0x5020", "node 30", "30", "heap set")], "10 30 "),
                    ]
                },
                "english_explanation": """
<h2>Sorted Unique Collections with <code>std::set</code></h2>
<p>Removing duplicates from an array and keeping elements sorted in C requires writing sorting plus manual deduplication loops. In C++, <strong><code>std::set&lt;T&gt;</code></strong> (from <code>&lt;set&gt;</code>) handles both automatically: every inserted item is stored <strong>uniquely</strong> (duplicates are silently ignored) and kept in <strong>sorted ascending order</strong> using a Red-Black Tree.</p>
<h3>Real-Life Analogy: An Alphabetical Guest Attendance List</h3>
<p>If someone signs the guest register twice (<code>30</code>, then <code>30</code> again), the receptionist refuses the duplicate entry and files every unique name strictly alphabetically.</p>
<h3>Core Operations &amp; Complexity</h3>
<ul>
  <li><code>s.insert(x)</code>, <code>s.erase(x)</code>, and <code>s.find(x)</code> all run in <code>O(log N)</code> worst-case time.</li>
  <li>Need duplicates allowed while still keeping sorted order? Use <code>std::multiset&lt;T&gt;</code>.</li>
  <li>Need fastest <code>O(1)</code> membership without sorting? Use <code>std::unordered_set&lt;T&gt;</code>.</li>
</ul>
<h3>Common College Lab Mistakes</h3>
<ul>
  <li><strong>Trying to index <code>s[0]</code>:</strong> Sets are tree structures, not contiguous arrays—<code>s[0]</code> fails to compile! Traverse with range-based <code>for (int x : s)</code> or iterators.</li>
  <li><strong>Trying to mutate <code>*it = 99;</code> in place:</strong> Set keys are immutable (const) because changing a key could break the sorted tree invariant; erase and re-insert instead.</li>
</ul>
""".strip(),
                "bengali_explanation": """
<p>একটি তালিকা থেকে ডুপ্লিকেট (Duplicate) মান বাদ দিয়ে সব সংখ্যাকে ছোট থেকে বড় সাজিয়ে রাখতে চাইলে সি++-এর <strong><code>std::set</code></strong> (<code>&lt;set&gt;</code> হেডারে) দারুণ কাজ করে। এতে <code>s.insert(30); s.insert(10); s.insert(30);</code> লিখলে দ্বিতীয় <code>30</code>-টি স্বয়ংক্রিয়ভাবে বাদ পড়ে যায় এবং প্রিন্ট করলে সাজানো অবস্থায় <code>10 30</code> পাওয়া যায়। সেট ভেতরে Red-Black Tree ব্যবহার করায় এতে ডেটা খোঁজা, ঢোকানো বা মোছার জন্য <code>O(log N)</code> সময় লাগে। মনে রাখবে, সেটে ভেক্টরের মতো <code>s[0]</code> লিখে ইনডেক্স অ্যাক্সেস করা যায় না—এর জন্য লুপ বা ইটারেটর চালাতে হয়।</p>
""".strip(),
                "viva_questions": [
                    {"question": "Why can't you access elements of std::set using s[0]?", "answer": "Because std::set is stored as a non-contiguous Red-Black Tree rather than a contiguous array, so it provides no operator[]."},
                    {"question": "What happens when you insert a duplicate value into std::set?", "answer": "The duplicate is ignored and set size stays unchanged; insert() returns a pair with .second == false."},
                    {"question": "What is the difference between std::set and std::multiset?", "answer": "std::set stores strictly unique sorted elements, while std::multiset allows duplicate sorted elements."},
                ],
                "quiz_json": [
                    mcq("After inserting 30, 10, 30 into std::set<int> s, what is s.size()?", ["3", "2", "1", "0"], 1, "Sets ignore duplicate values, storing only {10, 30}."),
                    mcq("In what order does for(int x : s) print elements of std::set<int>?", ["Insertion order", "Sorted ascending order", "Sorted descending order", "Random"], 1, "std::set iterates in sorted ascending order."),
                    mcq("Which operation fails to compile on std::set<int> s?", ["s.insert(5);", "s.erase(5);", "cout << s[0];", "s.count(5);"], 2, "std::set does not support random-access [] indexing."),
                ],
            },
            {
                "title": "std::priority_queue (Min/Max Heap)",
                "slug": "cpp-std-priority-queue-heap",
                "content_type": "Lab Program",
                "order": 4,
                "meta_description": "Master C++ std::priority_queue for Max-Heap and Min-Heap problems (Dijkstra, Top-K) with live heap top tracking.",
                "code_snippet": (
                    "#include <iostream>\n"
                    "#include <queue>\n"
                    "using namespace std;\n"
                    "\n"
                    "int main() {\n"
                    "    priority_queue<int> pq;\n"
                    "    pq.push(15); pq.push(40); pq.push(25);\n"
                    "    cout << \"Max=\" << pq.top() << endl;\n"
                    "    pq.pop();\n"
                    "    cout << \"Next=\" << pq.top() << endl;\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 7, "push(15), push(40), push(25): Binary Max-Heap bubbles largest value 40 to root!", [blk("0x5000", "pq Heap [40,15,25]", "top=40", "heap vector")], ""),
                        step(2, 8, "pq.top() reads root in O(1) -> prints Max=40.", [blk("0x5000", "pq Heap [40,15,25]", "top=40", "heap vector")], "Max=40"),
                        step(3, 9, "pq.pop() removes 40 and heapifies in O(log N), promoting 25 to top!", [blk("0x5000", "pq Heap [25,15]", "top=25", "heap vector")], "Max=40"),
                        step(4, 10, "pq.top() prints Next=25.", [blk("0x5000", "pq Heap [25,15]", "top=25", "heap vector")], "Max=40\nNext=25"),
                    ]
                },
                "english_explanation": """
<h2>Instant Highest-Priority Access with <code>std::priority_queue</code></h2>
<p>Unlike a normal FIFO queue—where everyone waits strictly in arrival order—a <strong><code>std::priority_queue</code></strong> (from <code>&lt;queue&gt;</code>) always keeps the <strong>highest-priority element at <code>top()</code></strong>! Implemented internally as a Binary Heap stored contiguously inside a <code>std::vector</code>, it lets you inspect the maximum element in <code>O(1)</code> and insert or pop in <code>O(log N)</code>.</p>
<h3>Real-Life Analogy: Hospital Emergency Room Triage</h3>
<p>Patients are not treated simply by arrival time; the patient with the highest urgency (<code>40</code>) jumps straight to the front (<code>top()</code>) ahead of routine cases (<code>15</code>, <code>25</code>).</p>
<h3>Max-Heap vs. Min-Heap Syntax</h3>
<ul>
  <li><strong>Default (Max-Heap):</strong> <code>priority_queue&lt;int&gt; pq;</code> puts the <em>largest</em> number on top.</li>
  <li><strong>Min-Heap (for Dijkstra's Shortest Path!):</strong> <code>priority_queue&lt;int, vector&lt;int&gt;, greater&lt;int&gt;&gt; minPq;</code> puts the <em>smallest</em> number on top!</li>
</ul>
<h3>Common Exam &amp; Lab Mistakes</h3>
<ul>
  <li><strong>Trying <code>pq.front()</code>:</strong> Just like <code>std::stack</code>, <code>priority_queue</code> uses <code>pq.top()</code>—NOT <code>pq.front()</code>!</li>
  <li><strong>Iterating over a <code>priority_queue</code>:</strong> Container adapters do not expose iterators; pop elements in a <code>while (!pq.empty())</code> loop.</li>
</ul>
""".strip(),
                "bengali_explanation": """
<p>সাধারণ কিউতে যে আগে আসে সে আগে সেবা পায়, কিন্তু <strong><code>std::priority_queue</code></strong>-তে সবসময় সবচেয়ে বড় বা সবচেয়ে জরুরি উপাদানটি সবার আগে (<code>top()</code>-এ) থাকে! ভেতরে ভেতরে এটি একটি বাইনারি হিপ (Binary Heap) ব্যবহার করে, তাই সবচেয়ে বড় মানটি দেখতে <code>O(1)</code> এবং নতুন মান যোগ বা পপ করতে <code>O(log N)</code> সময় লাগে। ডিফল্টভাবে <code>priority_queue&lt;int&gt;</code> হলো Max-Heap (বড় মান ওপরে)। আর ছোট মান ওপরে রাখতে চাইলে Min-Heap লিখতে হয়: <code>priority_queue&lt;int, vector&lt;int&gt;, greater&lt;int&gt;&gt;</code>। মনে রাখবে, সাধারণ queue-তে <code>front()</code> হলেও এখানে <code>pq.top()</code> ব্যবহার করতে হয়।</p>
""".strip(),
                "viva_questions": [
                    {"question": "Does std::priority_queue<int> act as a Min-Heap or Max-Heap by default?", "answer": "It acts as a Max-Heap by default, keeping the largest element at pq.top()."},
                    {"question": "How do you declare a Min-Heap using std::priority_queue?", "answer": "priority_queue<int, vector<int>, greater<int>> minPq;"},
                    {"question": "What are the time complexities of top(), push(), and pop() in priority_queue?", "answer": "top() is O(1); both push() and pop() are O(log N)."},
                ],
                "quiz_json": [
                    mcq("After pushing 15, 40, 25 into priority_queue<int> pq, what does pq.top() return?", ["15", "25", "40", "Compile error"], 2, "Default priority_queue is a Max-Heap, placing 40 at top()."),
                    mcq("Which method reads the highest-priority element in std::priority_queue?", ["pq.front()", "pq.top()", "pq.peek()", "pq[0]"], 1, "priority_queue exposes top(), not front()."),
                    mcq("Which underlying container stores the binary heap elements by default?", ["std::list", "std::vector", "std::set", "std::map"], 1, "std::vector provides contiguous O(1) parent/child index math."),
                ],
            },
        ],
    },
]
