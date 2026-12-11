from .c_quizzes_and_errors import mcq
from .helpers import blk, step

CPP_ERROR_MODULE = {
    "title": "Common C++ Errors Decoder",
    "slug": "cpp-common-errors-decoder",
    "order": 9,
    "university_tags": "MAKAUT 1st/2nd Sem, B.Sc CS, Diploma",
    "description": "Visual RAM post-mortems for C++ bugs: Dangling References, Vector Iterator Invalidation, new-without-delete Memory Leaks, and Out-of-Bounds [] vs at().",
    "topics": [
        {
            "title": "Dangling Reference to Local Variable",
            "slug": "cpp-error-dangling-reference",
            "content_type": "Error Decoder",
            "order": 1,
            "meta_description": "Decode Dangling Reference crashes in C++! See why returning int& to a local stack variable fails in RAM when the frame pops.",
            "code_snippet": (
                "#include <iostream>\n"
                "using namespace std;\n"
                "\n"
                "int& badRef() {\n"
                "    int local = 42;\n"
                "    return local; // BUG: Stack frame pops!\n"
                "}\n"
                "\n"
                "int main() {\n"
                "    int &r = badRef();\n"
                "    cout << r << endl;\n"
                "    return 0;\n"
                "}"
            ),
            "visual_config_json": {
                "steps": [
                    step(1, 5, "badRef() pushes local = 42 onto Stack at 0x1020.", [blk("0x1020", "badRef::local", "42", "int")], ""),
                    step(2, 6, "badRef() returns reference to 0x1020 and IMMEDIATELY destroys its stack frame!", [blk("0x1020", "0x1020 (freed stack!)", "garbage", "int")], "", "Stack Frame Popped (DANGLING)"),
                    step(3, 11, "ERROR: `r` aliases destroyed stack slot 0x1020 -> undefined garbage / crash! FIX: return by value `int` instead of `int&`.", [blk("0x1000", "r (dangling!)", "0x1020 -> CRASH", "int&")], "Undefined / Segfault", "Dangling Reference Access (ERROR)"),
                ]
            },
            "english_explanation": """
<h2>Decoding Dangling References in C++</h2>
<p>C++ references cannot be <code>NULL</code>, leading many students to assume references are always safe. Yet returning a reference (<code>int&amp;</code>) to a <strong>local non-static variable</strong> creates a silent, dangerous <strong>Dangling Reference</strong>—an alias pointing to stack memory that no longer exists!</p>
<h3>Real-Life Analogy: Giving Someone an Alias to a Demolished Room</h3>
<p>When <code>badRef()</code> runs, <code>local = 42</code> lives temporarily inside room <code>0x1020</code>. The instant <code>return local;</code> finishes, the CPU pops <code>badRef()</code>'s stack frame (demolishing room <code>0x1020</code>). Back in <code>main()</code>, <code>r</code> still aliases <code>0x1020</code>, which now holds garbage or gets overwritten by the next function call!</p>
<h3>When Returning a Reference IS Safe vs. Unsafe</h3>
<ul>
  <li><strong>UNSAFE:</strong> Returning <code>T&amp;</code> to a local variable declared inside the function.</li>
  <li><strong>SAFE:</strong> Returning <code>T&amp;</code> to a class member (<code>return *this;</code>), a <code>static</code> variable, or an argument that was passed in by reference.</li>
</ul>
<h3>How to Fix It</h3>
<p>Return by plain value (<code>int goodFunc() { int local = 42; return local; }</code>)! Modern C++ compilers automatically optimize value returns using RVO (Return Value Optimization) with zero extra copy cost. Watch the popped frame in our RAM Memory X-Ray View and pay attention to compiler warnings like <code>warning: reference to local variable 'local' returned</code>.</p>
""".strip(),
            "bengali_explanation": """
<p>সি++-এ রেফারেন্স কখনো <code>NULL</code> হতে না পারলেও একটি বড় ভুল থেকে <strong>Dangling Reference</strong> তৈরি হতে পারে: কোনো ফাংশনের ভেতরের লোকাল ভ্যারিয়েবলকে <code>int&amp;</code> (রেফারেন্স) হিসেবে রিটার্ন করা! যেমন <code>badRef()</code>-এর ভেতরের <code>local</code> ভ্যারিয়েবলটি স্ট্যাকের <code>0x1020</code> ঠিকানায় থাকে। ফাংশনটি শেষ হওয়া মাত্রই ওই স্ট্যাক ফ্রেমটি মুছে যায়! ফলে <code>main()</code>-এ ফিরে এসে <code>r</code> ব্যবহার করলে তা নষ্ট বা মৃত মেমোরিকে নির্দেশ করে এবং ভুল মান বা ক্র্যাশ ঘটায়। এর সমাধান খুব সহজ: লোকাল ভ্যারিয়েবল সবসময় <code>int</code> অর্থাৎ বাই-ভ্যালু রিটার্ন করবে, কখনোই <code>int&amp;</code> রিটার্ন করবে না।</p>
""".strip(),
            "viva_questions": [
                {"question": "Why is returning int& to a local stack variable undefined behavior in C++?", "answer": "Because the local variable's stack frame is destroyed as soon as the function returns, leaving the returned reference bound to dead RAM."},
                {"question": "When IS it safe for a C++ function to return a reference?", "answer": "When returning *this, a class member, a static/global variable, or a reference parameter whose lifetime outlives the function call."},
                {"question": "How should you fix badRef() returning a local int?", "answer": "Change the return type from int& to plain int (return by value)."},
            ],
            "quiz_json": [
                mcq("Why is int& f() { int x = 5; return x; } a bug?", ["x is private", "x is destroyed when f() returns, leaving a dangling reference", "Cannot return int", "Memory leak"], 1, "Local stack variables cease to exist after function exit."),
                mcq("Which fix solves a dangling local reference cleanly?", ["Return by value (int f())", "Use goto", "Cast to void*", "Use #define"], 0, "Returning by value copies/moves the value safely."),
                mcq("Which return-by-reference is VALID in C++?", ["Local int&", "return *this; inside a member method", "Local array ref", "Temp expression int&"], 1, "*this outlives the member function call."),
            ],
        },
        {
            "title": "Vector Iterator Invalidation on push_back",
            "slug": "cpp-error-vector-iterator-invalidation",
            "content_type": "Error Decoder",
            "order": 2,
            "meta_description": "Visualize C++ std::vector Iterator Invalidation! See how push_back() moves Heap memory from 0x5000 to 0x5020, stranding old iterators.",
            "code_snippet": (
                "#include <iostream>\n"
                "#include <vector>\n"
                "using namespace std;\n"
                "\n"
                "int main() {\n"
                "    vector<int> v = {10, 20};\n"
                "    auto it = v.begin();\n"
                "    v.push_back(30); // BUG: Reallocates Heap!\n"
                "    cout << *it << endl; // Dangling iterator!\n"
                "    return 0;\n"
                "}"
            ),
            "visual_config_json": {
                "steps": [
                    step(1, 7, "v sits on Heap at 0x5000 (cap=2); iterator `it` (0x1000) points to 0x5000.", [blk("0x1000", "it", "0x5000", "iterator*", "0x5000"), blk("0x5000", "v [10, 20]", "10, 20", "heap vector", capacity=2)], ""),
                    step(2, 8, "push_back(30) overflows cap=2! Vector moves to NEW Heap block 0x5020 (cap=4) and FREES 0x5000!", [blk("0x1000", "it (stale!)", "0x5000 (freed)", "iterator*", "0x5000"), blk("0x5000", "old 0x5000", "freed", "heap int"), blk("0x5020", "v [10,20,30,_]", "10, 20, 30", "heap vector", capacity=4)], "", "Iterator Invalidated (DANGLING)"),
                    step(3, 9, "ERROR: *it reads freed 0x5000 -> crash / garbage! FIX: re-fetch `it = v.begin();` after push_back.", [blk("0x1000", "it (fixed)", "0x5020", "iterator*", "0x5020"), blk("0x5020", "v [10,20,30,_]", "10, 20, 30", "heap vector", capacity=4)], "10 (after re-fetching it)"),
                ]
            },
            "english_explanation": """
<h2>Decoding <code>std::vector</code> Iterator Invalidation</h2>
<p>One of the sneakiest runtime bugs in C++ STL labs happens when you grab an iterator (or pointer/reference) into a <code>std::vector</code>, call <code>v.push_back()</code>, and then read the old iterator. Even though <code>v</code> itself is still alive, <strong><code>push_back()</code> invalidated every old iterator!</strong></p>
<h3>Real-Life Analogy: Holding an Old Apartment Address After Moving</h3>
<p>At line 7, <code>it</code> points to Heap block <code>0x5000</code> (capacity <code>2</code>). When <code>v.push_back(30)</code> runs at line 8, capacity is full, so <code>vector</code> allocates a fresh 4-slot block at <code>0x5020</code>, copies <code>{10, 20}</code> over, appends <code>30</code>, and <strong>frees <code>0x5000</code></strong>! Your old iterator <code>it</code> is now a dangling pointer still aiming at freed <code>0x5000</code>.</p>
<h3>How to Fix &amp; Prevent It</h3>
<ul>
  <li><strong>Re-acquire iterators after modification:</strong> Refresh <code>it = v.begin();</code> (or use integer indices like <code>v[0]</code>, which always follow the vector's new buffer!).</li>
  <li><strong>Pre-allocate capacity with <code>v.reserve(N)</code>:</strong> If capacity never overflows, <code>push_back</code> will not reallocate.</li>
  <li><strong>Erasing inside a loop:</strong> Always capture the updated iterator returned by erase: <code>it = v.erase(it);</code>.</li>
</ul>
<p>Understanding iterator invalidation in our RAM Memory X-Ray View helps you write bug-free STL loops and ace C++ technical interviews.</p>
""".strip(),
            "bengali_explanation": """
<p>সি++ STL-এ <code>vector</code>-এর ওপর একটি ইটারেটর <code>auto it = v.begin();</code> নেওয়ার পর যদি <code>v.push_back(30)</code> করা হয় এবং তারপর পুরোনো <code>*it</code> পড়া হয়, তবে মারাত্মক বাগ তৈরি হয়—যাকে <strong>Iterator Invalidation</strong> বলে! কারণ ভেক্টরের ক্যাপাসিটি পূর্ণ হয়ে গেলে <code>push_back()</code> Heap-এর পুরোনো ঠিকানা (<code>0x5000</code>) ছেড়ে দিয়ে নতুন ঠিকানায় (<code>0x5020</code>) চলে যায় এবং পুরোনো জায়গাটি মুক্ত করে দেয়। ফলে <code>it</code> তখনো মৃত ঠিকানা <code>0x5000</code>-কে নির্দেশ করে থাকে! এটি এড়াতে হয় <code>push_back()</code>-এর পর নতুন করে <code>it = v.begin()</code> নিতে হবে, অথবা শুরুতেই <code>v.reserve()</code> দিয়ে পর্যাপ্ত জায়গা নিয়ে রাখতে হবে।</p>
""".strip(),
            "viva_questions": [
                {"question": "Why can calling v.push_back() invalidate existing iterators and references to v?", "answer": "If size exceeds capacity, std::vector allocates a new Heap buffer, moves elements over, and frees the old buffer—leaving old iterators dangling."},
                {"question": "How do you safely erase elements while iterating through a std::vector?", "answer": "Use the iterator returned by erase: it = v.erase(it); (and only increment it when not erasing)."},
                {"question": "Do integer indices like idx = 0 get invalidated by push_back()?", "answer": "No, v[idx] always looks up via v's current data pointer, whereas iterators/pointers cache the old Heap address."},
            ],
            "quiz_json": [
                mcq("Why does *it become unsafe after v.push_back(30) triggers capacity growth?", ["v becomes empty", "Reallocation frees the old Heap buffer that 'it' pointed to", "it resets to 0", "Compile error"], 1, "push_back reallocation moves data to a new Heap address."),
                mcq("Which method prevents reallocation invalidation when final size N is known upfront?", ["v.clear()", "v.reserve(N)", "v.shrink_to_fit()", "v.pop_back()"], 1, "reserve(N) allocates capacity for N elements beforehand."),
                mcq("How do you fix stale iterator 'it' after push_back()?", ["it++", "Reassign it = v.begin()", "delete it", "Use void*"], 1, "Re-fetch iterators from the vector after mutating capacity."),
            ],
        },
        {
            "title": "Memory Leak (new without delete)",
            "slug": "cpp-error-memory-leak-new-without-delete",
            "content_type": "Error Decoder",
            "order": 3,
            "meta_description": "Visualize C++ Heap Memory Leaks when calling new inside a loop without delete, and fix it cleanly with delete or unique_ptr.",
            "code_snippet": (
                "#include <iostream>\n"
                "using namespace std;\n"
                "\n"
                "void makeLeak() {\n"
                "    int *p = new int(99);\n"
                "    cout << *p << endl;\n"
                "} // BUG: p pops off Stack, 0x5000 leaked!\n"
                "\n"
                "int main() {\n"
                "    makeLeak();\n"
                "    return 0;\n"
                "}"
            ),
            "visual_config_json": {
                "steps": [
                    step(1, 5, "makeLeak() allocates 99 on Heap (0x5000) pointed to by Stack variable p (0x1020).", [blk("0x1020", "makeLeak::p", "0x5000", "int*", "0x5000"), blk("0x5000", "heap *p", "99", "heap int")], ""),
                    step(2, 6, "cout prints 99.", [blk("0x1020", "makeLeak::p", "0x5000", "int*", "0x5000"), blk("0x5000", "heap *p", "99", "heap int")], "99"),
                    step(3, 7, "MEMORY LEAK! makeLeak() exits and destroys Stack pointer p, leaving Heap block 0x5000 orphaned forever! FIX: call `delete p;` or use `unique_ptr<int>`.", [blk("0x5000", "0x5000 (LEAKED!)", "99 (orphaned)", "heap int")], "99", "Orphaned Heap Memory Leak (ERROR)"),
                ]
            },
            "english_explanation": """
<h2>Decoding Heap Memory Leaks (<code>new</code> Without <code>delete</code>)</h2>
<p>In C++, Stack variables clean up automatically—yet <strong>Heap blocks created with <code>new</code> never free themselves</strong>! If a function allocates <code>int *p = new int(99);</code> and exits without calling <code>delete p;</code>, the local pointer <code>p</code> disappears off the Stack, leaving the Heap block at <code>0x5000</code> unreachable and locked forever—a classic <strong>Memory Leak</strong>.</p>
<h3>Real-Life Analogy: Losing the Only Key to a Rented Storage Locker</h3>
<p>The Heap block at <code>0x5000</code> stays rented indefinitely. When <code>makeLeak()</code> returns, you throw away the only note holding address <code>0x5000</code>—so now you can neither use that RAM nor return it to the OS! Calling <code>makeLeak()</code> inside a server loop eventually exhausts system RAM and crashes the application.</p>
<h3>Two Clean Fixes</h3>
<ul>
  <li><strong>Manual cleanup:</strong> Always pair every <code>new</code> with <code>delete p;</code> (or <code>delete[]</code> for arrays) before returning—including early error returns!</li>
  <li><strong>Modern C++ best practice (RAII):</strong> Replace raw <code>new</code>/<code>delete</code> with <code>auto p = std::make_unique&lt;int&gt;(99);</code> so C++ guarantees automatic cleanup even if exceptions occur.</li>
</ul>
<p>Watch Step 3 in our RAM Memory X-Ray View: Stack pointer <code>p</code> vanishes while <code>0x5000</code> remains glowing as an orphaned leak, making the root cause crystal clear.</p>
""".strip(),
            "bengali_explanation": """
<p>স্ট্যাকের ভ্যারিয়েবল ফাংশন শেষে নিজে থেকেই মুছে যায়, কিন্তু <code>new</code> দিয়ে নেওয়া <strong>Heap মেমোরি</strong> নিজে থেকে মুছে যায় না। উপরের <code>makeLeak()</code> ফাংশনে <code>int *p = new int(99);</code> নেওয়ার পর <code>delete p;</code> না লিখেই ফাংশন শেষ হয়ে গেলে স্ট্যাক থেকে পয়েন্টার <code>p</code> মুছে যায়—ফলে Heap-এর <code>0x5000</code> ঠিকানার জায়গাটি চিরতরে অনাথ বা হারিয়ে যায়, যাকে <strong>Memory Leak</strong> বলে। বড় সফটওয়্যারে লুপের ভেতর এমন লিক হলে একসময় পুরো RAM ভরে সিস্টেম হ্যাং হয়ে যায়। এটি আটকাতে প্রতিটি <code>new</code>-এর সাথে অবশ্যই <code>delete</code> লিখতে হবে, অথবা আধুনিক সি++-এ <code>std::unique_ptr</code> ব্যবহার করতে হবে।</p>
""".strip(),
            "viva_questions": [
                {"question": "Why does a memory leak happen when a function allocates with new and forgets delete?", "answer": "The local Stack pointer holding the Heap address is destroyed on return, leaving the Heap allocation unreachable and unfreed until process termination."},
                {"question": "Why can manual delete still leak memory if an exception is thrown before delete executes?", "answer": "Stack unwinding skips the remaining lines before delete; RAII smart pointers like unique_ptr solve this automatically."},
                {"question": "Name a tool used to detect memory leaks in C/C++ programs on Linux.", "answer": "Valgrind (valgrind --leak-check=full) or AddressSanitizer (-fsanitize=address)."},
            ],
            "quiz_json": [
                mcq("What happens to 0x5000 when makeLeak() returns without calling delete p?", ["Automatically freed", "Orphaned on the Heap (Memory Leak)", "Moved to Stack", "Zeroed out"], 1, "Heap blocks stay allocated until deleted or process exit."),
                mcq("Which modern C++ tool eliminates this leak even if an exception is thrown?", ["void*", "std::unique_ptr", "malloc()", "goto"], 1, "unique_ptr frees Heap memory automatically in its destructor."),
                mcq("If p = new int[50]; is used, which delete syntax prevents leaks/corruption?", ["delete p;", "delete[] p;", "free(p);", "p = NULL;"], 1, "Array new[] must always pair with delete[]."),
            ],
        },
        {
            "title": "Out-of-Bounds Access (v[i] vs v.at(i))",
            "slug": "cpp-error-out-of-bounds-bracket-vs-at",
            "content_type": "Error Decoder",
            "order": 4,
            "meta_description": "Compare unchecked v[i] vs bounds-checked v.at(i) in C++ std::vector! See why v[5] causes silent memory corruption while v.at(5) throws std::out_of_range.",
            "code_snippet": (
                "#include <iostream>\n"
                "#include <vector>\n"
                "using namespace std;\n"
                "\n"
                "int main() {\n"
                "    vector<int> v = {10, 20};\n"
                "    // v[5] = 99; // BUG: silent out-of-bounds!\n"
                "    try { cout << v.at(5); }\n"
                "    catch (const out_of_range &e) { cout << \"Safe catch!\\n\"; }\n"
                "    return 0;\n"
                "}"
            ),
            "visual_config_json": {
                "steps": [
                    step(1, 6, "vector v holds 2 valid elements: v[0]=10 (0x5000), v[1]=20 (0x5004).", [blk("0x5000", "v[0]", "10", "heap vector"), blk("0x5004", "v[1]", "20", "heap vector")], ""),
                    step(2, 8, "v.at(5) checks index 5 < size 2 (FALSE!) -> throws std::out_of_range instead of corrupting Heap!", [blk("0x5000", "v[0]", "10", "heap vector"), blk("0x5004", "v[1]", "20", "heap vector"), blk("0x1020", "out_of_range", "5 >= size 2", "object")], "", "5 < 2 (FALSE -> THROW)"),
                    step(3, 9, "catch(const out_of_range &e) handles the invalid index cleanly and prints Safe catch!.", [blk("0x5000", "v[0]", "10", "heap vector"), blk("0x5004", "v[1]", "20", "heap vector")], "Safe catch!"),
                ]
            },
            "english_explanation": """
<h2>Bounds Safety in C++: <code>v[i]</code> vs. <code>v.at(i)</code></h2>
<p>Just like C arrays, C++'s <code>v[i]</code> operator skips bounds checking for maximum speed. If <code>v</code> holds 2 elements and you accidentally execute <code>v[5] = 99;</code>, C++ blindly writes past the Heap buffer—causing silent memory corruption or sudden crashes! Fortunately, <code>std::vector</code> and <code>std::string</code> offer a bounds-checked alternative: <strong><code>v.at(i)</code></strong>.</p>
<h3>Real-Life Analogy: Unchecked Shortcut vs. Guarded Gate</h3>
<p><code>v[i]</code> is an unguarded shortcut: blazingly fast when your index is guaranteed valid (like inside <code>for (int i = 0; i &lt; v.size(); i++)</code>), yet catastrophic if your index goes out of bounds. <code>v.at(i)</code> places a security guard at the gate checking <code>if (i &gt;= size())</code> and throwing a catchable <code>std::out_of_range</code> exception instead of corrupting RAM!</p>
<h3>When to Use Each</h3>
<ul>
  <li><strong>Use <code>v[i]</code>:</strong> Inside verified loops or performance-critical algorithms where bounds are mathematically guaranteed.</li>
  <li><strong>Use <code>v.at(i)</code>:</strong> When indexing with untrusted user input or during debugging to catch off-by-one bugs loudly and safely!</li>
</ul>
<h3>Common College Lab Mistakes</h3>
<ul>
  <li><strong>Writing <code>i &lt;= v.size()</code> instead of <code>i &lt; v.size()</code>:</strong> Accessing <code>v[v.size()]</code> is always off-by-one out of bounds! Also remember <code>v.size()</code> returns unsigned <code>size_t</code>—so <code>v.size() - 1</code> on an <em>empty</em> vector wraps around to a massive positive number!</li>
</ul>
""".strip(),
            "bengali_explanation": """
<p>সি++-এ ভেক্টর বা স্ট্রিংয়ের উপাদান অ্যাক্সেস করার দুটি উপায় আছে: <code>v[i]</code> এবং <code>v.at(i)</code>। সাধারণ <code>v[i]</code> কোনো সীমা (Bounds) চেক করে না—তাই ২ ঘরের ভেক্টরে ভুল করে <code>v[5]</code> লিখলে প্রোগ্রাম অজানা মেমোরিতে চলে যায় এবং ক্র্যাশ বা ডেটা নষ্ট করে। অন্যদিকে, <strong><code>v.at(i)</code></strong> প্রতিটি অ্যাক্সেসের আগে যাচাই করে ইনডেক্সটি বৈধ সীমার (<code>0</code> থেকে <code>size-1</code>) ভেতরে আছে কি না; না থাকলে এটি সাথে সাথে <code>std::out_of_range</code> এক্সেপশন থ্রো করে, যা <code>try-catch</code> দিয়ে নিরাপদে ধরা যায়। এছাড়া খালি ভেক্টরে <code>v.size() - 1</code> করলে Unsigned আন্ডারফ্লো বাগ হয়, তাই সতর্ক থাকা উচিত।</p>
""".strip(),
            "viva_questions": [
                {"question": "What is the key difference between v[i] and v.at(i) in std::vector?", "answer": "v[i] does no bounds checking (faster, undefined behavior if out of bounds), whereas v.at(i) checks bounds and throws std::out_of_range if invalid."},
                {"question": "Why is writing for(int i = 0; i <= v.size() - 1; i++) dangerous when v is empty?", "answer": "Because v.size() returns unsigned size_t; 0 - 1 underflows to ~4 billion (or 18 quintillion on 64-bit), causing a massive out-of-bounds loop!"},
                {"question": "Which exception class does v.at(i) throw on an invalid index?", "answer": "std::out_of_range (defined in <stdexcept>)."},
            ],
            "quiz_json": [
                mcq("What does v.at(5) do on a 2-element vector<int> v?", ["Returns 0", "Throws std::out_of_range exception", "Resizes vector to 6", "Silent garbage"], 1, "at() performs bounds checking and throws std::out_of_range."),
                mcq("What does v[5] do on a 2-element vector<int> v?", ["Throws out_of_range", "Undefined behavior (unchecked out-of-bounds access)", "Returns -1", "Compile error"], 1, "operator[] skips bounds checks for speed."),
                mcq("Why can v.size() - 1 bug out when v is empty?", ["Returns -1.0", "Unsigned size_t(0) - 1 wraps to huge positive number", "Compile error", "Returns NULL"], 1, "Unsigned subtraction underflows to SIZE_MAX!"),
            ],
        },
    ],
}
