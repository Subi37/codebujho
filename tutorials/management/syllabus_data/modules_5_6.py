from .helpers import blk, step

MODULES_5_6 = [
    {
        "title": "Functions & Recursion Call Stack",
        "slug": "functions-and-recursion-call-stack",
        "order": 5,
        "description": "Learn modular C functions, compare Call by Value vs Call by Reference, and watch stack frames push and pop during Recursion.",
        "topics": [
            {
                "title": "User-Defined Functions",
                "slug": "user-defined-functions",
                "content_type": "Concept",
                "order": 1,
                "meta_description": "Learn C function prototypes, definitions, parameter passing, and how separate stack frames are created and destroyed in RAM.",
                "c_code_snippet": (
                    "#include <stdio.h>\n"
                    "\n"
                    "int add(int x, int y);\n"
                    "\n"
                    "int main() {\n"
                    "    int res = add(4, 5);\n"
                    "    printf(\"Sum = %d\\n\", res);\n"
                    "    return 0;\n"
                    "}\n"
                    "\n"
                    "int add(int x, int y) {\n"
                    "    return x + y;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 6, "main() calls add(4, 5); CPU pauses main() and prepares a new stack frame.", [blk("0x1000", "main::res", "?")], ""),
                        step(2, 11, "add() stack frame allocates parameters x=4 (0x1020) and y=5 (0x1024).", [blk("0x1000", "main::res", "?"), blk("0x1020", "add::x", "4"), blk("0x1024", "add::y", "5")], ""),
                        step(3, 12, "return x + y computes 4 + 5 = 9 and pops add()'s stack frame.", [blk("0x1000", "main::res", "?"), blk("0x1020", "add::x", "4"), blk("0x1024", "add::y", "5")], ""),
                        step(4, 6, "Back in main(), return value 9 is stored in res at 0x1000.", [blk("0x1000", "main::res", "9")], ""),
                        step(5, 7, "printf() prints Sum = 9.", [blk("0x1000", "main::res", "9")], "Sum = 9"),
                    ]
                },
                "english_explanation": """
<h2>Modular Programming with User-Defined Functions in C</h2>
<p>As programs grow beyond a few dozen lines, stuffing every calculation inside <code>main()</code> makes code hard to read, debug, and reuse. A <strong>user-defined function</strong> breaks a complex problem into small, self-contained, reusable building blocks—each responsible for one clear task.</p>
<h3>Real-Life Analogy: Delegating Tasks in a Kitchen</h3>
<p>The head chef (<code>main()</code>) does not chop every onion personally. Instead, the chef hands ingredients (arguments) to a sous-chef (<code>add(4, 5)</code>), waits for the finished dish (<code>return 9</code>), and uses the result on the main plate.</p>
<h3>Three Pillars &amp; RAM Walkthrough of Every C Function</h3>
<ul>
  <li><strong>1. Function Prototype (Declaration):</strong> Line 3 (<code>int add(int x, int y);</code>) informs the compiler of the function's return type and parameter types before <code>main()</code> calls it.</li>
  <li><strong>2. Function Call:</strong> Line 6 (<code>add(4, 5)</code>) pauses <code>main()</code>, pushes a brand-new stack frame onto RAM at <code>0x1020</code> and <code>0x1024</code> for <code>add()</code>, and jumps execution there.</li>
  <li><strong>3. Function Definition:</strong> Lines 11–13 compute <code>4 + 5 = 9</code> and return control back to <code>main()</code>, automatically popping <code>add()</code>'s local stack variables while saving <code>9</code> inside <code>res</code> at <code>0x1000</code>.</li>
</ul>
<h3>Common College Exam Mistakes</h3>
<ul>
  <li><strong>Missing prototype before <code>main()</code>:</strong> Defining <code>add()</code> below <code>main()</code> without a prototype causes implicit declaration warnings or errors in modern C compilers.</li>
  <li><strong>Mismatch between return type and <code>return</code>:</strong> Never return a value from a <code>void</code> function, and never forget <code>return</code> in a non-void function.</li>
  <li><strong>Assuming parameter names must match:</strong> The variable names in a prototype (<code>int add(int, int);</code>) do not need to match the caller's variable names.</li>
  <li><strong>Four standard function categories for exams:</strong> Be prepared to write examples of functions (1) with arguments &amp; return value, (2) with arguments &amp; no return value, (3) without arguments &amp; with return value, and (4) without either.</li>
  <li><strong>Benefits of modular code:</strong> Smaller functions reduce code duplication, simplify unit debugging, and let multiple team members develop separate modules independently.</li>
</ul>
<p>Watch the stack frame lifecycle in our RAM Memory X-Ray View: when <code>add(4, 5)</code> runs, temporary parameters <code>x</code> and <code>y</code> appear at <code>0x1020</code> and <code>0x1024</code>, compute the sum, and vanish automatically as soon as control returns to <code>main()</code>.</p>
""".strip(),
                "bengali_explanation": """
<p>বড় প্রোগ্রামকে ছোট ছোট অংশে ভাগ করে সহজভাবে লেখার জন্য সি ভাষায় <strong>User-Defined Function</strong> ব্যবহার করা হয়। একটি ফাংশনের ৩টি প্রধান অংশ থাকে: ১. ফাংশন প্রোটোটাইপ (Prototype)—যা <code>main()</code>-এর আগে কম্পাইলারকে ফাংশনটির নাম ও টাইপ জানিয়ে দেয়; ২. ফাংশন কল (Function Call)—যেমন <code>add(4, 5)</code>; এবং ৩. ফাংশন ডেফিনিশন (Definition)—যেখানে আসল কোড লেখা থাকে। যখন <code>add()</code> কল হয়, তখন RAM মেমোরিতে তার জন্য আলাদা একটি অস্থায়ী জায়গা (Stack Frame) তৈরি হয়। কাজ শেষে <code>return</code> মান ফেরত দিয়ে সেই মেমোরি মুক্ত হয়ে যায় এবং <code>res</code>-এ ফলাফল <code>9</code> জমা হয়। এর ফলে একই কোড বারবার লিখতে হয় না, ডিবাগিং সহজ হয় এবং প্রোগ্রাম দেখতে পরিচ্ছন্ন থাকে।</p>
""".strip(),
                "viva_questions": [
                    {"question": "What is the difference between actual parameters (arguments) and formal parameters?", "answer": "Actual parameters are the values passed in the function call (e.g., 4, 5), while formal parameters are the receiving local variables in the function definition (e.g., int x, int y)."},
                    {"question": "Why do we write a function prototype before main()?", "answer": "So the compiler knows the function's return type and argument types before encountering the call inside main()."},
                    {"question": "What happens to local variables inside a function once it returns?", "answer": "Its stack frame is popped and those local RAM locations are immediately released."},
                ],
            },
            {
                "title": "Call by Value vs Call by Reference",
                "slug": "call-by-value-vs-call-by-reference",
                "content_type": "Concept",
                "order": 2,
                "meta_description": "Compare Call by Value and Call by Reference in C visually with pointer arrows showing how &a lets a helper function modify main()'s RAM.",
                "c_code_snippet": (
                    "#include <stdio.h>\n"
                    "\n"
                    "void addTenValue(int x) { x = x + 10; }\n"
                    "void addTenRef(int *p) { *p = *p + 10; }\n"
                    "\n"
                    "int main() {\n"
                    "    int a = 5;\n"
                    "    addTenValue(a);\n"
                    "    addTenRef(&a);\n"
                    "    printf(\"a = %d\\n\", a);\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 7, "main() allocates int a = 5 at RAM address 0x1000.", [blk("0x1000", "a", "5")], ""),
                        step(2, 3, "Call by Value: x (0x1020) gets a COPY of 5; x becomes 15, leaving a (0x1000) untouched!", [blk("0x1000", "a", "5"), blk("0x1020", "x", "15")], ""),
                        step(3, 9, "Call by Reference: &a (0x1000) is passed into pointer *p at 0x1030.", [blk("0x1000", "a", "5"), blk("0x1030", "p", "0x1000", "int*", "0x1000")], ""),
                        step(4, 4, "*p = *p + 10 follows the pointer arrow to 0x1000 and updates a from 5 to 15!", [blk("0x1000", "a", "15"), blk("0x1030", "p", "0x1000", "int*", "0x1000")], ""),
                        step(5, 10, "Back in main(), printf() prints a = 15.", [blk("0x1000", "a", "15")], "a = 15"),
                    ]
                },
                "english_explanation": """
<h2>Call by Value vs. Call by Reference in C</h2>
<p>How does a function communicate with variables belonging to <code>main()</code>? C supports two distinct parameter-passing mechanisms, and understanding the difference in RAM is one of the top viva questions in every Indian engineering college.</p>
<h3>Real-Life Analogy: Photocopy vs. Sharing Your Locker Key</h3>
<p><strong>Call by Value</strong> is like handing a friend a photocopy of your notes: if they scribble on their copy, your original notebook stays completely unchanged. <strong>Call by Reference</strong> (simulated in C using pointers) is like handing your friend the physical key (memory address <code>&amp;a</code>) to your locker—any change they make inside affects your original variable directly.</p>
<h3>Comparing Both in RAM &amp; Common Exam Mistakes</h3>
<ul>
  <li><strong>Call by Value (<code>addTenValue(a)</code>):</strong> Copies the value <code>5</code> into a separate stack variable <code>x</code> at <code>0x1020</code>. Modifying <code>x</code> to <code>15</code> changes only <code>0x1020</code>; once the function returns, <code>a</code> at <code>0x1000</code> is still <code>5</code>.</li>
  <li><strong>Call by Reference (<code>addTenRef(&amp;a)</code>):</strong> Passes the address <code>0x1000</code> into pointer <code>int *p</code> at <code>0x1030</code>. Dereferencing <code>*p = *p + 10;</code> follows the orange pointer arrow straight back to <code>0x1000</code> and updates <code>a</code> to <code>15</code>.</li>
</ul>
<h3>Common College Exam Mistakes</h3>
<ul>
  <li><strong>Trying to write a <code>swap(int a, int b)</code> using Call by Value:</strong> Only the local copies swap; <code>main()</code>'s variables remain unchanged! Always use pointers for multi-variable mutation.</li>
  <li><strong>Forgetting <code>&amp;</code> at the call site:</strong> Passing <code>a</code> instead of <code>&amp;a</code> to an <code>int *p</code> parameter causes type mismatch errors or crashes.</li>
  <li><strong>Confusing arrays with scalar variables:</strong> Remember that passing an array to a function automatically passes its base address (like Call by Reference), so edits inside the function modify the caller's array directly!</li>
  <li><strong>Protecting read-only pointer arguments with <code>const</code>:</strong> When passing a large struct or array by address strictly for reading, declare <code>const int *p</code> so the compiler prevents accidental edits.</li>
  <li><strong>Viva comparison rule:</strong> Remember Call by Value protects caller data (safer for single outputs), whereas Call by Reference enables returning multiple modified values efficiently.</li>
</ul>
<p>For semester exams, always draw a clear side-by-side comparison table contrasting memory usage, pointer syntax, and mutability of actual arguments. Seeing the orange pointer arrow connect <code>p</code> at <code>0x1030</code> back to <code>a</code> at <code>0x1000</code> makes this distinction unforgettable.</p>
""".strip(),
                "bengali_explanation": """
<p>একটি ফাংশনে ডেটা পাঠানোর দুটি উপায় আছে: <strong>Call by Value</strong> এবং <strong>Call by Reference</strong>। Call by Value-তে ভ্যারিয়েবলের মানের শুধু একটি কপি (Copy) পাঠানো হয়—তাই নতুন ফাংশনে মান বদলালেও <code>main()</code>-এর মূল ভ্যারিয়েবল বদলায় না (যেমন ফটোকপিতে দাগ কাটলে আসল খাতা নষ্ট হয় না)। অন্যদিকে, Call by Reference-এ ভ্যারিয়েবলের আসল RAM ঠিকানা (<code>&amp;a</code>) পাঠানো হয় এবং ফাংশন তা পয়েন্টার (<code>*p</code>) দিয়ে গ্রহণ করে। ফলে <code>*p</code> পরিবর্তন করলে সরাসরি <code>0x1000</code> ঠিকানায় থাকা <code>main()</code>-এর আসল মানই বদলে যায় এবং প্রিন্ট করলে <code>15</code> দেখায়। তাই একাধিক ভ্যারিয়েবলের মান পরিবর্তন করতে বা বড় ডেটা বাঁচাতে হলে Call by Reference-ই সেরা উপায়।</p>
""".strip(),
                "viva_questions": [
                    {"question": "Does C natively have reference variables like C++ (&x), or how does C implement Call by Reference?", "answer": "C does not have C++-style reference aliases; C simulates Call by Reference by passing memory addresses (&x) into pointer parameters (*p)."},
                    {"question": "Why can't Call by Value swap two numbers from main()?", "answer": "Because Call by Value only swaps local copies inside the swap function's stack frame, leaving the caller's original RAM variables untouched."},
                    {"question": "When is Call by Reference preferred even if you don't want to mutate data?", "answer": "When passing large structures, because passing an 8-byte pointer address avoids copying hundreds of bytes onto the stack."},
                ],
            },
            {
                "title": "Recursion Call Stack (Factorial)",
                "slug": "recursion-call-stack-factorial",
                "content_type": "Lab Program",
                "order": 3,
                "meta_description": "Visualize C recursion call stack frames! Watch fact(3) -> fact(2) -> fact(1) push and unwind in RAM to compute 6.",
                "c_code_snippet": (
                    "#include <stdio.h>\n"
                    "\n"
                    "int fact(int n) {\n"
                    "    if (n <= 1) return 1;\n"
                    "    return n * fact(n - 1);\n"
                    "}\n"
                    "\n"
                    "int main() {\n"
                    "    int ans = fact(3);\n"
                    "    printf(\"3! = %d\\n\", ans);\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 9, "main() calls fact(3); waiting for return value into ans (0x1000).", [blk("0x1000", "main::ans", "?")], ""),
                        step(2, 5, "Frame 1: fact(n=3) checks 3<=1 (FALSE), pauses to call fact(2).", [blk("0x1000", "main::ans", "?"), blk("0x1020", "fact1::n", "3")], "", "n <= 1 -> 3 <= 1 (FALSE)"),
                        step(3, 5, "Frame 2: fact(n=2) checks 2<=1 (FALSE), pauses to call fact(1).", [blk("0x1000", "main::ans", "?"), blk("0x1020", "fact1::n", "3"), blk("0x1040", "fact2::n", "2")], "", "n <= 1 -> 2 <= 1 (FALSE)"),
                        step(4, 4, "Base Case! Frame 3: fact(n=1) hits 1<=1 (TRUE) and returns 1.", [blk("0x1000", "main::ans", "?"), blk("0x1020", "fact1::n", "3"), blk("0x1040", "fact2::n", "2"), blk("0x1060", "fact3::n", "1")], "", "n <= 1 -> 1 <= 1 (TRUE)"),
                        step(5, 5, "Unwinding Frame 2: returns 2 * 1 = 2; Frame 3 popped.", [blk("0x1000", "main::ans", "?"), blk("0x1020", "fact1::n", "3"), blk("0x1040", "fact2::n", "2")], ""),
                        step(6, 5, "Unwinding Frame 1: returns 3 * 2 = 6; Frame 2 popped.", [blk("0x1000", "main::ans", "?"), blk("0x1020", "fact1::n", "3")], ""),
                        step(7, 9, "Back in main(): ans at 0x1000 receives 6.", [blk("0x1000", "main::ans", "6")], ""),
                        step(8, 10, "printf() outputs 3! = 6.", [blk("0x1000", "main::ans", "6")], "3! = 6"),
                    ]
                },
                "english_explanation": """
<h2>Visualizing the Recursion Call Stack with Factorial</h2>
<p><strong>Recursion</strong> occurs when a function calls itself to solve a smaller version of the same problem. Many students wonder how the CPU keeps track of separate values of <code>n</code> (like <code>3</code>, <code>2</code>, and <code>1</code>) simultaneously without overwriting them. The secret is the <strong>Call Stack</strong> in RAM: each recursive call pushes a fresh, isolated stack frame with its own local <code>n</code>.</p>
<h3>Real-Life Analogy: Russian Nesting Dolls</h3>
<p>Opening each doll reveals a smaller doll inside until you reach the tiniest solid doll (the <strong>Base Case</strong>). Only then can you close them back up one by one in reverse order (<strong>Unwinding</strong>).</p>
<h3>Two Mandatory Rules for Every Recursive Function</h3>
<ul>
  <li><strong>1. Base Case (<code>if (n &lt;= 1) return 1;</code>):</strong> Stops recursion from continuing forever.</li>
  <li><strong>2. Recursive Step (<code>return n * fact(n - 1);</code>):</strong> Moves input strictly closer to the base case on every call.</li>
</ul>
<p>Watch the RAM Memory X-Ray View step by step: <code>fact(3)</code> allocates <code>0x1020</code>, pauses, and pushes <code>fact(2)</code> at <code>0x1040</code>, which pushes <code>fact(1)</code> at <code>0x1060</code>. Once <code>fact(1)</code> returns <code>1</code>, the frames unwind (LIFO: Last-In, First-Out) computing <code>2 * 1 = 2</code> and <code>3 * 2 = 6</code>.</p>
<h3>Common College Exam Mistakes &amp; Viva Strategy</h3>
<ul>
  <li><strong>Missing or unreachable base case:</strong> Omitting <code>if (n &lt;= 1)</code> causes infinite recursion until the Call Stack runs out of RAM and crashes with a <strong>Stack Overflow</strong>!</li>
  <li><strong>Integer overflow on large factorials:</strong> <code>13!</code> already overflows a 32-bit signed <code>int</code>; use <code>unsigned long long</code> for larger inputs.</li>
  <li><strong>Handling <code>0!</code> properly:</strong> Using <code>if (n &lt;= 1) return 1;</code> neatly handles both <code>fact(0) = 1</code> and <code>fact(1) = 1</code> without risking infinite calls on <code>0</code>.</li>
  <li><strong>Drawing the Call Stack in exams:</strong> Examiners award full marks when you sketch the growing stack frames (<code>fact(3) &rarr; fact(2) &rarr; fact(1)</code>) and show the return values bubbling back upward.</li>
  <li><strong>Iteration vs. Recursion:</strong> While recursion makes tree and divide-and-conquer code elegant, an iterative loop computes factorial in <code>O(1)</code> stack memory rather than <code>O(N)</code> frames.</li>
</ul>
<p>Stepping through our visualizer shows how each call keeps its own <code>n</code> isolated on the stack until the base case triggers the clean LIFO return chain.</p>
""".strip(),
                "bengali_explanation": """
<p>যখন একটি ফাংশন নিজেই নিজেকে কল করে, তখন তাকে <strong>Recursion</strong> বলে। ফ্যাক্টোরিয়াল (Factorial) বের করার সময় প্রশ্ন আসে—প্রতিটি ধাপে <code>n</code>-এর মান (৩, ২, ১) কীভাবে আলাদা থাকে? এর উত্তর হলো RAM-এর <strong>Call Stack</strong>। প্রতিবার <code>fact()</code> কল হলে স্ট্যাকের ওপর নতুন একটি ফ্রেম তৈরি হয় এবং নিজের জন্য আলাদা <code>n</code> রাখে। যখন <code>n &lt;= 1</code> শর্ত অর্থাৎ Base Case-এ পৌঁছায়, তখন ফাংশনগুলো একের পর এক পেছন দিক থেকে (LIFO নিয়মে) মান ফেরত দিয়ে <code>3 * 2 * 1 = 6</code> হিসাব করে। মনে রাখবে, Base Case না দিলে প্রোগ্রাম অসীম বার চলতে থাকবে এবং Stack Overflow হয়ে ক্র্যাশ করবে—তাই Base Case লেখা সর্বদা বাধ্যতামূলক।</p>
""".strip(),
                "viva_questions": [
                    {"question": "What happens if a recursive function does not have a base case?", "answer": "It keeps calling itself infinitely, pushing stack frames until RAM stack memory is exhausted, resulting in a Stack Overflow crash."},
                    {"question": "Which data structure does the CPU/OS use to manage recursive function calls?", "answer": "A Stack (LIFO — Last-In, First-Out), storing each call's parameters, local variables, and return address."},
                    {"question": "What is the time and space complexity of recursive factorial fact(n)?", "answer": "Time complexity is O(N) and auxiliary stack space complexity is O(N) due to N active stack frames."},
                ],
            },
            {
                "title": "Fibonacci Series Recursion",
                "slug": "fibonacci-series-recursion",
                "content_type": "Lab Program",
                "order": 4,
                "meta_description": "Trace recursive Fibonacci fib(n-1) + fib(n-2) in C, understand tree recursion overhead, and prepare for college viva exams.",
                "c_code_snippet": (
                    "#include <stdio.h>\n"
                    "\n"
                    "int fib(int n) {\n"
                    "    if (n <= 1) return n;\n"
                    "    return fib(n - 1) + fib(n - 2);\n"
                    "}\n"
                    "\n"
                    "int main() {\n"
                    "    int i;\n"
                    "    for (i = 0; i < 5; i++) {\n"
                    "        printf(\"%d \", fib(i));\n"
                    "    }\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 10, "main() starts loop i = 0 (0 < 5 TRUE) and calls fib(0).", [blk("0x1000", "i", "0")], "", "0 < 5 (TRUE)"),
                        step(2, 4, "fib(0) hits base case (0 <= 1) -> returns 0.", [blk("0x1000", "i", "0"), blk("0x1020", "fib::n", "0")], "0 "),
                        step(3, 11, "i = 1: fib(1) hits base case -> returns 1.", [blk("0x1000", "i", "1"), blk("0x1020", "fib::n", "1")], "0 1 "),
                        step(4, 5, "i = 2: fib(2) calls fib(1) + fib(0) = 1 + 0 = 1.", [blk("0x1000", "i", "2"), blk("0x1020", "fib::n", "2")], "0 1 1 "),
                        step(5, 5, "i = 3: fib(3) calls fib(2) + fib(1) = 1 + 1 = 2.", [blk("0x1000", "i", "3"), blk("0x1020", "fib::n", "3")], "0 1 1 2 "),
                        step(6, 5, "i = 4: fib(4) calls fib(3) + fib(2) = 2 + 1 = 3.", [blk("0x1000", "i", "4"), blk("0x1020", "fib::n", "4")], "0 1 1 2 3 "),
                        step(7, 10, "i++ becomes 5; 5 < 5 is FALSE -> series printed.", [blk("0x1000", "i", "5")], "0 1 1 2 3 ", "5 < 5 (FALSE)"),
                    ]
                },
                "english_explanation": """
<h2>Fibonacci Series Using Tree Recursion in C</h2>
<p>The <strong>Fibonacci sequence</strong> (<code>0, 1, 1, 2, 3, 5, 8, ...</code>) starts with <code>0</code> and <code>1</code>, and every subsequent term equals the sum of the previous two terms: <code>fib(n) = fib(n - 1) + fib(n - 2)</code>. Unlike factorial—which makes only one recursive call per frame—Fibonacci makes <strong>two recursive calls</strong>, creating a branching tree of calls.</p>
<h3>Real-Life Analogy: Family Ancestor Tree</h3>
<p>To find <code>fib(4)</code>, it asks both <code>fib(3)</code> and <code>fib(2)</code>; <code>fib(3)</code> in turn asks <code>fib(2)</code> and <code>fib(1)</code>. Notice that <code>fib(2)</code> gets recomputed twice! Because each call branches into two smaller calls, naive recursive Fibonacci has exponential time complexity <code>O(2^N)</code>, though its maximum stack depth at any instant is only <code>O(N)</code>.</p>
<h3>Base Case Breakdown &amp; Call Stack Behavior</h3>
<ul>
  <li><code>if (n &lt;= 1) return n;</code> handles both <code>fib(0) = 0</code> and <code>fib(1) = 1</code> cleanly in a single line.</li>
  <li>Inside <code>main()</code>, the <code>for</code> loop calls <code>fib(0)</code> through <code>fib(4)</code>, pushing and unwinding fresh stack frames for each term to print <code>0 1 1 2 3</code>.</li>
</ul>
<h3>Common College Exam &amp; Viva Traps</h3>
<ul>
  <li><strong>Only checking <code>n == 0</code>:</strong> Calling <code>fib(1)</code> without a base case for <code>1</code> calls <code>fib(0) + fib(-1)</code>, triggering infinite negative recursion! Always use <code>n &lt;= 1</code> (or separate <code>n == 0</code> and <code>n == 1</code>).</li>
  <li><strong>Iterative vs. Recursive trade-off:</strong> Examiners love asking which is faster—iterative looping runs in <code>O(N)</code> time and <code>O(1)</code> space, far faster than naive tree recursion for large <code>N</code>.</li>
  <li><strong>1-based vs. 0-based series convention:</strong> Clarify in exams whether the first term starts at <code>0</code> (standard CS) or <code>1</code>.</li>
  <li><strong>Recursion tree visualization:</strong> Sketching the binary call tree for <code>fib(4)</code> clearly shows why <code>fib(2)</code> is evaluated twice and explains why dynamic programming (memoization) speeds it up dramatically.</li>
  <li><strong>Avoiding global state:</strong> Keep recursive helper functions pure without relying on global variables so every stack frame remains independent.</li>
</ul>
<p>When writing the Fibonacci program in college lab assessments, make sure your loop starts at <code>0</code> and runs up to <code>n - 1</code> if asked for the first <code>n</code> terms. Understanding both the recursive call tree and the iterative loop alternative gives you a complete answer for any viva question.</p>
""".strip(),
                "bengali_explanation": """
<p>ফিবোনাচ্চি সিরিজ (Fibonacci Series) হলো এমন একটি ধারা (<code>0, 1, 1, 2, 3, 5...</code>), যেখানে প্রথম দুটি সংখ্যা <code>0</code> ও <code>1</code>-এর পর প্রতিটি সংখ্যা তার আগের দুটি সংখ্যার যোগফল হয়। রিকার্সন (Recursion) ব্যবহার করে <code>fib(n) = fib(n-1) + fib(n-2)</code> সূত্রে খুব ছোট কোডে এটি লেখা যায়। এখানে <code>if (n &lt;= 1) return n;</code> হলো Base Case, যা <code>0</code> এবং <code>1</code> উভয়ের জন্যই কাজ করে এবং নেগেটিভ সংখ্যায় যাওয়া আটকায়। তবে খেয়াল রাখবে, এতে একই ফাংশন বারবার কল হওয়ায় (যেমন <code>fib(2)</code> একাধিকবার হিসাব হয়) বড় সংখ্যার ক্ষেত্রে এটি সাধারণ <code>for</code> লুপের চেয়ে ধীরগতিতে চলে এবং বেশি স্ট্যাক মেমোরি খরচ করে থাকে।</p>
""".strip(),
                "viva_questions": [
                    {"question": "Why are two base cases (n == 0 and n == 1, or n <= 1) required in Fibonacci recursion?", "answer": "Because fib(n) calls fib(n-2); if n=1 had no base case, fib(1-2) would recurse into negative numbers infinitely."},
                    {"question": "Why is naive recursive Fibonacci slow for N = 45, and how can it be optimized?", "answer": "It recomputes overlapping subproblems in O(2^N) exponential time; it can be optimized to O(N) using Memoization (DP) or an iterative loop."},
                    {"question": "What is the maximum call stack depth during fib(N)?", "answer": "O(N), because the left branch fib(n-1) finishes and pops its frames before fib(n-2) expands."},
                ],
            },
        ],
    },
    {
        "title": "Pointers & Memory Addresses",
        "slug": "pointers-and-memory-addresses-module",
        "order": 6,
        "description": "Master C's superpower: address-of (&), dereferencing (*), pointer arithmetic offsets, array-pointer equivalence, and call-by-reference swaps.",
        "topics": [
            {
                "title": "Pointer Basics & Address-of (&)",
                "slug": "pointer-basics-address-of",
                "content_type": "Concept",
                "order": 1,
                "meta_description": "Visualize C pointers with live SVG arrows connecting ptr (0x1008) to x (0x1004) and see how *ptr = 50 mutates RAM indirectly.",
                "c_code_snippet": (
                    "#include <stdio.h>\n"
                    "\n"
                    "int main() {\n"
                    "    int x = 25;\n"
                    "    int *ptr = &x;\n"
                    "    *ptr = 50;\n"
                    "    printf(\"x=%d *ptr=%d\\n\", x, *ptr);\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 4, "int x = 25 allocates 4 bytes at RAM address 0x1004.", [blk("0x1004", "x", "25", "int")], ""),
                        step(2, 5, "Pointer ptr at 0x1008 stores &x (0x1004), drawing an active link to x.", [blk("0x1004", "x", "25", "int"), blk("0x1008", "ptr", "0x1004", "int*", "0x1004")], ""),
                        step(3, 6, "*ptr = 50 follows the arrow from 0x1008 to 0x1004 and writes 50 into x.", [blk("0x1004", "x", "50", "int"), blk("0x1008", "ptr", "0x1004", "int*", "0x1004")], ""),
                        step(4, 7, "Both x and *ptr read address 0x1004 and print 50.", [blk("0x1004", "x", "50", "int"), blk("0x1008", "ptr", "0x1004", "int*", "0x1004")], "x=50 *ptr=50"),
                    ]
                },
                "english_explanation": """
<h2>Pointer Basics: Address-of (<code>&amp;</code>) and Dereferencing (<code>*</code>)</h2>
<p>A <strong>pointer</strong> in C is simply a variable whose value is the <strong>RAM memory address</strong> of another variable. Once you see RAM as numbered boxes, pointers stop feeling mysterious: instead of holding a regular number like <code>25</code>, a pointer holds an address like <code>0x1004</code> that points directly to where <code>25</code> lives.</p>
<h3>Real-Life Analogy: House vs. GPS Pin on a Map</h3>
<p>Variable <code>x</code> is the actual house containing <code>25</code>. Pointer <code>ptr</code> is a sticky note with the GPS coordinates <code>0x1004</code> written on it. Writing <code>*ptr = 50;</code> means "follow the GPS pin to that house and change what is inside."</p>
<h3>Two Meanings of the Asterisk (<code>*</code>) &amp; RAM Walkthrough</h3>
<ul>
  <li><strong>In a declaration (<code>int *ptr = &amp;x;</code>):</strong> Marks <code>ptr</code> at <code>0x1008</code> as an integer pointer holding <code>&amp;x</code> (<code>0x1004</code>). Notice the orange SVG pointer arrow linking <code>ptr</code> directly to <code>x</code>.</li>
  <li><strong>In a statement (<code>*ptr = 50;</code>):</strong> The <strong>dereference operator</strong> follows the stored address and reads or modifies the target RAM box directly—overwriting <code>25</code> with <code>50</code> at <code>0x1004</code> without ever mentioning <code>x</code> on line 6!</li>
</ul>
<h3>Common College Exam Mistakes</h3>
<ul>
  <li><strong>Dereferencing an uninitialized (wild) pointer:</strong> Writing <code>int *p; *p = 10;</code> writes to a random garbage address and crashes! Always initialize pointers to a valid address or <code>NULL</code>.</li>
  <li><strong>Type mismatch:</strong> Assigning a <code>float</code>'s address to an <code>int *</code> pointer causes wrong byte interpretation when dereferenced.</li>
  <li><strong>Printing addresses with <code>%d</code>:</strong> Always use <code>%p</code> with <code>(void*)ptr</code> in <code>printf()</code> when displaying pointer addresses.</li>
  <li><strong>Pointer declaration trap:</strong> In <code>int *p, q;</code>, only <code>p</code> is a pointer—<code>q</code> is a plain <code>int</code>! Always attach the asterisk to each pointer variable: <code>int *p, *q;</code>.</li>
  <li><strong>Why pointers matter everywhere in C:</strong> Mastering <code>&amp;</code> and <code>*</code> unlocks dynamic heap allocation (<code>malloc</code>), linked lists, trees, and multi-value function updates.</li>
</ul>
<p>Spend a minute toggling Step 2 and Step 3 in the RAM Memory X-Ray View: watch how <code>ptr</code> stays fixed at <code>0x1008</code> holding <code>0x1004</code>, while <code>*ptr = 50;</code> modifies the value inside <code>0x1004</code> remotely. Once that picture clicks, every advanced C topic falls into place.</p>
""".strip(),
                "bengali_explanation": """
<p>সি প্রোগ্রামিংয়ের সবচেয়ে শক্তিশালী টপিক হলো <strong>Pointer</strong>। সহজ কথায়, পয়েন্টার হলো এমন একটি বিশেষ ভ্যারিয়েবল যা সাধারণ কোনো সংখ্যা না রেখে অন্য একটি ভ্যারিয়েবলের <strong>RAM মেমোরি ঠিকানা (Address)</strong> জমা রাখে। যেমন <code>int x = 25;</code> যদি <code>0x1004</code> ঠিকানায় থাকে, তবে <code>int *ptr = &amp;x;</code> লিখলে <code>ptr</code>-এর ভেতরে <code>0x1004</code> ঠিকানাটি জমা হয়। এখানে <code>&amp;</code> (Address-of) অপারেটর ঠিকানা বের করে, আর <code>*</code> (Dereference) অপারেটর সেই ঠিকানায় গিয়ে আসল মানটি পড়ে বা পরিবর্তন করে। তাই <code>*ptr = 50;</code> চালালে সরাসরি <code>x</code>-এর মানই ৫০ হয়ে যায়। তবে পয়েন্টার ইনিশিয়ালাইজ না করে (Wild Pointer) ব্যবহার করলে প্রোগ্রাম ক্র্যাশ করতে পারে, তাই শুরুতে <code>NULL</code> রাখা সর্বদা নিরাপদ।</p>
""".strip(),
                "viva_questions": [
                    {"question": "What are the roles of & and * operators with C pointers?", "answer": "& returns the memory address of a variable, while * dereferences a pointer to access or modify the value at that stored address."},
                    {"question": "What is a wild pointer vs a NULL pointer?", "answer": "A wild pointer is an uninitialized pointer holding a random garbage address; a NULL pointer explicitly holds 0x0 (points to nothing) to prevent accidental memory corruption."},
                    {"question": "Why does sizeof(ptr) equal 8 bytes on a 64-bit OS even for char *ptr?", "answer": "Because a pointer stores a memory address, and all virtual memory addresses on a 64-bit CPU are 64 bits (8 bytes) wide regardless of target type."},
                ],
            },
            {
                "title": "Pointer Arithmetic",
                "slug": "pointer-arithmetic-in-c",
                "content_type": "Concept",
                "order": 2,
                "meta_description": "See why ptr + 1 advances by 4 bytes (not 1 byte) for int* in C! Visualize pointer arithmetic stepping across RAM addresses.",
                "c_code_snippet": (
                    "#include <stdio.h>\n"
                    "\n"
                    "int main() {\n"
                    "    int nums[3] = {10, 20, 30};\n"
                    "    int *p = nums;\n"
                    "    p++;\n"
                    "    printf(\"*p = %d\\n\", *p);\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 4, "Array nums[3] sits at 0x1000, 0x1004, and 0x1008.", [blk("0x1000", "nums[0]", "10"), blk("0x1004", "nums[1]", "20"), blk("0x1008", "nums[2]", "30")], ""),
                        step(2, 5, "int *p = nums points p (0x1010) to nums[0] at 0x1000.", [blk("0x1000", "nums[0]", "10"), blk("0x1004", "nums[1]", "20"), blk("0x1008", "nums[2]", "30"), blk("0x1010", "p", "0x1000", "int*", "0x1000")], ""),
                        step(3, 6, "p++ advances address by sizeof(int) = 4 bytes: 0x1000 -> 0x1004!", [blk("0x1000", "nums[0]", "10"), blk("0x1004", "nums[1]", "20"), blk("0x1008", "nums[2]", "30"), blk("0x1010", "p", "0x1004", "int*", "0x1004")], ""),
                        step(4, 7, "*p dereferences 0x1004 and prints *p = 20.", [blk("0x1000", "nums[0]", "10"), blk("0x1004", "nums[1]", "20"), blk("0x1008", "nums[2]", "30"), blk("0x1010", "p", "0x1004", "int*", "0x1004")], "*p = 20"),
                    ]
                },
                "english_explanation": """
<h2>Pointer Arithmetic: Why <code>p + 1</code> Jumps by <code>sizeof(type)</code></h2>
<p>If an <code>int *p</code> holds address <code>0x1000</code> and you run <code>p++;</code>, what is the new address? Beginners often guess <code>0x1001</code>, yet the real answer is <strong><code>0x1004</code></strong>! C scales pointer arithmetic automatically by the byte size of the pointed-to data type so the pointer always lands cleanly on the start of the next element.</p>
<h3>Real-Life Analogy: Stepping Seat-by-Seat in a Train Coach</h3>
<p>If each train seat spans 4 feet, saying "move forward 1 seat" moves you 4 feet ahead—not 1 foot into the middle of the same seat. Likewise, incrementing an <code>int*</code> jumps 4 bytes, whereas incrementing a <code>char*</code> jumps 1 byte and a <code>double*</code> jumps 8 bytes.</p>
<h3>Allowed vs. Forbidden Pointer Operations &amp; RAM Walkthrough</h3>
<p>Watch our RAM Memory X-Ray View when line 6 runs: initially <code>p</code> at <code>0x1010</code> points to <code>nums[0]</code> (<code>0x1000</code>, value <code>10</code>). Executing <code>p++;</code> adds <code>1 &times; sizeof(int) = 4</code> bytes, snapping the arrow cleanly onto <code>nums[1]</code> (<code>0x1004</code>, value <code>20</code>).</p>
<ul>
  <li><strong>Allowed:</strong> <code>p + n</code>, <code>p - n</code>, <code>p++</code>, <code>p--</code>, and subtracting two pointers of the same array (<code>p2 - p1</code> gives element count between them).</li>
  <li><strong>Forbidden:</strong> Adding two pointers (<code>p1 + p2</code>), multiplying, or dividing pointers makes no sense and causes a compiler error.</li>
</ul>
<h3>Common College Exam Mistakes</h3>
<ul>
  <li><strong>Arithmetic on <code>void *</code>:</strong> Standard C does not permit arithmetic on generic <code>void*</code> pointers because the compiler does not know the element byte size; cast to a typed pointer first.</li>
  <li><strong>Confusing <code>*p++</code> with <code>(*p)++</code>:</strong> <code>*p++</code> reads <code>*p</code> and then advances the pointer address, whereas <code>(*p)++</code> increments the integer value stored at the target address!</li>
  <li><strong>Comparing pointers safely:</strong> Relational operators like <code>p1 &lt; p2</code> are meaningful only when both pointers point into elements of the exact same array (or one past its end).</li>
  <li><strong>Viva quick check:</strong> Remember the byte jump formula: <code>new_addr = old_addr + (n * sizeof(target_type))</code>.</li>
</ul>
<p>In college MCQ tests, pointer arithmetic questions almost always specify a starting hex address like <code>0x1000</code> and ask what <code>ptr + 3</code> equals for a <code>float*</code> or <code>double*</code>. Simply multiply <code>3</code> by the type's byte size and convert to hex for an instant, foolproof answer.</p>
""".strip(),
                "bengali_explanation": """
<p>পয়েন্টারের মান ১ বাড়ালে (<code>p++</code>) ঠিকানা কতটা বাড়ে? অনেকেই ভাবে <code>0x1000</code> থেকে <code>0x1001</code> হবে, কিন্তু আসল উত্তর হলো <strong><code>0x1004</code></strong>! কারণ <strong>Pointer Arithmetic</strong> সবসময় ডেটা টাইপের সাইজ (<code>sizeof(type)</code>) অনুযায়ী হিসাব করে। অর্থাৎ একটি <code>int*</code> পয়েন্টারকে ১ বাড়ালে সে ৪ বাইট লাফ দিয়ে পরবর্তী ইন্টিজার ঘরের শুরুতে (<code>nums[1]</code>) চলে যায়, আর <code>char*</code> হলে ১ বাইট এবং <code>double*</code> হলে ৮ বাইট এগোয়। মনে রাখবে, দুটি পয়েন্টারের মধ্যে যোগ, গুণ বা ভাগ করা যায় না; শুধু দুটি পয়েন্টারের বিয়োগ (<code>p2 - p1</code>) বা পূর্ণ সংখ্যা যোগ-বিয়োগ করা যায়। আর <code>(*p)++</code> মানে মান বাড়ানো, কিন্তু <code>*p++</code> মানে পরের ঠিকানায় যাওয়া। পরীক্ষার এমসিকিউ-তে এই নিয়মটি খুব আসে।</p>
""".strip(),
                "viva_questions": [
                    {"question": "If a double pointer ptr holds 0x2000, what address does ptr + 2 hold?", "answer": "0x2010 (in decimal, 0x2000 + 2 * 8 = +16 bytes, which is +0x10 in hex)."},
                    {"question": "Which arithmetic operations are illegal on pointers in C?", "answer": "Adding two pointers (p1 + p2), multiplying pointers, or dividing pointers are all illegal."},
                    {"question": "What does subtracting two pointers (p2 - p1) within the same array return?", "answer": "It returns the number of elements (not raw bytes) between the two pointers."},
                ],
            },
            {
                "title": "Pointers with Arrays",
                "slug": "pointers-with-arrays",
                "content_type": "Concept",
                "order": 3,
                "meta_description": "Understand array-pointer decay in C, why arr[i] equals *(arr + i), and traverse an array using a pointer in RAM X-Ray View.",
                "c_code_snippet": (
                    "#include <stdio.h>\n"
                    "\n"
                    "int main() {\n"
                    "    int a[3] = {5, 15, 25};\n"
                    "    int *p = a;\n"
                    "    int val = *(p + 2);\n"
                    "    printf(\"*(p+2) = %d\\n\", val);\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 4, "Array a[3] occupies 0x1000, 0x1004, and 0x1008.", [blk("0x1000", "a[0]", "5"), blk("0x1004", "a[1]", "15"), blk("0x1008", "a[2]", "25")], ""),
                        step(2, 5, "Array name 'a' decays to &a[0] (0x1000) and is stored in pointer p at 0x1010.", [blk("0x1000", "a[0]", "5"), blk("0x1004", "a[1]", "15"), blk("0x1008", "a[2]", "25"), blk("0x1010", "p", "0x1000", "int*", "0x1000")], ""),
                        step(3, 6, "*(p + 2) computes 0x1000 + 2*4 = 0x1008 and reads 25 into val (0x1018).", [blk("0x1000", "a[0]", "5"), blk("0x1004", "a[1]", "15"), blk("0x1008", "a[2]", "25"), blk("0x1010", "p", "0x1000", "int*", "0x1000"), blk("0x1018", "val", "25")], ""),
                        step(4, 7, "printf() prints *(p+2) = 25.", [blk("0x1000", "a[0]", "5"), blk("0x1004", "a[1]", "15"), blk("0x1008", "a[2]", "25"), blk("0x1010", "p", "0x1000", "int*", "0x1000"), blk("0x1018", "val", "25")], "*(p+2) = 25"),
                    ]
                },
                "english_explanation": """
<h2>Array-Pointer Equivalence: Why <code>a[i]</code> Is Really <code>*(a + i)</code></h2>
<p>In C, arrays and pointers are deeply connected. Whenever you use an array's name <code>a</code> in an expression (except with <code>sizeof</code> or <code>&amp;</code>), it automatically converts—or <strong>decays</strong>—into a pointer to its very first element, <code>&amp;a[0]</code>. In fact, the compiler literally translates array subscripting <code>a[i]</code> into pointer arithmetic <code>*(a + i)</code>!</p>
<h3>Real-Life Analogy: Street Start Sign vs. Moving Tour Guide</h3>
<p>The array name <code>a</code> is like a fixed milestone bolted to the start of the street (<code>0x1000</code>)—you cannot move the milestone itself (<code>a++</code> is illegal!). A pointer variable <code>int *p = a;</code> is a movable tour guide starting at the same milestone who can walk forward using <code>p++</code> or peek ahead with <code>*(p + 2)</code>.</p>
<h3>Crucial Differences &amp; RAM Walkthrough</h3>
<p>In the RAM Memory X-Ray View, <code>a[0..2]</code> sit at <code>0x1000</code>, <code>0x1004</code>, and <code>0x1008</code>, while <code>p</code> at <code>0x1010</code> stores <code>0x1000</code>. When <code>*(p + 2)</code> runs, C scales the offset <code>2</code> by <code>4</code> bytes (<code>0x1000 + 8 = 0x1008</code>) and fetches <code>25</code> directly into <code>val</code>.</p>
<ul>
  <li><strong>Modifiability:</strong> <code>p</code> is a mutable variable (<code>p++</code> works), whereas <code>a</code> is a constant base address (<code>a++</code> fails to compile!).</li>
  <li><strong><code>sizeof</code> behavior:</strong> <code>sizeof(a)</code> returns total array bytes (<code>12</code>), while <code>sizeof(p)</code> returns only the pointer size (<code>8</code> bytes on 64-bit).</li>
</ul>
<h3>Common College Exam Mistakes</h3>
<ul>
  <li><strong>Writing <code>a++</code> on an array:</strong> Triggers "lvalue required as increment operand." Always copy into a pointer <code>int *p = a;</code> before incrementing.</li>
  <li><strong>Forgetting parentheses in <code>*(p + 2)</code>:</strong> Writing <code>*p + 2</code> dereferences <code>p</code> first (<code>5</code>) and then adds <code>2</code> (getting <code>7</code> instead of <code>25</code>)!</li>
  <li><strong>Pointer indexing works both ways:</strong> Once <code>p = a;</code>, you can even write <code>p[2]</code> just like <code>a[2]</code> because both compile identically to <code>*(p + 2)</code>.</li>
  <li><strong>Function parameter equivalence:</strong> Inside a function header, <code>void print(int a[])</code> and <code>void print(int *a)</code> mean the exact same thing to the C compiler.</li>
</ul>
<p>Knowing that <code>a[i]</code> is syntactic sugar for <code>*(a + i)</code> explains why array indexing starts at <code>0</code> and why passing arrays to functions is fast (only an 8-byte address is copied, never the entire array!).</p>
""".strip(),
                "bengali_explanation": """
<p>সি প্রোগ্রামিংয়ে অ্যারে (Array) এবং পয়েন্টার (Pointer) খুব ঘনিষ্ঠভাবে যুক্ত। অ্যারের নামটি (যেমন <code>a</code>) নিজেই তার প্রথম উপাদানের ঠিকানা (<code>&amp;a[0]</code>) নির্দেশ করে। আসলে সি কম্পাইলার <code>a[2]</code>-কে ভেতরে ভেতরে <code>*(a + 2)</code> হিসেবেই হিসাব করে—যা <code>0x1000</code> থেকে ২ ঘর সামনে <code>0x1008</code> ঠিকানায় গিয়ে <code>25</code> মানটি বের করে আনে। তবে দুটির মধ্যে একটি বড় পার্থক্য আছে: পয়েন্টার <code>p</code>-এর ঠিকানা পরিবর্তন করা যায় (<code>p++</code> বৈধ), কিন্তু অ্যারের নাম <code>a</code> একটি স্থির ঠিকানা হওয়ায় <code>a++</code> লেখা যায় না। এছাড়া <code>sizeof(a)</code> পুরো অ্যারের সাইজ (১২ বাইট) দেয়, আর <code>sizeof(p)</code> শুধু পয়েন্টারের সাইজ (সাধারণত ৮ বাইট) দেয়—এই পার্থক্যটি পরীক্ষায় আসে।</p>
""".strip(),
                "viva_questions": [
                    {"question": "Why is a++ illegal for an array int a[3], whereas p++ is legal for int *p = a?", "answer": "An array name is a non-modifiable base address (not an lvalue), whereas a pointer p is a normal mutable variable holding an address."},
                    {"question": "Prove why a[i] and i[a] both work in C!", "answer": "Because C defines a[i] as *(a + i), and by commutativity of addition *(a + i) equals *(i + a), which is i[a]."},
                    {"question": "When does an array name NOT decay into a pointer?", "answer": "When used as the operand of sizeof(a) or the address-of operator &a."},
                ],
            },
            {
                "title": "Swapping Two Numbers Using Pointers",
                "slug": "swapping-two-numbers-using-pointers",
                "content_type": "Lab Program",
                "order": 4,
                "meta_description": "Visualize Call-by-Reference swap(&a, &b) in C using pointers and watch RAM addresses 0x1000 and 0x1004 exchange values live.",
                "c_code_snippet": (
                    "#include <stdio.h>\n"
                    "\n"
                    "void swap(int *p1, int *p2) {\n"
                    "    int temp = *p1;\n"
                    "    *p1 = *p2;\n"
                    "    *p2 = temp;\n"
                    "}\n"
                    "\n"
                    "int main() {\n"
                    "    int a = 10, b = 20;\n"
                    "    swap(&a, &b);\n"
                    "    printf(\"a=%d b=%d\\n\", a, b);\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 10, "main() creates a = 10 at 0x1000 and b = 20 at 0x1004.", [blk("0x1000", "a", "10"), blk("0x1004", "b", "20")], ""),
                        step(2, 11, "swap(&a, &b) passes addresses into pointers p1 (0x1000) and p2 (0x1004).", [blk("0x1000", "a", "10"), blk("0x1004", "b", "20"), blk("0x1020", "p1", "0x1000", "int*", "0x1000"), blk("0x1028", "p2", "0x1004", "int*", "0x1004")], ""),
                        step(3, 4, "int temp = *p1 saves 10 safely at 0x1030.", [blk("0x1000", "a", "10"), blk("0x1004", "b", "20"), blk("0x1020", "p1", "0x1000", "int*", "0x1000"), blk("0x1028", "p2", "0x1004", "int*", "0x1004"), blk("0x1030", "temp", "10")], ""),
                        step(4, 5, "*p1 = *p2 copies 20 from 0x1004 directly into 0x1000 (a becomes 20).", [blk("0x1000", "a", "20"), blk("0x1004", "b", "20"), blk("0x1020", "p1", "0x1000", "int*", "0x1000"), blk("0x1028", "p2", "0x1004", "int*", "0x1004"), blk("0x1030", "temp", "10")], ""),
                        step(5, 6, "*p2 = temp writes saved 10 directly into 0x1004 (b becomes 10).", [blk("0x1000", "a", "20"), blk("0x1004", "b", "10"), blk("0x1020", "p1", "0x1000", "int*", "0x1000"), blk("0x1028", "p2", "0x1004", "int*", "0x1004"), blk("0x1030", "temp", "10")], ""),
                        step(6, 12, "Back in main(), printf() outputs swapped values: a=20 b=10.", [blk("0x1000", "a", "20"), blk("0x1004", "b", "10")], "a=20 b=10"),
                    ]
                },
                "english_explanation": """
<h2>Swapping Two Numbers Using Pointers (Call by Reference Lab)</h2>
<p>Swapping two variables using a helper function <code>swap()</code> is the single most common pointer lab program in Indian university practical exams. Because a C function can only <code>return</code> one value directly, modifying <em>two</em> variables in <code>main()</code> requires passing their RAM addresses so <code>swap()</code> can edit both memory boxes remotely.</p>
<h3>Real-Life Analogy: Trading Water Between Two Glasses</h3>
<p>To swap water (<code>10</code>) in Glass A and juice (<code>20</code>) in Glass B without spilling, you need a third empty glass (<code>temp</code>): pour A into <code>temp</code>, pour B into A, then pour <code>temp</code> into B.</p>
<h3>Three-Step Pointer Swap &amp; RAM Walkthrough</h3>
<ul>
  <li><code>int temp = *p1;</code> follows <code>p1</code> (<code>0x1000</code>) to read <code>a</code> (<code>10</code>) and backs it up in <code>temp</code> (<code>0x1030</code>).</li>
  <li><code>*p1 = *p2;</code> writes <code>b</code>'s value (<code>20</code>) into <code>a</code>'s RAM address (<code>0x1000</code>), so momentarily both <code>a</code> and <code>b</code> hold <code>20</code>.</li>
  <li><code>*p2 = temp;</code> writes the backed-up <code>10</code> into <code>b</code>'s RAM address (<code>0x1004</code>), completing the swap cleanly before <code>swap()</code> returns.</li>
</ul>
<h3>Common College Exam Mistakes</h3>
<ul>
  <li><strong>Swapping the pointers instead of values:</strong> Writing <code>int *t = p1; p1 = p2; p2 = t;</code> only swaps the local pointer arrows inside <code>swap()</code> and leaves <code>a</code> and <code>b</code> unchanged in <code>main()</code>! Always dereference with <code>*p1</code> and <code>*p2</code>.</li>
  <li><strong>Passing values instead of addresses:</strong> Calling <code>swap(a, b)</code> instead of <code>swap(&amp;a, &amp;b)</code> fails to compile when parameters are declared as <code>int *p1, int *p2</code>.</li>
  <li><strong>Pointer vs. dereference clarity in viva:</strong> Be ready to explain that <code>p1</code> holds an address (<code>0x1000</code>), whereas <code>*p1</code> accesses the integer (<code>10</code>) inside that address.</li>
  <li><strong>Why <code>temp</code> is safest:</strong> Unlike bitwise XOR or <code>+ / -</code> swap tricks, using a <code>temp</code> integer avoids arithmetic overflow and never fails when both pointers point to the same variable!</li>
</ul>
<p>In the RAM Memory X-Ray View, pay close attention to Steps 3 through 5: you will literally watch the orange arrows from <code>p1</code> and <code>p2</code> reach into <code>0x1000</code> and <code>0x1004</code> inside <code>main()</code>'s frame and trade <code>10</code> and <code>20</code> in place.</p>
""".strip(),
                "bengali_explanation": """
<p>একটি ফাংশন দিয়ে <code>main()</code>-এর দুটি ভ্যারিয়েবলের মান অদল-বদল (Swap) করতে গেলে সাধারণ Call by Value কাজ করে না, কারণ ফাংশন শুধু একটি মান রিটার্ন করতে পারে। তাই আমরা <code>swap(&amp;a, &amp;b)</code> দিয়ে দুটি ভ্যারিয়েবলের RAM ঠিকানা পাঠিয়ে দিই এবং <code>int *p1, int *p2</code> পয়েন্টার দিয়ে তা গ্রহণ করি। এরপর একটি অস্থায়ী ভ্যারিয়েবল <code>temp</code> নিয়ে <code>temp = *p1; *p1 = *p2; *p2 = temp;</code> চালালে সরাসরি <code>0x1000</code> এবং <code>0x1004</code> ঠিকানার মান বদলে যায়—অর্থাৎ <code>a=20</code> ও <code>b=10</code> হয়ে যায়। খেয়াল রাখবে, <code>*p1</code>-এর বদলে শুধু <code>p1 = p2</code> লিখলে মূল মান বদলাবে না এবং কল করার সময় <code>&amp;</code> চিহ্ন দেওয়া একদম বাধ্যতামূলক।</p>
""".strip(),
                "viva_questions": [
                    {"question": "Why does writing p1 = p2 inside swap() fail to swap a and b in main()?", "answer": "Changing p1 and p2 only re-points the local pointer variables inside swap()'s stack frame without touching the target values at *p1 and *p2."},
                    {"question": "Can we swap two numbers without a temp variable using arithmetic or XOR?", "answer": "Yes, using *p1 = *p1 ^ *p2; *p2 = *p1 ^ *p2; *p1 = *p1 ^ *p2; (though temp is safer and faster on modern CPUs, and avoids aliasing bugs if p1 == p2)."},
                    {"question": "What happens if someone calls swap(&x, &x) with the same variable twice?", "answer": "With a temp variable it works safely; with XOR or +/- swap without temp, x gets zeroed out to 0!"},
                ],
            },
        ],
    },
]
