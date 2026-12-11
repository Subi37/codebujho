from .helpers import blk, step

MODULES_7_8 = [
    {
        "title": "Structures, Unions & Typedef",
        "slug": "structures-unions-and-typedef",
        "order": 7,
        "description": "Group heterogeneous student/employee fields into structs, store records in struct arrays, contrast unions' shared RAM, and simplify types with enum & typedef.",
        "topics": [
            {
                "title": "Structures & Memory Layout",
                "slug": "structures-and-memory-layout",
                "content_type": "Concept",
                "order": 1,
                "meta_description": "Visualize C struct memory layout in RAM! Learn how struct Student packs int, float, and char fields at contiguous offsets.",
                "c_code_snippet": (
                    "#include <stdio.h>\n"
                    "\n"
                    "struct Student {\n"
                    "    int roll;\n"
                    "    float gpa;\n"
                    "};\n"
                    "\n"
                    "int main() {\n"
                    "    struct Student s1 = {101, 9.2};\n"
                    "    s1.gpa = 9.5;\n"
                    "    printf(\"Roll:%d GPA:%.1f\\n\", s1.roll, s1.gpa);\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 9, "struct Student s1 reserves separate contiguous RAM slots: roll (4B) at 0x1000 and gpa (4B) at 0x1004.", [blk("0x1000", "s1.roll", "101", "int"), blk("0x1004", "s1.gpa", "9.2", "float")], ""),
                        step(2, 10, "Dot operator s1.gpa = 9.5 updates 0x1004 without affecting s1.roll at 0x1000.", [blk("0x1000", "s1.roll", "101", "int"), blk("0x1004", "s1.gpa", "9.5", "float")], ""),
                        step(3, 11, "printf() prints Roll:101 GPA:9.5.", [blk("0x1000", "s1.roll", "101", "int"), blk("0x1004", "s1.gpa", "9.5", "float")], "Roll:101 GPA:9.5"),
                    ]
                },
                "english_explanation": """
<h2>Grouping Mixed Data Types with C Structures (<code>struct</code>)</h2>
<p>Arrays can only store elements of a <em>single</em> data type—all <code>int</code>s or all <code>float</code>s. Real-world college records, however, mix types: a student has an integer roll number, a floating-point GPA, and a character name. A <strong>structure (<code>struct</code>)</strong> lets you bundle multiple heterogeneous variables into one custom composite data type.</p>
<h3>Real-Life Analogy: A Printed Student ID Card</h3>
<p>A student ID card is a single physical object divided into labeled boxes: one box for Roll Number, another for GPA. Each member gets its own dedicated space inside the card—changing GPA never overwrites Roll Number.</p>
<h3>Memory Layout, Alignment &amp; Member Access</h3>
<ul>
  <li><strong>Separate memory per field:</strong> Total size of a <code>struct</code> is at least the sum of its members (<code>4 + 4 = 8 bytes</code> here, plus any CPU alignment padding when mixing <code>char</code> and <code>int</code>).</li>
  <li><strong>Dot (<code>.</code>) vs. Arrow (<code>-&gt;</code>):</strong> Use <code>s1.gpa</code> with a struct variable, and <code>ptr-&gt;gpa</code> when accessing via a struct pointer.</li>
  <li><strong>RAM trace:</strong> Notice how line 10 updates <code>s1.gpa</code> at <code>0x1004</code> from <code>9.2</code> to <code>9.5</code> while leaving <code>s1.roll</code> at <code>0x1000</code> untouched.</li>
</ul>
<h3>Common College Exam Mistakes</h3>
<ul>
  <li><strong>Forgetting the semicolon after <code>struct { ... };</code>:</strong> Closing braces of functions do not take semicolons, but <code>struct</code> definitions <em>must</em> end with <code>;</code>.</li>
  <li><strong>Initializing fields inside the struct definition:</strong> Writing <code>int roll = 0;</code> inside <code>struct Student { ... };</code> fails in C because a struct blueprint allocates zero RAM until you declare a variable like <code>s1</code>.</li>
  <li><strong>Comparing two structs with <code>==</code>:</strong> C does not allow <code>if (s1 == s2)</code>; compare individual fields one by one instead!</li>
  <li><strong>Nested structures:</strong> You can embed one <code>struct</code> inside another (e.g., <code>struct Date dob;</code> inside <code>struct Student</code>) and chain dot operators like <code>s1.dob.year</code>.</li>
  <li><strong>Viva alignment note:</strong> Mentioning CPU memory padding (why <code>char + int</code> often takes 8 bytes instead of 5) immediately impresses external viva examiners.</li>
</ul>
<p>Understanding <code>struct</code> memory layout also lays the groundwork for linked lists, binary trees, and graphs—every node in Data Structures is simply a <code>struct</code> containing data fields alongside a self-referential pointer (<code>struct Node *next;</code>).</p>
""".strip(),
                "bengali_explanation": """
<p>অ্যারে শুধু একই ধরনের ডেটা রাখতে পারে, কিন্তু বাস্তবে একজন ছাত্রের রোল নম্বর (<code>int</code>), সিজিপিএ (<code>float</code>) ও নাম একসাথে রাখতে হয়। ভিন্ন ভিন্ন ডেটা টাইপকে একত্রে একটি প্যাকেটে রাখার জন্য সি ভাষায় <strong>Structure (<code>struct</code>)</strong> ব্যবহৃত হয়। মেমোরিতে একটি <code>struct</code>-এর প্রতিটি সদস্য (Member) আলাদা আলাদা জায়গা পায়—যেমন <code>s1.roll</code> থাকে <code>0x1000</code>-তে এবং <code>s1.gpa</code> থাকে <code>0x1004</code>-এ। ডট অপারেটর (<code>.</code>) দিয়ে সদস্যদের মান পড়া বা বদলানো যায়, আর পয়েন্টার থাকলে তীর চিহ্ন (<code>-&gt;</code>) ব্যবহার করতে হয়। মনে রাখবে, <code>struct</code>-এর সেকেন্ড ব্র্যাকেটের শেষে অবশ্যই সেমিকোলন (<code>;</code>) দিতে হয় এবং দুটি স্ট্রাক্ট সরাসরি <code>==</code> দিয়ে তুলনা করা যায় না—ফিল্ড ধরে তুলনা করতে হয়।</p>
""".strip(),
                "viva_questions": [
                    {"question": "What is the key difference between an Array and a Structure in C?", "answer": "An array stores homogeneous elements (all the same data type), whereas a structure groups heterogeneous members of different data types."},
                    {"question": "When do we use the dot (.) operator vs the arrow (->) operator with structs?", "answer": "Use dot (s.roll) for a direct struct variable, and arrow (ptr->roll) for a pointer to a struct."},
                    {"question": "What is structure padding in C?", "answer": "Extra unused alignment bytes inserted by the compiler between struct members so multi-byte fields sit at CPU-aligned memory addresses."},
                ],
            },
            {
                "title": "Array of Structures (Student Record)",
                "slug": "array-of-structures-student-record",
                "content_type": "Lab Program",
                "order": 2,
                "meta_description": "Build a Student Record table in C using an Array of Structures and watch sequential struct slots update in RAM.",
                "c_code_snippet": (
                    "#include <stdio.h>\n"
                    "\n"
                    "struct Student {\n"
                    "    int roll;\n"
                    "    int marks;\n"
                    "};\n"
                    "\n"
                    "int main() {\n"
                    "    struct Student cls[2] = {{1, 88}, {2, 95}};\n"
                    "    int i;\n"
                    "    for (i = 0; i < 2; i++) {\n"
                    "        printf(\"Roll %d: %d\\n\", cls[i].roll, cls[i].marks);\n"
                    "    }\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 9, "cls[2] allocates 2 consecutive Student structs (16 bytes total) in RAM.", [blk("0x1000", "cls[0].roll", "1"), blk("0x1004", "cls[0].marks", "88"), blk("0x1008", "cls[1].roll", "2"), blk("0x100C", "cls[1].marks", "95")], ""),
                        step(2, 12, "Iteration i=0 prints cls[0]: Roll 1: 88.", [blk("0x1000", "cls[0].roll", "1"), blk("0x1004", "cls[0].marks", "88"), blk("0x1008", "cls[1].roll", "2"), blk("0x100C", "cls[1].marks", "95"), blk("0x1010", "i", "0")], "Roll 1: 88", "0 < 2 (TRUE)"),
                        step(3, 12, "Iteration i=1 prints cls[1]: Roll 2: 95.", [blk("0x1000", "cls[0].roll", "1"), blk("0x1004", "cls[0].marks", "88"), blk("0x1008", "cls[1].roll", "2"), blk("0x100C", "cls[1].marks", "95"), blk("0x1010", "i", "1")], "Roll 1: 88\nRoll 2: 95", "1 < 2 (TRUE)"),
                        step(4, 11, "i++ becomes 2; 2 < 2 is FALSE -> loop exits.", [blk("0x1000", "cls[0].roll", "1"), blk("0x1004", "cls[0].marks", "88"), blk("0x1008", "cls[1].roll", "2"), blk("0x100C", "cls[1].marks", "95"), blk("0x1010", "i", "2")], "Roll 1: 88\nRoll 2: 95", "2 < 2 (FALSE)"),
                    ]
                },
                "english_explanation": """
<h2>Managing Student Records with an Array of Structures</h2>
<p>In real college lab projects—like managing 60 students, library books, or employee payrolls—declaring variables named <code>s1, s2, ..., s60</code> is impractical. Combining structs and arrays gives you an <strong>Array of Structures</strong> (<code>struct Student cls[2]</code>), essentially an in-memory database table where each array index holds one complete record.</p>
<h3>Real-Life Analogy: A Filing Cabinet of Student Folders</h3>
<p>Each student folder is a <code>struct Student</code> holding multiple fields (<code>roll</code>, <code>marks</code>). Placing 60 folders sequentially in a drawer creates an array of structs indexed from <code>cls[0]</code> to <code>cls[59]</code>.</p>
<h3>RAM Layout, Access Syntax &amp; Exam Walkthrough</h3>
<ul>
  <li>Each <code>struct Student</code> occupies 8 bytes (<code>4 + 4</code>), so <code>cls[0]</code> sits at <code>0x1000..0x1007</code> and <code>cls[1]</code> immediately follows at <code>0x1008..0x100F</code>. Notice there are zero gaps between records.</li>
  <li>Combine bracket indexing with the dot operator: <code>cls[i].marks</code> accesses the <code>marks</code> field of the <code>i</code>-th student.</li>
  <li>During the <code>for</code> loop, <code>i = 0</code> reads <code>cls[0]</code> (<code>Roll 1: 88</code>) and <code>i = 1</code> reads <code>cls[1]</code> (<code>Roll 2: 95</code>), then exits when <code>i</code> reaches <code>2</code>.</li>
</ul>
<h3>Common College Exam Mistakes &amp; Lab Tips</h3>
<ul>
  <li><strong>Writing <code>cls.marks[i]</code> instead of <code>cls[i].marks</code>:</strong> The array is <code>cls</code>, not <code>marks</code>! Index the array first, then access the member with <code>.</code>.</li>
  <li><strong>Float-input bug in older compilers:</strong> If reading a <code>float</code> field via <code>scanf("%f", &amp;cls[i].gpa)</code> inside Turbo C or legacy labs, ensure proper buffer handling or declare a temporary float if needed.</li>
  <li><strong>Searching or sorting records:</strong> In college exams, you can sort an array of structs by marks simply by swapping entire <code>struct Student</code> elements with a single <code>temp = cls[j]; cls[j] = cls[j+1]; cls[j+1] = temp;</code>!</li>
  <li><strong>Pointer notation equivalence:</strong> Writing <code>(cls + i)-&gt;marks</code> accesses the exact same RAM slot as <code>cls[i].marks</code>.</li>
  <li><strong>Bounds checking:</strong> Just like regular 1D arrays, valid indices for <code>cls[2]</code> are strictly <code>0</code> and <code>1</code>; accessing <code>cls[2]</code> reads past the end of the struct array.</li>
</ul>
<p>Notice in our RAM Memory X-Ray View how <code>cls[0]</code> and <code>cls[1]</code> pack seamlessly back-to-back in memory. Practice combining struct arrays with <code>for</code> loops to compute class averages, find the topper student, or search by roll number—these three variations cover almost every college practical exam prompt.</p>
""".strip(),
                "bengali_explanation": """
<p>একজন ছাত্রের তথ্যের জন্য একটি <code>struct</code> যথেষ্ট, কিন্তু পুরো ক্লাসের ৬০ জন ছাত্রের তথ্য রাখতে হলে <strong>Array of Structures</strong> ব্যবহার করতে হয়, যেমন <code>struct Student cls[2]</code>। এটি অনেকটা এক্সেল টেবিল বা ডাটাবেসের মতো কাজ করে, যেখানে প্রতিটি ইনডেক্সে (<code>cls[0]</code>, <code>cls[1]</code>) একটি সম্পূর্ণ ছাত্রের ফোল্ডার থাকে। মেমোরিতে এগুলো পাশাপাশি বসে—প্রথম ছাত্রের <code>roll</code> ও <code>marks</code> শেষ হলেই দ্বিতীয় ছাত্রের তথ্য শুরু হয়। অ্যাক্সেস করার সঠিক নিয়ম হলো <code>cls[i].marks</code>; ভুল করে <code>cls.marks[i]</code> লিখলে কম্পাইলার এরর দেবে। এছাড়া একটি সম্পূর্ণ স্ট্রাক্ট ভ্যারিয়েবল অন্যটিতে কপি করতে চাইলে সরাসরি <code>temp = cls[i];</code> লেখা যায় এবং খুব সহজে সর্টিং করা যায়।</p>
""".strip(),
                "viva_questions": [
                    {"question": "What is the correct syntax to access the marks of the 3rd student in struct Student cls[10]?", "answer": "cls[2].marks (using 0-based indexing first on the array, then the dot operator)."},
                    {"question": "How is an array of structures laid out in RAM?", "answer": "All fields of element 0 sit contiguously, followed immediately in RAM by all fields of element 1, and so on."},
                    {"question": "Can we assign one struct variable directly to another of the same type (s2 = s1)?", "answer": "Yes! Unlike raw arrays, C supports direct member-by-member assignment between two variables of the exact same struct type."},
                ],
            },
            {
                "title": "Union vs Structure Memory Sharing",
                "slug": "union-vs-structure-memory-sharing",
                "content_type": "Concept",
                "order": 3,
                "meta_description": "See how a C union shares the exact same RAM address (0x1000) across all fields, unlike a struct that allocates separate boxes.",
                "c_code_snippet": (
                    "#include <stdio.h>\n"
                    "\n"
                    "union Data {\n"
                    "    int id;\n"
                    "    char tag;\n"
                    "};\n"
                    "\n"
                    "int main() {\n"
                    "    union Data d;\n"
                    "    d.id = 65;\n"
                    "    printf(\"id=%d tag=%c\\n\", d.id, d.tag);\n"
                    "    d.tag = 'B';\n"
                    "    printf(\"tag=%c (size=%zu)\\n\", d.tag, sizeof(d));\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 9, "union Data d allocates ONLY max(sizeof(int), sizeof(char)) = 4 bytes at 0x1000.", [blk("0x1000", "d (shared)", "?", "union")], ""),
                        step(2, 10, "d.id = 65 writes integer 65 into shared RAM address 0x1000.", [blk("0x1000", "d.id / d.tag", "65 ('A')", "union")], ""),
                        step(3, 11, "Because d.id and d.tag share 0x1000, reading d.tag interprets 65 as ASCII 'A'!", [blk("0x1000", "d.id / d.tag", "65 ('A')", "union")], "id=65 tag=A"),
                        step(4, 12, "d.tag = 'B' (66) overwrites the low byte at 0x1000!", [blk("0x1000", "d.id / d.tag", "'B' (66)", "union")], "id=65 tag=A"),
                        step(5, 13, "Prints tag=B and sizeof(d)=4 (not 5!).", [blk("0x1000", "d.id / d.tag", "'B' (66)", "union")], "id=65 tag=A\ntag=B (size=4)"),
                    ]
                },
                "english_explanation": """
<h2>Unions vs. Structures: Shared RAM Memory in C</h2>
<p>Syntactically, a <code>union</code> looks almost identical to a <code>struct</code>. Yet inside computer RAM, their behavior is completely opposite. While a <code>struct</code> gives every member its own separate memory slot, a <strong><code>union</code> forces all members to share the exact same starting RAM address</strong> (<code>0x1000</code>)!</p>
<h3>Real-Life Analogy: One Whiteboard vs. Multiple Sticky Notes</h3>
<p>A <code>struct</code> is a desk with two separate sticky notes—writing on one never erases the other. A <code>union</code> is a single shared whiteboard: only <em>one</em> value can live on it reliably at any given moment. Writing a new member overwrites the previous member's bytes.</p>
<h3>Size, RAM Walkthrough &amp; Memory Rules</h3>
<ul>
  <li><strong>Total size:</strong> <code>sizeof(union)</code> equals the size of its <strong>largest member</strong> (here <code>max(4, 1) = 4 bytes</code>), rather than the sum of all members.</li>
  <li><strong>Live trace:</strong> Setting <code>d.id = 65;</code> writes <code>65</code> at <code>0x1000</code>, so reading <code>d.tag</code> interprets that exact same low byte as ASCII <code>'A'</code>! Then assigning <code>d.tag = 'B';</code> overwrites <code>0x1000</code> with <code>66</code>.</li>
  <li><strong>Why unions exist:</strong> Used heavily in embedded systems, network packet parsers, and OS kernels where a variable may hold either an integer ID <em>or</em> a character code at different times, saving precious RAM.</li>
</ul>
<h3>Common College Exam Mistakes</h3>
<ul>
  <li><strong>Reading two union members as independent values:</strong> Writing <code>d.id = 65; d.tag = 'B';</code> and expecting <code>d.id</code> to remain <code>65</code> fails because both occupy address <code>0x1000</code>.</li>
  <li><strong>Initializing multiple union members at declaration:</strong> <code>union Data d = {65, 'B'};</code> is invalid—only the first member can be initialized with braces!</li>
  <li><strong>Tagged union pattern:</strong> In real C software, developers pair a <code>union</code> with an <code>enum</code> tag inside an outer <code>struct</code> so the program always remembers which union field is currently active.</li>
  <li><strong>Exam comparison summary:</strong> Remember the golden rule: <em>struct = separate RAM boxes (all active)</em>, <em>union = single shared RAM box (one active at a time)</em>.</li>
</ul>
<p>When external examiners ask you to write the difference between a <code>struct</code> and a <code>union</code>, include a tiny RAM diagram showing shared address <code>0x1000</code> and give the <code>sizeof()</code> comparison—that visual clarity always secures full credit in both theory and practical lab exams.</p>
""".strip(),
                "bengali_explanation": """
<p>দেখতে <code>struct</code>-এর মতো হলেও মেমোরি ব্যবহারের দিক থেকে <strong>Union</strong> সম্পূর্ণ আলাদা। <code>struct</code>-এ প্রতিটি সদস্যের জন্য আলাদা আলাদা RAM ঘর তৈরি হয়, কিন্তু <code>union</code>-এ সব সদস্য <strong>একই মেমোরি ঠিকানা (যেমন <code>0x1000</code>)</strong> ভাগাভাগি করে ব্যবহার করে! তাই একটি ইউনিয়নের মোট সাইজ হয় তার সবচেয়ে বড় সদস্যের সাইজের সমান (এখানে ৪ বাইট)। এর ফলে একসাথে শুধু একটি সদস্যের মানই সঠিকভাবে রাখা যায়—নতুন একটি সদস্যে মান বসালে আগের সদস্যের মানটি মুছে বা বদলে যায় (যেমন <code>d.tag = 'B'</code> দিলে <code>0x1000</code> ওভাররাইট হয়)। এমবেডেড সিস্টেম ও নেটওয়ার্কিং প্রোগ্রামিংয়ে মেমোরি বাঁচানোর জন্য এবং কম জায়গায় বিভিন্ন ডেটা রাখতে ইউনিয়ন ব্যবহার করা হয়।</p>
""".strip(),
                "viva_questions": [
                    {"question": "What is the primary memory difference between a struct and a union?", "answer": "In a struct, every member has its own separate RAM location (size is sum + padding). In a union, all members share the exact same RAM address (size equals the largest member)."},
                    {"question": "How many members of a union can hold valid independent values at the same time?", "answer": "Only one member at a time, because writing to another member overwrites the shared memory bytes."},
                    {"question": "If a union contains char c (1B), int i (4B), and double d (8B), what is sizeof(union)?", "answer": "8 bytes, which is the size of its largest member (double)."},
                ],
            },
            {
                "title": "Enum & Typedef",
                "slug": "enum-and-typedef",
                "content_type": "Concept",
                "order": 4,
                "meta_description": "Write cleaner C code with enum named integer constants and typedef type aliases; see how enum values map to integers in RAM.",
                "c_code_snippet": (
                    "#include <stdio.h>\n"
                    "\n"
                    "typedef unsigned int uint;\n"
                    "enum Level { LOW = 1, MEDIUM, HIGH };\n"
                    "\n"
                    "int main() {\n"
                    "    enum Level lvl = HIGH;\n"
                    "    uint score = 95;\n"
                    "    printf(\"Level=%d Score=%u\\n\", lvl, score);\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 4, "enum Level assigns compile-time constants: LOW=1, MEDIUM=2, HIGH=3.", [], ""),
                        step(2, 7, "enum Level lvl stores integer 3 (HIGH) at RAM address 0x1000.", [blk("0x1000", "lvl", "3", "enum")], ""),
                        step(3, 8, "typedef alias 'uint' creates an unsigned int score = 95 at 0x1004.", [blk("0x1000", "lvl", "3", "enum"), blk("0x1004", "score", "95", "uint")], ""),
                        step(4, 9, "printf() prints Level=3 Score=95.", [blk("0x1000", "lvl", "3", "enum"), blk("0x1004", "score", "95", "uint")], "Level=3 Score=95"),
                    ]
                },
                "english_explanation": """
<h2>Cleaner, Self-Documenting Code with <code>enum</code> and <code>typedef</code></h2>
<p>Magic numbers like <code>status = 2;</code> make C programs confusing to maintain. Two simple keywords—<strong><code>enum</code></strong> (Enumeration) and <strong><code>typedef</code></strong> (Type Definition)—replace cryptic numbers and verbose declarations with readable, self-documenting names without adding any runtime RAM overhead.</p>
<h3>Real-Life Analogy: Named Traffic Signals &amp; Nicknames</h3>
<p>An <code>enum</code> replaces raw numbers (<code>0, 1, 2</code>) with meaningful names (<code>RED, YELLOW, GREEN</code>) while still storing compact integers in RAM. Meanwhile, <code>typedef</code> gives a long type like <code>struct Student</code> or <code>unsigned int</code> a crisp nickname like <code>Student</code> or <code>uint</code>.</p>
<h3>How <code>enum</code> Auto-Numbering &amp; <code>typedef</code> Work</h3>
<ul>
  <li>By default, the first enumerator starts at <code>0</code>, and each subsequent item increments by <code>1</code>.</li>
  <li>If you explicitly set <code>LOW = 1</code>, then <code>MEDIUM</code> automatically becomes <code>2</code> and <code>HIGH</code> becomes <code>3</code>.</li>
  <li>In RAM, <code>lvl</code> (<code>0x1000</code>) simply stores integer <code>3</code>, and <code>score</code> (<code>0x1004</code>) uses the <code>typedef</code> alias <code>uint</code> (which compiles identically to <code>unsigned int</code>).</li>
</ul>
<h3>Common College Exam Mistakes</h3>
<ul>
  <li><strong>Confusing <code>typedef</code> vs. <code>#define</code>:</strong> <code>#define</code> is a dumb text preprocessor substitution, whereas <code>typedef</code> is a true compiler-level type alias (important for pointer declarations like <code>typedef int* IntPtr;</code>, where <code>IntPtr a, b;</code> makes <em>both</em> pointers!).</li>
  <li><strong>Expecting <code>printf("%s", lvl)</code> to print <code>"HIGH"</code>:</strong> Enums store integers, not strings—always print with <code>%d</code>.</li>
  <li><strong>Trying to reassign an enum constant:</strong> Writing <code>HIGH = 10;</code> inside <code>main()</code> fails because enumerators are read-only compile-time constants.</li>
  <li><strong>Duplicate values across enumerators:</strong> Two different enum names (e.g., <code>OFF = 0, DISABLED = 0</code>) are allowed to share the same integer value, though names within the same scope must stay unique.</li>
  <li><strong>Clean switch-case pairing:</strong> Combining <code>enum</code> with <code>switch</code> makes state machines and menu programs effortless to read and verify in college projects.</li>
</ul>
<p>Think of <code>enum</code> and <code>typedef</code> as readability multipliers: neither adds extra RAM bytes or slows down CPU execution, yet both turn cryptic code into clear, self-documenting C programs. In semester exams, using <code>typedef struct { ... } Student;</code> is also a great time-saver when writing linked-list, binary tree, stack, or student-record code by hand cleanly and consistently.</p>
""".strip(),
                "bengali_explanation": """
<p>কোডকে পরিষ্কার ও সহজে বোঝার উপযোগী করতে সি ভাষায় <strong>Enum</strong> এবং <strong>Typedef</strong> ব্যবহৃত হয়। <code>enum</code>-এর মাধ্যমে পূর্ণ সংখ্যাগুলোর (যেমন ১, ২, ৩) বদলে অর্থবহ নাম (যেমন <code>LOW, MEDIUM, HIGH</code>) দেওয়া যায়। শুরুতে মান না দিলে প্রথমটি <code>0</code> থেকে শুরু হয়, আর <code>LOW = 1</code> লিখলে পরেরগুলো স্বয়ংক্রিয়ভাবে ২, ৩ হয়ে যায়। তবে RAM-এ এগুলো পূর্ণ সংখ্যা হিসেবেই জমা থাকে এবং <code>%d</code> দিয়ে প্রিন্ট করতে হয়। অন্যদিকে <code>typedef</code> কোনো বড় ডেটা টাইপের (যেমন <code>unsigned int</code> বা <code>struct Student</code>) একটি ছোট ডাকনাম তৈরি করে, যাতে কোডে বারবার বড় নাম লিখতে না হয় এবং প্রোগ্রাম পড়তে অনেক সহজ ও সুন্দর হয়।</p>
""".strip(),
                "viva_questions": [
                    {"question": "What is the default starting value of the first constant in a C enum?", "answer": "0, and each subsequent constant increments by 1 unless explicitly assigned a different integer."},
                    {"question": "What is the difference between typedef and #define?", "answer": "typedef is processed by the compiler to create real type aliases (and respects scope), whereas #define is a preprocessor macro performing blind text replacement."},
                    {"question": "How is typedef commonly combined with struct in C?", "answer": "typedef struct { int roll; } Student; allows declaring variables simply as Student s1; without repeating the struct keyword."},
                ],
            },
        ],
    },
    {
        "title": "Dynamic Memory Allocation & File Handling",
        "slug": "dynamic-memory-and-file-handling",
        "order": 8,
        "description": "Allocate flexible heap memory with malloc, calloc, realloc, and free, read/write disk files with FILE*, and parse CLI arguments.",
        "topics": [
            {
                "title": "Dynamic Memory (malloc & calloc)",
                "slug": "dynamic-memory-malloc-and-calloc",
                "content_type": "Concept",
                "order": 1,
                "meta_description": "Visualize Heap memory allocation in C using malloc() and calloc()! Compare garbage vs zero initialization with live pointer arrows.",
                "c_code_snippet": (
                    "#include <stdio.h>\n"
                    "#include <stdlib.h>\n"
                    "\n"
                    "int main() {\n"
                    "    int *p = (int*)malloc(2 * sizeof(int));\n"
                    "    int *q = (int*)calloc(2, sizeof(int));\n"
                    "    p[0] = 42;\n"
                    "    printf(\"p[0]=%d q[0]=%d\\n\", p[0], q[0]);\n"
                    "    free(p); free(q);\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 5, "malloc(8) allocates 8 uninitialized bytes on the Heap (0x5000) and stores its base address in stack pointer p.", [blk("0x1000", "p", "0x5000", "int*", "0x5000"), blk("0x5000", "heap p[0]", "?", "heap int"), blk("0x5004", "heap p[1]", "?", "heap int")], ""),
                        step(2, 6, "calloc(2, 4) allocates 8 bytes on the Heap (0x5020) and zeroes every bit to 0!", [blk("0x1000", "p", "0x5000", "int*", "0x5000"), blk("0x1008", "q", "0x5020", "int*", "0x5020"), blk("0x5000", "heap p[0]", "?", "heap int"), blk("0x5020", "heap q[0]", "0", "heap int")], ""),
                        step(3, 7, "p[0] = 42 writes 42 into heap block 0x5000 via pointer p.", [blk("0x1000", "p", "0x5000", "int*", "0x5000"), blk("0x1008", "q", "0x5020", "int*", "0x5020"), blk("0x5000", "heap p[0]", "42", "heap int"), blk("0x5020", "heap q[0]", "0", "heap int")], ""),
                        step(4, 8, "printf() prints p[0]=42 and zero-initialized q[0]=0.", [blk("0x1000", "p", "0x5000", "int*", "0x5000"), blk("0x1008", "q", "0x5020", "int*", "0x5020"), blk("0x5000", "heap p[0]", "42", "heap int"), blk("0x5020", "heap q[0]", "0", "heap int")], "p[0]=42 q[0]=0"),
                        step(5, 9, "free(p) and free(q) release Heap blocks back to the OS.", [blk("0x1000", "p", "freed", "int*"), blk("0x1008", "q", "freed", "int*")], "p[0]=42 q[0]=0"),
                    ]
                },
                "english_explanation": """
<h2>Runtime Heap Allocation with <code>malloc()</code> and <code>calloc()</code></h2>
<p>Regular arrays like <code>int arr[100]</code> have a fixed compile-time size allocated on the <strong>Stack</strong>. What if you do not know how many records a user will enter until the program runs? Dynamic Memory Allocation (via <code>&lt;stdlib.h&gt;</code>) lets you request exact memory blocks at runtime from the <strong>Heap</strong>—returning a pointer to the newly allocated memory.</p>
<h3>Real-Life Analogy: Booking Hotel Rooms on Demand</h3>
<p>Static stack arrays are like buying a fixed 5-bedroom house before knowing how many guests will arrive. Dynamic heap allocation is like booking exact hotel rooms at check-in (<code>malloc</code> gives you an uncleaned room with leftover bits; <code>calloc</code> cleans and resets every room to zero first).</p>
<h3>Comparing <code>malloc()</code> vs. <code>calloc()</code> &amp; RAM Walkthrough</h3>
<p>In our visualizer, watch the Stack-to-Heap pointer arrows: <code>p</code> on the Stack (<code>0x1000</code>) points to Heap address <code>0x5000</code> (uninitialized <code>?</code> until <code>p[0] = 42</code>), whereas <code>q</code> (<code>0x1008</code>) points to Heap address <code>0x5020</code>, which <code>calloc()</code> already zeroed to <code>0</code>!</p>
<ul>
  <li><strong>Arguments:</strong> <code>malloc(total_bytes)</code> takes 1 argument (total bytes), while <code>calloc(count, size_each)</code> takes 2 arguments.</li>
  <li><strong>Initialization:</strong> <code>malloc</code> leaves random garbage values in RAM; <code>calloc</code> initializes every byte to <code>0</code> (making it slightly slower on huge blocks).</li>
  <li><strong>Return on failure:</strong> Both return <code>NULL</code> if RAM is exhausted—always check <code>if (p == NULL)</code> before dereferencing!</li>
</ul>
<h3>Common College Exam Mistakes</h3>
<ul>
  <li><strong>Forgetting <code>&lt;stdlib.h&gt;</code> or <code>sizeof(int)</code>:</strong> Hardcoding <code>malloc(2 * 4)</code> breaks portability; always multiply by <code>sizeof(type)</code>.</li>
  <li><strong>Forgetting <code>free()</code>:</strong> Unlike stack variables, heap blocks stay reserved until you call <code>free()</code> or the program exits.</li>
  <li><strong>Zero-byte allocation edge case:</strong> Passing <code>0</code> to <code>malloc(0)</code> returns either <code>NULL</code> or a unique pointer that must not be dereferenced—always validate <code>n &gt; 0</code> from user input first.</li>
  <li><strong>Casting in C vs. C++:</strong> While <code>malloc()</code> returns <code>void*</code> (implicitly convertible in C), adding <code>(int*)</code> keeps your code clean and compatible across strict university compilers.</li>
</ul>
<p>Dynamic memory allocation is a cornerstone of Data Structures labs. Whenever you build linked lists, dynamic arrays, or binary search trees, <code>malloc()</code> and <code>calloc()</code> allocate each node on the Heap while pointers on the Stack connect them together seamlessly—making memory grow flexibly to match real user input at runtime.</p>
""".strip(),
                "bengali_explanation": """
<p>সাধারণ অ্যারে তৈরির সময়ই সাইজ নির্দিষ্ট করে দিতে হয়, যা প্রোগ্রাম চলার সময় বদলানো যায় না। কিন্তু রান-টাইমে (Runtime) প্রয়োজন অনুযায়ী মেমোরি নেওয়ার জন্য <strong>Dynamic Memory Allocation</strong> ব্যবহৃত হয়, যা স্ট্যাকের বদলে <strong>Heap</strong> মেমোরি থেকে জায়গা দেয়। এর জন্য <code>&lt;stdlib.h&gt;</code> হেডারে <code>malloc()</code> এবং <code>calloc()</code> ফাংশন রয়েছে। এদের মূল পার্থক্য হলো: <code>malloc(total_bytes)</code> ১টি আর্গুমেন্ট নেয় এবং মেমোরিতে গারবেজ (Garbage) মান রাখে; কিন্তু <code>calloc(count, size)</code> ২টি আর্গুমেন্ট নেয় এবং সব ঘর শূন্য (<code>0</code>) দিয়ে পরিষ্কার করে দেয়। জায়গা না পেলে উভয়েই <code>NULL</code> রিটার্ন করে, আর ব্যবহার শেষে অবশ্যই <code>free()</code> দিয়ে মেমোরি ছেড়ে দিতে হয় যাতে কোনো মেমোরি নষ্ট না হয়।</p>
""".strip(),
                "viva_questions": [
                    {"question": "State two main differences between malloc() and calloc().", "answer": "malloc(bytes) takes one argument and leaves memory uninitialized (garbage), whereas calloc(n, size) takes two arguments and initializes all bytes to 0."},
                    {"question": "In which RAM segment are malloc/calloc blocks allocated, and where is the pointer variable stored?", "answer": "The dynamically allocated block lives on the Heap, while the local pointer variable holding its address lives on the Stack."},
                    {"question": "What do malloc() and calloc() return if the system runs out of memory?", "answer": "They return a NULL pointer."},
                ],
            },
            {
                "title": "realloc & free (Preventing Memory Leaks)",
                "slug": "realloc-and-free-preventing-memory-leaks",
                "content_type": "Lab Program",
                "order": 2,
                "meta_description": "Learn how realloc() resizes heap memory in C and how free() plus NULL assignment prevent memory leaks and dangling pointers.",
                "c_code_snippet": (
                    "#include <stdio.h>\n"
                    "#include <stdlib.h>\n"
                    "\n"
                    "int main() {\n"
                    "    int *arr = (int*)malloc(1 * sizeof(int));\n"
                    "    arr[0] = 10;\n"
                    "    arr = (int*)realloc(arr, 2 * sizeof(int));\n"
                    "    arr[1] = 20;\n"
                    "    printf(\"%d %d\\n\", arr[0], arr[1]);\n"
                    "    free(arr);\n"
                    "    arr = NULL;\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 5, "malloc(4) allocates 1 int on the Heap at 0x5000.", [blk("0x1000", "arr", "0x5000", "int*", "0x5000"), blk("0x5000", "arr[0]", "?", "heap int")], ""),
                        step(2, 6, "arr[0] = 10 stores 10 at Heap address 0x5000.", [blk("0x1000", "arr", "0x5000", "int*", "0x5000"), blk("0x5000", "arr[0]", "10", "heap int")], ""),
                        step(3, 7, "realloc(arr, 8) grows allocation to 2 ints (0x5000..0x5007) preserving arr[0]=10!", [blk("0x1000", "arr", "0x5000", "int*", "0x5000"), blk("0x5000", "arr[0]", "10", "heap int"), blk("0x5004", "arr[1]", "?", "heap int")], ""),
                        step(4, 8, "arr[1] = 20 stores 20 in the newly expanded slot 0x5004.", [blk("0x1000", "arr", "0x5000", "int*", "0x5000"), blk("0x5000", "arr[0]", "10", "heap int"), blk("0x5004", "arr[1]", "20", "heap int")], ""),
                        step(5, 9, "printf() outputs 10 20.", [blk("0x1000", "arr", "0x5000", "int*", "0x5000"), blk("0x5000", "arr[0]", "10", "heap int"), blk("0x5004", "arr[1]", "20", "heap int")], "10 20"),
                        step(6, 11, "free(arr) releases the Heap block and arr = NULL prevents a dangling pointer.", [blk("0x1000", "arr", "NULL", "int*")], "10 20"),
                    ]
                },
                "english_explanation": """
<h2>Resizing Heap Memory with <code>realloc()</code> &amp; Eliminating Memory Leaks</h2>
<p>Suppose you allocated space for 1 item using <code>malloc()</code>, and later need room for 2 items without losing the original data. Calling <strong><code>realloc(ptr, new_size_bytes)</code></strong> resizes an existing heap block—preserving old contents and even moving the block to a larger contiguous heap region if needed.</p>
<h3>Real-Life Analogy: Expanding a Restaurant Table</h3>
<p>If more friends arrive, <code>realloc()</code> either adds an extra chair to your current table or moves your whole group (preserving all existing plates!) to a bigger table across the room. Calling <code>free(arr)</code> at the end is paying the bill and clearing the table; setting <code>arr = NULL;</code> ensures nobody tries to sit at an already-cleared reservation (a <strong>dangling pointer</strong>).</p>
<h3>Memory Leaks vs. Dangling Pointers &amp; RAM Walkthrough</h3>
<p>In our visualizer, <code>arr</code> (<code>0x1000</code>) initially points to a 4-byte Heap block at <code>0x5000</code> holding <code>10</code>. When <code>realloc(arr, 2 * sizeof(int))</code> runs, the allocation expands to 8 bytes (<code>0x5000..0x5007</code>) while preserving <code>arr[0] = 10</code> intact. Finally, <code>free(arr); arr = NULL;</code> returns the heap memory and safely clears the arrow.</p>
<ul>
  <li><strong>Memory Leak:</strong> Forgetting to call <code>free()</code> (or overwriting the only pointer to a heap block before freeing it) leaves unreachable RAM locked up until the program terminates.</li>
  <li><strong>Dangling Pointer:</strong> A pointer that still holds an address (<code>0x5000</code>) <em>after</em> <code>free(arr)</code> was called. Setting <code>arr = NULL;</code> right after <code>free(arr);</code> eliminates this bug.</li>
</ul>
<h3>Common College Exam Mistakes</h3>
<ul>
  <li><strong>Assigning <code>arr = realloc(arr, ...);</code> blindly in production:</strong> If <code>realloc</code> fails and returns <code>NULL</code>, overwriting <code>arr</code> loses the pointer to the original block, causing a leak; using a temporary pointer <code>int *tmp = realloc(...)</code> is best practice.</li>
  <li><strong>Double free error:</strong> Calling <code>free(arr)</code> twice on a non-NULL pointer corrupts the heap allocator; setting <code>arr = NULL;</code> prevents this because <code>free(NULL)</code> is safely a no-op!</li>
  <li><strong>Special edge cases of <code>realloc()</code>:</strong> Remember for viva that <code>realloc(NULL, size)</code> behaves just like <code>malloc(size)</code>, and shrinking a block truncates trailing elements beyond the new size.</li>
</ul>
<p>Step through our RAM Memory X-Ray View to watch the full Heap lifecycle: allocation at <code>0x5000</code>, seamless expansion to <code>0x5000..0x5007</code> without losing <code>10</code>, and safe teardown with <code>free(arr); arr = NULL;</code>.</p>
""".strip(),
                "bengali_explanation": """
<p><code>malloc()</code> বা <code>calloc()</code> দিয়ে নেওয়া মেমোরি যদি পরে ছোট বা বড় করার দরকার হয়, তখন <strong><code>realloc()</code></strong> ব্যবহার করা হয়। এটি আগের ডেটা ঠিক রেখেই মেমোরি ব্লকের আকার বদলে দেয় (যেমন এখানে ১টি ইন্টিজার থেকে ২টি ইন্টিজারের জায়গা নেওয়া হয়েছে)। আর ডাইনামিক মেমোরির কাজ শেষ হলে অবশ্যই <code>free(arr);</code> দিয়ে তা ফিরিয়ে দিতে হয়। যদি <code>free()</code> না করা হয়, তবে সেই মেমোরি নষ্ট হয়ে পড়ে থাকে—যাকে <strong>Memory Leak</strong> বলে। আবার <code>free()</code> করার পরেও পয়েন্টারটি পুরোনো ঠিকানা ধরে রাখলে তাকে <strong>Dangling Pointer</strong> বলে; এই ঝুঁকি এড়াতেই <code>free(arr);</code>-এর ঠিক পরে <code>arr = NULL;</code> লিখে দেওয়া উচিত এবং একই ব্লকে দুবার <code>free()</code> কখনোই করা যাবে না।</p>
""".strip(),
                "viva_questions": [
                    {"question": "What is a memory leak in C and how do you prevent it?", "answer": "A memory leak happens when dynamically allocated heap memory is never released with free() or its pointer is lost; prevent it by pairing every malloc/calloc with free()."},
                    {"question": "What is a dangling pointer and why do we set ptr = NULL after free(ptr)?", "answer": "A dangling pointer still points to freed RAM memory; setting ptr = NULL guarantees you cannot accidentally dereference invalid freed memory."},
                    {"question": "Does realloc() preserve existing data when growing a heap block?", "answer": "Yes, realloc() preserves existing bytes up to the smaller of the old and new sizes."},
                ],
            },
            {
                "title": "File Handling (fopen, fprintf, fscanf)",
                "slug": "file-handling-fopen-fprintf-fscanf",
                "content_type": "Lab Program",
                "order": 3,
                "meta_description": "Learn C File I/O with FILE* pointers, fopen(\"w\"/\"r\"), fprintf, fscanf, and fclose, visualized with RAM variables and disk output.",
                "c_code_snippet": (
                    "#include <stdio.h>\n"
                    "\n"
                    "int main() {\n"
                    "    FILE *fp = fopen(\"data.txt\", \"w\");\n"
                    "    if (fp == NULL) return 1;\n"
                    "    fprintf(fp, \"%d\\n\", 95);\n"
                    "    fclose(fp);\n"
                    "    fp = fopen(\"data.txt\", \"r\");\n"
                    "    int val = 0;\n"
                    "    fscanf(fp, \"%d\", &val);\n"
                    "    printf(\"Read from file: %d\\n\", val);\n"
                    "    fclose(fp);\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 4, "fopen(\"data.txt\", \"w\") creates a FILE stream struct at 0x8000 and links stack pointer fp.", [blk("0x1000", "fp", "0x8000", "FILE*", "0x8000"), blk("0x8000", "FILE (w)", "data.txt", "FILE")], ""),
                        step(2, 6, "fprintf(fp, \"%d\\n\", 95) writes '95' into the file buffer for data.txt.", [blk("0x1000", "fp", "0x8000", "FILE*", "0x8000"), blk("0x8000", "FILE (w)", "buf: \"95\"", "FILE")], ""),
                        step(3, 7, "fclose(fp) flushes buffered bytes to disk and releases the write FILE stream.", [blk("0x1000", "fp", "closed", "FILE*")], ""),
                        step(4, 8, "Re-opens data.txt in read mode (\"r\") at 0x8040.", [blk("0x1000", "fp", "0x8040", "FILE*", "0x8040"), blk("0x8040", "FILE (r)", "data.txt", "FILE")], ""),
                        step(5, 10, "fscanf(fp, \"%d\", &val) reads 95 from disk into val (0x1008).", [blk("0x1000", "fp", "0x8040", "FILE*", "0x8040"), blk("0x8040", "FILE (r)", "data.txt", "FILE"), blk("0x1008", "val", "95", "int")], ""),
                        step(6, 11, "printf() prints Read from file: 95, then fclose(fp) closes the stream.", [blk("0x1000", "fp", "closed", "FILE*"), blk("0x1008", "val", "95", "int")], "Read from file: 95"),
                    ]
                },
                "english_explanation": """
<h2>Persistent Disk Storage with C File Handling</h2>
<p>Everything stored in RAM variables disappears the instant your C program terminates because RAM is volatile memory. To save student marks, logs, or settings permanently on a hard drive or SSD, C provides standard file streams via a <strong><code>FILE *</code> pointer</strong> in <code>&lt;stdio.h&gt;</code>.</p>
<h3>Real-Life Analogy: Opening, Writing, and Closing a Notebook</h3>
<p>Calling <code>fopen("data.txt", "w")</code> is like opening a notebook with a pen; <code>fprintf()</code> writes notes onto the page; <code>fclose(fp)</code> saves and closes the cover so nothing gets lost. Later, opening it in read mode (<code>"r"</code>) lets <code>fscanf()</code> read the numbers back into RAM.</p>
<h3>Common File Modes &amp; RAM-to-Disk Walkthrough</h3>
<p>Watch how <code>fp</code> on the Stack points to a <code>FILE</code> control structure (<code>0x8000</code>) in write mode. <code>fprintf()</code> writes <code>95</code> into the stream buffer, and <code>fclose(fp)</code> flushes it safely to disk. Re-opening with <code>"r"</code> creates a read stream (<code>0x8040</code>) so <code>fscanf()</code> can load <code>95</code> back into <code>val</code> at <code>0x1008</code>.</p>
<ul>
  <li><code>"r"</code>: Read existing file (returns <code>NULL</code> if file does not exist).</li>
  <li><code>"w"</code>: Write mode (creates new file, or <strong>erases</strong> existing file content!).</li>
  <li><code>"a"</code>: Append mode (writes at the end without erasing existing lines).</li>
</ul>
<h3>Common College Exam Mistakes</h3>
<ul>
  <li><strong>Skipping the <code>if (fp == NULL)</code> check:</strong> Reading from a missing file returns <code>NULL</code>; passing <code>NULL</code> to <code>fscanf()</code> crashes immediately.</li>
  <li><strong>Forgetting <code>fclose(fp)</code>:</strong> Leaving files open can prevent buffered writes from flushing to disk before reading them back.</li>
  <li><strong>Opening a file in <code>"w"</code> mode by mistake when adding records:</strong> Always use <code>"a"</code> if you want to keep old data intact!</li>
  <li><strong>Text vs. Binary files:</strong> Adding <code>b</code> (such as <code>"rb"</code> or <code>"wb"</code>) with <code>fread()</code> and <code>fwrite()</code> stores raw struct bytes directly on disk without text formatting overhead.</li>
  <li><strong>Detecting End of File (<code>EOF</code>):</strong> In lab loops reading unknown line counts, check <code>while (fscanf(fp, "%d", &amp;val) == 1)</code> or <code>feof(fp)</code> carefully.</li>
</ul>
<p>Remember this three-step file workflow for every college lab exam: <strong>Open</strong> with <code>fopen()</code> (always checking for <code>NULL</code>), <strong>Process</strong> using <code>fprintf()</code> / <code>fscanf()</code> / <code>fgetc()</code>, and <strong>Close</strong> cleanly with <code>fclose()</code> so your saved data persists safely on disk.</p>
""".strip(),
                "bengali_explanation": """
<p>RAM মেমোরি হলো অস্থায়ী—প্রোগ্রাম বন্ধ হলেই সব ভ্যারিয়েবলের মান মুছে যায়। ডেটা স্থায়ীভাবে হার্ডডিস্কে সেভ করে রাখতে সি ভাষায় <strong>File Handling</strong> ব্যবহৃত হয়। এর জন্য প্রথমে <code>FILE *fp</code> পয়েন্টার নিয়ে <code>fopen("data.txt", "w")</code> দিয়ে ফাইল খুলতে হয়। এখানে <code>"w"</code> মানে নতুন করে লেখা (Write, যা পুরোনো ডেটা মুছে দেয়), <code>"r"</code> মানে পড়া (Read) এবং <code>"a"</code> মানে আগের লেখার শেষে নতুন লেখা যোগ করা (Append)। <code>fprintf()</code> দিয়ে ফাইলে লেখা হয় এবং <code>fscanf()</code> দিয়ে ফাইল থেকে ডেটা পড়া হয়। কাজ শেষে অবশ্যই <code>fclose(fp)</code> দিয়ে ফাইল বন্ধ করতে হয় এবং ফাইল না থাকলে <code>fp == NULL</code> হয় কি না তা যাচাই করা জরুরি।</p>
""".strip(),
                "viva_questions": [
                    {"question": "What is the difference between \"w\" and \"a\" file opening modes in fopen()?", "answer": "\"w\" truncates (erases) any existing file content and starts from the beginning, whereas \"a\" preserves existing content and appends new writes at the end."},
                    {"question": "Why is it critical to call fclose(fp) after writing to a file?", "answer": "fclose() flushes any remaining buffered data in RAM onto disk and releases the OS file descriptor."},
                    {"question": "What does fopen(\"missing.txt\", \"r\") return if the file does not exist?", "answer": "It returns NULL, which is why you must always check if (fp == NULL) before reading."},
                ],
            },
            {
                "title": "Command Line Arguments",
                "slug": "command-line-arguments-argc-argv",
                "content_type": "Concept",
                "order": 4,
                "meta_description": "Understand int main(int argc, char *argv[]) in C! See how terminal arguments populate argv[0], argv[1] and convert strings via atoi().",
                "c_code_snippet": (
                    "#include <stdio.h>\n"
                    "#include <stdlib.h>\n"
                    "\n"
                    "int main(int argc, char *argv[]) {\n"
                    "    // Simulated command: ./app 15 25\n"
                    "    int x = atoi(argv[1]);\n"
                    "    int y = atoi(argv[2]);\n"
                    "    printf(\"argc=%d sum=%d\\n\", argc, x + y);\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 4, "OS passes argc=3 and argv array of string pointers: [\"./app\", \"15\", \"25\"].", [blk("0x1000", "argc", "3", "int"), blk("0x1008", "argv[0]", "\"./app\"", "char*"), blk("0x1010", "argv[1]", "\"15\"", "char*"), blk("0x1018", "argv[2]", "\"25\"", "char*")], ""),
                        step(2, 6, "atoi(argv[1]) converts string \"15\" into integer 15 stored in x (0x1020).", [blk("0x1000", "argc", "3", "int"), blk("0x1010", "argv[1]", "\"15\"", "char*"), blk("0x1020", "x", "15", "int")], ""),
                        step(3, 7, "atoi(argv[2]) converts string \"25\" into integer 25 stored in y (0x1024).", [blk("0x1000", "argc", "3", "int"), blk("0x1018", "argv[2]", "\"25\"", "char*"), blk("0x1020", "x", "15", "int"), blk("0x1024", "y", "25", "int")], ""),
                        step(4, 8, "printf() prints argc=3 sum=40.", [blk("0x1000", "argc", "3", "int"), blk("0x1020", "x", "15", "int"), blk("0x1024", "y", "25", "int")], "argc=3 sum=40"),
                    ]
                },
                "english_explanation": """
<h2>Passing Terminal Inputs via Command Line Arguments (<code>argc</code> &amp; <code>argv</code>)</h2>
<p>Every Linux/Windows CLI tool—such as <code>gcc main.c -o app</code>—receives options directly from the terminal command instead of prompting with <code>scanf()</code>. C supports this through two optional parameters on <code>main</code>: <strong><code>int main(int argc, char *argv[])</code></strong>.</p>
<h3>Real-Life Analogy: Envelopes Handed at Launch</h3>
<p>When you run <code>./app 15 25</code>, the operating system counts how many words you typed (<strong><code>argc</code> = Argument Count = 3</strong>) and hands <code>main()</code> an array of string pointers (<strong><code>argv</code> = Argument Vector</strong>): <code>argv[0]</code> is always the program name <code>"./app"</code>, <code>argv[1]</code> is <code>"15"</code>, and <code>argv[2]</code> is <code>"25"</code>.</p>
<h3>Converting Strings with <code>atoi()</code> &amp; RAM Walkthrough</h3>
<p>Notice that every element of <code>argv</code> is a <strong>string (<code>char*</code>)</strong>, even if the user typed digits! When <code>./app 15 25</code> launches, <code>argc</code> receives <code>3</code> and <code>argv[0..2]</code> point to <code>"./app"</code>, <code>"15"</code>, and <code>"25"</code>. To perform math on <code>argv[1]</code> and <code>argv[2]</code>, you must convert them from text into integers using <code>atoi()</code> (or <code>strtol()</code> for stricter error checking) from <code>&lt;stdlib.h&gt;</code>, yielding <code>x = 15</code> and <code>y = 25</code> and printing <code>argc=3 sum=40</code>.</p>
<h3>Common College Exam Mistakes</h3>
<ul>
  <li><strong>Assuming <code>argv[0]</code> is the first user argument:</strong> <code>argv[0]</code> holds the executable name; user arguments always start at <code>argv[1]</code>!</li>
  <li><strong>Forgetting to check <code>if (argc &lt; 3)</code>:</strong> Accessing <code>argv[2]</code> when the user didn't pass enough arguments crashes with a Segmentation Fault.</li>
  <li><strong>Using <code>int argv[]</code> instead of <code>char *argv[]</code>:</strong> Always declare the second parameter as <code>char *argv[]</code> (or equivalently <code>char **argv</code>).</li>
  <li><strong>Quoted arguments with spaces:</strong> Passing <code>./app "Hello World"</code> on the terminal keeps <code>"Hello World"</code> together as a single argument inside <code>argv[1]</code>.</li>
  <li><strong>Real-world utility labs:</strong> Command line arguments are ideal for building file-copy utilities (<code>./mycopy src.txt dst.txt</code>) in OS and Systems Programming labs!</li>
</ul>
<p>In the RAM Memory X-Ray View, look at how <code>argv[0]</code>, <code>argv[1]</code>, and <code>argv[2]</code> sit as an array of <code>char*</code> pointers passed straight into <code>main()</code> by the operating system—making CLI tools fast, scriptable, and completely free of interactive prompts for automated college lab testing and shell scripting.</p>
""".strip(),
                "bengali_explanation": """
<p>টার্মিনাল বা কমান্ড প্রম্পট থেকে প্রোগ্রাম রান করার সময় সরাসরি ইনপুট পাঠানোর পদ্ধতিকে <strong>Command Line Arguments</strong> বলে। এর জন্য লিখতে হয় <code>int main(int argc, char *argv[])</code>। এখানে <code>argc</code> (Argument Count) মোট কতটি শব্দ পাঠানো হয়েছে তার সংখ্যা রাখে, আর <code>argv</code> (Argument Vector) হলো স্ট্রিং পয়েন্টারের একটি অ্যারে। মনে রাখবে, <code>argv[0]</code>-তে সবসময় প্রোগ্রামের নিজের নাম (যেমন <code>./app</code>) থাকে এবং ব্যবহারকারীর পাঠানো প্রথম মান থাকে <code>argv[1]</code>-এ। যেহেতু <code>argv</code>-এর সব মান স্ট্রিং (<code>char*</code>) আকারে আসে, তাই সংখ্যা নিয়ে যোগ-বিয়োগ করতে হলে <code>atoi()</code> ফাংশন দিয়ে সেগুলোকে <code>int</code>-এ বদলে নিতে হয় এবং আগে <code>argc</code> ঠিক আছে কি না তা যাচাই করে নেওয়া ভালো।</p>
""".strip(),
                "viva_questions": [
                    {"question": "What do argc and argv stand for in int main(int argc, char *argv[])?", "answer": "argc stands for Argument Count (number of CLI arguments), and argv stands for Argument Vector (an array of char* strings)."},
                    {"question": "What is stored in argv[0] and what is stored in argv[argc]?", "answer": "argv[0] stores the program/executable name, and argv[argc] is guaranteed by the C standard to be a NULL pointer."},
                    {"question": "Why can't we add argv[1] + argv[2] directly without atoi()?", "answer": "Because argv[1] and argv[2] are char* pointers to strings, not integer values; you must parse them with atoi() or strtol() first."},
                ],
            },
        ],
    },
]
