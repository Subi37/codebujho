from .helpers import blk, step

MODULES_1_2 = [
    {
        "title": "Basics, History & Compilation",
        "slug": "basics-history-and-compilation",
        "order": 1,
        "description": "Explore the origins of C, how source code turns into machine binary, how variables occupy RAM, and standard console I/O.",
        "topics": [
            {
                "title": "History & Why Learn C",
                "slug": "history-and-why-learn-c",
                "content_type": "Concept",
                "order": 1,
                "meta_description": "Discover the history of C programming by Dennis Ritchie, why C powers OS kernels and embedded systems, and how your first C program runs in RAM.",
                "c_code_snippet": (
                    "#include <stdio.h>\n"
                    "\n"
                    "int main() {\n"
                    "    int year = 1972;\n"
                    "    printf(\"C born in %d at Bell Labs\\n\", year);\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 3, "OS loader calls main(), creating a stack frame in RAM.", [], ""),
                        step(2, 4, "4 bytes at 0x1000 store integer 1972 for variable year.", [blk("0x1000", "year", "1972")], ""),
                        step(3, 5, "printf() reads 1972 from 0x1000 and prints the formatted string.", [blk("0x1000", "year", "1972")], "C born in 1972 at Bell Labs"),
                        step(4, 6, "main() returns exit status 0 to the operating system.", [blk("0x1000", "year", "1972")], "C born in 1972 at Bell Labs"),
                    ]
                },
                "english_explanation": """
<h2>The Origins of C and Why It Still Rules Systems Programming</h2>
<p>Created in <strong>1972 by Dennis Ritchie</strong> at AT&amp;T Bell Laboratories, the C programming language was originally designed to build and port the UNIX operating system across different hardware architectures. Derived from earlier languages BCPL and B, C struck a rare balance: it offered high-level structured control flow like loops and functions while still giving programmers direct, byte-level access to computer RAM through pointers.</p>
<h3>Real-Life Analogy: Learning to Drive a Manual Transmission Car</h3>
<p>Modern high-level languages like Python or JavaScript are like automatic cars—they handle memory allocation, garbage collection, and hardware details behind the scenes. Learning C is like learning to drive a manual-transmission sports car. You control the clutch, gears, and exact engine RPM. Once you understand how RAM addresses, stack frames, and CPU instructions actually behave in C, every other language—C++, Java, Rust, or Python—becomes dramatically easier to master.</p>
<h3>Anatomy of Your First C Program</h3>
<p>Even a short 7-line C program demonstrates the core structure required by every university syllabus:</p>
<ul>
  <li><code>#include &lt;stdio.h&gt;</code> imports the Standard Input/Output header so the compiler recognizes <code>printf()</code>.</li>
  <li><code>int main()</code> is the mandatory entry point where program execution begins.</li>
  <li><code>int year = 1972;</code> reserves 4 bytes in RAM (at <code>0x1000</code>) and writes the value <code>1972</code>.</li>
  <li><code>return 0;</code> tells the operating system that the program terminated without errors.</li>
</ul>
<h3>Why Indian Engineering Colleges Start with C</h3>
<p>Major operating systems (Linux, Windows, macOS kernels), database engines (MySQL, PostgreSQL, SQLite), embedded microcontrollers, and even the reference Python interpreter (CPython) are written in C. Because C compiles directly to native machine instructions with zero runtime overhead, it delivers predictable performance and minimal memory footprint. When you trace this program in our RAM Memory X-Ray View, notice how <code>main()</code> reserves 4 bytes at <code>0x1000</code> for <code>year</code> before passing its value to <code>printf()</code>.</p>
<h3>Common Exam &amp; Lab Tips</h3>
<ul>
  <li><strong>Case sensitivity:</strong> C treats <code>Main()</code> and <code>main()</code> as completely different identifiers; always write lowercase <code>main()</code>.</li>
  <li><strong>Semicolon terminators:</strong> Every executable statement ends with a semicolon (<code>;</code>), whereas preprocessor directives like <code>#include</code> never take a semicolon.</li>
  <li><strong>ANSI / ISO Standards:</strong> Be ready to mention C89 (ANSI C), C99, and C11 in semester viva exams, along with Dennis Ritchie's classic book <em>The C Programming Language</em> (K&amp;R).</li>
</ul>
""".strip(),
                "bengali_explanation": """
<p>১৯৭২ সালে ডেনিস রিচি (Dennis Ritchie) বেল ল্যাবসে (Bell Labs) ইউনিক্স অপারেটিং সিস্টেম তৈরি করার জন্য <strong>সি (C)</strong> ভাষাটি তৈরি করেন। একে আধুনিক প্রোগ্রামিংয়ের ভিত্তি বা 'Mother of All Languages' বলা হয়। পাইথন বা জাভা শেখার আগে সি শেখা জরুরি, কারণ সি তোমাকে সরাসরি কম্পিউটারের RAM মেমোরি (Memory) ও সিপিইউ (CPU) কীভাবে কাজ করে তা শেখায়। যেমন উপরের কোডে <code>#include &lt;stdio.h&gt;</code> লাইব্রেরি ফাইল যুক্ত করে, আর <code>main()</code> ফাংশন থেকে প্রোগ্রাম শুরু হয়। <code>int year = 1972;</code> মেমোরির <code>0x1000</code> ঠিকানায় একটি ঘর তৈরি করে মান রাখে এবং <code>return 0;</code> প্রোগ্রাম সফলভাবে শেষ হওয়ার সংকেত দেয়। সি কেস-সেন্সিটিভ ভাষা হওয়ায় <code>main()</code> সবসময় ছোট হাতের অক্ষরে লিখতে হয়।</p>
""".strip(),
                "viva_questions": [
                    {"question": "Who developed the C programming language and in which year?", "answer": "Dennis Ritchie developed C in 1972 at AT&T Bell Laboratories."},
                    {"question": "Why is C called a middle-level language?", "answer": "Because C combines high-level structured programming constructs (functions, loops) with low-level hardware features like direct RAM pointer manipulation and bitwise operations."},
                    {"question": "What does return 0 inside main() signify?", "answer": "It returns an exit code of 0 to the operating system, signaling that the program executed successfully without runtime errors."},
                ],
            },
            {
                "title": "Compilation Process",
                "slug": "c-compilation-process",
                "content_type": "Concept",
                "order": 2,
                "meta_description": "Understand the 4 stages of C compilation: Preprocessing, Compilation, Assembly, and Linking, with memory constants and macro expansion.",
                "c_code_snippet": (
                    "#include <stdio.h>\n"
                    "#define PI 3\n"
                    "\n"
                    "int main() {\n"
                    "    int r = 5;\n"
                    "    int area = PI * r * r;\n"
                    "    printf(\"Approx Area = %d\\n\", area);\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 2, "Preprocessor expands #define PI 3 before compilation; PI uses zero RAM.", [], ""),
                        step(2, 5, "After linking and loading, main() allocates r = 5 at 0x1000.", [blk("0x1000", "r", "5")], ""),
                        step(3, 6, "CPU computes 3 * 5 * 5 = 75 and stores area at 0x1004.", [blk("0x1000", "r", "5"), blk("0x1004", "area", "75")], ""),
                        step(4, 7, "printf() linked from stdio library prints Approx Area = 75.", [blk("0x1000", "r", "5"), blk("0x1004", "area", "75")], "Approx Area = 75"),
                        step(5, 8, "Program finishes and returns 0.", [blk("0x1000", "r", "5"), blk("0x1004", "area", "75")], "Approx Area = 75"),
                    ]
                },
                "english_explanation": """
<h2>From Source File (.c) to Executable (.exe): The 4 Stages of C Compilation</h2>
<p>Computers cannot understand human-readable C code directly; the CPU only executes binary machine instructions (zeros and ones). When you run <code>gcc main.c -o app</code>, the compiler pipeline transforms your source code through <strong>four sequential phases</strong>: Preprocessing, Compilation, Assembly, and Linking.</p>
<h3>Real-Life Analogy: Publishing a Translated Textbook</h3>
<p>Imagine writing a manuscript with shorthand notes. First, an editor expands all your shorthand abbreviations (Preprocessing). Next, a translator converts the text into precise technical language (Compilation to Assembly). A typesetter then encodes every word into machine-readable plates (Assembly to Object Code). Finally, a binder attaches external reference chapters from the library (Linking) to produce the finished book.</p>
<h3>Detailed Breakdown of Each Stage</h3>
<ul>
  <li><strong>1. Preprocessing (<code>.c</code> &rarr; <code>.i</code>):</strong> The preprocessor strips comments, copies header files like <code>stdio.h</code>, and substitutes macros such as <code>#define PI 3</code> directly into the code before the compiler sees it. Notice that <code>PI</code> never creates a variable box in RAM!</li>
  <li><strong>2. Compilation (<code>.i</code> &rarr; <code>.s</code>):</strong> Checks syntax and type rules, then translates the expanded C code into CPU-specific Assembly instructions.</li>
  <li><strong>3. Assembly (<code>.s</code> &rarr; <code>.o</code> / <code>.obj</code>):</strong> The assembler converts mnemonic assembly instructions into raw binary machine opcodes stored in an object file.</li>
  <li><strong>4. Linking (<code>.o</code> &rarr; <code>.exe</code> / <code>a.out</code>):</strong> The linker connects function calls like <code>printf()</code> in your object file to their precompiled binary definitions inside the C Standard Library (<code>libc</code>).</li>
</ul>
<h3>RAM Walkthrough &amp; Common College Exam Mistakes</h3>
<p>In the RAM Memory X-Ray View above, observe that <code>PI</code> never appears as a variable box because the preprocessor already replaced <code>PI * r * r</code> with <code>3 * r * r</code> before compilation. Only <code>r</code> (<code>0x1000</code>) and <code>area</code> (<code>0x1004</code>) receive stack memory slots at runtime.</p>
<ul>
  <li><strong>Confusing compiler errors with linker errors:</strong> Missing a semicolon triggers a <em>compilation error</em>, whereas misspelling <code>printf</code> as <code>prntf</code> (with no declaration) or omitting a function body triggers a <em>linker error</em> (<code>undefined reference</code>).</li>
  <li><strong>Putting <code>=</code> or <code>;</code> in <code>#define</code>:</strong> Writing <code>#define PI = 3;</code> substitutes the equals sign and semicolon literally into expressions, breaking arithmetic syntax.</li>
  <li><strong>Inspecting intermediate files:</strong> In lab viva, remember that running <code>gcc -save-temps main.c</code> keeps the generated <code>.i</code>, <code>.s</code>, and <code>.o</code> files so you can inspect every stage directly.</li>
</ul>
""".strip(),
                "bengali_explanation": """
<p>কম্পিউটার সরাসরি আমাদের লেখা সি কোড বুঝতে পারে না; সে শুধু বাইনারি (0 এবং 1) বোঝে। তাই <code>.c</code> ফাইল থেকে এক্সিকিউটেবল (Executable) প্রোগ্রাম তৈরি হতে ৪টি ধাপ লাগে: <strong>১. প্রি-প্রসেসিং (Preprocessing):</strong> এখানে <code>#include</code> ফাইল যুক্ত হয় এবং <code>#define PI 3</code>-এর মতো ম্যাক্রো (Macro) টেক্সট হিসেবে বসে যায় (তাই RAM-এ <code>PI</code>-এর কোনো আলাদা ঘর হয় না)। <strong>২. কম্পাইলেশন (Compilation):</strong> সিনট্যাক্স চেক করে কোডকে অ্যাসেম্বলি (Assembly) ভাষায় রূপান্তর করে। <strong>৩. অ্যাসেম্বলি (Assembly):</strong> অ্যাসেম্বলি কোডকে মেশিন কোড বা অবজেক্ট ফাইলে (<code>.o</code>) বদলায়। <strong>৪. লিংকিং (Linking):</strong> <code>printf()</code>-এর মতো লাইব্রেরি ফাংশনগুলোকে যুক্ত করে চূড়ান্ত প্রোগ্রাম তৈরি করে। পরীক্ষার খাতায় <code>#define</code> লেখার সময় কখনো শেষে সেমিকোলন (<code>;</code>) দেবে না।</p>
""".strip(),
                "viva_questions": [
                    {"question": "What are the four stages of compiling a C program?", "answer": "Preprocessing (.i), Compilation (.s), Assembly (.o), and Linking (executable binary)."},
                    {"question": "Does a #define macro occupy RAM memory at runtime?", "answer": "No, #define macros are replaced textually by the preprocessor before compilation, so they do not allocate runtime RAM variables."},
                    {"question": "What is the difference between a syntax error and a linker error?", "answer": "A syntax error occurs during compilation due to broken grammar (like a missing semicolon), while a linker error occurs when a referenced function or global symbol cannot be found during linking."},
                ],
            },
            {
                "title": "Variables & Data Types",
                "slug": "variables-and-data-types",
                "content_type": "Concept",
                "order": 3,
                "meta_description": "Learn C primitive data types (int, float, char), byte sizes, ASCII storage, and how variable mutation overwrites RAM addresses.",
                "c_code_snippet": (
                    "#include <stdio.h>\n"
                    "\n"
                    "int main() {\n"
                    "    int age = 20;\n"
                    "    float cgpa = 8.75;\n"
                    "    char grade = 'A';\n"
                    "    age = age + 1;\n"
                    "    printf(\"Age:%d CGPA:%.2f Grade:%c\\n\", age, cgpa, grade);\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 4, "int age reserves 4 bytes at 0x1000 and stores 20.", [blk("0x1000", "age", "20", "int")], ""),
                        step(2, 5, "float cgpa reserves 4 bytes at 0x1004 and stores 8.75.", [blk("0x1000", "age", "20", "int"), blk("0x1004", "cgpa", "8.75", "float")], ""),
                        step(3, 6, "char grade reserves 1 byte at 0x1008 and stores 'A' (ASCII 65).", [blk("0x1000", "age", "20", "int"), blk("0x1004", "cgpa", "8.75", "float"), blk("0x1008", "grade", "'A'", "char")], ""),
                        step(4, 7, "age = age + 1 overwrites address 0x1000 in place with 21.", [blk("0x1000", "age", "21", "int"), blk("0x1004", "cgpa", "8.75", "float"), blk("0x1008", "grade", "'A'", "char")], ""),
                        step(5, 8, "printf() formats and displays all three RAM values.", [blk("0x1000", "age", "21", "int"), blk("0x1004", "cgpa", "8.75", "float"), blk("0x1008", "grade", "'A'", "char")], "Age:21 CGPA:8.75 Grade:A"),
                        step(6, 9, "main() finishes cleanly and returns 0.", [blk("0x1000", "age", "21", "int"), blk("0x1004", "cgpa", "8.75", "float"), blk("0x1008", "grade", "'A'", "char")], "Age:21 CGPA:8.75 Grade:A"),
                    ]
                },
                "english_explanation": """
<h2>Understanding Variables and Primitive Data Types in RAM</h2>
<p>In C programming, a <strong>variable</strong> is a human-readable name attached to a reserved block of Random Access Memory (RAM). Because C is statically typed, you must declare every variable's <strong>data type</strong> before using it. The data type tells the compiler two critical facts: how many bytes to allocate in RAM, and how to decode the binary bits stored inside those bytes.</p>
<h3>Real-Life Analogy: Color-Coded Storage Containers</h3>
<p>Imagine packing items into boxes of different sizes: a tiny jewelry box (1 byte) for a single letter, a medium shoebox (4 bytes) for an integer, and a specialized decimal meter box (4 or 8 bytes) for floating-point numbers. Labeling each box with a variable name lets you retrieve or replace its contents at any time without moving the box to a new address.</p>
<h3>Core Primitive Data Types &amp; Syntax</h3>
<ul>
  <li><code>int</code> (usually <strong>4 bytes</strong>): Stores signed whole numbers without decimals. Example: <code>int age = 20;</code>.</li>
  <li><code>float</code> (<strong>4 bytes</strong>): Stores single-precision decimal values (~6-7 digits of precision). Example: <code>float cgpa = 8.75;</code>.</li>
  <li><code>double</code> (<strong>8 bytes</strong>): Stores double-precision floating-point values (~15 digits of precision).</li>
  <li><code>char</code> (always <strong>1 byte</strong>): Stores a single character encoded via its numeric ASCII code (<code>'A'</code> = 65).</li>
</ul>
<p>Notice on line 7 that executing <code>age = age + 1;</code> does not create a second variable box. The CPU reads <code>20</code> from <code>0x1000</code>, adds <code>1</code>, and writes <code>21</code> straight back into <code>0x1000</code>. Understanding that a variable keeps its fixed RAM address while its contents mutate is the key to mastering pointers later.</p>
<h3>Common College Exam Mistakes</h3>
<ul>
  <li><strong>Using uninitialized local variables:</strong> Declaring <code>int x;</code> without assigning a value leaves unpredictable garbage data in RAM.</li>
  <li><strong>Integer division surprise:</strong> Dividing two integers like <code>5 / 2</code> yields <code>2</code>, not <code>2.5</code>, even if stored in a <code>float</code> unless at least one operand is a decimal (<code>5.0 / 2</code>).</li>
  <li><strong>Double quotes for char:</strong> Use single quotes for characters (<code>'A'</code>) and double quotes strictly for strings (<code>"A"</code>).</li>
  <li><strong>Format specifier mismatch:</strong> Always match <code>%d</code> with <code>int</code>, <code>%f</code> with <code>float</code>, and <code>%c</code> with <code>char</code> inside <code>printf()</code>.</li>
</ul>
""".strip(),
                "bengali_explanation": """
<p>সি প্রোগ্রামিংয়ে ভ্যারিয়েবল (Variable) হলো কম্পিউটারের RAM মেমোরিতে ডেটা রাখার জন্য নামকরণ করা একটি ঘর। সি হলো স্ট্যাটিক্যালি টাইপড (Statically Typed) ভাষা, অর্থাৎ ভ্যারিয়েবল তৈরি করার সময় তার ডেটা টাইপ (Data Type) বলে দিতে হয় যাতে কম্পাইলার বুঝতে পারে কত বাইট (Bytes) জায়গা লাগবে। সাধারণত <code>int</code> পূর্ণ সংখ্যার জন্য ৪ বাইট, <code>float</code> দশমিক সংখ্যার জন্য ৪ বাইট এবং <code>char</code> একটি অক্ষরের (ASCII মান) জন্য ১ বাইট জায়গা নেয়। মনে রাখবে, <code>age = age + 1;</code> লিখলে RAM-এ নতুন ঘর তৈরি হয় না; বরং আগের <code>0x1000</code> ঠিকানাতেই নতুন মান <code>21</code> বসে যায়। আর স্থানীয় ভ্যারিয়েবল (Local Variable) মান না দিয়ে ফেলে রাখলে তাতে অজানা গারবেজ (Garbage) মান জমা থাকে।</p>
""".strip(),
                "viva_questions": [
                    {"question": "What is the difference between float and double in C?", "answer": "float occupies 4 bytes with ~6-7 decimal digits of precision, whereas double occupies 8 bytes with ~15 decimal digits of precision."},
                    {"question": "Why does char occupy 1 byte and how are characters stored in RAM?", "answer": "A char uses 1 byte (8 bits) to store the numeric ASCII code of the character (for example, 'A' is stored as 65)."},
                    {"question": "How do you find the exact byte size of any data type on your system?", "answer": "Use the compile-time sizeof() operator, such as sizeof(int) or sizeof(variable_name)."},
                ],
            },
            {
                "title": "Input/Output (scanf/printf)",
                "slug": "input-output-scanf-printf",
                "content_type": "Lab Program",
                "order": 4,
                "meta_description": "Master scanf() and printf() in C with format specifiers (%d, %f, %c), why scanf needs the & address-of operator, and live RAM updates.",
                "c_code_snippet": (
                    "#include <stdio.h>\n"
                    "\n"
                    "int main() {\n"
                    "    int roll = 0;\n"
                    "    float score = 0.0;\n"
                    "    // Simulated user input: 105 and 92.5\n"
                    "    scanf(\"%d %f\", &roll, &score);\n"
                    "    printf(\"Roll %d scored %.1f%%\\n\", roll, score);\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 4, "int roll is allocated at 0x1000 with initial value 0.", [blk("0x1000", "roll", "0", "int")], ""),
                        step(2, 5, "float score is allocated at 0x1004 with initial value 0.0.", [blk("0x1000", "roll", "0", "int"), blk("0x1004", "score", "0.0", "float")], ""),
                        step(3, 7, "scanf() uses &roll (0x1000) and &score (0x1004) to write keyboard input directly into RAM.", [blk("0x1000", "roll", "105", "int"), blk("0x1004", "score", "92.5", "float")], "Input: 105 92.5"),
                        step(4, 8, "printf() reads values from 0x1000 and 0x1004; %% prints a literal % sign.", [blk("0x1000", "roll", "105", "int"), blk("0x1004", "score", "92.5", "float")], "Roll 105 scored 92.5%"),
                        step(5, 9, "Program completes and returns 0.", [blk("0x1000", "roll", "105", "int"), blk("0x1004", "score", "92.5", "float")], "Roll 105 scored 92.5%"),
                    ]
                },
                "english_explanation": """
<h2>Standard Console Input &amp; Output with scanf() and printf()</h2>
<p>Interactive C lab programs rely on two library functions declared in <code>&lt;stdio.h&gt;</code>: <code>printf()</code> for formatted output to the screen (<code>stdout</code>), and <code>scanf()</code> for reading formatted user input from the keyboard (<code>stdin</code>). Mastering why one takes plain variable names while the other requires the ampersand (<code>&amp;</code>) is a rite of passage for every first-year C student.</p>
<h3>Real-Life Analogy: Reading a Mail Slot vs. Delivering a Parcel</h3>
<p>When you want someone to read out loud what is inside your locker (<code>printf</code>), you just hand them a copy of the number inside. However, when a courier needs to place a new parcel inside your locker (<code>scanf</code>), knowing the old number inside is useless—they need the <strong>exact locker address</strong> (<code>&amp;roll</code>, which is <code>0x1000</code>) so they can open it and store the new value in RAM.</p>
<h3>Essential Format Specifiers</h3>
<ul>
  <li><code>%d</code>: Signed decimal integer (<code>int</code>).</li>
  <li><code>%f</code>: Floating-point decimal (<code>float</code>); use <code>%.1f</code> or <code>%.2f</code> in <code>printf()</code> to control decimal digits.</li>
  <li><code>%lf</code>: Double-precision float (<code>double</code>) in <code>scanf()</code>.</li>
  <li><code>%c</code>: Single character (<code>char</code>).</li>
  <li><code>%%</code>: Escapes and prints a literal percent symbol (<code>%</code>).</li>
</ul>
<h3>RAM Trace &amp; Common College Lab Mistakes</h3>
<p>In the visualizer above, watch how <code>roll</code> (<code>0x1000</code>) and <code>score</code> (<code>0x1004</code>) start at <code>0</code> and immediately update to <code>105</code> and <code>92.5</code> when <code>scanf()</code> writes through their addresses. Notice also that <code>printf()</code> returns the total number of characters printed, whereas <code>scanf()</code> returns how many input items were successfully parsed.</p>
<ul>
  <li><strong>Forgetting <code>&amp;</code> in <code>scanf()</code>:</strong> Writing <code>scanf("%d", roll);</code> passes the value <code>0</code> as a memory address instead of <code>0x1000</code>, causing an immediate crash (Segmentation Fault).</li>
  <li><strong>Whitespace buffer bug with <code>%c</code>:</strong> Reading a <code>char</code> right after an <code>int</code> often consumes the leftover Enter key (<code>'\n'</code>). Fix it by placing a space before <code>%c</code>: <code>scanf(" %c", &amp;ch);</code>.</li>
  <li><strong>Precision specifiers inside <code>scanf()</code>:</strong> Never write <code>scanf("%.2f", &amp;score);</code>—precision formatting belongs only in <code>printf()</code>.</li>
  <li><strong>Multiple inputs in one call:</strong> Separating specifiers by spaces like <code>"%d %f"</code> lets users press either Space or Enter between values cleanly during college lab demos.</li>
</ul>
""".strip(),
                "bengali_explanation": """
<p>সি প্রোগ্রামে ব্যবহারকারীর কাছ থেকে ইনপুট নেওয়ার জন্য <code>scanf()</code> এবং স্ক্রিনে আউটপুট দেখানোর জন্য <code>printf()</code> ফাংশন ব্যবহৃত হয়। <code>printf()</code> শুধু ভ্যারিয়েবলের মান (Value) প্রিন্ট করে, তাই এখানে ভ্যারিয়েবলের নাম দিলেই চলে। কিন্তু <code>scanf()</code>-কে কী-বোর্ড থেকে নেওয়া ডেটা কম্পিউটারের RAM মেমোরিতে সেভ করতে হয়, তাই তাকে ভ্যারিয়েবলের ঠিকানা (Memory Address) বলে দিতে হয়। এজন্যই <code>scanf("%d", &amp;roll);</code>-তে অ্যাম্পারস্যান্ড চিহ্ন (<code>&amp;</code>) দিতে হয়—এটি ভুলে গেলে প্রোগ্রাম ক্র্যাশ (Segmentation Fault) করতে পারে। এছাড়া পূর্ণ সংখ্যার জন্য <code>%d</code>, দশমিকের জন্য <code>%f</code>, অক্ষরের জন্য <code>%c</code> এবং আক্ষরিক <code>%</code> চিহ্ন প্রিন্ট করতে <code>%%</code> ফরম্যাট স্পেসিফায়ার (Format Specifier) ব্যবহৃত হয়। পাশাপাশি <code>scanf()</code>-তে কখনো <code>%.2f</code> লেখা উচিত নয়।</p>
""".strip(),
                "viva_questions": [
                    {"question": "Why does scanf() require the & operator before a scalar variable, while printf() does not?", "answer": "scanf() needs the variable's RAM memory address (&var) so it can write input directly into that location, whereas printf() only needs a copy of the value to display."},
                    {"question": "What happens if you omit & in scanf(\"%d\", x)?", "answer": "scanf() treats the current garbage or zero value of x as a memory address and tries to write there, usually causing a Segmentation Fault crash."},
                    {"question": "How do you print a literal % symbol using printf()?", "answer": "Write a double percent sign %% inside the format string, because a single % starts a format specifier."},
                ],
            },
        ],
    },
    {
        "title": "Operators & Decision Making (If-Else, Switch)",
        "slug": "operators-and-decision-making",
        "order": 2,
        "description": "Perform arithmetic, relational, ternary, and bitwise operations and control program branching with if-else ladders and switch-case.",
        "topics": [
            {
                "title": "Arithmetic & Relational Operators",
                "slug": "arithmetic-and-relational-operators",
                "content_type": "Concept",
                "order": 1,
                "meta_description": "Learn C arithmetic (+, -, *, /, %), pre/post increment, and relational operators returning 1 or 0 with live RAM step animations.",
                "c_code_snippet": (
                    "#include <stdio.h>\n"
                    "\n"
                    "int main() {\n"
                    "    int a = 17, b = 5;\n"
                    "    int rem = a % b;\n"
                    "    int is_greater = (a > b);\n"
                    "    a++;\n"
                    "    printf(\"Rem=%d Flag=%d a=%d\\n\", rem, is_greater, a);\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 4, "Allocate a = 17 at 0x1000 and b = 5 at 0x1004.", [blk("0x1000", "a", "17"), blk("0x1004", "b", "5")], ""),
                        step(2, 5, "Modulus operator 17 % 5 returns remainder 2 and stores it in rem (0x1008).", [blk("0x1000", "a", "17"), blk("0x1004", "b", "5"), blk("0x1008", "rem", "2")], ""),
                        step(3, 6, "Relational check (17 > 5) evaluates to integer 1 (TRUE) at 0x100C.", [blk("0x1000", "a", "17"), blk("0x1004", "b", "5"), blk("0x1008", "rem", "2"), blk("0x100C", "is_greater", "1")], "", "17 > 5 -> TRUE (1)"),
                        step(4, 7, "Unary increment a++ updates a at 0x1000 from 17 to 18.", [blk("0x1000", "a", "18"), blk("0x1004", "b", "5"), blk("0x1008", "rem", "2"), blk("0x100C", "is_greater", "1")], ""),
                        step(5, 8, "printf() outputs Rem=2 Flag=1 a=18.", [blk("0x1000", "a", "18"), blk("0x1004", "b", "5"), blk("0x1008", "rem", "2"), blk("0x100C", "is_greater", "1")], "Rem=2 Flag=1 a=18"),
                    ]
                },
                "english_explanation": """
<h2>Arithmetic &amp; Relational Operators: How C Computes and Compares</h2>
<p>Operators are symbols that instruct the CPU's Arithmetic Logic Unit (ALU) to perform mathematical or logical work on variables and constants. In C, arithmetic operators (<code>+</code>, <code>-</code>, <code>*</code>, <code>/</code>, <code>%</code>) calculate numbers, while relational operators (<code>&gt;</code>, <code>&lt;</code>, <code>&gt;=</code>, <code>&lt;=</code>, <code>==</code>, <code>!=</code>) compare values and return an integer result: <code>1</code> for true and <code>0</code> for false.</p>
<h3>Real-Life Analogy: A Store Cashier &amp; Security Check</h3>
<p>Think of arithmetic operators as a cashier's calculator computing totals and leftover change (<code>%</code>), and relational operators as a yes/no security gate answering "Is age &gt;= 18?" with either a green light (<code>1</code>) or a red light (<code>0</code>).</p>
<h3>Key Rules and Precedence</h3>
<ul>
  <li><strong>Modulus Operator (<code>%</code>):</strong> Computes the integer remainder of division (<code>17 % 5 == 2</code>). It works <em>only</em> with integer operands; applying <code>%</code> to floats causes a compiler error.</li>
  <li><strong>Integer Division Truncation:</strong> Dividing two integers drops the fractional remainder (<code>17 / 5 == 3</code>).</li>
  <li><strong>Increment / Decrement (<code>++</code> / <code>--</code>):</strong> <code>++a</code> (pre-increment) increments before using the value in an expression, whereas <code>a++</code> (post-increment) uses the current value first and increments afterward.</li>
  <li><strong>Operator Precedence:</strong> <code>*</code>, <code>/</code>, and <code>%</code> bind tighter than <code>+</code> and <code>-</code>, which bind tighter than relational checks like <code>&gt;</code> or <code>==</code>.</li>
</ul>
<h3>RAM Walkthrough &amp; Common College Exam Mistakes</h3>
<p>Observe how <code>is_greater</code> at <code>0x100C</code> stores the plain integer <code>1</code> because classic C represents truth values as integers (<code>1</code> for true, <code>0</code> for false). Afterward, <code>a++</code> mutates <code>0x1000</code> directly from <code>17</code> to <code>18</code> without touching <code>b</code> or <code>rem</code>.</p>
<ul>
  <li><strong>Confusing <code>=</code> with <code>==</code>:</strong> Writing <code>if (x = 5)</code> assigns <code>5</code> to <code>x</code> and evaluates as TRUE (non-zero), instead of testing equality with <code>x == 5</code>.</li>
  <li><strong>Chaining comparisons:</strong> Writing <code>10 &lt; x &lt; 20</code> in C evaluates <code>(10 &lt; x)</code> first (producing <code>0</code> or <code>1</code>), then compares that boolean against <code>20</code>—always true! Write <code>(x &gt; 10 &amp;&amp; x &lt; 20)</code> instead.</li>
  <li><strong>Negative modulus sign:</strong> In C99/C11, the sign of <code>a % b</code> matches the dividend <code>a</code> (for example, <code>-17 % 5 == -2</code>).</li>
</ul>
""".strip(),
                "bengali_explanation": """
<p>সি প্রোগ্রামিংয়ে গাণিতিক হিসাবের জন্য অ্যারিথমেটিক অপারেটর (Arithmetic Operators: <code>+</code>, <code>-</code>, <code>*</code>, <code>/</code>, <code>%</code>) এবং তুলনা করার জন্য রিলেশনাল অপারেটর (Relational Operators: <code>&gt;</code>, <code>&lt;</code>, <code>==</code>, <code>!=</code>) ব্যবহার করা হয়। এখানে <code>%</code> (Modulus) অপারেটরটি দুটি পূর্ণ সংখ্যার ভাগশেষ বের করে, যেমন <code>17 % 5 = 2</code>। সি ভাষায় তুলনার ফলাফল সত্য (True) হলে <code>1</code> এবং মিথ্যা (False) হলে <code>0</code> রিটার্ন করে। পরীক্ষায় একটি সাধারণ ভুল হলো সমতা যাচাই করতে গিয়ে <code>==</code>-এর বদলে <code>=</code> লিখে ফেলা। মনে রাখবে, <code>=</code> মানে মান বসানো (Assignment), আর <code>==</code> মানে সমান কি না তা চেক করা—আর <code>a++</code> মানে মান ১ বাড়ানো।</p>
""".strip(),
                "viva_questions": [
                    {"question": "Can we use the modulus operator (%) on float or double variables in C?", "answer": "No, % works strictly with integer types; for floating-point remainders, use fmod() from <math.h>."},
                    {"question": "What is the difference between = and == in C?", "answer": "= is the assignment operator that stores a value into RAM, whereas == is the relational equality operator that returns 1 if equal or 0 if not."},
                    {"question": "What is the difference between ++a and a++?", "answer": "++a (pre-increment) increases a first and returns the new value; a++ (post-increment) returns the old value first and increases a afterward."},
                ],
            },
            {
                "title": "If-Else Ladder (Leap Year Program)",
                "slug": "if-else-ladder-leap-year",
                "content_type": "Lab Program",
                "order": 2,
                "meta_description": "Visualize the C if-else-if ladder with the classic college lab Leap Year program (divisible by 400, 100, and 4) step-by-step in RAM.",
                "c_code_snippet": (
                    "#include <stdio.h>\n"
                    "\n"
                    "int main() {\n"
                    "    int year = 2024;\n"
                    "    if (year % 400 == 0) {\n"
                    "        printf(\"%d is a Leap Year\\n\", year);\n"
                    "    } else if (year % 100 == 0) {\n"
                    "        printf(\"%d is Not a Leap Year\\n\", year);\n"
                    "    } else if (year % 4 == 0) {\n"
                    "        printf(\"%d is a Leap Year\\n\", year);\n"
                    "    } else {\n"
                    "        printf(\"%d is Not a Leap Year\\n\", year);\n"
                    "    }\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 4, "Allocate int year = 2024 at RAM address 0x1000.", [blk("0x1000", "year", "2024")], ""),
                        step(2, 5, "First check: 2024 % 400 == 0 -> remainder is 24, so FALSE.", [blk("0x1000", "year", "2024")], "", "2024 % 400 == 0 (FALSE)"),
                        step(3, 7, "Second check: 2024 % 100 == 0 -> remainder is 24, so FALSE.", [blk("0x1000", "year", "2024")], "", "2024 % 100 == 0 (FALSE)"),
                        step(4, 9, "Third check: 2024 % 4 == 0 -> remainder is 0, so TRUE!", [blk("0x1000", "year", "2024")], "", "2024 % 4 == 0 (TRUE)"),
                        step(5, 10, "Enters matching branch and prints 2024 is a Leap Year; skips else.", [blk("0x1000", "year", "2024")], "2024 is a Leap Year"),
                        step(6, 14, "Returns 0 to exit main().", [blk("0x1000", "year", "2024")], "2024 is a Leap Year"),
                    ]
                },
                "english_explanation": """
<h2>Decision Making with the If-Else-If Ladder (Leap Year Lab)</h2>
<p>Real programs rarely run straight from top to bottom without branching. The <strong>if-else-if ladder</strong> lets C test multiple mutually exclusive conditions from top to bottom, executing the block for the <em>very first</em> condition that evaluates to true (any non-zero value) and immediately skipping all remaining branches.</p>
<h3>Real-Life Analogy: Multi-Tier Ticket Counter</h3>
<p>Imagine checking eligibility at a train counter: first check if the passenger has a VIP pass; if not, check for a senior citizen card; if not, check for a student ID; otherwise charge the regular fare. Only one rule applies, and the order in which you check matters.</p>
<h3>Why Leap Year Order Matters</h3>
<p>A year is a leap year if it is divisible by <code>400</code>, OR divisible by <code>4</code> but <em>not</em> by <code>100</code>. That is why century years like <code>1900</code> are NOT leap years even though <code>1900 % 4 == 0</code>! Testing <code>year % 400 == 0</code> first, then <code>year % 100 == 0</code>, and finally <code>year % 4 == 0</code> guarantees every edge case (like <code>2000</code>, <code>1900</code>, and <code>2024</code>) evaluates accurately.</p>
<h3>Step-by-Step Execution &amp; Alternative Single-Condition Formula</h3>
<p>In our visualizer trace for <code>year = 2024</code> at <code>0x1000</code>, the first two modulo checks (<code>2024 % 400 == 0</code> and <code>2024 % 100 == 0</code>) both fail. The third condition <code>2024 % 4 == 0</code> succeeds, prints <code>2024 is a Leap Year</code>, and skips the trailing <code>else</code> block completely. In semester exams, you can also combine all three checks into a single logical expression: <code>(year % 400 == 0) || (year % 4 == 0 &amp;&amp; year % 100 != 0)</code>.</p>
<h3>Common Exam &amp; Lab Mistakes</h3>
<ul>
  <li><strong>Checking <code>year % 4 == 0</code> first:</strong> If you put <code>year % 4 == 0</code> at the top of the ladder, <code>1900</code> matches immediately and wrongly prints "Leap Year."</li>
  <li><strong>Dangling semicolon after <code>if (...)</code>:</strong> Writing <code>if (year % 4 == 0);</code> terminates the <code>if</code> immediately with an empty statement, causing the block inside <code>{ }</code> to execute unconditionally!</li>
  <li><strong>Omitting curly braces <code>{ }</code>:</strong> Without braces, only the single line right below <code>if</code> belongs to the condition. Always wrap blocks in braces for safety and clarity.</li>
</ul>
""".strip(),
                "bengali_explanation": """
<p>সি প্রোগ্রামিংয়ে একাধিক শর্ত (Conditions) পরপর যাচাই করার জন্য <strong>If-Else Ladder</strong> ব্যবহৃত হয়। উপর থেকে নিচে যে শর্তটি প্রথম সত্য (True) হয়, কম্পিউটার শুধু সেই ব্লকের কোডটি চালায় এবং বাকি সব <code>else if</code> ও <code>else</code> বাদ দিয়ে দেয়। লিপ ইয়ার (Leap Year) নির্ণয়ের ল্যাব প্রোগ্রামে শর্তের ক্রম খুব গুরুত্বপূর্ণ: প্রথমে <code>400</code> দিয়ে ভাগ যায় কি না, তারপর <code>100</code> দিয়ে ভাগ গেলে তা লিপ ইয়ার নয়, এবং শেষে <code>4</code> দিয়ে ভাগ গেলে তা লিপ ইয়ার—এভাবে চেক করতে হয়। ভুল করে প্রথমেই <code>year % 4 == 0</code> লিখলে <code>1900</code> সালের মতো শতাব্দী বছরগুলোতে ভুল উত্তর আসবে। এছাড়া <code>if</code>-এর পর কখনো ভুল করে সেমিকোলন দেবে না।</p>
""".strip(),
                "viva_questions": [
                    {"question": "Why is the year 1900 not a leap year even though it is divisible by 4?", "answer": "Century years divisible by 100 are only leap years if they are also divisible by 400; 1900 is divisible by 100 but not by 400."},
                    {"question": "In an if-else-if ladder, what happens if two conditions are both true?", "answer": "Only the code block of the first true condition from the top executes, and the rest of the ladder is skipped."},
                    {"question": "What values are treated as false and true inside a C if() condition?", "answer": "Exact integer 0 is treated as FALSE; any non-zero value (positive or negative) is treated as TRUE."},
                ],
            },
            {
                "title": "Switch-Case Calculator",
                "slug": "switch-case-calculator",
                "content_type": "Lab Program",
                "order": 3,
                "meta_description": "Build a clean menu-driven Switch-Case calculator in C and see how break statements prevent fall-through in execution.",
                "c_code_snippet": (
                    "#include <stdio.h>\n"
                    "\n"
                    "int main() {\n"
                    "    char op = '*';\n"
                    "    int a = 6, b = 4, res = 0;\n"
                    "    switch (op) {\n"
                    "        case '+': res = a + b; break;\n"
                    "        case '-': res = a - b; break;\n"
                    "        case '*': res = a * b; break;\n"
                    "        default: printf(\"Invalid\\n\");\n"
                    "    }\n"
                    "    printf(\"Result = %d\\n\", res);\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 4, "char op is allocated at 0x1000 storing '*'.", [blk("0x1000", "op", "'*'", "char")], ""),
                        step(2, 5, "Integers a=6 (0x1004), b=4 (0x1008), res=0 (0x100C) are created.", [blk("0x1000", "op", "'*'", "char"), blk("0x1004", "a", "6"), blk("0x1008", "b", "4"), blk("0x100C", "res", "0")], ""),
                        step(3, 6, "switch(op) checks op ('*') against case labels.", [blk("0x1000", "op", "'*'", "char"), blk("0x1004", "a", "6"), blk("0x1008", "b", "4"), blk("0x100C", "res", "0")], "", "op == '*' (Jump to case '*')"),
                        step(4, 9, "Matches case '*': computes 6 * 4 = 24 into res (0x100C), then break exits switch.", [blk("0x1000", "op", "'*'", "char"), blk("0x1004", "a", "6"), blk("0x1008", "b", "4"), blk("0x100C", "res", "24")], ""),
                        step(5, 12, "printf() displays Result = 24.", [blk("0x1000", "op", "'*'", "char"), blk("0x1004", "a", "6"), blk("0x1008", "b", "4"), blk("0x100C", "res", "24")], "Result = 24"),
                    ]
                },
                "english_explanation": """
<h2>Clean Multi-Way Branching with switch-case</h2>
<p>When a decision depends on matching one discrete integer or character value against many fixed choices—such as a menu-driven calculator—writing a long chain of <code>else if</code> statements becomes repetitive. C's <code>switch</code> statement dispatches execution straight to the matching <code>case</code> label, making menu programs cleaner and often compiled into a fast jump table.</p>
<h3>Real-Life Analogy: Pressing an Elevator Floor Button</h3>
<p>An <code>if-else</code> ladder asks every floor one by one ("Is it Floor 1? No. Floor 2? No..."). A <code>switch</code> works like an elevator button panel: pressing <code>'*'</code> jumps directly to the matching floor without checking unrelated floors first.</p>
<h3>Rules Every Student Must Know</h3>
<ul>
  <li><strong>Integral expressions only:</strong> The <code>switch(expr)</code> expression and <code>case</code> constants must evaluate to an integer or <code>char</code> (since <code>char</code> is stored as an integer ASCII code). You <strong>cannot</strong> switch on a <code>float</code>, <code>double</code>, or string.</li>
  <li><strong>The crucial <code>break</code> keyword:</strong> Without <code>break;</code>, execution "falls through" into the next <code>case</code> block automatically—one of the most classic C viva trap questions!</li>
  <li><strong><code>default:</code> case:</strong> Runs when none of the explicit <code>case</code> labels match, acting like the final <code>else</code> in a ladder.</li>
</ul>
<h3>RAM Execution Trace &amp; Intentional Fall-Through</h3>
<p>In the RAM Memory X-Ray View, <code>op</code> (<code>0x1000</code>) holds <code>'*'</code> (ASCII <code>42</code>), while <code>a=6</code>, <code>b=4</code>, and <code>res=0</code> sit at <code>0x1004..0x100C</code>. When <code>switch (op)</code> executes, it skips <code>case '+'</code> and <code>case '-'</code> completely, jumps straight to <code>case '*'</code>, computes <code>24</code> into <code>res</code>, and immediately exits via <code>break</code>. Sometimes programmers intentionally omit <code>break</code> to group cases—such as checking vowels with <code>case 'a': case 'e': case 'i': case 'o': case 'u':</code>.</p>
<h3>Common College Exam Mistakes</h3>
<ul>
  <li><strong>Forgetting <code>break;</code>:</strong> Omitting <code>break</code> after <code>case '+'</code> causes <code>case '-'</code> and <code>case '*'</code> to run as well, silently overwriting <code>res</code> with the wrong answer.</li>
  <li><strong>Using ranges in <code>case</code>:</strong> Standard C does not allow <code>case x &gt; 10:</code>; <code>case</code> labels must be compile-time integer or character constants like <code>case 1:</code> or <code>case '+':</code>.</li>
  <li><strong>Duplicate case constants:</strong> Having two <code>case '+':</code> labels in the same <code>switch</code> triggers an immediate compilation error.</li>
  <li><strong>Declaring new variables inside a <code>case</code> without braces:</strong> If you declare a local variable right after a <code>case</code> label, wrap that branch in <code>{ ... }</code> to avoid C scope-jumping compiler errors.</li>
</ul>
""".strip(),
                "bengali_explanation": """
<p>একটি মাত্র ভ্যারিয়েবলের (Variable) মানের ওপর ভিত্তি করে অনেকগুলো নির্দিষ্ট অপশন থেকে একটি বেছে নিতে হলে <strong>Switch-Case</strong> ব্যবহার করা হয়—যেমন একটি মেনু-চালিত ক্যালকুলেটর (Calculator)। এখানে <code>switch (op)</code> সরাসরি মিলে যাওয়া <code>case</code> লেবেলে (যেমন <code>case '*':</code>) লাফ দিয়ে চলে যায় এবং <code>res</code>-এর মান ২৪ করে দেয়। মনে রাখবে, <code>switch</code> শুধু <code>int</code> বা <code>char</code> ডেটা টাইপ নিয়ে কাজ করে; <code>float</code> বা স্ট্রিং ব্যবহার করা যায় না। আর প্রতিটি <code>case</code>-এর শেষে অবশ্যই <code>break;</code> লিখতে হয়, নাহলে নিচের অন্য <code>case</code>-গুলোও পরপর রান হয়ে যাবে—যাকে ফল-থ্রু (Fall-through) বলা হয়। কোনো <code>case</code> না মিললে <code>default</code> অংশটি চলে এবং সঠিক বার্তা প্রিন্ট করে।</p>
""".strip(),
                "viva_questions": [
                    {"question": "What happens if you omit the break statement inside a switch case?", "answer": "Execution experiences fall-through: it continues running into all subsequent case blocks until a break or the closing brace of switch is reached."},
                    {"question": "Can we pass a float or string to switch() in C?", "answer": "No, C switch expressions must have an integral type (int, char, short, long, or enum)."},
                    {"question": "Is the default case mandatory in a switch statement?", "answer": "No, default is optional, though it is good practice for handling unexpected inputs."},
                ],
            },
            {
                "title": "Ternary & Bitwise Operators",
                "slug": "ternary-and-bitwise-operators",
                "content_type": "Concept",
                "order": 4,
                "meta_description": "Learn C's conditional ternary operator (?:) and bitwise operators (&, |, ^, <<, >>) to manipulate raw binary bits in RAM.",
                "c_code_snippet": (
                    "#include <stdio.h>\n"
                    "\n"
                    "int main() {\n"
                    "    int a = 5, b = 3;\n"
                    "    int max = (a > b) ? a : b;\n"
                    "    int bit_and = a & b;\n"
                    "    int shifted = b << 1;\n"
                    "    printf(\"Max=%d AND=%d Shift=%d\\n\", max, bit_and, shifted);\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 4, "a = 5 (binary 0101) at 0x1000, b = 3 (binary 0011) at 0x1004.", [blk("0x1000", "a", "5"), blk("0x1004", "b", "3")], ""),
                        step(2, 5, "Ternary (5 > 3) is TRUE, so max gets a (5) at 0x1008.", [blk("0x1000", "a", "5"), blk("0x1004", "b", "3"), blk("0x1008", "max", "5")], "5 > 3 ? 5 : 3 -> 5"),
                        step(3, 6, "Bitwise AND: 0101 & 0011 = 0001 (decimal 1) stored at 0x100C.", [blk("0x1000", "a", "5"), blk("0x1004", "b", "3"), blk("0x1008", "max", "5"), blk("0x100C", "bit_and", "1")], ""),
                        step(4, 7, "Left shift b << 1 shifts 0011 left to 0110 (3 * 2 = 6) at 0x1010.", [blk("0x1000", "a", "5"), blk("0x1004", "b", "3"), blk("0x1008", "max", "5"), blk("0x100C", "bit_and", "1"), blk("0x1010", "shifted", "6")], ""),
                        step(5, 8, "printf() outputs Max=5 AND=1 Shift=6.", [blk("0x1000", "a", "5"), blk("0x1004", "b", "3"), blk("0x1008", "max", "5"), blk("0x100C", "bit_and", "1"), blk("0x1010", "shifted", "6")], "Max=5 AND=1 Shift=6"),
                    ]
                },
                "english_explanation": """
<h2>Compact Decisions (? :) and Bit-Level Control (&amp;, |, ^, &lt;&lt;, &gt;&gt;)</h2>
<p>C gives developers two powerful tools frequently tested in technical interviews and competitive exams: the <strong>ternary conditional operator (<code>?:</code>)</strong>, which is C's only operator taking three operands, and <strong>bitwise operators</strong>, which operate directly on the individual 0s and 1s stored inside RAM bytes.</p>
<h3>Real-Life Analogy: A Quick Coin Toss &amp; Individual Light Switches</h3>
<p>The ternary operator <code>(cond) ? val1 : val2</code> is like a compact inline fork: "Is it raining? Grab umbrella : Grab sunglasses." Bitwise operators, meanwhile, treat an integer like a row of 32 tiny light switches—allowing embedded engineers to turn on, turn off, or flip a single hardware pin without disturbing the other bits.</p>
<h3>Bitwise Operators Cheat Sheet</h3>
<ul>
  <li><strong>Bitwise AND (<code>&amp;</code>):</strong> Outputs <code>1</code> only if both corresponding bits are <code>1</code> (<code>0101 &amp; 0011 == 0001</code>).</li>
  <li><strong>Bitwise OR (<code>|</code>):</strong> Outputs <code>1</code> if either bit is <code>1</code> (<code>0101 | 0011 == 0111</code>).</li>
  <li><strong>Bitwise XOR (<code>^</code>):</strong> Outputs <code>1</code> when the two bits differ (<code>0101 ^ 0011 == 0110</code>).</li>
  <li><strong>Left Shift (<code>&lt;&lt;</code>) &amp; Right Shift (<code>&gt;&gt;</code>):</strong> Shifting left by <code>1</code> multiplies a positive integer by <code>2</code> (<code>3 &lt;&lt; 1 == 6</code>); shifting right by <code>1</code> divides by <code>2</code>.</li>
</ul>
<h3>RAM Trace &amp; Common College Exam Mistakes</h3>
<p>Watch how <code>max</code> (<code>0x1008</code>) receives <code>5</code> in one compact expression, <code>bit_and</code> (<code>0x100C</code>) computes <code>0101 &amp; 0011 = 0001</code> (<code>1</code>), and <code>shifted</code> (<code>0x1010</code>) turns <code>3</code> (<code>0011</code>) into <code>6</code> (<code>0110</code>). Bitwise tricks are favorite viva topics: for instance, checking <code>(n &amp; 1) == 0</code> tests if an integer is even without division.</p>
<ul>
  <li><strong>Mixing up <code>&amp;</code> and <code>&amp;&amp;</code>:</strong> <code>5 &amp; 2</code> compares binary bits (<code>0101 &amp; 0010 = 0</code>), whereas <code>5 &amp;&amp; 2</code> treats both non-zero values as logical TRUE and returns <code>1</code>!</li>
  <li><strong>Precedence of ternary:</strong> Always wrap the condition and nested ternaries in parentheses for readability and bug-free evaluation.</li>
  <li><strong>Shifting by negative or excessive counts:</strong> Shifting an integer left or right by a negative number or &ge; 32 bits causes undefined behavior in C.</li>
</ul>
""".strip(),
                "bengali_explanation": """
<p>সি প্রোগ্রামিংয়ে ছোট <code>if-else</code>-কে এক লাইনে লেখার জন্য <strong>Ternary Operator (<code>?:</code>)</strong> ব্যবহার করা হয়; যেমন <code>(a &gt; b) ? a : b</code> মানে শর্ত সত্য হলে <code>a</code>, নাহলে <code>b</code>। অন্যদিকে, কম্পিউটারের মেমোরিতে থাকা বাইনারি বিট (Bits: 0 এবং 1) সরাসরি পরিবর্তন করতে <strong>Bitwise Operators</strong> (<code>&amp;</code>, <code>|</code>, <code>^</code>, <code>&lt;&lt;</code>, <code>&gt;&gt;</code>) ব্যবহৃত হয়। যেমন <code>5</code> (বাইনারি <code>0101</code>) এবং <code>3</code> (বাইনারি <code>0011</code>)-এর ওপর <code>a &amp; b</code> করলে বিট অনুযায়ী <code>0001</code> বা <code>1</code> পাওয়া যায়। আর <code>&lt;&lt; 1</code> করলে সংখ্যাটি ২ দিয়ে গুণ হয়ে যায় (যেমন <code>3 &lt;&lt; 1 = 6</code>)। মনে রাখবে, লজিক্যাল <code>&amp;&amp;</code> ও বিটওয়াইজ <code>&amp;</code> এক নয়।</p>
""".strip(),
                "viva_questions": [
                    {"question": "Why is ?: called the ternary operator in C?", "answer": "Because it is the only operator in C that takes three operands: a condition, a true expression, and a false expression."},
                    {"question": "What is the difference between bitwise & and logical &&?", "answer": "Bitwise & operates bit-by-bit on binary representations of numbers, whereas logical && evaluates whole values as true/false (non-zero vs 0) and returns 1 or 0."},
                    {"question": "What arithmetic effect does left shifting a positive integer by n bits (x << n) have?", "answer": "It effectively multiplies x by 2 raised to the power n (x * 2^n), provided no overflow occurs."},
                ],
            },
        ],
    },
]
