from .helpers import blk, step

MODULES_3_4 = [
    {
        "title": "Loops & Dry Run Patterns",
        "slug": "loops-and-dry-run-patterns",
        "order": 3,
        "description": "Master iterative execution with for, while, and do-while loops, reverse-number logic, and nested pattern dry-runs.",
        "topics": [
            {
                "title": "For Loop Dry-Run",
                "slug": "for-loop-dry-run",
                "content_type": "Concept",
                "order": 1,
                "meta_description": "Trace a C for loop step-by-step in RAM! Watch initialization, condition checks (TRUE/FALSE), body execution, and i++ updates live.",
                "c_code_snippet": (
                    "#include <stdio.h>\n"
                    "\n"
                    "int main() {\n"
                    "    int sum = 0, i;\n"
                    "    for (i = 1; i <= 3; i++) {\n"
                    "        sum = sum + i;\n"
                    "    }\n"
                    "    printf(\"Total = %d (i=%d)\\n\", sum, i);\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 4, "Allocate sum = 0 at 0x1000 and uninitialized i at 0x1004.", [blk("0x1000", "sum", "0"), blk("0x1004", "i", "?")], ""),
                        step(2, 5, "Init i = 1 (once) and check 1 <= 3 (TRUE).", [blk("0x1000", "sum", "0"), blk("0x1004", "i", "1")], "", "1 <= 3 (TRUE)"),
                        step(3, 6, "Iteration 1: sum = 0 + 1 = 1 at 0x1000.", [blk("0x1000", "sum", "1"), blk("0x1004", "i", "1")], ""),
                        step(4, 5, "i++ makes i = 2; condition 2 <= 3 is TRUE.", [blk("0x1000", "sum", "1"), blk("0x1004", "i", "2")], "", "2 <= 3 (TRUE)"),
                        step(5, 6, "Iteration 2: sum = 1 + 2 = 3 at 0x1000.", [blk("0x1000", "sum", "3"), blk("0x1004", "i", "2")], ""),
                        step(6, 5, "i++ makes i = 3; condition 3 <= 3 is TRUE.", [blk("0x1000", "sum", "3"), blk("0x1004", "i", "3")], "", "3 <= 3 (TRUE)"),
                        step(7, 6, "Iteration 3: sum = 3 + 3 = 6 at 0x1000.", [blk("0x1000", "sum", "6"), blk("0x1004", "i", "3")], ""),
                        step(8, 5, "i++ makes i = 4; condition 4 <= 3 is FALSE -> loop exits!", [blk("0x1000", "sum", "6"), blk("0x1004", "i", "4")], "", "4 <= 3 (FALSE)"),
                        step(9, 8, "printf() displays Total = 6 (i=4).", [blk("0x1000", "sum", "6"), blk("0x1004", "i", "4")], "Total = 6 (i=4)"),
                    ]
                },
                "english_explanation": """
<h2>Mastering For Loop Dry-Run Execution in C</h2>
<p>A <code>for</code> loop is an entry-controlled loop designed for situations where you know in advance how many iterations are needed. Nearly every college exam includes "trace the output" questions on <code>for</code> loops, and students who perform a disciplined dry-run—tracking each variable in RAM line by line—never fall into off-by-one traps.</p>
<h3>Real-Life Analogy: Running Laps Around a Track</h3>
<p>Think of <code>for (i = 1; i &lt;= 3; i++)</code> like a coach's instruction: start your lap counter at 1 (Initialization); before starting each lap, check if your counter is still at or below 3 (Condition); run the lap (Loop Body); then click your lap counter up by 1 (Update) before checking again.</p>
<h3>Exact 4-Stage Execution Order</h3>
<ul>
  <li><strong>1. Initialization (<code>i = 1</code>):</strong> Runs strictly <em>once</em> when the loop starts.</li>
  <li><strong>2. Condition Test (<code>i &lt;= 3</code>):</strong> Evaluated <em>before</em> every iteration. If true, enter the body; if false, exit immediately.</li>
  <li><strong>3. Body (<code>sum = sum + i;</code>):</strong> Executes all statements inside <code>{ }</code>.</li>
  <li><strong>4. Update (<code>i++</code>):</strong> Runs <em>after</em> the body completes, right before jumping back to Step 2.</li>
</ul>
<h3>RAM Trace &amp; Common College Exam Mistakes</h3>
<p>Notice in our RAM X-Ray trace that when the loop finally exits, <code>i</code> at <code>0x1004</code> holds <code>4</code>—not <code>3</code>! That final increment is what makes <code>4 &lt;= 3</code> evaluate to false, while <code>sum</code> at <code>0x1000</code> holds the cumulative total <code>6</code> (<code>1 + 2 + 3</code>). Mastering this step-by-step dry-run habit prevents off-by-one bugs in every loop question.</p>
<ul>
  <li><strong>Semicolon trap:</strong> Writing <code>for (i = 1; i &lt;= 3; i++);</code> runs an empty loop 3 times, then runs the following block once with <code>i == 4</code>.</li>
  <li><strong>Modifying the loop counter inside the body accidentally:</strong> Changing <code>i</code> inside both the body and header can trigger an infinite loop.</li>
  <li><strong>Using <code>=</code> instead of <code>&lt;=</code> in condition:</strong> Writing <code>for (i = 1; i = 3; i++)</code> assigns <code>3</code> (always non-zero/TRUE) on every pass, creating an infinite loop!</li>
  <li><strong>Exam dry-run checklist:</strong> Always draw a trace table with columns for <code>i</code>, <code>sum</code>, and the condition result (<code>TRUE</code>/<code>FALSE</code>) before writing your final output.</li>
</ul>
""".strip(),
                "bengali_explanation": """
<p>সি প্রোগ্রামিংয়ে একই কাজ বারবার করার জন্য <strong>For Loop</strong> সবচেয়ে বেশি ব্যবহৃত হয়। পরীক্ষায় লুপের আউটপুট সঠিকভাবে বের করতে Dry-Run পদ্ধতি জানা খুব জরুরি। <code>for (i = 1; i &lt;= 3; i++)</code> চারটি ধাপে চলে: ১. শুরুতে শুধু একবার <code>i = 1</code> সেট হয়; ২. লুপে ঢোকার আগে <code>i &lt;= 3</code> শর্ত (Condition) চেক হয়; ৩. সত্য (True) হলে ভেতরের কোড <code>sum = sum + i;</code> চলে; ৪. বডি শেষে <code>i++</code> হয়ে <code>i</code>-এর মান ১ বাড়ে এবং আবার শর্ত চেক হয়। এভাবে সবশেষে যখন <code>i</code>-এর মান <code>4</code> হয়, তখন <code>4 &lt;= 3</code> মিথ্যা (False) হয়ে লুপ থেমে যায় এবং <code>Total = 6 (i=4)</code> প্রিন্ট হয়।</p>
""".strip(),
                "viva_questions": [
                    {"question": "How many times does the condition i <= 3 get checked for a loop running 3 iterations?", "answer": "4 times: 3 times where it evaluates to TRUE and 1 final time (when i becomes 4) where it evaluates to FALSE and exits."},
                    {"question": "Is a for loop an entry-controlled or exit-controlled loop?", "answer": "It is an entry-controlled loop because the condition is checked before entering the loop body."},
                    {"question": "Can any of the three expressions inside for(init; cond; update) be omitted?", "answer": "Yes, any or all expressions can be omitted (e.g., for(;;) creates an infinite loop), though the two semicolons are mandatory."},
                ],
            },
            {
                "title": "While Loop (Reverse a Number Program)",
                "slug": "while-loop-reverse-number",
                "content_type": "Lab Program",
                "order": 2,
                "meta_description": "Dry-run the classic college C lab program to reverse an integer using a while loop, % 10 digit extraction, and / 10 reduction.",
                "c_code_snippet": (
                    "#include <stdio.h>\n"
                    "\n"
                    "int main() {\n"
                    "    int n = 123, rev = 0, rem;\n"
                    "    while (n > 0) {\n"
                    "        rem = n % 10;\n"
                    "        rev = rev * 10 + rem;\n"
                    "        n = n / 10;\n"
                    "    }\n"
                    "    printf(\"Reversed = %d\\n\", rev);\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 4, "Initialize n = 123 (0x1000), rev = 0 (0x1004), and rem (0x1008).", [blk("0x1000", "n", "123"), blk("0x1004", "rev", "0"), blk("0x1008", "rem", "?")], ""),
                        step(2, 5, "Check while (n > 0): 123 > 0 is TRUE.", [blk("0x1000", "n", "123"), blk("0x1004", "rev", "0"), blk("0x1008", "rem", "?")], "", "123 > 0 (TRUE)"),
                        step(3, 6, "Extract last digit: rem = 123 % 10 = 3.", [blk("0x1000", "n", "123"), blk("0x1004", "rev", "0"), blk("0x1008", "rem", "3")], ""),
                        step(4, 7, "Shift and append: rev = 0 * 10 + 3 = 3.", [blk("0x1000", "n", "123"), blk("0x1004", "rev", "3"), blk("0x1008", "rem", "3")], ""),
                        step(5, 8, "Drop last digit: n = 123 / 10 = 12.", [blk("0x1000", "n", "12"), blk("0x1004", "rev", "3"), blk("0x1008", "rem", "3")], ""),
                        step(6, 7, "Iteration 2 (n=12 > 0): rem = 2, rev = 3*10+2 = 32, then n becomes 1.", [blk("0x1000", "n", "1"), blk("0x1004", "rev", "32"), blk("0x1008", "rem", "2")], "", "12 > 0 (TRUE)"),
                        step(7, 8, "Iteration 3 (n=1 > 0): rem = 1, rev = 32*10+1 = 321, then n becomes 0.", [blk("0x1000", "n", "0"), blk("0x1004", "rev", "321"), blk("0x1008", "rem", "1")], "", "1 > 0 (TRUE)"),
                        step(8, 5, "Check while (n > 0): 0 > 0 is FALSE -> exit loop.", [blk("0x1000", "n", "0"), blk("0x1004", "rev", "321"), blk("0x1008", "rem", "1")], "", "0 > 0 (FALSE)"),
                        step(9, 10, "printf() prints Reversed = 321.", [blk("0x1000", "n", "0"), blk("0x1004", "rev", "321"), blk("0x1008", "rem", "1")], "Reversed = 321"),
                    ]
                },
                "english_explanation": """
<h2>Reversing a Number with a While Loop (Classic College Lab)</h2>
<p>When you do not know beforehand how many digits a user's number has, a <code>while</code> loop is the cleanest tool in C. The <code>while</code> loop checks a condition before every pass and keeps running as long as the condition stays true. Reversing an integer (turning <code>123</code> into <code>321</code>) is one of the top five semester lab programs, and the exact same pattern powers Palindrome and Armstrong number programs.</p>
<h3>Real-Life Analogy: Unstacking Numbered Coins</h3>
<p>Imagine a stack of numbered coins <code>1-2-3</code>. To reverse them into a new stack, you peel off the bottom digit using <code>n % 10</code>, slide existing digits left by multiplying <code>rev * 10</code> and placing the new digit, and then remove the peeled digit from the original number using integer division <code>n / 10</code>.</p>
<h3>Step-by-Step Math Breakdown</h3>
<ul>
  <li><code>rem = n % 10;</code> extracts the rightmost digit (<code>123 % 10 == 3</code>).</li>
  <li><code>rev = rev * 10 + rem;</code> builds the reversed number left-to-right (<code>0 &rarr; 3 &rarr; 32 &rarr; 321</code>).</li>
  <li><code>n = n / 10;</code> chops off the rightmost digit via integer division (<code>123 &rarr; 12 &rarr; 1 &rarr; 0</code>).</li>
</ul>
<h3>RAM Trace &amp; Common College Exam Mistakes</h3>
<p>Watch the three RAM boxes across iterations: in pass 1, <code>n</code> drops from <code>123</code> to <code>12</code> while <code>rev</code> grows to <code>3</code>; in pass 2, <code>n</code> becomes <code>1</code> and <code>rev</code> becomes <code>32</code>; in pass 3, <code>n</code> hits <code>0</code> and <code>rev</code> reaches <code>321</code>. When the loop checks <code>0 &gt; 0</code>, it fails and exits cleanly.</p>
<ul>
  <li><strong>Forgetting to initialize <code>rev = 0</code>:</strong> Multiplying garbage memory by 10 produces corrupted answers.</li>
  <li><strong>Forgetting to save original <code>n</code> in Palindrome checks:</strong> Notice <code>n</code> becomes <code>0</code> in RAM when the loop finishes! Always copy <code>int original = n;</code> before the loop if you need to compare <code>original == rev</code> afterward.</li>
  <li><strong>Trailing zero inputs:</strong> Keep in mind that reversing <code>120</code> numerically yields <code>21</code> (not <code>021</code>) because integers drop leading zeros.</li>
  <li><strong>Exam &amp; lab bonus:</strong> Notice that changing <code>rev = rev * 10 + rem</code> to <code>sum = sum + rem</code> immediately transforms this same loop into a Sum-of-Digits program!</li>
</ul>
""".strip(),
                "bengali_explanation": """
<p>কতবার লুপ ঘুরবে তা আগে থেকে জানা না থাকলে <strong>While Loop</strong> ব্যবহার করা হয়। একটি সংখ্যাকে উল্টে দেওয়া (যেমন <code>123</code> থেকে <code>321</code>) কলেজের খুব জনপ্রিয় একটি ল্যাব প্রোগ্রাম। এটি ৩টি সহজ সূত্রে কাজ করে: ১. <code>rem = n % 10;</code> দিয়ে সংখ্যার শেষ অঙ্কটি (Digit) আলাদা করা হয়; ২. <code>rev = rev * 10 + rem;</code> দিয়ে উল্টো সংখ্যাটি তৈরি করা হয়; এবং ৩. <code>n = n / 10;</code> দিয়ে মূল সংখ্যার শেষ অঙ্কটি কেটে ফেলা হয়। যতক্ষণ <code>n &gt; 0</code> সত্য থাকে ততক্ষণ লুপ চলে, আর <code>n</code> শূন্য হয়ে গেলে লুপ থেমে <code>Reversed = 321</code> প্রিন্ট করে। প্যালিনড্রোম (Palindrome) চেক করতে হলে লুপের আগেই <code>n</code>-এর মান অন্য একটি ভ্যারিয়েবলে সেভ করে রাখতে হয়।</p>
""".strip(),
                "viva_questions": [
                    {"question": "Why do we use % 10 and / 10 inside the reverse-a-number while loop?", "answer": "% 10 extracts the rightmost decimal digit, and integer division / 10 removes that last digit from n."},
                    {"question": "How would you modify this program to check whether a number is a Palindrome?", "answer": "Save a copy of n (e.g., int orig = n;) before the while loop, then check if (orig == rev) after the loop finishes."},
                    {"question": "When should you prefer a while loop over a for loop?", "answer": "Use a while loop when the number of iterations depends on a runtime condition (like n > 0 or reading until EOF) rather than a fixed counter."},
                ],
            },
            {
                "title": "Do-While Loop",
                "slug": "do-while-loop",
                "content_type": "Concept",
                "order": 3,
                "meta_description": "Understand C's exit-controlled do-while loop, why it executes at least once even when the condition is false, and the mandatory trailing semicolon.",
                "c_code_snippet": (
                    "#include <stdio.h>\n"
                    "\n"
                    "int main() {\n"
                    "    int count = 5;\n"
                    "    do {\n"
                    "        printf(\"Run once: count=%d\\n\", count);\n"
                    "        count++;\n"
                    "    } while (count < 3);\n"
                    "    printf(\"After loop: count=%d\\n\", count);\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 4, "Allocate count = 5 at RAM address 0x1000.", [blk("0x1000", "count", "5")], ""),
                        step(2, 6, "do-while enters body WITHOUT checking condition first and prints count=5.", [blk("0x1000", "count", "5")], "Run once: count=5"),
                        step(3, 7, "count++ updates 0x1000 from 5 to 6.", [blk("0x1000", "count", "6")], "Run once: count=5"),
                        step(4, 8, "Exit check while (count < 3): 6 < 3 is FALSE -> stops after 1 run.", [blk("0x1000", "count", "6")], "Run once: count=5", "6 < 3 (FALSE)"),
                        step(5, 9, "Prints After loop: count=6.", [blk("0x1000", "count", "6")], "Run once: count=5\nAfter loop: count=6"),
                    ]
                },
                "english_explanation": """
<h2>Exit-Controlled Looping: The Do-While Loop</h2>
<p>Unlike <code>for</code> and <code>while</code>, which test their condition at the gate before executing a single line, the <code>do-while</code> loop is an <strong>exit-controlled loop</strong>. It runs the loop body first, and checks the condition at the bottom. This guarantees that the body always executes <strong>at least once</strong>, even if the condition is false from the very beginning.</p>
<h3>Real-Life Analogy: ATM Menu or Restaurant Tasting</h3>
<p>An ATM always displays its main menu at least once before asking "Do you want another transaction?". Similarly, input-validation prompts in C labs use <code>do-while</code> so the user gets prompted at least once before checking whether their entered PIN or menu choice is valid.</p>
<h3>Syntax &amp; Key Distinction</h3>
<p>Notice line 8 in the code snippet: <code>} while (count &lt; 3);</code>. Unlike <code>for</code> and <code>while</code>, a <code>do-while</code> loop <strong>must end with a semicolon</strong> after the closing parenthesis.</p>
<ul>
  <li><strong>Entry-controlled (<code>while</code>, <code>for</code>):</strong> Minimum executions = <code>0</code>.</li>
  <li><strong>Exit-controlled (<code>do-while</code>):</strong> Minimum executions = <code>1</code>.</li>
</ul>
<h3>Step-by-Step RAM Walkthrough &amp; Common Mistakes</h3>
<p>In the visualizer above, <code>count</code> starts at <code>5</code> inside <code>0x1000</code>. Even though <code>5 &lt; 3</code> is false, execution enters the <code>do</code> block immediately, prints <code>Run once: count=5</code>, and increments <code>count</code> to <code>6</code>. Only at line 8 does C evaluate <code>6 &lt; 3</code> (FALSE), exit the loop, and print <code>After loop: count=6</code>.</p>
<ul>
  <li><strong>Missing trailing semicolon:</strong> Forgetting the <code>;</code> after <code>while (cond);</code> causes a compilation syntax error.</li>
  <li><strong>Confusing execution count in MCQ exams:</strong> Even though <code>count = 5</code> fails <code>count &lt; 3</code> immediately, the body still executes once and increments <code>count</code> to <code>6</code>!</li>
  <li><strong>Accidental infinite loop on menu input:</strong> Make sure the variable tested in <code>while (choice != 0);</code> is actually updated inside the loop body, or the program will repeat forever.</li>
  <li><strong>Converting between <code>while</code> and <code>do-while</code>:</strong> Any <code>while</code> loop can be rewritten using <code>do-while</code> wrapped in an outer <code>if</code> guard, whereas <code>do-while</code> shines whenever an interactive prompt or validation menu must appear first.</li>
</ul>
<p>In university practical exams, always double-check your exit condition direction (<code>&lt;</code> vs. <code>&gt;</code>) by tracing the first and final iterations on paper. Remembering that <code>do-while</code> always guarantees one initial pass before testing the condition ensures you never lose easy marks on output-prediction questions.</p>
""".strip(),
                "bengali_explanation": """
<p>সি প্রোগ্রামিংয়ে <code>for</code> এবং <code>while</code> লুপ হলো Entry-controlled অর্থাৎ শুরুতেই শর্ত চেক করে। কিন্তু <strong>Do-While Loop</strong> হলো Exit-controlled লুপ—এটি প্রথমে একবার লুপের ভেতরের কোড চালায় এবং একদম শেষে গিয়ে শর্ত যাচাই করে। এর ফলে শর্ত শুরু থেকেই মিথ্যা (False) হলেও কোডটি অন্তত <strong>১ বার</strong> অবশ্যই রান হবে। যেমন উপরের কোডে <code>count = 5</code> থাকা সত্ত্বেও <code>while (count &lt; 3)</code> চেক করার আগেই লাইন ৬ একবার প্রিন্ট হয়ে যায় এবং <code>count</code> বেড়ে <code>6</code> হয়। সাধারণত ATM বা মেনু-ভিত্তিক প্রোগ্রামে যেখানে অন্তত একবার মেনু দেখাতে হয়, সেখানে এটি ব্যবহৃত হয়। মনে রাখবে, <code>do-while</code> লুপের শেষে অবশ্যই সেমিকোলন (<code>;</code>) দিতে হয়, নাহলে সিনট্যাক্স এরর আসবে। এই সূক্ষ্ম পার্থক্যটি ল্যাব ভাইভায় প্রায়ই জিজ্ঞাসা করা হয়।</p>
""".strip(),
                "viva_questions": [
                    {"question": "What is the main difference between while and do-while loops in C?", "answer": "while is entry-controlled (checks condition first, minimum 0 runs), whereas do-while is exit-controlled (runs body first, checks condition last, minimum 1 run)."},
                    {"question": "Why does do-while require a semicolon at the end while a regular while loop does not?", "answer": "In do { ... } while (cond);, the while clause terminates the statement rather than introducing a block, so C syntax requires a semicolon."},
                    {"question": "Give a practical real-world use case for a do-while loop.", "answer": "Menu-driven console applications or password/input validation prompts that must ask the user at least once before checking validity."},
                ],
            },
            {
                "title": "Nested Loops (Star Pyramid Pattern)",
                "slug": "nested-loops-star-pattern",
                "content_type": "Lab Program",
                "order": 4,
                "meta_description": "Visualize nested for loops in C! Trace outer row counter (i) and inner column counter (j) in RAM to master star pyramid patterns.",
                "c_code_snippet": (
                    "#include <stdio.h>\n"
                    "\n"
                    "int main() {\n"
                    "    int i, j, rows = 3;\n"
                    "    for (i = 1; i <= rows; i++) {\n"
                    "        for (j = 1; j <= i; j++) {\n"
                    "            printf(\"* \");\n"
                    "        }\n"
                    "        printf(\"\\n\");\n"
                    "    }\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 4, "Allocate row counter i, col counter j, and rows = 3.", [blk("0x1000", "i", "?"), blk("0x1004", "j", "?"), blk("0x1008", "rows", "3")], ""),
                        step(2, 5, "Outer loop sets i = 1 (Row 1); 1 <= 3 is TRUE.", [blk("0x1000", "i", "1"), blk("0x1004", "j", "?"), blk("0x1008", "rows", "3")], "", "i <= 3 (TRUE)"),
                        step(3, 7, "Inner loop j = 1 (1 <= 1 TRUE) prints 1 star on Row 1, then exits inner loop.", [blk("0x1000", "i", "1"), blk("0x1004", "j", "1"), blk("0x1008", "rows", "3")], "* ", "j <= i -> 1 <= 1 (TRUE)"),
                        step(4, 9, "Prints newline after Row 1.", [blk("0x1000", "i", "1"), blk("0x1004", "j", "2"), blk("0x1008", "rows", "3")], "* \n"),
                        step(5, 7, "Outer i = 2: inner loop runs j = 1, 2 (2 <= 2 TRUE) printing '* * '.", [blk("0x1000", "i", "2"), blk("0x1004", "j", "2"), blk("0x1008", "rows", "3")], "* \n* * ", "j <= i -> 2 <= 2 (TRUE)"),
                        step(6, 9, "Prints newline after Row 2.", [blk("0x1000", "i", "2"), blk("0x1004", "j", "3"), blk("0x1008", "rows", "3")], "* \n* * \n"),
                        step(7, 7, "Outer i = 3: inner loop runs j = 1, 2, 3 printing '* * * '.", [blk("0x1000", "i", "3"), blk("0x1004", "j", "3"), blk("0x1008", "rows", "3")], "* \n* * \n* * * ", "j <= i -> 3 <= 3 (TRUE)"),
                        step(8, 5, "Outer i++ becomes 4; 4 <= 3 is FALSE -> pattern complete!", [blk("0x1000", "i", "4"), blk("0x1004", "j", "4"), blk("0x1008", "rows", "3")], "* \n* * \n* * * \n", "4 <= 3 (FALSE)"),
                    ]
                },
                "english_explanation": """
<h2>Nested Loops Explained Through Star Patterns</h2>
<p>Placing one loop completely inside the body of another creates a <strong>nested loop</strong>. In college C lab exams, nested loops power everything from star pyramids and number triangles to 2D matrix traversal and sorting algorithms like Bubble Sort.</p>
<h3>Real-Life Analogy: Hours and Minutes on a Clock</h3>
<p>The outer loop (<code>i</code>) acts like the hour hand, and the inner loop (<code>j</code>) acts like the minute hand. For <em>every single tick</em> of the outer loop (one row), the inner loop must complete its <em>entire cycle</em> (all columns on that row) before the outer loop advances to the next row.</p>
<h3>Row-by-Row Dry Run</h3>
<ul>
  <li><strong>Row 1 (<code>i = 1</code>):</strong> Inner loop runs <code>j = 1</code> (1 star), then <code>printf("\n");</code> moves to the next line.</li>
  <li><strong>Row 2 (<code>i = 2</code>):</strong> Inner loop resets <code>j = 1</code> and runs up to <code>2</code> (2 stars).</li>
  <li><strong>Row 3 (<code>i = 3</code>):</strong> Inner loop runs <code>j = 1, 2, 3</code> (3 stars).</li>
</ul>
<p>Because the inner loop repeats <code>i</code> times per outer row, total stars printed equals <code>1 + 2 + ... + N = N(N + 1) / 2</code>, giving time complexity <code>O(N^2)</code>.</p>
<h3>Common College Exam Mistakes &amp; Exam Tips</h3>
<ul>
  <li><strong>Forgetting <code>printf("\n");</code> between outer iterations:</strong> All stars print on one flat horizontal line instead of forming rows.</li>
  <li><strong>Reusing the same counter <code>i</code> in both loops:</strong> Using <code>i</code> for both outer and inner loops corrupts the outer counter and causes wrong row counts or infinite loops. Always use distinct variables (<code>i</code> for rows, <code>j</code> for columns).</li>
  <li><strong>Centered pyramid spacing:</strong> To turn this left-aligned triangle into a centered pyramid, print <code>rows - i</code> leading spaces in a separate inner loop before printing the stars on each row!</li>
  <li><strong>Number &amp; alphabet patterns:</strong> Replacing <code>printf("* ")</code> with <code>printf("%d ", j)</code> or <code>printf("%d ", i)</code> immediately produces classic semester exam number triangles using the exact same loop structure.</li>
</ul>
<p>Practice tracing both <code>i</code> and <code>j</code> side-by-side in our RAM Memory X-Ray View. Once you clearly see how <code>j</code> resets back to <code>1</code> at the start of every outer iteration while <code>i</code> stays constant across that row, solving inverted pyramids, diamond shapes, and Floyd's triangle becomes effortless in lab tests.</p>
""".strip(),
                "bengali_explanation": """
<p>যখন একটি লুপের ভেতরে আরেকটি লুপ লেখা হয়, তখন তাকে <strong>Nested Loop</strong> বলে। কলেজের ল্যাব পরীক্ষায় পিরামিড বা তারার (Star) প্যাটার্ন প্রিন্ট করার জন্য এটি ব্যবহার করা হয়। এখানে বাইরের লুপটি (<code>i</code>) সারি বা রো (Row) নিয়ন্ত্রণ করে, আর ভেতরের লুপটি (<code>j</code>) প্রতিটি সারিতে কয়টি তারা প্রিন্ট হবে অর্থাৎ কলাম (Column) নিয়ন্ত্রণ করে। বাইরের লুপ <code>i</code>-এর মান একবার বাড়লে ভেতরের লুপ <code>j</code> শুরু থেকে শেষ পর্যন্ত পুরোটা ঘুরে আসে। যেমন <code>i = 2</code> হলে ভেতরের লুপ ২ বার চলে ২টি তারা প্রিন্ট করে, তারপর <code>printf("\n")</code> নতুন লাইনে নিয়ে যায়। মনে রাখবে, দুটি লুপের জন্য কখনোই একই কাউন্টার ভ্যারিয়েবল ব্যবহার করা যাবে না এবং প্রিন্টের সময় <code>*</code> ও সংখ্যার প্যাটার্ন একই নিয়মে চলে।</p>
""".strip(),
                "viva_questions": [
                    {"question": "In a nested loop pattern program, what do the outer and inner loop counters typically control?", "answer": "The outer loop counter controls the row number, while the inner loop counter controls the columns (characters/spaces) printed within each row."},
                    {"question": "What happens if we place printf(\"\\n\") inside the inner loop instead of the outer loop?", "answer": "Every single star would print on its own separate line vertically instead of forming a horizontal row."},
                    {"question": "What is the time complexity of two nested loops each running N times?", "answer": "O(N^2), because the inner statement executes N * N times."},
                ],
            },
        ],
    },
    {
        "title": "1D & 2D Arrays and Strings",
        "slug": "arrays-and-strings",
        "order": 4,
        "description": "See how arrays reserve contiguous RAM blocks, implement linear search and 2D matrix addition, and understand null-terminated C strings.",
        "topics": [
            {
                "title": "1D Arrays & Contiguous RAM Memory",
                "slug": "1d-arrays-contiguous-ram-memory",
                "content_type": "Concept",
                "order": 1,
                "meta_description": "Learn 1D arrays in C visually! See contiguous RAM blocks (0x1000, 0x1004), zero-based indexing, loop traversal, and college viva Q&A.",
                "c_code_snippet": (
                    "#include <stdio.h>\n"
                    "\n"
                    "int main() {\n"
                    "    int marks[3] = {78, 85, 92};\n"
                    "    int i;\n"
                    "    marks[1] = 90;\n"
                    "    for (i = 0; i < 3; i++) {\n"
                    "        printf(\"marks[%d]=%d\\n\", i, marks[i]);\n"
                    "    }\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 4, "C allocates 12 contiguous bytes at 0x1000, 0x1004, and 0x1008 for marks[0..2].", [blk("0x1000", "marks[0]", "78"), blk("0x1004", "marks[1]", "85"), blk("0x1008", "marks[2]", "92")], ""),
                        step(2, 6, "marks[1] = 90 computes 0x1000 + (1 * 4) = 0x1004 and updates 85 to 90.", [blk("0x1000", "marks[0]", "78"), blk("0x1004", "marks[1]", "90"), blk("0x1008", "marks[2]", "92")], ""),
                        step(3, 8, "Iteration i=0 prints marks[0]=78 from 0x1000.", [blk("0x1000", "marks[0]", "78"), blk("0x1004", "marks[1]", "90"), blk("0x1008", "marks[2]", "92"), blk("0x100C", "i", "0")], "marks[0]=78", "0 < 3 (TRUE)"),
                        step(4, 8, "Iteration i=1 prints updated marks[1]=90 from 0x1004.", [blk("0x1000", "marks[0]", "78"), blk("0x1004", "marks[1]", "90"), blk("0x1008", "marks[2]", "92"), blk("0x100C", "i", "1")], "marks[0]=78\nmarks[1]=90", "1 < 3 (TRUE)"),
                        step(5, 8, "Iteration i=2 prints marks[2]=92 from 0x1008.", [blk("0x1000", "marks[0]", "78"), blk("0x1004", "marks[1]", "90"), blk("0x1008", "marks[2]", "92"), blk("0x100C", "i", "2")], "marks[0]=78\nmarks[1]=90\nmarks[2]=92", "2 < 3 (TRUE)"),
                        step(6, 7, "i++ becomes 3; 3 < 3 is FALSE -> loop exits.", [blk("0x1000", "marks[0]", "78"), blk("0x1004", "marks[1]", "90"), blk("0x1008", "marks[2]", "92"), blk("0x100C", "i", "3")], "marks[0]=78\nmarks[1]=90\nmarks[2]=92", "3 < 3 (FALSE)"),
                    ]
                },
                "english_explanation": """
<h2>What Is a 1D Array in C Programming?</h2>
<p>A <strong>one-dimensional (1D) array</strong> is a fixed-size collection of elements of the exact same data type stored in <strong>contiguous (side-by-side) memory locations</strong> in RAM. Instead of declaring fifty separate variables like <code>m1</code>, <code>m2</code>, and <code>m3</code> for student marks, an array groups all values under a single name and accesses any item directly by index.</p>
<h3>Real-Life Analogy: Numbered Hostel Lockers</h3>
<p>Think of a 1D array like a row of identical college hostel lockers placed side by side along one corridor, numbered starting from <code>0</code>. Because there are zero gaps between lockers, knowing the base address of Locker 0 lets you jump directly to Locker 2 in one step.</p>
<h3>Syntax Breakdown, RAM Layout &amp; Address Formula</h3>
<ul>
  <li><code>int marks[3] = {78, 85, 92};</code> reserves <code>3 &times; 4 = 12</code> consecutive bytes in RAM at <code>0x1000</code>, <code>0x1004</code>, and <code>0x1008</code>. Notice how each integer sits exactly 4 bytes apart with zero gaps.</li>
  <li>To access <code>marks[i]</code>, C calculates <code>base_address + (i * sizeof(int))</code>. So <code>marks[1]</code> maps directly to <code>0x1000 + 4 = 0x1004</code> in constant <code>O(1)</code> time, regardless of whether the array holds 3 items or 3 million items!</li>
  <li>If you partially initialize an array like <code>int a[5] = {10, 20};</code>, C automatically fills the remaining slots (<code>a[2..4]</code>) with <code>0</code>.</li>
</ul>
<h3>Common College Exam Mistakes</h3>
<ul>
  <li><strong>Off-by-one bounds bug:</strong> Valid indices for size <code>N</code> run from <code>0</code> to <code>N - 1</code>. Reading <code>marks[3]</code> accesses out-of-bounds memory (undefined behavior).</li>
  <li><strong>Loops starting at 1:</strong> Writing <code>for (i = 1; i &lt;= 3; i++)</code> skips <code>marks[0]</code> and reads garbage past the end of the array.</li>
  <li><strong>Copying arrays with <code>=</code>:</strong> Writing <code>b = a;</code> fails to compile in C; copy elements one by one using a loop.</li>
  <li><strong>Calculating array length dynamically:</strong> Use <code>int len = sizeof(marks) / sizeof(marks[0]);</code> inside the declaring scope so your <code>for</code> loop automatically adapts whenever you resize the array!</li>
</ul>
<p>Notice in the RAM Memory X-Ray View how <code>marks[0]</code>, <code>marks[1]</code>, and <code>marks[2]</code> sit at consecutive 4-byte offsets (<code>0x1000</code>, <code>0x1004</code>, <code>0x1008</code>). This contiguous placement enables CPU cache pre-fetching and direct pointer arithmetic, making 1D arrays the fundamental building block for stacks, queues, and hash tables in Data Structures.</p>
""".strip(),
                "bengali_explanation": """
<p>সি প্রোগ্রামিংয়ে <strong>1D Array</strong> হলো একই ডেটা টাইপের অনেকগুলো মান কম্পিউটারের RAM-এ একদম পাশাপাশি (Contiguous Locations) সাজিয়ে রাখার একটি পদ্ধতি। ধরো ক্লাসের ৩ জন ছাত্রের নম্বর রাখতে হবে—আলাদা আলাদা ভ্যারিয়েবল না বানিয়ে <code>int marks[3] = {78, 85, 92};</code> লিখলে মেমোরিতে পরপর <code>0x1000</code>, <code>0x1004</code> এবং <code>0x1008</code> ঠিকানায় ৩টি ঘর তৈরি হয়। অ্যারের ইনডেক্স (Index) সবসময় <code>0</code> থেকে শুরু হয়—তাই প্রথম উপাদানটি হলো <code>marks[0]</code> এবং শেষটি হলো <code>marks[2]</code>। ঠিকানা গণনার সূত্র <code>Base + Index * Size</code> হওয়ায় যেকোনো ঘরের মান মুহূর্তেই পড়া বা বদলানো যায়। তবে <code>marks[3]</code>-এর মতো সীমার বাইরের ইনডেক্স ব্যবহার করলে গারবেজ মান আসতে পারে বা প্রোগ্রাম ক্র্যাশ করতে পারে।</p>
""".strip(),
                "viva_questions": [
                    {"question": "Why does array indexing in C start at 0?", "answer": "Because the index represents the offset from the base address; marks[0] means *(marks + 0), zero bytes away from the start."},
                    {"question": "How many bytes does int arr[5] occupy in RAM?", "answer": "20 contiguous bytes (5 elements multiplied by 4 bytes per int)."},
                    {"question": "Does C automatically prevent out-of-bounds array access like marks[10]?", "answer": "No, C performs no runtime bounds checking, so accessing outside allocated indices causes undefined behavior."},
                ],
            },
            {
                "title": "Linear Search Program",
                "slug": "linear-search-program",
                "content_type": "Lab Program",
                "order": 2,
                "meta_description": "Step-by-step Linear Search C lab program visualizing array traversal, key comparison, found flag, and index reporting in RAM.",
                "c_code_snippet": (
                    "#include <stdio.h>\n"
                    "\n"
                    "int main() {\n"
                    "    int arr[3] = {14, 29, 42};\n"
                    "    int key = 29, i, pos = -1;\n"
                    "    for (i = 0; i < 3; i++) {\n"
                    "        if (arr[i] == key) {\n"
                    "            pos = i;\n"
                    "            break;\n"
                    "        }\n"
                    "    }\n"
                    "    printf(\"Found at index %d\\n\", pos);\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 4, "Allocate array arr[3] = {14, 29, 42} at 0x1000..0x1008.", [blk("0x1000", "arr[0]", "14"), blk("0x1004", "arr[1]", "29"), blk("0x1008", "arr[2]", "42")], ""),
                        step(2, 5, "Set search key = 29 (0x100C) and sentinel pos = -1 (0x1010).", [blk("0x1000", "arr[0]", "14"), blk("0x1004", "arr[1]", "29"), blk("0x1008", "arr[2]", "42"), blk("0x100C", "key", "29"), blk("0x1010", "pos", "-1")], ""),
                        step(3, 7, "i = 0: compare arr[0] (14) == 29 -> FALSE.", [blk("0x1000", "arr[0]", "14"), blk("0x1004", "arr[1]", "29"), blk("0x1008", "arr[2]", "42"), blk("0x100C", "key", "29"), blk("0x1010", "pos", "-1")], "", "14 == 29 (FALSE)"),
                        step(4, 7, "i = 1: compare arr[1] (29) == 29 -> TRUE!", [blk("0x1000", "arr[0]", "14"), blk("0x1004", "arr[1]", "29"), blk("0x1008", "arr[2]", "42"), blk("0x100C", "key", "29"), blk("0x1010", "pos", "-1")], "", "29 == 29 (TRUE)"),
                        step(5, 8, "Record pos = 1 at 0x1010 and break out early without checking arr[2].", [blk("0x1000", "arr[0]", "14"), blk("0x1004", "arr[1]", "29"), blk("0x1008", "arr[2]", "42"), blk("0x100C", "key", "29"), blk("0x1010", "pos", "1")], ""),
                        step(6, 12, "printf() outputs Found at index 1.", [blk("0x1000", "arr[0]", "14"), blk("0x1004", "arr[1]", "29"), blk("0x1008", "arr[2]", "42"), blk("0x100C", "key", "29"), blk("0x1010", "pos", "1")], "Found at index 1"),
                    ]
                },
                "english_explanation": """
<h2>Linear Search Algorithm in C (College Lab Essential)</h2>
<p><strong>Linear Search</strong> (also called Sequential Search) is the simplest searching algorithm in computer science. Starting from index <code>0</code>, it inspects each element of an array one by one until it either finds the target <code>key</code> or reaches the end of the array. Unlike Binary Search, Linear Search works on both sorted and unsorted arrays.</p>
<h3>Real-Life Analogy: Scanning Books on an Unsorted Shelf</h3>
<p>If your friend asks you to find a red notebook in a messy stack of textbooks, you check the first book, then the second, and stop immediately the moment you spot the red cover.</p>
<h3>Why We Use a Sentinel Flag (<code>pos = -1</code>) and <code>break</code></h3>
<ul>
  <li>Initializing <code>pos = -1</code> distinguishes "not found" from valid array index <code>0</code> (since <code>0</code> is the first element!).</li>
  <li>Calling <code>break;</code> right after updating <code>pos = i;</code> stops unnecessary comparisons once the key is located, improving best-case performance to <code>O(1)</code>.</li>
  <li>If the key is absent or at the very last slot, the loop makes <code>N</code> comparisons, giving worst-case time complexity <code>O(N)</code>.</li>
</ul>
<h3>RAM Trace &amp; Common College Exam Mistakes</h3>
<p>Follow the RAM Memory X-Ray steps above: <code>arr</code> occupies <code>0x1000..0x1008</code>, <code>key = 29</code> sits at <code>0x100C</code>, and <code>pos = -1</code> sits at <code>0x1010</code>. On <code>i = 0</code>, <code>14 == 29</code> fails; on <code>i = 1</code>, <code>29 == 29</code> succeeds, updates <code>pos</code> to <code>1</code>, and hits <code>break;</code>—skipping <code>arr[2]</code> completely! If duplicate occurrences exist, removing <code>break</code> would instead record the last matching index.</p>
<ul>
  <li><strong>Printing "Not Found" inside the loop's <code>else</code> block:</strong> Putting an <code>else { printf("Not Found"); }</code> inside the <code>for</code> loop prints "Not Found" on every mismatch before the key is reached! Always check <code>pos == -1</code> <em>after</em> the loop finishes.</li>
  <li><strong>Initializing <code>pos = 0</code>:</strong> If the key is missing, <code>pos = 0</code> falsely looks like the key was found at index <code>0</code>.</li>
  <li><strong>Comparing strings with <code>==</code>:</strong> When searching an array of strings, use <code>strcmp(arr[i], key) == 0</code> instead of <code>==</code>.</li>
  <li><strong>Viva comparison tip:</strong> Be ready to contrast Linear Search (<code>O(N)</code>, works on unsorted arrays) against Binary Search (<code>O(log N)</code>, strictly requires a sorted array).</li>
</ul>
""".strip(),
                "bengali_explanation": """
<p>একটি অ্যারের (Array) মধ্যে নির্দিষ্ট কোনো সংখ্যা (<code>key</code>) খুঁজে বের করার সবচেয়ে সহজ পদ্ধতি হলো <strong>Linear Search</strong>। এতে <code>0</code> নম্বর ইনডেক্স থেকে শুরু করে একের পর এক প্রতিটি উপাদান <code>arr[i] == key</code> দিয়ে মিলিয়ে দেখা হয়। সংখ্যাটি খুঁজে পেলে তার অবস্থান <code>pos = i;</code>-তে সেভ করে <code>break;</code> দিয়ে লুপ থেকে বেরিয়ে আসা হয়, যাতে বাকি ঘরগুলো অযথা চেক করতে না হয়। শুরুতে <code>pos = -1</code> রাখা হয় কারণ অ্যারের বৈধ ইনডেক্স কখনো ঋণাত্মক হয় না। লুপ শেষে <code>pos</code> যদি <code>-1</code> থাকে তবে বোঝা যায় সংখ্যাটি অ্যারেতে নেই। এটি আনসর্টেড (Unsorted) অ্যারেতেও সহজে কাজ করে এবং এর Worst-case সময় লাগে O(N)।</p>
""".strip(),
                "viva_questions": [
                    {"question": "What is the best-case and worst-case time complexity of Linear Search?", "answer": "Best case is O(1) when the key is at index 0; worst case is O(N) when the key is at the last index or absent."},
                    {"question": "Why is pos (or found index) initialized to -1 instead of 0?", "answer": "Because 0 is a valid array index (the first element), whereas -1 cannot be a valid index and clearly represents 'not found'."},
                    {"question": "When is Linear Search preferred over Binary Search?", "answer": "When the array is unsorted or very small, because Binary Search requires the data to be sorted first."},
                ],
            },
            {
                "title": "2D Matrix Addition",
                "slug": "2d-matrix-addition",
                "content_type": "Lab Program",
                "order": 3,
                "meta_description": "Visualize 2D arrays in C in row-major RAM order and trace 2x2 Matrix Addition step-by-step with nested loops.",
                "c_code_snippet": (
                    "#include <stdio.h>\n"
                    "\n"
                    "int main() {\n"
                    "    int a[2][2] = {{1, 2}, {3, 4}};\n"
                    "    int b[2][2] = {{5, 6}, {7, 8}};\n"
                    "    int c[2][2], i, j;\n"
                    "    for (i = 0; i < 2; i++) {\n"
                    "        for (j = 0; j < 2; j++) {\n"
                    "            c[i][j] = a[i][j] + b[i][j];\n"
                    "        }\n"
                    "    }\n"
                    "    printf(\"c[1][1]=%d\\n\", c[1][1]);\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 4, "2D array a[2][2] is laid out row-major in RAM (Row 0 then Row 1).", [blk("0x1000", "a[0][0]", "1"), blk("0x1004", "a[0][1]", "2"), blk("0x1008", "a[1][0]", "3"), blk("0x100C", "a[1][1]", "4")], ""),
                        step(2, 5, "Matrix b[2][2] holds {5, 6, 7, 8} at 0x1010..0x101C.", [blk("0x1000", "a[0][0]", "1"), blk("0x100C", "a[1][1]", "4"), blk("0x1010", "b[0][0]", "5"), blk("0x101C", "b[1][1]", "8")], ""),
                        step(3, 9, "i=0, j=0: c[0][0] = 1 + 5 = 6; then i=0, j=1: c[0][1] = 2 + 6 = 8.", [blk("0x1020", "c[0][0]", "6"), blk("0x1024", "c[0][1]", "8"), blk("0x1028", "c[1][0]", "?"), blk("0x102C", "c[1][1]", "?")], ""),
                        step(4, 9, "i=1, j=0: c[1][0] = 3 + 7 = 10; then i=1, j=1: c[1][1] = 4 + 8 = 12.", [blk("0x1020", "c[0][0]", "6"), blk("0x1024", "c[0][1]", "8"), blk("0x1028", "c[1][0]", "10"), blk("0x102C", "c[1][1]", "12")], ""),
                        step(5, 12, "printf() prints c[1][1]=12.", [blk("0x1020", "c[0][0]", "6"), blk("0x1024", "c[0][1]", "8"), blk("0x1028", "c[1][0]", "10"), blk("0x102C", "c[1][1]", "12")], "c[1][1]=12"),
                    ]
                },
                "english_explanation": """
<h2>2D Arrays and Row-Major Matrix Addition in C</h2>
<p>A <strong>two-dimensional (2D) array</strong> represents tabular grid data organized by rows and columns, written as <code>int a[rows][cols]</code>. Although we draw matrices as 2D grids on paper, physical computer RAM is strictly a flat 1D street of bytes. C stores 2D arrays in <strong>row-major order</strong>—all elements of Row 0 first, followed immediately by Row 1.</p>
<h3>Real-Life Analogy: Classroom Bench Seating Flattened into a Line</h3>
<p>Imagine two benches (rows) with two students per bench (columns). If everyone walks single-file through a doorway starting with Bench 0 left-to-right, then Bench 1 left-to-right, that exact sequence is how C lays out <code>a[2][2]</code> in RAM: <code>a[0][0], a[0][1], a[1][0], a[1][1]</code>.</p>
<h3>Matrix Addition Rule &amp; RAM Walkthrough</h3>
<p>Two matrices <code>A</code> and <code>B</code> can only be added if they share identical dimensions (<code>rows &times; cols</code>). Using two nested <code>for</code> loops (<code>i</code> for rows, <code>j</code> for columns), each output cell becomes <code>c[i][j] = a[i][j] + b[i][j];</code>. In our visualizer, watch <code>c[0][0]</code> through <code>c[1][1]</code> populate sequentially at addresses <code>0x1020</code>, <code>0x1024</code>, <code>0x1028</code>, and <code>0x102C</code>—mirroring row-major layout in physical RAM.</p>
<h3>Common College Exam Mistakes &amp; Viva Tips</h3>
<ul>
  <li><strong>Swapping row and column bounds:</strong> On an asymmetric matrix like <code>a[3][4]</code>, looping <code>i &lt; 4</code> and <code>j &lt; 3</code> corrupts adjacent memory.</li>
  <li><strong>Omitting column size in function parameters:</strong> When passing a 2D array to a function, C requires the column dimension (e.g., <code>void add(int a[][2])</code>) so it knows how far to jump per row.</li>
  <li><strong>Printing without newlines:</strong> Remember to add <code>printf("\n");</code> inside the outer loop after finishing each row when displaying the full resulting matrix!</li>
  <li><strong>Matrix multiplication reminder:</strong> Unlike addition (which requires identical dimensions), multiplying two matrices <code>A[m][n]</code> and <code>B[p][q]</code> requires <code>n == p</code> and produces a <code>C[m][q]</code> result using three nested loops.</li>
  <li><strong>Row-major address formula:</strong> In semester theory papers, the address of <code>a[i][j]</code> in an array with <code>C</code> columns is <code>Base + ((i * C) + j) * sizeof(type)</code>.</li>
</ul>
<p>By stepping through the RAM Memory X-Ray View, you can verify how matrix addition processes every row cleanly without altering input arrays <code>a</code> and <code>b</code>. Mastering 2D array indexing and row-major address math directly prepares you for transpose, diagonal sum, and matrix multiplication lab assignments.</p>
""".strip(),
                "bengali_explanation": """
<p>সারি (Row) এবং কলাম (Column) আকারের টেবিল বা ম্যাট্রিক্স (Matrix) রাখার জন্য সি ভাষায় <strong>2D Array</strong> ব্যবহৃত হয়, যেমন <code>int a[2][2]</code>। খাতায় আমরা ম্যাট্রিক্সকে ছক হিসেবে আঁকলেও, কম্পিউটারের RAM আসলে এক লাইনের মতো। তাই সি ভাষা 2D Array-কে <strong>Row-Major Order</strong>-এ সেভ করে—অর্থাৎ প্রথমে ০ নম্বর সারির সব উপাদান, তারপর ১ নম্বর সারির উপাদান। দুটি ম্যাট্রিক্স যোগ করার জন্য নেস্টেড লুপ (Nested Loop) চালিয়ে <code>c[i][j] = a[i][j] + b[i][j];</code> সূত্র ব্যবহার করা হয়। মনে রাখবে, যোগ করার জন্য দুটি ম্যাট্রিক্সের আকার অবশ্যই সমান হতে হবে এবং প্রিন্ট করার সময় প্রতিটি সারির শেষে নতুন লাইন দিতে হয়—নাহলে সব সংখ্যা এক লাইনে চলে আসবে এবং দেখতে ভুল লাগবে।</p>
""".strip(),
                "viva_questions": [
                    {"question": "Does C store 2D arrays in row-major or column-major order in RAM?", "answer": "C stores 2D arrays in row-major order, meaning elements of row 0 sit contiguously before row 1."},
                    {"question": "How many bytes does int mat[3][4] occupy in RAM?", "answer": "48 bytes (3 rows * 4 columns * 4 bytes per int)."},
                    {"question": "Why must the column size be specified when passing a 2D array to a C function?", "answer": "Because the compiler needs the row stride (number of columns) to compute the address of mat[i][j] in flat 1D RAM."},
                ],
            },
            {
                "title": "Strings & Null Terminator (\\0)",
                "slug": "strings-and-null-terminator",
                "content_type": "Concept",
                "order": 4,
                "meta_description": "Discover how C strings work as char arrays ending with '\\0', why char s[4] holds only 3 letters, and how strlen counts characters in RAM.",
                "c_code_snippet": (
                    "#include <stdio.h>\n"
                    "#include <string.h>\n"
                    "\n"
                    "int main() {\n"
                    "    char name[4] = \"CSE\";\n"
                    "    int len = strlen(name);\n"
                    "    printf(\"%s has length %d\\n\", name, len);\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 5, "char name[4] = \"CSE\" stores 'C', 'S', 'E', plus hidden '\\0' at 0x1003.", [blk("0x1000", "name[0]", "'C'", "char"), blk("0x1001", "name[1]", "'S'", "char"), blk("0x1002", "name[2]", "'E'", "char"), blk("0x1003", "name[3]", "'\\0'", "char")], ""),
                        step(2, 6, "strlen(name) scans from 0x1000 until hitting '\\0' at 0x1003, returning 3.", [blk("0x1000", "name[0]", "'C'", "char"), blk("0x1001", "name[1]", "'S'", "char"), blk("0x1002", "name[2]", "'E'", "char"), blk("0x1003", "name[3]", "'\\0'", "char"), blk("0x1004", "len", "3", "int")], ""),
                        step(3, 7, "printf(\"%s\") prints characters until '\\0', outputting CSE has length 3.", [blk("0x1000", "name[0]", "'C'", "char"), blk("0x1001", "name[1]", "'S'", "char"), blk("0x1002", "name[2]", "'E'", "char"), blk("0x1003", "name[3]", "'\\0'", "char"), blk("0x1004", "len", "3", "int")], "CSE has length 3"),
                    ]
                },
                "english_explanation": """
<h2>How C Strings Work in RAM: The Null Terminator (<code>'\0'</code>)</h2>
<p>Unlike Java or Python, C has no dedicated <code>string</code> data type. Instead, a <strong>C string</strong> is simply a 1D <code>char</code> array terminated by a special 1-byte sentinel character: the <strong>null character <code>'\0'</code></strong> (whose ASCII value is <code>0</code>). Every standard string function—<code>printf("%s")</code>, <code>strlen()</code>, <code>strcpy()</code>—relies on finding <code>'\0'</code> to know where the text ends in memory.</p>
<h3>Real-Life Analogy: A Full Stop at the End of a Telegram</h3>
<p>In old telegrams, the word "STOP" marked the end of a message so the reader would not read unrelated notes sitting next to it on the desk. In RAM, <code>'\0'</code> acts as that STOP marker for <code>printf()</code>.</p>
<h3>Why <code>"CSE"</code> Requires 4 Bytes, Not 3</h3>
<p>As shown in the RAM Memory X-Ray View, storing 3 letters (<code>'C'</code>, <code>'S'</code>, <code>'E'</code>) requires a minimum array size of <code>4</code> bytes: indices <code>0</code>, <code>1</code>, <code>2</code> hold the letters, and index <code>3</code> (<code>0x1003</code>) holds <code>'\0'</code>. Notice also that <code>strlen(name)</code> returns <code>3</code> (excluding <code>'\0'</code>), whereas <code>sizeof(name)</code> returns <code>4</code> (total allocated bytes).</p>
<h3>Common College Exam Mistakes &amp; Viva Tips</h3>
<ul>
  <li><strong>Declaring <code>char s[3] = "CSE";</code>:</strong> Leaves zero room for <code>'\0'</code>, causing <code>printf("%s", s)</code> to keep reading random garbage bytes after <code>'E'</code>!</li>
  <li><strong>Using <code>scanf("%s", &amp;name)</code> or <code>gets()</code>:</strong> An array name already decays to a pointer, so omit <code>&amp;</code> in <code>scanf("%s", name)</code>. Also use <code>fgets()</code> instead of deprecated <code>gets()</code> to avoid buffer overflows.</li>
  <li><strong>Comparing strings with <code>==</code>:</strong> Writing <code>if (s1 == s2)</code> compares their RAM addresses rather than their text! Always use <code>strcmp(s1, s2) == 0</code> from <code>&lt;string.h&gt;</code>.</li>
  <li><strong>Stopping on spaces with <code>scanf("%s")</code>:</strong> Remember that <code>%s</code> stops reading at the first space, whereas <code>fgets()</code> reads an entire multi-word line safely.</li>
  <li><strong>Essential <code>&lt;string.h&gt;</code> functions for viva:</strong> Know <code>strlen()</code> (length), <code>strcpy()</code> (copy), <code>strcat()</code> (concatenate), and <code>strcmp()</code> (compare)—and how to implement them manually using a <code>while (str[i] != '\0')</code> loop!</li>
</ul>
<p>Always double-check string buffer capacity before concatenating or copying user text in lab assignments. Remembering that every <code>N</code>-character C string needs at least <code>N + 1</code> bytes in RAM to store the invisible <code>'\0'</code> terminator prevents the vast majority of string-corruption bugs in college practical exams.</p>
""".strip(),
                "bengali_explanation": """
<p>পাইথন বা জাভার মতো সি ভাষায় আলাদা কোনো <code>string</code> ডেটা টাইপ নেই। সি-তে স্ট্রিং (String) হলো আসলে একটি <code>char</code> অ্যারে, যার একদম শেষে একটি বিশেষ চিহ্ন <strong>Null Terminator (<code>'\0'</code>)</strong> থাকে। <code>printf("%s")</code> বা <code>strlen()</code>-এর মতো ফাংশনগুলো <code>'\0'</code> (যার ASCII মান 0) না পাওয়া পর্যন্ত মেমোরি পড়তেই থাকে। তাই ৩ অক্ষরের <code>"CSE"</code> শব্দটি রাখতে <code>char name[4]</code> অর্থাৎ ৪ বাইট জায়গা লাগে—শেষ ঘরে থাকে <code>'\0'</code>। খেয়াল রাখবে, <code>strlen()</code> শুধু অক্ষরের সংখ্যা (3) গোনে, কিন্তু <code>sizeof()</code> পুরো ৪ বাইটই হিসাব করে। দুটি স্ট্রিং তুলনা করতে <code>==</code> নয়, <code>strcmp()</code> ফাংশন ব্যবহার করতে হয় এবং পুরো লাইন পড়তে <code>fgets()</code> সবচেয়ে নিরাপদ।</p>
""".strip(),
                "viva_questions": [
                    {"question": "What is the difference between strlen(name) and sizeof(name) for char name[4] = \"CSE\"?", "answer": "strlen(name) returns 3 (counting characters up to '\\0'), whereas sizeof(name) returns 4 (total allocated bytes including '\\0')."},
                    {"question": "What happens if a char array holding a string lacks the '\\0' terminator?", "answer": "Functions like printf(\"%s\") and strlen() keep reading past the array boundary into adjacent RAM until they accidentally hit a zero byte."},
                    {"question": "Why don't we put & before a string array in scanf(\"%s\", name)?", "answer": "Because the array name already evaluates to the memory address of its first character (&name[0])."},
                ],
            },
        ],
    },
]
