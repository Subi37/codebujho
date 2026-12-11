from django.core.management.base import BaseCommand
from tutorials.models import Language, Module, Topic


class Command(BaseCommand):
    help = "Populate 2 sample C Programming modules and 3 interactive visual topics with RAM X-Ray steps."

    def handle(self, *args, **options):
        c_lang, _ = Language.objects.update_or_create(
            slug="c",
            defaults={"name": "C Programming", "order": 1},
        )
        mod_basics, _ = Module.objects.update_or_create(
            slug="basics-and-variables",
            defaults={
                "language": c_lang,
                "title": "Basics & Variables",
                "order": 1,
                "description": "Understand how C reserves bytes in RAM, assigns memory addresses, and stores integers, floats, and characters.",
            },
        )

        mod_pointers_loops, _ = Module.objects.update_or_create(
            slug="pointers-and-loops",
            defaults={
                "language": c_lang,
                "title": "Pointers & Loops",
                "order": 2,
                "description": "Master iterative dry-runs with for loops and visualize how C pointers store and dereference RAM addresses.",
            },
        )

        # ---------------------------------------------------------------------
        # Topic 1: Variables, Data Types & RAM Allocation (Module 1)
        # ---------------------------------------------------------------------
        code_vars = (
            "#include <stdio.h>\n"
            "\n"
            "int main() {\n"
            "    int age = 20;\n"
            "    float cgpa = 8.75;\n"
            "    char grade = 'A';\n"
            "    age = age + 1;\n"
            "    printf(\"Age: %d, CGPA: %.2f, Grade: %c\\n\", age, cgpa, grade);\n"
            "    return 0;\n"
            "}"
        )

        visual_vars = {
            "memory_layout": "stack",
            "steps": [
                {
                    "line": 3,
                    "title": "Enter main() Stack Frame",
                    "explanation": "The operating system creates a stack frame for main(). No local variables have been allocated in RAM yet.",
                    "output": "",
                    "variables": [],
                },
                {
                    "line": 4,
                    "title": "Allocate int age = 20",
                    "explanation": "C reserves 4 contiguous bytes in RAM at address 0x1000 for integer variable 'age' and stores value 20.",
                    "output": "",
                    "variables": [
                        {"name": "age", "type": "int", "value": "20", "address": "0x1000", "bytes": 4, "state": "created", "is_pointer": False, "points_to": None},
                    ],
                },
                {
                    "line": 5,
                    "title": "Allocate float cgpa = 8.75",
                    "explanation": "C reserves the next 4 bytes at 0x1004 for floating-point variable 'cgpa' and stores 8.75.",
                    "output": "",
                    "variables": [
                        {"name": "age", "type": "int", "value": "20", "address": "0x1000", "bytes": 4, "state": "idle", "is_pointer": False, "points_to": None},
                        {"name": "cgpa", "type": "float", "value": "8.75", "address": "0x1004", "bytes": 4, "state": "created", "is_pointer": False, "points_to": None},
                    ],
                },
                {
                    "line": 6,
                    "title": "Allocate char grade = 'A'",
                    "explanation": "A char requires only 1 byte. RAM address 0x1008 stores ASCII 65 representing character 'A'.",
                    "output": "",
                    "variables": [
                        {"name": "age", "type": "int", "value": "20", "address": "0x1000", "bytes": 4, "state": "idle", "is_pointer": False, "points_to": None},
                        {"name": "cgpa", "type": "float", "value": "8.75", "address": "0x1004", "bytes": 4, "state": "idle", "is_pointer": False, "points_to": None},
                        {"name": "grade", "type": "char", "value": "'A'", "address": "0x1008", "bytes": 1, "state": "created", "is_pointer": False, "points_to": None},
                    ],
                },
                {
                    "line": 7,
                    "title": "Mutate age at 0x1000",
                    "explanation": "age + 1 evaluates to 21 and overwrites the existing bytes at 0x1000. Notice the memory address does not change.",
                    "output": "",
                    "variables": [
                        {"name": "age", "type": "int", "value": "21", "address": "0x1000", "bytes": 4, "state": "updated", "is_pointer": False, "points_to": None},
                        {"name": "cgpa", "type": "float", "value": "8.75", "address": "0x1004", "bytes": 4, "state": "idle", "is_pointer": False, "points_to": None},
                        {"name": "grade", "type": "char", "value": "'A'", "address": "0x1008", "bytes": 1, "state": "idle", "is_pointer": False, "points_to": None},
                    ],
                },
                {
                    "line": 8,
                    "title": "Print Values via printf()",
                    "explanation": "printf() reads the current values from 0x1000, 0x1004, and 0x1008 using format specifiers %d, %.2f, and %c.",
                    "output": "Age: 21, CGPA: 8.75, Grade: A",
                    "variables": [
                        {"name": "age", "type": "int", "value": "21", "address": "0x1000", "bytes": 4, "state": "active", "is_pointer": False, "points_to": None},
                        {"name": "cgpa", "type": "float", "value": "8.75", "address": "0x1004", "bytes": 4, "state": "active", "is_pointer": False, "points_to": None},
                        {"name": "grade", "type": "char", "value": "'A'", "address": "0x1008", "bytes": 1, "state": "active", "is_pointer": False, "points_to": None},
                    ],
                },
                {
                    "line": 9,
                    "title": "Return 0 & Pop Stack Frame",
                    "explanation": "main() returns 0 to the OS indicating successful execution, and the stack memory blocks are released.",
                    "output": "Age: 21, CGPA: 8.75, Grade: A",
                    "variables": [
                        {"name": "age", "type": "int", "value": "21", "address": "0x1000", "bytes": 4, "state": "idle", "is_pointer": False, "points_to": None},
                        {"name": "cgpa", "type": "float", "value": "8.75", "address": "0x1004", "bytes": 4, "state": "idle", "is_pointer": False, "points_to": None},
                        {"name": "grade", "type": "char", "value": "'A'", "address": "0x1008", "bytes": 1, "state": "idle", "is_pointer": False, "points_to": None},
                    ],
                },
            ],
        }

        english_vars = """
<h2>How Variables and Data Types Work Inside Computer RAM</h2>
<p>
  When you declare a variable in C, you are asking the compiler to reserve a named chunk of bytes inside your computer's Random Access Memory (RAM). Unlike dynamically typed languages such as Python or JavaScript, C is statically typed, meaning you must tell the compiler in advance what kind of data a variable will hold so it knows exactly how many bytes to allocate and how to interpret the binary bits stored there.
</p>
<h3>Understanding Byte Sizes and Memory Addresses</h3>
<p>
  Every byte in RAM has a unique hexadecimal address, much like houses on a street. On most modern 32-bit and 64-bit systems, an <code>int</code> occupies <strong>4 bytes</strong> (32 bits), a single-precision <code>float</code> occupies <strong>4 bytes</strong>, and a <code>char</code> occupies just <strong>1 byte</strong> (8 bits). When <code>int age = 20;</code> executes, C assigns a starting address—for example, <code>0x1000</code>—and writes the binary representation of <code>20</code> across bytes <code>0x1000</code> through <code>0x1003</code>.
</p>
<p>
  Next, when <code>float cgpa = 8.75;</code> runs, the stack allocator places it at the next aligned memory slot, such as <code>0x1004</code>. Finally, <code>char grade = 'A';</code> reserves 1 byte at <code>0x1008</code> and stores the ASCII numeric code <code>65</code>. Notice that when line 7 executes <code>age = age + 1;</code>, C does not create a new box in RAM; instead, it reads the old value from <code>0x1000</code>, adds <code>1</code> in the CPU's Arithmetic Logic Unit (ALU), and overwrites the same memory address <code>0x1000</code> with <code>21</code>.
</p>
<h3>Why Format Specifiers Matter in printf()</h3>
<p>
  Inside RAM, everything is stored purely as zeros and ones. The <code>printf()</code> function relies on format specifiers like <code>%d</code> (signed decimal integer), <code>%.2f</code> (floating-point rounded to two decimal places), and <code>%c</code> (single ASCII character) to decode those raw memory bytes properly. Using the wrong specifier—such as printing a <code>float</code> with <code>%d</code>—produces garbage output because C interprets IEEE-754 floating-point bits as an integer. Mastering this mental model of variable boxes, byte sizes, and fixed memory addresses builds the foundation for arrays, structs, and pointers.
</p>
<ul>
  <li><strong>int:</strong> Typically 4 bytes; stores whole numbers without decimals (range approx. -2.14 billion to +2.14 billion).</li>
  <li><strong>float:</strong> Typically 4 bytes; stores single-precision decimal values up to ~6-7 significant digits.</li>
  <li><strong>char:</strong> Always 1 byte; stores a single character using its integer ASCII code.</li>
</ul>
"""

        bengali_vars = """
<h2>সহজ বাংলায় ভ্যারিয়েবল ও RAM মেমোরি</h2>
<p>
  সি (C) প্রোগ্রামিংয়ে ভ্যারিয়েবল মানে হলো কম্পিউটারের RAM-এর ভেতরে একটি নির্দিষ্ট নামের ছোট্ট বক্স। আমরা যখন <code>int age = 20;</code> লিখি, তখন কম্পাইলার RAM-এ ৪ বাইট জায়গা (যেমন <code>0x1000</code> ঠিকানায়) রিজার্ভ করে এবং সেখানে <code>20</code> সংখ্যাটি জমা রাখে।
</p>
<ul>
  <li><strong>int (৪ বাইট):</strong> পূর্ণ সংখ্যা যেমন <code>20</code> বা <code>-5</code> রাখার জন্য ব্যবহার হয়।</li>
  <li><strong>float (৪ বাইট):</strong> দশমিক সংখ্যা যেমন <code>8.75</code> রাখার জন্য ব্যবহার হয়।</li>
  <li><strong>char (১ বাইট):</strong> একটি মাত্র অক্ষর যেমন <code>'A'</code> রাখার জন্য (ASCII কোড হিসেবে) ব্যবহার হয়।</li>
</ul>
<p>
  <strong>গুরুত্বপূর্ণ বিষয়:</strong> লাইন ৭-এ যখন <code>age = age + 1;</code> চলে, তখন RAM-এ নতুন কোনো বক্স তৈরি হয় না! বরং আগের <code>0x1000</code> ঠিকানাতেই <code>20</code> মুছে গিয়ে <code>21</code> বসে যায়। আর <code>printf()</code> সেই ঠিকানা থেকে মানগুলো পড়ে আউটপুটে দেখায়।
</p>
"""

        viva_vars = [
            {
                "question": "What happens in RAM when a variable's value is updated (e.g., age = age + 1)?",
                "answer": "No new memory address is allocated. The CPU reads the existing value from the variable's address (0x1000), computes the new value, and overwrites the same memory location.",
            },
            {
                "question": "Why does a char take 1 byte while an int usually takes 4 bytes in C?",
                "answer": "A char only needs 8 bits (256 combinations) to encode standard ASCII characters (0 to 127), whereas an int uses 32 bits to represent large positive and negative whole numbers.",
            },
            {
                "question": "How can you check the exact size and RAM address of a variable in C?",
                "answer": "Use the sizeof() operator (e.g., sizeof(age)) to get byte size, and use the address-of operator & with %p in printf (e.g., printf(\"%p\", (void*)&age)) to print its memory address.",
            },
            {
                "question": "What happens if you declare a local variable in C without initializing it?",
                "answer": "Local stack variables hold indeterminate 'garbage' values left over from previous memory usage until you explicitly assign a value.",
            },
        ]

        Topic.objects.update_or_create(
            slug="variables-data-types-ram-allocation",
            defaults={
                "module": mod_basics,
                "title": "Variables, Data Types & RAM Allocation",
                "content_type": Topic.ContentType.CONCEPT,
                "english_explanation": english_vars.strip(),
                "bengali_explanation": bengali_vars.strip(),
                "code_snippet": code_vars,
                "visual_config_json": visual_vars,
                "viva_questions": viva_vars,
                "is_premium": False,
                "order": 1,
                "meta_description": "Visualize how C variables (int, float, char) occupy RAM memory addresses like 0x1000 and update step-by-step in our RAM X-Ray View.",
            },
        )

        # ---------------------------------------------------------------------
        # Topic 2: For Loop Dry-Run & Cumulative Sum (Module 2)
        # ---------------------------------------------------------------------
        code_loop = (
            "#include <stdio.h>\n"
            "\n"
            "int main() {\n"
            "    int sum = 0;\n"
            "    for (int i = 1; i <= 3; i++) {\n"
            "        sum = sum + i;\n"
            "    }\n"
            "    printf(\"Total Sum = %d\\n\", sum);\n"
            "    return 0;\n"
            "}"
        )

        visual_loop = {
            "memory_layout": "stack",
            "steps": [
                {
                    "line": 4,
                    "title": "Initialize Accumulator sum = 0",
                    "explanation": "Before entering the loop, C allocates 4 bytes at 0x1000 for 'sum' and initializes it to 0.",
                    "condition": "",
                    "output": "",
                    "variables": [
                        {"name": "sum", "type": "int", "value": "0", "address": "0x1000", "bytes": 4, "state": "created", "is_pointer": False, "points_to": None},
                    ],
                },
                {
                    "line": 5,
                    "title": "Loop Init & 1st Condition Check",
                    "explanation": "Loop counter 'i' is created at 0x1004 with value 1. Then C evaluates i <= 3, which is TRUE.",
                    "condition": "i <= 3  ->  1 <= 3 (TRUE)",
                    "output": "",
                    "variables": [
                        {"name": "sum", "type": "int", "value": "0", "address": "0x1000", "bytes": 4, "state": "idle", "is_pointer": False, "points_to": None},
                        {"name": "i", "type": "int", "value": "1", "address": "0x1004", "bytes": 4, "state": "created", "is_pointer": False, "points_to": None},
                    ],
                },
                {
                    "line": 6,
                    "title": "Iteration 1: sum = 0 + 1",
                    "explanation": "Loop body runs: sum becomes 0 + 1 = 1 and is stored back into 0x1000.",
                    "condition": "Iteration 1 Body",
                    "output": "",
                    "variables": [
                        {"name": "sum", "type": "int", "value": "1", "address": "0x1000", "bytes": 4, "state": "updated", "is_pointer": False, "points_to": None},
                        {"name": "i", "type": "int", "value": "1", "address": "0x1004", "bytes": 4, "state": "idle", "is_pointer": False, "points_to": None},
                    ],
                },
                {
                    "line": 5,
                    "title": "Increment i++ & 2nd Check",
                    "explanation": "i++ updates 'i' at 0x1004 from 1 to 2. Next, C checks 2 <= 3 (TRUE), so the loop continues.",
                    "condition": "i <= 3  ->  2 <= 3 (TRUE)",
                    "output": "",
                    "variables": [
                        {"name": "sum", "type": "int", "value": "1", "address": "0x1000", "bytes": 4, "state": "idle", "is_pointer": False, "points_to": None},
                        {"name": "i", "type": "int", "value": "2", "address": "0x1004", "bytes": 4, "state": "updated", "is_pointer": False, "points_to": None},
                    ],
                },
                {
                    "line": 6,
                    "title": "Iteration 2: sum = 1 + 2",
                    "explanation": "Loop body runs again: sum becomes 1 + 2 = 3 at address 0x1000.",
                    "condition": "Iteration 2 Body",
                    "output": "",
                    "variables": [
                        {"name": "sum", "type": "int", "value": "3", "address": "0x1000", "bytes": 4, "state": "updated", "is_pointer": False, "points_to": None},
                        {"name": "i", "type": "int", "value": "2", "address": "0x1004", "bytes": 4, "state": "idle", "is_pointer": False, "points_to": None},
                    ],
                },
                {
                    "line": 5,
                    "title": "Increment i++ & 3rd Check",
                    "explanation": "i++ updates 'i' from 2 to 3. Condition 3 <= 3 is TRUE, entering the final iteration.",
                    "condition": "i <= 3  ->  3 <= 3 (TRUE)",
                    "output": "",
                    "variables": [
                        {"name": "sum", "type": "int", "value": "3", "address": "0x1000", "bytes": 4, "state": "idle", "is_pointer": False, "points_to": None},
                        {"name": "i", "type": "int", "value": "3", "address": "0x1004", "bytes": 4, "state": "updated", "is_pointer": False, "points_to": None},
                    ],
                },
                {
                    "line": 6,
                    "title": "Iteration 3: sum = 3 + 3",
                    "explanation": "Loop body adds i (3) to sum (3), updating 0x1000 to 6.",
                    "condition": "Iteration 3 Body",
                    "output": "",
                    "variables": [
                        {"name": "sum", "type": "int", "value": "6", "address": "0x1000", "bytes": 4, "state": "updated", "is_pointer": False, "points_to": None},
                        {"name": "i", "type": "int", "value": "3", "address": "0x1004", "bytes": 4, "state": "idle", "is_pointer": False, "points_to": None},
                    ],
                },
                {
                    "line": 5,
                    "title": "Increment i++ to 4 & Exit Check",
                    "explanation": "i++ updates 'i' to 4. Now 4 <= 3 evaluates to FALSE! Control jumps out of the for loop.",
                    "condition": "i <= 3  ->  4 <= 3 (FALSE)",
                    "output": "",
                    "variables": [
                        {"name": "sum", "type": "int", "value": "6", "address": "0x1000", "bytes": 4, "state": "idle", "is_pointer": False, "points_to": None},
                        {"name": "i", "type": "int", "value": "4", "address": "0x1004", "bytes": 4, "state": "updated", "is_pointer": False, "points_to": None},
                    ],
                },
                {
                    "line": 8,
                    "title": "Print Total Sum",
                    "explanation": "After the loop terminates, printf() reads sum (6) from 0x1000 and prints 'Total Sum = 6'.",
                    "condition": "Loop Finished",
                    "output": "Total Sum = 6",
                    "variables": [
                        {"name": "sum", "type": "int", "value": "6", "address": "0x1000", "bytes": 4, "state": "active", "is_pointer": False, "points_to": None},
                    ],
                },
            ],
        }

        english_loop = """
<h2>Understanding For Loop Execution and Dry-Run Tracing in C</h2>
<p>
  The <code>for</code> loop is one of the most heavily tested topics in college C programming exams and viva interviews. Students often struggle with off-by-one bugs—like running a loop 4 times instead of 3—because they do not trace the exact order in which C executes the four parts of a <code>for</code> loop.
</p>
<h3>The 4-Stage For Loop Execution Order</h3>
<p>
  Look closely at line 5: <code>for (int i = 1; i &lt;= 3; i++)</code>. Inside the CPU, C breaks this single line into distinct steps:
</p>
<ol>
  <li><strong>Initialization (<code>int i = 1</code>):</strong> Executes <em>only once</em> at the very start of the loop. RAM allocates <code>i</code> at <code>0x1004</code> with value <code>1</code>.</li>
  <li><strong>Condition Check (<code>i &lt;= 3</code>):</strong> Evaluated <em>before</em> every iteration. If true (non-zero), execution enters the loop body. If false (0), the loop terminates immediately.</li>
  <li><strong>Loop Body (<code>sum = sum + i;</code>):</strong> Runs only when the condition passed. On iteration 1, <code>sum</code> changes from <code>0</code> to <code>1</code>; on iteration 2, to <code>3</code>; and on iteration 3, to <code>6</code>.</li>
  <li><strong>Update / Increment (<code>i++</code>):</strong> Runs <em>after</em> the body finishes, right before jumping back to re-test the condition.</li>
</ol>
<h3>Why Dry-Run Tracing Prevents Off-By-One Errors</h3>
<p>
  Notice in Step 8 of our RAM Memory X-Ray View that <code>i</code> actually reaches <code>4</code> before the loop exits. That final increment happens after the third iteration, causing <code>4 &lt;= 3</code> to evaluate to <strong>FALSE</strong>. Also remember that because <code>int i</code> was declared inside the <code>for</code> header (C99 standard), its scope ends as soon as the loop finishes—which is why <code>i</code> disappears from the stack frame by line 8! Practicing dry-run steps like this prepares you for nested loops, pattern printing lab programs, and array traversal algorithms.
</p>
"""

        bengali_loop = """
<h2>সহজ বাংলায় For Loop এবং Dry-Run</h2>
<p>
  পরীক্ষায় বা ল্যাব ভাইভায় <code>for</code> লুপের আউটপুট বের করার জন্য Dry-Run খুব জরুরি। <code>for (int i = 1; i &lt;= 3; i++)</code> ঠিক কীভাবে কাজ করে তা ৪টি ধাপে মনে রাখো:
</p>
<ol>
  <li><strong>প্রথম ধাপ (Initialization):</strong> <code>int i = 1</code> শুধু শুরুতে একবার চলে।</li>
  <li><strong>দ্বিতীয় ধাপ (Condition):</strong> প্রতিবার লুপের ভেতরে ঢোকার আগে <code>i &lt;= 3</code> চেক হয়। সত্য (TRUE) হলে লুপের ভেতরে ঢোকে, মিথ্যা (FALSE) হলে বেরিয়ে আসে।</li>
  <li><strong>তৃতীয় ধাপ (Body):</strong> লুপের ভেতরের কোড <code>sum = sum + i;</code> রান হয়ে <code>sum</code> আপডেট হয়।</li>
  <li><strong>চতুর্থ ধাপ (Increment):</strong> বডি শেষ হওয়ার পর <code>i++</code> হয়ে <code>i</code>-এর মান ১ বাড়ে, তারপর আবার শর্ত চেক হয়।</li>
</ol>
<p>
  সবশেষে যখন <code>i</code> বেড়ে <code>4</code> হয়, তখন <code>4 &lt;= 3</code> মিথ্যা (FALSE) হয়ে যায় এবং লুপ থেমে <code>Total Sum = 6</code> প্রিন্ট করে।
</p>
"""

        viva_loop = [
            {
                "question": "How many times does the initialization expression execute in a for loop?",
                "answer": "Only once, right when the for loop starts, before the first condition check.",
            },
            {
                "question": "What is the final value of 'i' when the loop condition i <= 3 becomes false?",
                "answer": "The value of i reaches 4, because i++ increments i from 3 to 4 after the third iteration, causing 4 <= 3 to fail.",
            },
            {
                "question": "Why does 'i' go out of scope after the loop if declared as for (int i = 1; ...)?",
                "answer": "In C99 and later, a variable declared inside the for-loop header has block scope restricted strictly to that loop.",
            },
            {
                "question": "What happens if you put a semicolon right after for (int i = 1; i <= 3; i++); ?",
                "answer": "The semicolon creates an empty loop body. The loop runs 3 times doing nothing, and the following block executes only once after the loop ends.",
            },
        ]

        Topic.objects.update_or_create(
            slug="for-loop-dry-run-cumulative-sum",
            defaults={
                "module": mod_pointers_loops,
                "title": "For Loop Dry-Run & Cumulative Sum",
                "content_type": Topic.ContentType.LAB_PROGRAM,
                "english_explanation": english_loop.strip(),
                "bengali_explanation": bengali_loop.strip(),
                "code_snippet": code_loop,
                "visual_config_json": visual_loop,
                "viva_questions": viva_loop,
                "is_premium": False,
                "order": 1,
                "meta_description": "Step-by-step interactive C for-loop dry-run visualizer showing condition checks, i++ increments, and RAM updates.",
            },
        )

        # ---------------------------------------------------------------------
        # Topic 3: Pointers & Memory Addresses (& and *) (Module 2)
        # ---------------------------------------------------------------------
        code_ptr = (
            "#include <stdio.h>\n"
            "\n"
            "int main() {\n"
            "    int x = 25;\n"
            "    int *ptr = &x;\n"
            "    *ptr = 50;\n"
            "    printf(\"x = %d, *ptr = %d\\n\", x, *ptr);\n"
            "    return 0;\n"
            "}"
        )

        visual_ptr = {
            "memory_layout": "stack",
            "steps": [
                {
                    "line": 4,
                    "title": "Declare & Initialize int x = 25",
                    "explanation": "C allocates 4 bytes at RAM address 0x1004 for normal integer variable 'x' and stores 25 inside it.",
                    "output": "",
                    "variables": [
                        {"name": "x", "type": "int", "value": "25", "address": "0x1004", "bytes": 4, "state": "created", "is_pointer": False, "points_to": None},
                    ],
                },
                {
                    "line": 5,
                    "title": "Point ptr to Address of x (&x)",
                    "explanation": "Pointer variable 'ptr' is allocated at 0x1008. The &x operator extracts 0x1004 and stores it inside ptr—forming a live link!",
                    "output": "",
                    "variables": [
                        {"name": "x", "type": "int", "value": "25", "address": "0x1004", "bytes": 4, "state": "idle", "is_pointer": False, "points_to": None},
                        {"name": "ptr", "type": "int*", "value": "0x1004", "address": "0x1008", "bytes": 8, "state": "created", "is_pointer": True, "points_to": "0x1004"},
                    ],
                },
                {
                    "line": 6,
                    "title": "Dereference *ptr = 50",
                    "explanation": "The dereference operator * follows the arrow from ptr (0x1008) to address 0x1004 and writes 50 directly into x's memory box!",
                    "output": "",
                    "variables": [
                        {"name": "x", "type": "int", "value": "50", "address": "0x1004", "bytes": 4, "state": "updated", "is_pointer": False, "points_to": None},
                        {"name": "ptr", "type": "int*", "value": "0x1004", "address": "0x1008", "bytes": 8, "state": "dereferenced", "is_pointer": True, "points_to": "0x1004"},
                    ],
                },
                {
                    "line": 7,
                    "title": "Print x and *ptr",
                    "explanation": "Both x and *ptr read from address 0x1004, so both print 50!",
                    "output": "x = 50, *ptr = 50",
                    "variables": [
                        {"name": "x", "type": "int", "value": "50", "address": "0x1004", "bytes": 4, "state": "active", "is_pointer": False, "points_to": None},
                        {"name": "ptr", "type": "int*", "value": "0x1004", "address": "0x1008", "bytes": 8, "state": "active", "is_pointer": True, "points_to": "0x1004"},
                    ],
                },
                {
                    "line": 8,
                    "title": "Program Completes Safely",
                    "explanation": "main() returns 0. Notice that ptr itself never changed its stored address (0x1004)—only the value at the target changed.",
                    "output": "x = 50, *ptr = 50",
                    "variables": [
                        {"name": "x", "type": "int", "value": "50", "address": "0x1004", "bytes": 4, "state": "idle", "is_pointer": False, "points_to": None},
                        {"name": "ptr", "type": "int*", "value": "0x1004", "address": "0x1008", "bytes": 8, "state": "idle", "is_pointer": True, "points_to": "0x1004"},
                    ],
                },
            ],
        }

        english_ptr = """
<h2>Demystifying C Pointers: Addresses (&amp;) and Dereferencing (*)</h2>
<p>
  Pointers are considered the single most important—and often most feared—feature of the C programming language. Yet once you visualize RAM as labeled mailboxes, a pointer becomes remarkably simple: <strong>a pointer is just a variable whose value is the memory address of another variable</strong>.
</p>
<h3>Step-by-Step Breakdown of the Memory Graph</h3>
<p>
  In our interactive example, line 4 creates a regular integer <code>int x = 25;</code> at memory address <code>0x1004</code>. On line 5, we declare <code>int *ptr = &amp;x;</code>. Here, the asterisk (<code>*</code>) in the declaration tells the compiler that <code>ptr</code> is not a plain integer—it is an <em>integer pointer</em> (<code>int*</code>). On the right-hand side, the <strong>address-of operator (<code>&amp;</code>)</strong> asks RAM for the location of <code>x</code>, which is <code>0x1004</code>.
</p>
<p>
  As shown in the RAM Memory X-Ray View, <code>ptr</code> lives in its own memory slot at <code>0x1008</code>, and the value stored inside it is <code>0x1004</code>. That stored address creates the orange pointer arrow linking <code>ptr</code> directly to <code>x</code>.
</p>
<h3>Modifying Memory Indirectly via Dereferencing</h3>
<p>
  Line 6 introduces the <strong>dereference operator (<code>*</code>)</strong> in an executable statement: <code>*ptr = 50;</code>. Notice the difference! In a declaration (<code>int *ptr</code>), the star means "this variable is a pointer." In a normal statement (<code>*ptr = 50</code>), the star means "follow the address stored inside <code>ptr</code> and access the box at the end of the arrow." Because <code>ptr</code> points to <code>0x1004</code>, assigning <code>50</code> to <code>*ptr</code> overwrites <code>x</code> directly inside RAM without ever naming <code>x</code> on line 6.
</p>
<p>
  Why do software engineers and college lab assignments rely so heavily on pointers? Pointers enable <strong>call by reference</strong> (allowing functions like <code>swap(&amp;a, &amp;b)</code> to modify caller variables), efficient array traversal without copying huge blocks of memory, and dynamic memory management on the heap using <code>malloc()</code> and <code>free()</code>.
</p>
"""

        bengali_ptr = """
<h2>সহজ বাংলায় পয়েন্টার (Pointer) ও মেমোরি ঠিকানা</h2>
<p>
  অনেকের কাছে সি-এর Pointer কঠিন মনে হয়, কিন্তু আসল ব্যাপারটা খুব সোজা: <strong>Pointer হলো এমন একটি ভ্যারিয়েবল যেটা কোনো সাধারণ সংখ্যা না রেখে অন্য একটি ভ্যারিয়েবলের RAM ঠিকানা (Address) জমিয়ে রাখে</strong>।
</p>
<ul>
  <li><code>int x = 25;</code> — এখানে <code>x</code> নামের বক্সটি <code>0x1004</code> ঠিকানায় তৈরি হলো এবং ভেতরে <code>25</code> বসল।</li>
  <li><code>int *ptr = &amp;x;</code> — <code>&amp;x</code> মানে হলো <code>x</code>-এর ঠিকানা (<code>0x1004</code>)। আর <code>ptr</code> হলো একটি পয়েন্টার (<code>0x1008</code> ঠিকানায়), যার ভেতরে <code>0x1004</code> জমা আছে।</li>
  <li><code>*ptr = 50;</code> — এখানে <code>*ptr</code> মানে "ptr যে ঠিকানাকে নির্দেশ করছে, সেই ঠিকানায় যাও"। অর্থাৎ তীর চিহ্ন ধরে <code>0x1004</code> বক্সে গিয়ে <code>25</code>-এর বদলে <code>50</code> বসিয়ে দেওয়া হলো!</li>
</ul>
<p>
  তাই লাইন ৭-এ <code>x</code> এবং <code>*ptr</code> দুটোই প্রিন্ট করলে উত্তর আসবে <code>50</code>।
</p>
"""

        viva_ptr = [
            {
                "question": "What is the difference between & and * operators in C pointers?",
                "answer": "& (address-of) returns the RAM memory address of a variable, whereas * (dereference/indirection) accesses or modifies the value stored at the address held by a pointer.",
            },
            {
                "question": "Why does int *ptr take 8 bytes on a 64-bit machine even though an int takes 4 bytes?",
                "answer": "A pointer stores a memory address, not an integer value. On a 64-bit CPU architecture, memory addresses are 64 bits (8 bytes) wide regardless of whether the pointer is int*, char*, or double*.",
            },
            {
                "question": "What is a NULL pointer and why should pointers be initialized to NULL?",
                "answer": "A NULL pointer points to nothing (address 0x0). Initializing unused pointers to NULL prevents 'wild pointer' bugs where a pointer accidentally references random garbage memory.",
            },
            {
                "question": "Can we print a pointer's stored address in C? Which format specifier is used?",
                "answer": "Yes! Use the %p format specifier with printf: printf(\"%p\", (void*)ptr);",
            },
        ]

        Topic.objects.update_or_create(
            slug="pointers-and-memory-addresses",
            defaults={
                "module": mod_pointers_loops,
                "title": "Pointers & Memory Addresses (& and *)",
                "content_type": Topic.ContentType.CONCEPT,
                "english_explanation": english_ptr.strip(),
                "bengali_explanation": bengali_ptr.strip(),
                "code_snippet": code_ptr,
                "visual_config_json": visual_ptr,
                "viva_questions": viva_ptr,
                "is_premium": False,
                "order": 2,
                "meta_description": "Learn C pointers visually with live SVG pointer arrows connecting ptr (0x1008) to x (0x1004) in our RAM Memory X-Ray View.",
            },
        )

        self.stdout.write(
            self.style.SUCCESS(
                "Successfully populated 2 modules and 3 interactive C visual topics!"
            )
        )
