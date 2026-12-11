from .c_quizzes_and_errors import mcq
from .helpers import blk, step

CPP_MODULES_1_2 = [
    {
        "title": "C++ Basics, Streams & Namespaces",
        "slug": "cpp-basics-streams-and-namespaces",
        "order": 1,
        "university_tags": "MAKAUT 1st/2nd Sem, B.Sc CS, Diploma",
        "description": "Transition smoothly from C to C++: master iostream, std namespaces, reference aliases (&), and function overloading.",
        "topics": [
            {
                "title": "History of C++ & C vs C++",
                "slug": "cpp-history-and-c-vs-cpp",
                "content_type": "Concept",
                "order": 1,
                "meta_description": "Learn how Bjarne Stroustrup created C++ from C, compare procedural vs OOP paradigms, and trace your first C++ program in RAM.",
                "code_snippet": (
                    "#include <iostream>\n"
                    "\n"
                    "int main() {\n"
                    "    int year = 1979;\n"
                    "    bool oop = true;\n"
                    "    std::cout << \"C++:\" << year << \" OOP:\" << oop << std::endl;\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 4, "int year = 1979 reserves 4 bytes on the Stack at 0x1000.", [blk("0x1000", "year", "1979", "int")], ""),
                        step(2, 5, "bool oop = true reserves 1 byte at 0x1004 storing 1 (true).", [blk("0x1000", "year", "1979", "int"), blk("0x1004", "oop", "true", "bool")], ""),
                        step(3, 6, "std::cout chains << insertions and prints C++:1979 OOP:1.", [blk("0x1000", "year", "1979", "int"), blk("0x1004", "oop", "true", "bool")], "C++:1979 OOP:1"),
                        step(4, 7, "main() returns 0 to the OS.", [blk("0x1000", "year", "1979", "int"), blk("0x1004", "oop", "true", "bool")], "C++:1979 OOP:1"),
                    ]
                },
                "english_explanation": """
<h2>From "C with Classes" to Modern C++</h2>
<p>Created in <strong>1979 by Bjarne Stroustrup</strong> at Bell Labs, <strong>C++</strong> began as "C with Classes" before being renamed C++ in 1983 (referencing C's increment operator <code>++</code>). Stroustrup wanted to combine C's blazingly fast, zero-overhead hardware access with Object-Oriented Programming (OOP) tools like classes, encapsulation, inheritance, and polymorphism so teams could build massive software systems cleanly.</p>
<h3>Real-Life Analogy: Upgrading a Manual Workshop to Modular Blueprints</h3>
<p>Procedural C gives you precision hand tools—fast for small programs, yet repetitive when managing thousands of entities. C++ keeps every single tool from C while adding reusable blueprint factories (<code>class</code>) and automatic smart containers (<code>std::vector</code>, <code>std::string</code>) that prevent common manual memory bugs.</p>
<h3>Key Differences Between C and C++</h3>
<ul>
  <li><strong>Paradigm:</strong> C is strictly procedural (top-down functions); C++ is multi-paradigm (procedural + OOP + generic templates).</li>
  <li><strong>Built-in <code>bool</code> type:</strong> C++ provides native <code>bool</code> (<code>true</code>/<code>false</code>) storing 1 byte in RAM, whereas classic C used integers <code>1</code>/<code>0</code>.</li>
  <li><strong>Type-safe I/O:</strong> C++ replaces format specifiers like <code>%d</code> in <code>printf()</code> with <code>std::cout &lt;&lt;</code>, which deduces types automatically at compile time.</li>
  <li><strong>Data Security:</strong> C structs expose every field publicly; C++ classes protect internal fields with <code>private</code> encapsulation.</li>
</ul>
<h3>Common Exam &amp; Viva Mistakes</h3>
<ul>
  <li><strong>Assuming C++ is strictly slower than C:</strong> Well-written C++ compiles to native machine code at the exact same speed as C ("zero-cost abstractions").</li>
  <li><strong>Using <code>&lt;iostream.h&gt;</code>:</strong> Legacy Turbo C++ used <code>&lt;iostream.h&gt;</code>; standard ISO C++ always uses <code>#include &lt;iostream&gt;</code> without <code>.h</code>.</li>
  <li><strong>Printing <code>bool</code> values:</strong> Without <code>std::boolalpha</code>, <code>std::cout &lt;&lt; true</code> prints <code>1</code>, not the word <code>true</code>.</li>
</ul>
""".strip(),
                "bengali_explanation": """
<p>১৯৭৯ সালে বিজার্ন স্ট্রাউস্ট্রাপ (Bjarne Stroustrup) সি ভাষাকে আরও উন্নত করে অবজেক্ট-ওরিয়েন্টেড ফিচার যোগ করে <strong>সি++ (C++)</strong> তৈরি করেন। সি হলো প্রসিডিউরাল (Procedural) ভাষা, যেখানে শুধু ফাংশন দিয়ে কাজ হয়; অন্যদিকে সি++ হলো মাল্টি-প্যারাডাইম ভাষা—এতে সি-এর দ্রুতগতির পাশাপাশি ক্লাস (Class), অবজেক্ট (Object), ইনহেরিটেন্স এবং টেমপ্লেটের সুবিধা রয়েছে। যেমন উপরের কোডে <code>&lt;iostream&gt;</code> হেডার ব্যবহার করে <code>std::cout</code> দিয়ে আউটপুট দেখানো হয়েছে, যেখানে <code>%d</code> বা <code>%f</code> লেখার ঝামেলা নেই। এছাড়া সি++-এ বিল্ট-ইন <code>bool</code> (<code>true</code>/<code>false</code>) ডেটা টাইপ আছে যা মেমোরিতে ১ বাইট জায়গা নেয়, এবং প্রিন্ট করলে ডিফল্টভাবে <code>1</code> বা <code>0</code> দেখায়।</p>
""".strip(),
                "viva_questions": [
                    {"question": "Who created C++ and what was its original name?", "answer": "Bjarne Stroustrup created C++ in 1979 at Bell Labs, originally naming it 'C with Classes'."},
                    {"question": "State two major differences between C and C++.", "answer": "C is procedural with no classes/encapsulation and uses printf/scanf; C++ supports OOP, templates, references, and type-safe iostream I/O."},
                    {"question": "Why is the .h omitted in #include <iostream>?", "answer": "Modern ISO C++ (C++98 onward) places standard library headers without .h inside namespace std."},
                ],
                "quiz_json": [
                    mcq("What does std::cout << true; print by default in C++?", ["true", "1", "TRUE", "Compile error"], 1, "Without std::boolalpha, cout prints booleans as 1 or 0."),
                    mcq("Which header replaces <stdio.h> for console streams in standard C++?", ["<iostream.h>", "<iostream>", "<stream>", "<conio.h>"], 1, "Standard ISO C++ uses #include <iostream>."),
                    mcq("Which programming paradigm does C++ add on top of C?", ["Only assembly", "Object-Oriented & Generic Programming", "Only functional", "Interpreted scripting"], 1, "C++ adds OOP (classes/inheritance) and generic templates."),
                ],
            },
            {
                "title": "cout, cin & std Namespace",
                "slug": "cpp-cout-cin-std-namespace",
                "content_type": "Lab Program",
                "order": 2,
                "meta_description": "Master C++ console I/O with std::cin, std::cout, extraction (>>), insertion (<<), and why namespaces prevent naming clashes.",
                "code_snippet": (
                    "#include <iostream>\n"
                    "using namespace std;\n"
                    "\n"
                    "int main() {\n"
                    "    int id = 0;\n"
                    "    double gpa = 0.0;\n"
                    "    // Simulated input: 204 9.1\n"
                    "    cin >> id >> gpa;\n"
                    "    cout << \"ID=\" << id << \" GPA=\" << gpa << endl;\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 5, "Allocate int id = 0 at 0x1000.", [blk("0x1000", "id", "0", "int")], ""),
                        step(2, 6, "Allocate double gpa = 0.0 (8 bytes) at 0x1008.", [blk("0x1000", "id", "0", "int"), blk("0x1008", "gpa", "0.0", "double")], ""),
                        step(3, 8, "cin >> id >> gpa extracts 204 into 0x1000 and 9.1 into 0x1008 without needing &!", [blk("0x1000", "id", "204", "int"), blk("0x1008", "gpa", "9.1", "double")], "Input: 204 9.1"),
                        step(4, 9, "cout << chains values and endl flushes buffer: ID=204 GPA=9.1.", [blk("0x1000", "id", "204", "int"), blk("0x1008", "gpa", "9.1", "double")], "ID=204 GPA=9.1"),
                    ]
                },
                "english_explanation": """
<h2>Type-Safe Streams: <code>cin</code>, <code>cout</code> &amp; <code>namespace std</code></h2>
<p>In C, forgetting <code>&amp;</code> in <code>scanf()</code> or mismatching <code>%d</code> with a <code>double</code> causes silent corruption or crashes. C++ replaces format strings with object-oriented <strong>I/O streams</strong> declared in <code>&lt;iostream&gt;</code>: <code>std::cout</code> (Standard Output Stream) paired with the insertion operator <code>&lt;&lt;</code>, and <code>std::cin</code> (Standard Input Stream) paired with the extraction operator <code>&gt;&gt;</code>.</p>
<h3>Real-Life Analogy: Folder Names Preventing Duplicate File Clashes</h3>
<p>Suppose two libraries both define a function named <code>count()</code>. Putting C++ standard symbols inside <strong><code>namespace std</code></strong> is like placing them inside a folder named <code>std</code>—you can either write the full path <code>std::cout</code> or import the folder at the top with <code>using namespace std;</code>.</p>
<h3>Why <code>cin &gt;&gt; id</code> Doesn't Need <code>&amp;</code></h3>
<ul>
  <li>Unlike C's <code>scanf("%d", &amp;id)</code>, C++'s <code>&gt;&gt;</code> operator accepts variables by <strong>reference</strong>, automatically writing straight into <code>0x1000</code>!</li>
  <li><code>endl</code> inserts a newline <em>and</em> flushes the output buffer; for high-speed loops in competitive programming, <code>'\n'</code> is faster because it avoids flushing every iteration.</li>
</ul>
<h3>Common College Lab Mistakes</h3>
<ul>
  <li><strong>Reversing arrow directions:</strong> Remember data flows <em>into</em> the program from keyboard (<code>cin &gt;&gt; x</code>) and flows <em>out</em> to the screen (<code>cout &lt;&lt; x</code>).</li>
  <li><strong>Overusing <code>using namespace std;</code> in header files:</strong> Never write <code>using namespace std;</code> inside shared <code>.h</code> headers, as it pollutes every file that includes it.</li>
</ul>
""".strip(),
                "bengali_explanation": """
<p>সি++-এ ইনপুট ও আউটপুটের জন্য যথাক্রমে <code>cin</code> এবং <code>cout</code> স্ট্রিম (Stream) ব্যবহৃত হয়। সি-এর <code>scanf()</code>-এ যেমন <code>&amp;</code> এবং <code>%d</code> লিখতে হতো, সি++-এ তা লাগে না—<code>cin &gt;&gt; id &gt;&gt; gpa;</code> নিজেই ডেটা টাইপ চিনে নিয়ে মেমোরিতে (যেমন <code>0x1000</code> ও <code>0x1008</code>) মান বসিয়ে দেয়! এখানে <code>&lt;&lt;</code> হলো Insertion Operator (ডেটা স্ক্রিনে পাঠায়) এবং <code>&gt;&gt;</code> হলো Extraction Operator (কী-বোর্ড থেকে ডেটা নেয়)। আর <code>std</code> হলো একটি নেমস্পেস (Namespace) বা ফোল্ডার, যার ভেতরে সব স্ট্যান্ডার্ড লাইব্রেরি থাকে। তাই <code>using namespace std;</code> লিখলে বারবার <code>std::</code> লিখতে হয় না। এছাড়া <code>endl</code> নতুন লাইন তৈরি করে ও বাফার ফ্লাশ করে।</p>
""".strip(),
                "viva_questions": [
                    {"question": "Why does cin >> x work without the & operator unlike C's scanf?", "answer": "Because C++ operator>> takes its argument by reference (int&), allowing cin to modify x's RAM directly."},
                    {"question": "What is the difference between '\\n' and std::endl?", "answer": "Both print a newline, but std::endl also flushes the output stream buffer, making '\\n' noticeably faster in tight loops."},
                    {"question": "What is the purpose of namespaces in C++?", "answer": "Namespaces group identifiers under named scopes (like std::) to prevent naming collisions across libraries."},
                ],
                "quiz_json": [
                    mcq("Which operator direction is valid for reading input into x in C++?", ["cin << x;", "cin >> x;", "cout >> x;", "cin &x;"], 1, "Extraction operator >> pulls data from cin into variable x."),
                    mcq("Why is '\\n' preferred over endl in competitive programming?", ["endl doesn't print newline", "endl forces an expensive buffer flush every call", "'\\n' is only for C", "endl causes overflow"], 1, "Flushing on every line slows down large outputs."),
                    mcq("What does using namespace std; allow you to skip?", ["return 0;", "#include <iostream>", "Writing std:: prefix before cout/cin/vector", "Semicolons"], 2, "It brings std symbols directly into the current scope."),
                ],
            },
            {
                "title": "References (&) vs Pointers",
                "slug": "cpp-references-vs-pointers",
                "content_type": "Concept",
                "order": 3,
                "meta_description": "Visualize C++ Reference variables (int& ref = x) vs Pointers in RAM! Learn why references cannot be NULL or reassigned.",
                "code_snippet": (
                    "#include <iostream>\n"
                    "using namespace std;\n"
                    "\n"
                    "int main() {\n"
                    "    int x = 10;\n"
                    "    int &ref = x;\n"
                    "    ref = 30;\n"
                    "    cout << \"x=\" << x << \" ref=\" << ref << endl;\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 5, "int x = 10 allocates 4 bytes at RAM address 0x1000.", [blk("0x1000", "x", "10", "int")], ""),
                        step(2, 6, "int &ref = x creates an alias bound permanently to 0x1000 (shares the exact same box!).", [blk("0x1000", "x (alias: ref)", "10", "int&")], ""),
                        step(3, 7, "ref = 30 writes directly into 0x1000 — updating x to 30 without any * dereference!", [blk("0x1000", "x (alias: ref)", "30", "int&")], ""),
                        step(4, 8, "Both x and ref read 0x1000 and print x=30 ref=30.", [blk("0x1000", "x (alias: ref)", "30", "int&")], "x=30 ref=30"),
                    ]
                },
                "english_explanation": """
<h2>C++ References (<code>&amp;</code>) vs. Pointers (<code>*</code>)</h2>
<p>While C forced programmers to use pointers and <code>*</code> dereferencing everywhere just to mutate a caller's variable, C++ introduced a cleaner, safer alternative: <strong>reference variables</strong>. A reference (<code>int &amp;ref = x;</code>) is simply an <strong>alias (second name)</strong> for an existing RAM location—sharing the exact same memory address (<code>0x1000</code>) as the original variable.</p>
<h3>Real-Life Analogy: Nickname vs. Postal Forwarding Address</h3>
<p>A <strong>pointer</strong> is a separate envelope holding someone else's street address—it occupies its own RAM box, can be left <code>nullptr</code>, and can be redirected to a different house later. A <strong>reference</strong> is a person's nickname: "Rohan" and "Roh" refer to the exact same person at the exact same address, permanently.</p>
<h3>4 Critical Rules Comparing References &amp; Pointers</h3>
<ul>
  <li><strong>Initialization:</strong> References <em>must</em> be initialized at declaration (<code>int &amp;ref;</code> fails to compile!), whereas pointers can start uninitialized or <code>nullptr</code>.</li>
  <li><strong>NULL safety:</strong> A reference can never be <code>NULL</code>.</li>
  <li><strong>Reassignment:</strong> Once bound to <code>x</code>, <code>ref = y;</code> copies <code>y</code>'s value into <code>x</code>—it never rebinds <code>ref</code> to <code>y</code>! Pointers, however, can be reassigned freely (<code>p = &amp;y;</code>).</li>
  <li><strong>Syntax:</strong> References require no <code>*</code> or <code>&amp;</code> at call sites (<code>swap(a, b)</code> looks clean!).</li>
</ul>
<h3>Common College Exam Mistakes</h3>
<ul>
  <li><strong>Returning a reference to a local variable:</strong> Never return <code>int&amp;</code> to a local stack variable—it creates a dangling reference the moment the function pops!</li>
</ul>
""".strip(),
                "bengali_explanation": """
<p>সি-তে অন্য ভ্যারিয়েবলের মান বদলাতে সবসময় পয়েন্টার ও <code>*</code> লাগত, কিন্তু সি++-এ এর চেয়ে সহজ ও নিরাপদ একটি সুবিধা আছে—<strong>Reference Variable (<code>&amp;</code>)</strong>। যেমন <code>int &amp;ref = x;</code> লিখলে মেমোরিতে আলাদা কোনো বক্স তৈরি হয় না; বরং <code>0x1000</code> ঠিকানাটিরই দ্বিতীয় একটি ডাকনাম (Alias) তৈরি হয় <code>ref</code>! তাই <code>ref = 30;</code> লিখলে সরাসরি <code>x</code>-এর মানই ৩০ হয়ে যায়। পয়েন্টারের সাথে এর মূল পার্থক্য হলো: রেফারেন্স তৈরি করার সময়ই অবশ্যই মান বা ভ্যারিয়েবল যুক্ত করতে হয়, রেফারেন্স কখনো <code>NULL</code> হতে পারে না, এবং একবার যুক্ত হলে পরে অন্য ভ্যারিয়েবলে সরানো যায় না।</p>
""".strip(),
                "viva_questions": [
                    {"question": "List three differences between a C++ reference and a pointer.", "answer": "A reference cannot be NULL, must be initialized at declaration, and cannot be rebound to another variable later; a pointer can be nullptr, uninitialized, and reassigned."},
                    {"question": "Does int &ref = x; allocate a separate writable RAM variable?", "answer": "Conceptually it is an alias sharing x's exact RAM address (&ref == &x)."},
                    {"question": "What happens if you write ref = y; after int &ref = x;?", "answer": "It copies the value of y into x; it does NOT make ref refer to y."},
                ],
                "quiz_json": [
                    mcq("What happens when compiling int &r; without initialization?", ["Defaults to NULL", "Defaults to 0", "Compilation error: reference must be initialized", "Runtime crash"], 2, "References must bind to a valid object at declaration."),
                    mcq("Given int x=5, y=9; int &r=x; r=y; what is x?", ["5", "9", "Address of y", "Compile error"], 1, "r = y assigns y's value (9) into x."),
                    mcq("Which CANNOT be null in valid C++?", ["int*", "void*", "int& (reference)", "FILE*"], 2, "C++ references must always alias a valid object."),
                ],
            },
            {
                "title": "Function Overloading & Default Args",
                "slug": "cpp-function-overloading-default-args",
                "content_type": "Concept",
                "order": 4,
                "meta_description": "Learn C++ Compile-Time Polymorphism via Function Overloading and Default Arguments, plus name mangling rules.",
                "code_snippet": (
                    "#include <iostream>\n"
                    "using namespace std;\n"
                    "\n"
                    "int area(int s, int factor = 1) { return s * s * factor; }\n"
                    "double area(double r) { return 3.14 * r * r; }\n"
                    "\n"
                    "int main() {\n"
                    "    int a1 = area(4);\n"
                    "    double a2 = area(2.0);\n"
                    "    cout << a1 << \" \" << a2 << endl;\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 8, "area(4) matches int area(int s, int factor=1), using default factor=1 -> returns 16 into a1 (0x1000).", [blk("0x1000", "a1", "16", "int")], ""),
                        step(2, 9, "area(2.0) matches double overload area(double r) -> returns 12.56 into a2 (0x1008).", [blk("0x1000", "a1", "16", "int"), blk("0x1008", "a2", "12.56", "double")], ""),
                        step(3, 10, "cout prints 16 12.56.", [blk("0x1000", "a1", "16", "int"), blk("0x1008", "a2", "12.56", "double")], "16 12.56"),
                    ]
                },
                "english_explanation": """
<h2>Compile-Time Polymorphism: Function Overloading &amp; Default Arguments</h2>
<p>In C, having two functions both named <code>area()</code> causes an immediate duplicate-symbol linker error. C++ enables <strong>Function Overloading</strong>—defining multiple functions with the exact same name inside the same scope, provided their <strong>parameter lists differ</strong> in number, data types, or parameter order. The compiler resolves which version to call at compile time (Static / Compile-Time Polymorphism) using internal <strong>Name Mangling</strong>.</p>
<h3>Real-Life Analogy: One Button, Context-Smart Behavior</h3>
<p>A smartphone's "Share" button shares a photo differently than it shares a PDF or a contact card—yet you only need to remember one name ("Share"). Similarly, calling <code>area(4)</code> computes a square while <code>area(2.0)</code> computes a circle.</p>
<h3>Rules for Overloading &amp; Default Arguments</h3>
<ul>
  <li><strong>Return type alone is NOT enough:</strong> <code>int f(int)</code> and <code>double f(int)</code> cannot overload each other because the call <code>f(5);</code> would be ambiguous!</li>
  <li><strong>Default arguments go right-to-left:</strong> In <code>int area(int s, int factor = 1)</code>, all trailing parameters after a default must also have defaults.</li>
</ul>
<h3>Common College Exam Mistakes</h3>
<ul>
  <li><strong>Ambiguous overload with defaults:</strong> Defining both <code>void g(int x)</code> and <code>void g(int x, int y = 0)</code> makes <code>g(5)</code> ambiguous and fails compilation!</li>
  <li><strong>Implicit float/double promotion trap:</strong> Passing an <code>int</code> when overloads only exist for <code>float</code> and <code>double</code> causes an ambiguity error.</li>
</ul>
""".strip(),
                "bengali_explanation": """
<p>সি-তে একই নামে দুটি ফাংশন লেখা যেত না, কিন্তু সি++-এ <strong>Function Overloading</strong>-এর মাধ্যমে একই নামে একাধিক ফাংশন লেখা যায়—যদি তাদের প্যারামিটারের (Parameters) সংখ্যা বা ডেটা টাইপ আলাদা হয়। কম্পাইলার কম্পাইল করার সময় আর্গুমেন্ট দেখে ঠিক করে নেয় কোন ফাংশনটি চলবে (যাকে Compile-Time Polymorphism বলে)। যেমন <code>area(4)</code> কল করলে <code>int</code> ভার্সনটি চলে, আর <code>area(2.0)</code> দিলে <code>double</code> ভার্সনটি চলে। তবে মনে রাখবে, শুধু Return Type আলাদা হলে ওভারলোডিং হয় না। অন্যদিকে <strong>Default Argument</strong> (যেমন <code>factor = 1</code>) সবসময় ডান দিক থেকে বাম দিকে দিতে হয়।</p>
""".strip(),
                "viva_questions": [
                    {"question": "Can two functions in C++ be overloaded if they differ only in return type?", "answer": "No, overloaded functions must differ in parameter count, types, or order; return type alone causes a compilation error."},
                    {"question": "How does the C++ compiler distinguish overloaded functions internally?", "answer": "Through Name Mangling, encoding the function's parameter types into its internal linker symbol name."},
                    {"question": "What is the placement rule for default arguments in C++?", "answer": "Default values must be assigned from right to left—no non-default parameter can follow a parameter with a default value."},
                ],
                "quiz_json": [
                    mcq("Which pair CANNOT overload a function in C++?", ["void f(int); void f(double);", "void f(int); void f(int, int);", "int f(int); double f(int);", "void f(int, char); void f(char, int);"], 2, "Differing solely by return type is illegal for overloading."),
                    mcq("Which default argument signature is INVALID in C++?", ["void f(int a, int b=1);", "void f(int a=1, int b=2);", "void f(int a=1, int b);", "void f(int a);"], 2, "Parameters with defaults must appear on the right."),
                    mcq("Function overloading is an example of which OOP concept?", ["Runtime Polymorphism", "Compile-Time Polymorphism", "Encapsulation", "Inheritance"], 1, "Overload resolution happens statically at compile time."),
                ],
            },
        ],
    },
    {
        "title": "Classes, Objects & Encapsulation",
        "slug": "cpp-classes-objects-and-encapsulation",
        "order": 2,
        "university_tags": "MAKAUT 1st/2nd Sem, B.Sc CS, Diploma",
        "description": "Design real-world C++ classes and objects, guard private fields, trace constructors/destructors, and understand the hidden this pointer.",
        "topics": [
            {
                "title": "Class & Object RAM Layout",
                "slug": "cpp-class-and-object-ram-layout",
                "content_type": "Concept",
                "order": 1,
                "meta_description": "Visualize C++ Class vs Object in RAM! See how member variables live inside object memory while member functions are shared.",
                "code_snippet": (
                    "#include <iostream>\n"
                    "using namespace std;\n"
                    "\n"
                    "class Box {\n"
                    "public:\n"
                    "    int w, h;\n"
                    "    int area() { return w * h; }\n"
                    "};\n"
                    "\n"
                    "int main() {\n"
                    "    Box b1;\n"
                    "    b1.w = 5; b1.h = 4;\n"
                    "    cout << \"Area=\" << b1.area() << endl;\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 4, "class Box is a compile-time blueprint — it reserves ZERO bytes of RAM on its own.", [], ""),
                        step(2, 11, "Box b1 instantiates an object in RAM: b1.w (0x1000) and b1.h (0x1004). Member function area() is shared in Code segment!", [blk("0x1000", "b1.w", "?", "class Box"), blk("0x1004", "b1.h", "?", "class Box")], ""),
                        step(3, 12, "b1.w = 5 and b1.h = 4 populate the object's fields in RAM.", [blk("0x1000", "b1.w", "5", "object"), blk("0x1004", "b1.h", "4", "object")], ""),
                        step(4, 13, "b1.area() computes 5 * 4 = 20 and prints Area=20.", [blk("0x1000", "b1.w", "5", "object"), blk("0x1004", "b1.h", "4", "object")], "Area=20"),
                    ]
                },
                "english_explanation": """
<h2>Classes, Objects &amp; How C++ Objects Live in RAM</h2>
<p>A <strong>class</strong> is a user-defined blueprint combining data members (variables) and member functions (methods) into a single logical unit. An <strong>object</strong> is a concrete runtime instance built from that blueprint. Understanding what actually occupies RAM when you instantiate <code>Box b1;</code> is essential for every OOP exam.</p>
<h3>Real-Life Analogy: House Blueprint vs. Built Houses</h3>
<p>An architect's blueprint (<code>class Box</code>) takes zero physical land until builders construct actual houses (<code>Box b1, b2;</code>). Every house gets its own rooms (<code>w</code> and <code>h</code>), yet all houses share the same single copy of the instruction manual (<code>area()</code>) stored in the program's Code segment!</p>
<h3>RAM Footprint Rule</h3>
<ul>
  <li><strong>Data members occupy per-object RAM:</strong> <code>sizeof(b1)</code> equals <code>sizeof(int) + sizeof(int) = 8 bytes</code>.</li>
  <li><strong>Member functions do NOT inflate object size:</strong> Even if a class defines 50 methods, only non-static data members count toward <code>sizeof(object)</code> (unless the class uses virtual functions, which add a 1-pointer <code>vptr</code>).</li>
  <li><strong>Empty class size:</strong> An empty <code>class Empty {};</code> still has <code>sizeof(Empty) == 1</code> byte so two distinct objects always have distinct memory addresses!</li>
</ul>
<h3>Common College Exam Mistakes</h3>
<ul>
  <li><strong>Forgetting <code>public:</code> inside a <code>class</code>:</strong> Unlike C/C++ <code>struct</code> (default public), members of a <code>class</code> are <code>private</code> by default!</li>
  <li><strong>Forgetting the semicolon after <code>class Box { ... };</code>:</strong> Triggers syntax errors on <code>main()</code> right below.</li>
</ul>
""".strip(),
                "bengali_explanation": """
<p>সি++ হলো অবজেক্ট-ওরিয়েন্টেড প্রোগ্রামিং (OOP), যার মূল ভিত্তি হলো <strong>Class</strong> এবং <strong>Object</strong>। সহজ কথায়, <code>class</code> হলো একটি নকশা বা ব্লুপ্রিন্ট (যেমন বাড়ির নকশা)—এটি তৈরি করলে RAM-এ কোনো জায়গা খরচ হয় না। কিন্তু যখন <code>Box b1;</code> লিখে একটি <code>Object</code> তৈরি করা হয়, তখন মেমোরিতে আসল জায়গা (যেমন <code>b1.w</code> এবং <code>b1.h</code>-এর জন্য ৮ বাইট) বরাদ্দ হয়। মজার বিষয় হলো, ক্লাসের ভেতরের ফাংশনগুলো (যেমন <code>area()</code>) প্রতিটি অবজেক্টের জন্য আলাদা আলাদা তৈরি হয় না, বরং কোড সেগমেন্টে একবারই থাকে। মনে রাখবে, <code>class</code>-এ সবকিছু ডিফল্টভাবে <code>private</code> থাকে, তাই বাইরে থেকে ব্যবহার করতে <code>public:</code> লিখতে হয়।</p>
""".strip(),
                "viva_questions": [
                    {"question": "Does a class definition occupy RAM before creating an object?", "answer": "No, a class is just a compile-time blueprint; RAM is allocated only when an object instance is created."},
                    {"question": "What is sizeof() for an empty class in C++ and why?", "answer": "1 byte, so that two distinct instances of the empty class can have unique memory addresses."},
                    {"question": "Do member functions increase sizeof(object)?", "answer": "No, regular member functions live once in the Code segment and do not add to each object's RAM size."},
                ],
                "quiz_json": [
                    mcq("What is the default access specifier inside a C++ class?", ["public", "private", "protected", "static"], 1, "Class members default to private, whereas struct members default to public."),
                    mcq("For class A { int x; void f(); }; what is sizeof(A) on a 4-byte int system?", ["4", "8", "12", "0"], 0, "Only non-static data member x (4 bytes) contributes to object size."),
                    mcq("What is sizeof(class Empty {};) in C++?", ["0", "1", "4", "8"], 1, "C++ ensures empty objects occupy at least 1 byte for unique addressing."),
                ],
            },
            {
                "title": "Access Specifiers (public, private, protected)",
                "slug": "cpp-access-specifiers-encapsulation",
                "content_type": "Concept",
                "order": 2,
                "meta_description": "Master Encapsulation in C++ with public, private, and protected access specifiers and getter/setter validation.",
                "code_snippet": (
                    "#include <iostream>\n"
                    "using namespace std;\n"
                    "\n"
                    "class Account {\n"
                    "private:\n"
                    "    int balance = 1000;\n"
                    "public:\n"
                    "    void deposit(int amt) { if (amt > 0) balance += amt; }\n"
                    "    int getBalance() { return balance; }\n"
                    "};\n"
                    "\n"
                    "int main() {\n"
                    "    Account acc;\n"
                    "    acc.deposit(500);\n"
                    "    cout << \"Bal=\" << acc.getBalance() << endl;\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 13, "Account acc is created at 0x1000 with private balance = 1000.", [blk("0x1000", "acc.balance (private)", "1000", "object")], ""),
                        step(2, 8, "acc.deposit(500) validates 500 > 0 (TRUE) and updates private balance to 1500.", [blk("0x1000", "acc.balance (private)", "1500", "object")], "", "amt > 0 -> 500 > 0 (TRUE)"),
                        step(3, 15, "acc.getBalance() safely reads 1500 and prints Bal=1500.", [blk("0x1000", "acc.balance (private)", "1500", "object")], "Bal=1500"),
                    ]
                },
                "english_explanation": """
<h2>Data Hiding &amp; Encapsulation: <code>public</code>, <code>private</code> &amp; <code>protected</code></h2>
<p><strong>Encapsulation</strong> means wrapping data and the methods that operate on that data inside a single class while restricting direct outside access to sensitive fields. Instead of letting external code blindly set <code>acc.balance = -9999;</code>, C++ enforces compile-time access boundaries via three <strong>access specifiers</strong>: <code>private</code>, <code>public</code>, and <code>protected</code>.</p>
<h3>Real-Life Analogy: Bank Vault vs. Teller Window</h3>
<p>A bank's cash vault is <code>private</code>—customers cannot walk directly inside and grab bills. The teller counter is <code>public</code> (<code>deposit()</code>, <code>getBalance()</code>), validating every transaction before touching the vault. Meanwhile, <code>protected</code> is like an internal employee-only hallway shared with branch subclasses.</p>
<h3>Comparing the Three Access Levels</h3>
<ul>
  <li><strong><code>private</code>:</strong> Accessible <em>only</em> inside the same class (or declared <code>friend</code> functions). Invisible to <code>main()</code> and derived classes.</li>
  <li><strong><code>protected</code>:</strong> Accessible inside the class <em>and</em> its derived (child) classes, yet blocked from outside code in <code>main()</code>.</li>
  <li><strong><code>public</code>:</strong> Accessible from anywhere in the program.</li>
</ul>
<h3>Common College Exam Mistakes</h3>
<ul>
  <li><strong>Accessing <code>private</code> members from <code>main()</code>:</strong> Writing <code>acc.balance = 500;</code> triggers an immediate compile error (<code>is private within this context</code>). Always expose controlled public getters/setters.</li>
</ul>
""".strip(),
                "bengali_explanation": """
<p>সি++ অবজেক্ট-ওরিয়েন্টেড প্রোগ্রামিংয়ের অন্যতম প্রধান স্তম্ভ হলো <strong>Encapsulation</strong> বা ডেটা লুকিয়ে রাখা (Data Hiding)। এর জন্য ৩টি <strong>Access Specifiers</strong> ব্যবহৃত হয়: <strong>১. <code>private</code>:</strong> এর ভেতরের ডেটা (যেমন ব্যাংকের <code>balance</code>) শুধু নিজের ক্লাসের ফাংশনই ব্যবহার করতে পারে; <code>main()</code> থেকে সরাসরি বদলানো যায় না। <strong>২. <code>public</code>:</strong> এটি প্রোগ্রামের যেকোনো জায়গা থেকে অ্যাক্সেস করা যায়—যেমন <code>deposit()</code> ফাংশন যা ডেটা যাচাই করে ব্যালেন্স বাড়ায়। <strong>৩. <code>protected</code>:</strong> এটি বাইরের কোডের জন্য লুকানো থাকে, তবে চাইল্ড ক্লাস (Derived Class) ইনহেরিট করলে তা ব্যবহার করতে পারে। এভাবে প্রাইভেট ডেটায় ভুল মান ঢোকা আটকানো যায়।</p>
""".strip(),
                "viva_questions": [
                    {"question": "What is the difference between private and protected access specifiers?", "answer": "private members cannot be accessed by derived classes, whereas protected members can be accessed inside derived (child) classes while staying hidden from main()."},
                    {"question": "How does encapsulation improve software reliability?", "answer": "By making fields private and exposing public setter/getter methods that validate inputs (like rejecting negative deposits) before mutating RAM."},
                    {"question": "What is the only key difference between struct and class in C++?", "answer": "struct members and inheritance default to public, whereas class members and inheritance default to private."},
                ],
                "quiz_json": [
                    mcq("Which access specifier allows access in derived classes but blocks main()?", ["private", "public", "protected", "friend"], 2, "protected opens access to child classes while hiding from outside code."),
                    mcq("What happens if main() runs acc.balance = 500; when balance is private?", ["Sets balance to 500", "Compile error", "Runtime crash", "Sets 0"], 1, "C++ enforces access control strictly at compile time."),
                    mcq("What is the default access level of members inside a C++ struct?", ["private", "protected", "public", "static"], 2, "In C++, struct defaults to public while class defaults to private."),
                ],
            },
            {
                "title": "Constructors & Destructors Lifecycle",
                "slug": "cpp-constructors-and-destructors",
                "content_type": "Lab Program",
                "order": 3,
                "meta_description": "Trace C++ Constructors and Destructors (~ClassName) in RAM! Watch automatic initialization and LIFO cleanup when scope ends.",
                "code_snippet": (
                    "#include <iostream>\n"
                    "using namespace std;\n"
                    "\n"
                    "class Item {\n"
                    "public:\n"
                    "    int id;\n"
                    "    Item(int x) { id = x; cout << \"Init \" << id << endl; }\n"
                    "    ~Item() { cout << \"Destroy \" << id << endl; }\n"
                    "};\n"
                    "\n"
                    "int main() {\n"
                    "    Item a(1);\n"
                    "    Item b(2);\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 12, "Item a(1) allocates a.id at 0x1000 and calls Constructor Item(1).", [blk("0x1000", "a.id", "1", "object")], "Init 1"),
                        step(2, 13, "Item b(2) allocates b.id at 0x1004 and calls Constructor Item(2).", [blk("0x1000", "a.id", "1", "object"), blk("0x1004", "b.id", "2", "object")], "Init 1\nInit 2"),
                        step(3, 14, "Scope ends at return 0: Destructors fire automatically in REVERSE (LIFO) order: ~b then ~a!", [blk("0x1000", "a (destroyed)", "freed", "object"), blk("0x1004", "b (destroyed)", "freed", "object")], "Init 1\nInit 2\nDestroy 2\nDestroy 1"),
                    ]
                },
                "english_explanation": """
<h2>Automatic Lifecycle: Constructors &amp; Destructors in C++</h2>
<p>In C, forgetting to initialize a struct left garbage values in RAM, and forgetting to clean up leaked memory. C++ solves both automatically with two special member functions: the <strong>Constructor</strong> (runs automatically the moment an object is born) and the <strong>Destructor</strong> (runs automatically the moment an object leaves scope).</p>
<h3>Real-Life Analogy: Hotel Check-In and Check-Out</h3>
<p>A constructor is the automatic check-in setup (setting room ID and keys as soon as a guest arrives). A destructor (<code>~Item()</code>) is automatic housekeeping that runs the instant the guest checks out—guaranteeing cleanup even if you forget!</p>
<h3>Rules &amp; LIFO Destruction Order</h3>
<ul>
  <li><strong>Same name, NO return type:</strong> Neither constructors nor destructors ever specify a return type—not even <code>void</code>.</li>
  <li><strong>Destructor takes zero arguments:</strong> Marked with tilde <code>~Item()</code>, a class can have multiple overloaded constructors, yet only <strong>one</strong> destructor.</li>
  <li><strong>Reverse (LIFO) order:</strong> Notice in our output that <code>a(1)</code> constructs before <code>b(2)</code>, yet <code>b</code> destroys <em>before</em> <code>a</code> because stack objects unwind Last-In, First-Out!</li>
</ul>
<h3>Common College Exam Mistakes</h3>
<ul>
  <li><strong>Writing <code>void Item(int x)</code>:</strong> Adding a return type turns it into a normal method instead of a constructor!</li>
  <li><strong>Defining a parameterized constructor without a default:</strong> Once you define <code>Item(int x)</code>, writing <code>Item c;</code> fails unless you also provide <code>Item()</code>.</li>
</ul>
""".strip(),
                "bengali_explanation": """
<p>সি++-এ কোনো অবজেক্ট তৈরি হওয়ার সাথে সাথেই স্বয়ংক্রিয়ভাবে যে ফাংশনটি চলে তাকে <strong>Constructor</strong> বলে, আর অবজেক্টের কাজ শেষে (Scope শেষ হলে) মেমোরি পরিষ্কার করার জন্য যে ফাংশনটি চলে তাকে <strong>Destructor (<code>~ClassName</code>)</strong> বলে। এদের নাম ক্লাসের নামের সাথে হুবহু এক হয় এবং এদের কোনো Return Type (এমনকি <code>void</code>-ও) থাকে না। কনস্ট্রাক্টর ওভারলোড করা যায়, কিন্তু ডেস্ট্রাক্টর ক্লাসে একটাই থাকে এবং কোনো প্যারামিটার নেয় না। একটি মজার বিষয় হলো: স্ট্যাকে <code>a</code> এবং তারপর <code>b</code> তৈরি হলে, প্রোগ্রাম শেষে উল্টো ক্রমে (LIFO নিয়মে) আগে <code>b</code> ধ্বংস হয় এবং তারপর <code>a</code> ধ্বংস হয়!</p>
""".strip(),
                "viva_questions": [
                    {"question": "Why does a constructor or destructor never have a return type (not even void)?", "answer": "Because constructors/destructors are invoked implicitly by the compiler during object creation/destruction and cannot return a value to caller expressions."},
                    {"question": "In what order are local stack objects destroyed when a function ends?", "answer": "In reverse order of construction (LIFO: Last Constructed, First Destroyed)."},
                    {"question": "Can a constructor be overloaded? What about a destructor?", "answer": "Yes, a class can have multiple overloaded constructors; no, a class can have only one destructor taking no parameters."},
                ],
                "quiz_json": [
                    mcq("For Item a(1); Item b(2); inside main(), in which order do destructors run?", ["~a then ~b", "~b then ~a", "Only ~a", "Random"], 1, "Stack objects destruct in reverse (LIFO) order."),
                    mcq("Which symbol prefixes a C++ destructor name?", ["#", "&", "~ (tilde)", "*"], 2, "Destructors are written as ~ClassName()."),
                    mcq("What return type should a C++ constructor declare?", ["void", "int", "ClassName*", "None at all"], 3, "Constructors have no return type whatsoever."),
                ],
            },
            {
                "title": "The this Pointer & Static Members",
                "slug": "cpp-this-pointer-and-static-members",
                "content_type": "Concept",
                "order": 4,
                "meta_description": "Visualize the hidden this pointer inside C++ member functions and see how static class members live in shared global RAM.",
                "code_snippet": (
                    "#include <iostream>\n"
                    "using namespace std;\n"
                    "\n"
                    "class Counter {\n"
                    "public:\n"
                    "    static int total;\n"
                    "    int val;\n"
                    "    Counter(int val) { this->val = val; total++; }\n"
                    "};\n"
                    "int Counter::total = 0;\n"
                    "\n"
                    "int main() {\n"
                    "    Counter c1(10), c2(20);\n"
                    "    cout << c1.val << \" total=\" << Counter::total << endl;\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 10, "static int Counter::total is allocated ONCE in Static/Global RAM (0x0800) = 0.", [blk("0x0800", "Counter::total", "0", "static int")], ""),
                        step(2, 8, "c1(10): hidden `this` pointer points to c1 (0x1000), setting c1.val=10 and incrementing shared total to 1.", [blk("0x0800", "Counter::total", "1", "static int"), blk("0x1000", "c1.val", "10", "object"), blk("0x1020", "this", "0x1000", "Counter*", "0x1000")], ""),
                        step(3, 8, "c2(20): hidden `this` pointer switches to c2 (0x1004), setting c2.val=20 and total to 2.", [blk("0x0800", "Counter::total", "2", "static int"), blk("0x1000", "c1.val", "10", "object"), blk("0x1004", "c2.val", "20", "object"), blk("0x1020", "this", "0x1004", "Counter*", "0x1004")], ""),
                        step(4, 14, "Prints 10 total=2.", [blk("0x0800", "Counter::total", "2", "static int"), blk("0x1000", "c1.val", "10", "object"), blk("0x1004", "c2.val", "20", "object")], "10 total=2"),
                    ]
                },
                "english_explanation": """
<h2>The Hidden <code>this</code> Pointer &amp; Shared <code>static</code> Members</h2>
<p>Remember earlier when we noted that 50 objects of a class share only <em>one</em> copy of each member function? How does that single function know whether <code>c1</code> or <code>c2</code> called it? The compiler secretly passes an invisible first parameter—the <strong><code>this</code> pointer</strong>—holding the RAM address of the invoking object! Meanwhile, <strong><code>static</code> data members</strong> belong to the class as a whole rather than any single object.</p>
<h3>Real-Life Analogy: Individual Employee IDs vs. Shared Office Wall Clock</h3>
<p>Every employee has their own private badge number (<code>val</code>, accessed via <code>this-&gt;val</code>), whereas the office wall clock (<code>static int total</code>) exists only once on the wall and is shared by every employee equally.</p>
<h3>Key Rules for <code>this</code> and <code>static</code></h3>
<ul>
  <li><strong>Resolving name shadowing:</strong> Inside <code>Counter(int val)</code>, writing <code>val = val;</code> assigns the parameter to itself! Writing <code>this-&gt;val = val;</code> explicitly targets the object's member at <code>0x1000</code>.</li>
  <li><strong>Static initialization:</strong> Prior to C++17 <code>inline static</code>, a non-const <code>static</code> member must be defined once outside the class (<code>int Counter::total = 0;</code>).</li>
  <li><strong>No <code>this</code> inside <code>static</code> methods:</strong> Because static functions can be called without any object (<code>Counter::getTotal()</code>), they do not receive a <code>this</code> pointer and can only access static members.</li>
</ul>
<h3>Common College Exam Mistakes</h3>
<ul>
  <li><strong>Forgetting <code>int Counter::total = 0;</code> outside the class:</strong> Causes an <code>undefined reference to Counter::total</code> linker error!</li>
</ul>
""".strip(),
                "bengali_explanation": """
<p>ক্লাসের সব অবজেক্ট মেমোরিতে একটাই ফাংশন শেয়ার করে—তাহলে ফাংশনটি কীভাবে বোঝে তাকে কোন অবজেক্ট (<code>c1</code> নাকি <code>c2</code>) কল করেছে? এর পেছনে কাজ করে একটি গোপন পয়েন্টার <strong><code>this</code></strong>! যখনই কোনো মেম্বার ফাংশন কল হয়, কম্পাইলার ওই অবজেক্টের ঠিকানা <code>this</code>-এর ভেতরে পাঠিয়ে দেয়। প্যারামিটার ও ক্লাস ভ্যারিয়েবলের নাম এক হলে (যেমন <code>val</code>), তখন <code>this-&gt;val = val;</code> লিখে বিভ্রান্তি দূর করা হয়। অন্যদিকে <strong><code>static</code></strong> মেম্বার অবজেক্টের অংশ নয়, বরং পুরো ক্লাসের জন্য Static/Global RAM-এ মাত্র একবারই তৈরি হয় এবং সব অবজেক্ট তা শেয়ার করে—যেমন মোট কয়টি অবজেক্ট তৈরি হলো তা গোনা।</p>
""".strip(),
                "viva_questions": [
                    {"question": "Why can't a static member function use the 'this' pointer?", "answer": "Because static member functions belong to the class rather than any specific object instance, so no object address is passed to them."},
                    {"question": "When is using the 'this' pointer essential inside a constructor or method?", "answer": "When a parameter shadows a member name (this->val = val) or when returning *this for method chaining."},
                    {"question": "Where are static data members stored in RAM?", "answer": "In the Static/Global data segment (initialized once for the entire program lifetime), not inside individual objects."},
                ],
                "quiz_json": [
                    mcq("What type does the 'this' pointer have inside a non-const class Counter method?", ["Counter", "Counter*", "Counter&", "void"], 1, "this is a pointer holding the invoking object's RAM address."),
                    mcq("After creating 3 Counter objects with Counter() { total++; }, what is Counter::total?", ["0", "1", "3", "Compile error"], 2, "total is shared across all 3 instances, incrementing to 3."),
                    mcq("Why does writing static void f() { cout << val; } fail to compile?", ["static cannot print", "Static methods have no 'this' pointer to access non-static member val", "Missing return", "Syntax error"], 1, "Non-static members belong to an object instance."),
                ],
            },
        ],
    },
]
