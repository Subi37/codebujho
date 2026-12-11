from .helpers import blk, step


def mcq(question, options, correct_index, explanation):
    return {
        "question": question,
        "options": options,
        "correct_index": correct_index,
        "explanation": explanation,
    }


C_MODULE_TAGS = {
    1: "MAKAUT 1st/2nd Sem, B.Sc CS, Diploma",
    2: "MAKAUT 1st/2nd Sem, B.Sc CS, Diploma",
    3: "MAKAUT 1st/2nd Sem, B.Sc CS, Diploma",
    4: "MAKAUT 1st/2nd Sem, B.Sc CS, Diploma",
    5: "MAKAUT 1st/2nd Sem, B.Sc CS",
    6: "MAKAUT 1st/2nd Sem, B.Sc CS",
    7: "MAKAUT 1st/2nd Sem, B.Sc CS",
    8: "B.Sc CS, Diploma",
}


# 3 tailored Output-Prediction MCQs for each of the 32 C topics
C_QUIZZES = {
    "history-and-why-learn-c": [
        mcq('What is the output of:\nint y = 1972;\nprintf("%d", y + 1);', ["1972", "1973", "y + 1", "Compile Error"], 1, "y holds 1972 in RAM, so y + 1 evaluates to 1973."),
        mcq('Which line is required before calling printf() in standard C?', ["#include <stdio.h>", "#include <math.h>", "#define stdio", "import stdio"], 0, "<stdio.h> declares printf() and scanf()."),
        mcq('What happens if you name the entry function Main() instead of main()?', ["Runs normally", "Prints 0", "Linker error: undefined reference to main", "Skips return 0"], 2, "C is case-sensitive and looks specifically for lowercase main()."),
    ],
    "c-compilation-process": [
        mcq('Given #define X 2+3, what does printf("%d", X * 2); print?', ["10", "8", "12", "Compile Error"], 1, "Preprocessor expands X * 2 textually as 2+3 * 2 = 2 + 6 = 8."),
        mcq('Which file extension is produced right after the Assembly stage?', [".i", ".s", ".o", ".exe"], 2, "Preprocessing -> .i, Compilation -> .s, Assembly -> .o, Linking -> executable."),
        mcq('Misspelling printf as prntf without a prototype typically fails at which stage?', ["Preprocessing", "Assembly", "Linking", "Execution"], 2, "The linker cannot resolve the undefined symbol prntf."),
    ],
    "variables-and-data-types": [
        mcq('What does printf("%d", 5 / 2); print?', ["2.5", "2", "3", "2.0"], 1, "Integer division truncates the decimal part, yielding 2."),
        mcq('What is the output of:\nchar c = \'A\';\nprintf("%d", c);', ["A", "65", "97", "Error"], 1, "char stores the ASCII integer code; 'A' has ASCII value 65."),
        mcq('What does:\nint a = 10; a = a + 5;\nprintf("%d", a); print?', ["10", "5", "15", "Address of a"], 2, "The value at a's RAM address is overwritten with 15."),
    ],
    "input-output-scanf-printf": [
        mcq('What does printf("Score: 90%%"); print?', ["Score: 90%%", "Score: 90%", "Score: 90", "Error"], 1, "%% escapes and prints a single literal % character."),
        mcq('What happens if you write scanf("%d", x); without &?', ["Reads into x safely", "Prints x", "Likely Segmentation Fault (treats x's value as an address)", "Compiles as 0"], 2, "scanf() expects a memory address (&x); passing x's value accesses invalid memory."),
        mcq('What does printf("%.1f", 8.76); print?', ["8.7", "8.8", "8.76", "9"], 1, "%.1f rounds to 1 decimal place: 8.8."),
    ],
    "arithmetic-and-relational-operators": [
        mcq('What does printf("%d", 17 % 5); print?', ["3", "2", "3.4", "0"], 1, "% returns the remainder of 17 divided by 5, which is 2."),
        mcq('What is the output of:\nint a = 5;\nprintf("%d", a > 3);', ["true", "5", "1", "0"], 2, "Relational operators return integer 1 for true and 0 for false."),
        mcq('What does:\nint x = 4;\nprintf("%d", x++); print?', ["5", "4", "6", "Error"], 1, "Post-increment x++ returns 4 first, then increments x to 5."),
    ],
    "if-else-ladder-leap-year": [
        mcq('For int y = 1900; what does the standard leap-year ladder output?', ["Leap Year", "Not a Leap Year", "Both", "Error"], 1, "1900 % 400 != 0, and 1900 % 100 == 0, so it is Not a Leap Year."),
        mcq('What does:\nint x = 0;\nif (x = 5) printf("YES"); else printf("NO"); print?', ["NO", "YES", "0", "Compile Error"], 1, "x = 5 assigns 5 (non-zero/TRUE), so YES prints!"),
        mcq('What does:\nif (1 > 2); printf("Hi"); print?', ["Nothing", "Hi", "Compile Error", "0"], 1, "The trailing semicolon ends the if statement early, so printf(\"Hi\") always runs."),
    ],
    "switch-case-calculator": [
        mcq('What does:\nint x = 1;\nswitch(x){ case 1: printf("A"); case 2: printf("B"); break; } print?', ["A", "AB", "B", "Error"], 1, "Missing break in case 1 causes fall-through into case 2, printing AB."),
        mcq('Which data type CANNOT be passed to switch(expr) in C?', ["int", "char", "float", "enum"], 2, "switch only accepts integral types (int, char, enum)."),
        mcq('What runs if none of the case labels match and there is no default?', ["First case", "Last case", "Nothing inside switch executes", "Crash"], 2, "Execution simply skips past the switch block."),
    ],
    "ternary-and-bitwise-operators": [
        mcq('What does printf("%d", 5 & 3); print?', ["1", "7", "8", "0"], 0, "0101 & 0011 equals 0001 (decimal 1)."),
        mcq('What does printf("%d", 3 << 2); print?', ["6", "12", "5", "1"], 1, "Shifting 3 left by 2 bits computes 3 * 2^2 = 12."),
        mcq('What does:\nint a = 4, b = 9;\nprintf("%d", (a > b) ? a : b); print?', ["4", "9", "1", "0"], 1, "4 > 9 is false, so ternary returns b (9)."),
    ],
    "for-loop-dry-run": [
        mcq('What is the value of i after: for (i = 1; i <= 3; i++) {}', ["3", "4", "2", "0"], 1, "i increments to 4, then 4 <= 3 fails and exits the loop."),
        mcq('What does:\nint s = 0;\nfor(int i=1; i<=3; i++) s += i;\nprintf("%d", s); print?', ["3", "5", "6", "10"], 2, "1 + 2 + 3 = 6."),
        mcq('How many times does "Hi" print?\nfor(int i=0; i<3; i++); printf("Hi");', ["3", "4", "1", "0"], 2, "The semicolon makes the loop body empty; printf(\"Hi\") runs once afterward."),
    ],
    "while-loop-reverse-number": [
        mcq('What does the reverse-number loop output for n = 120?', ["021", "21", "120", "12"], 1, "Leading zero is dropped in an integer, giving 21."),
        mcq('What is the final value of n after while (n > 0) { n /= 10; } starting from n = 123?', ["1", "0", "-1", "123"], 1, "123 -> 12 -> 1 -> 0, then 0 > 0 fails."),
        mcq('What does 456 % 10 evaluate to?', ["45", "6", "4", "56"], 1, "Modulo 10 extracts the rightmost digit: 6."),
    ],
    "do-while-loop": [
        mcq('What does:\nint c = 5;\ndo { printf("%d ", c); c++; } while (c < 3); print?', ["Nothing", "5 ", "5 6 ", "3 "], 1, "do-while executes the body once before testing 6 < 3 (FALSE)."),
        mcq('What is the minimum number of times a do-while body executes?', ["0", "1", "2", "Depends on condition"], 1, "Exit-controlled loops always run at least 1 time."),
        mcq('Which punctuation is required right after while(cond) in a do-while loop?', ["Colon :", "Semicolon ;", "Comma ,", "None"], 1, "do { ... } while (cond); requires a trailing semicolon."),
    ],
    "nested-loops-star-pattern": [
        mcq('How many total * characters print for rows = 4 in a 1..i triangle?', ["4", "8", "10", "16"], 2, "1 + 2 + 3 + 4 = 10 stars."),
        mcq('In for(i=1; i<=2; i++) for(j=1; j<=3; j++) printf("*"); how many stars print?', ["5", "6", "3", "2"], 1, "2 outer rows * 3 inner columns = 6 stars."),
        mcq('Where should printf("\\n"); be placed to separate pattern rows?', ["Inside inner loop", "End of outer loop", "Before outer loop", "After return 0"], 1, "One newline after all columns of row i finish printing."),
    ],
    "1d-arrays-contiguous-ram-memory": [
        mcq('If int a[3] starts at 0x1000 (4-byte int), what is the address of a[2]?', ["0x1002", "0x1004", "0x1008", "0x100C"], 2, "0x1000 + 2 * 4 = 0x1008."),
        mcq('What does:\nint a[4] = {10, 20};\nprintf("%d", a[3]); print?', ["Garbage", "20", "0", "Error"], 2, "Partially initialized arrays zero-fill remaining elements."),
        mcq('What is sizeof(int a[5]) on a 4-byte int system?', ["5", "10", "20", "4"], 2, "5 elements * 4 bytes = 20 bytes."),
    ],
    "linear-search-program": [
        mcq('In arr = {14, 29, 42}, what index is returned for key = 29?', ["0", "1", "2", "-1"], 1, "29 sits at index 1."),
        mcq('What is the worst-case time complexity of Linear Search on N elements?', ["O(1)", "O(log N)", "O(N)", "O(N^2)"], 2, "It may scan all N elements if the key is last or absent."),
        mcq('Why initialize pos = -1 before searching?', ["Saves RAM", "-1 is not a valid array index, distinguishing 'not found' from index 0", "Makes loop faster", "Required by C"], 1, "Index 0 is valid, so -1 unambiguously indicates missing."),
    ],
    "2d-matrix-addition": [
        mcq('How many bytes does int m[2][3] occupy (4-byte int)?', ["12", "24", "16", "6"], 1, "2 * 3 * 4 = 24 bytes."),
        mcq('In row-major RAM order, which element immediately follows a[0][1] in int a[2][2]?', ["a[1][0]", "a[1][1]", "a[0][0]", "None"], 0, "Row 0 finishes at a[0][1], followed by Row 1 starting at a[1][0]."),
        mcq('Given a[1][1]=4 and b[1][1]=8, what is c[1][1] = a[1][1] + b[1][1]?', ["4", "8", "12", "32"], 2, "4 + 8 = 12."),
    ],
    "strings-and-null-terminator": [
        mcq('What does strlen("CSE") + sizeof("CSE") evaluate to?', ["6", "7", "8", "3"], 1, "strlen is 3 and sizeof includes '\\0' (4), so 3 + 4 = 7."),
        mcq('Which character marks the end of every valid C string?', ["'\\n'", "' '", "'\\0'", "EOF"], 2, "The null terminator '\\0' (ASCII 0) ends C strings."),
        mcq('What does printf("%c", "Code"[2]); print?', ["C", "o", "d", "e"], 2, "Index 0='C', 1='o', 2='d'."),
    ],
    "user-defined-functions": [
        mcq('What does:\nint f(int x) { return x * 2; }\nint main(){ printf("%d", f(f(3))); } print?', ["6", "9", "12", "Error"], 2, "f(3) returns 6, then f(6) returns 12."),
        mcq('Where do local variables inside a called function live in RAM?', ["Heap", "Stack Frame", "ROM", "Disk"], 1, "Each function call pushes its local variables onto the Call Stack."),
        mcq('Which keyword specifies a function returns no value?', ["null", "empty", "void", "none"], 2, "void indicates no return value."),
    ],
    "call-by-value-vs-call-by-reference": [
        mcq('What does:\nvoid inc(int x){ x+=10; }\nint main(){ int a=5; inc(a); printf("%d", a); } print?', ["15", "5", "10", "0"], 1, "Call by Value modifies only the copy x; a remains 5."),
        mcq('What does:\nvoid inc(int *p){ *p+=10; }\nint main(){ int a=5; inc(&a); printf("%d", a); } print?', ["5", "15", "10", "Address"], 1, "Passing &a lets *p modify a directly in RAM."),
        mcq('Passing an array name arr to a function uses which behavior?', ["Full array copy", "Base address pointer is passed", "Global variable copy", "Compile error"], 1, "Arrays decay to &arr[0], letting functions modify elements directly."),
    ],
    "recursion-call-stack-factorial": [
        mcq('What does fact(4) return for if(n<=1) return 1; return n*fact(n-1);?', ["12", "24", "10", "4"], 1, "4 * 3 * 2 * 1 = 24."),
        mcq('What error occurs if you omit the base case in a recursive function?', ["Syntax error", "Linker error", "Stack Overflow", "Division by zero"], 2, "Infinite frames exhaust Stack RAM."),
        mcq('How many stack frames of fact() exist simultaneously at the deepest point of fact(3)?', ["1", "2", "3", "6"], 2, "fact(3), fact(2), and fact(1) are all active when fact(1) hits the base case."),
    ],
    "fibonacci-series-recursion": [
        mcq('What is fib(5) for fib(0)=0, fib(1)=1, fib(n)=fib(n-1)+fib(n-2)?', ["3", "5", "8", "13"], 1, "Sequence: 0, 1, 1, 2, 3, 5 -> fib(5) = 5."),
        mcq('How many total calls to fib() happen when computing fib(3)?', ["3", "4", "5", "6"], 2, "fib(3) -> fib(2)+fib(1); fib(2) -> fib(1)+fib(0) => 5 calls."),
        mcq('Why is naive recursive Fibonacci slower than a loop for N=40?', ["Uses Heap", "Recomputes overlapping subproblems in O(2^N)", "Overflow", "Uses pointers"], 1, "Same values like fib(2) get recalculated exponentially many times."),
    ],
    "pointer-basics-address-of": [
        mcq('What does:\nint x = 10, *p = &x;\n*p = 25;\nprintf("%d", x); print?', ["10", "25", "Address of x", "Error"], 1, "*p = 25 writes 25 directly into x's RAM address."),
        mcq('What does &x return?', ["Value of x", "RAM memory address of x", "Size of x", "0"], 1, "& is the address-of operator."),
        mcq('In int *p, q; what is the data type of q?', ["int*", "int", "void*", "char"], 1, "The * binds only to p, so q is a plain int."),
    ],
    "pointer-arithmetic-in-c": [
        mcq('If int *p = 0x1000 (4-byte int), what is p + 2?', ["0x1002", "0x1004", "0x1008", "0x1010"], 2, "0x1000 + 2 * 4 = 0x1008."),
        mcq('In int a[3] = {10, 20, 30}; int *p = a; p++; what does *p print?', ["10", "20", "30", "0x1004"], 1, "p++ advances 4 bytes to a[1], which holds 20."),
        mcq('What does (*p)++ do compared to *p++?', ["Both advance p", "(*p)++ increments the value pointed to; *p++ advances the pointer", "Both increment value", "Compile error"], 1, "Parentheses force dereferencing first, then incrementing the target value."),
    ],
    "pointers-with-arrays": [
        mcq('In int a[3] = {5, 15, 25}; what does *(a + 2) equal?', ["5", "15", "25", "7"], 2, "*(a + 2) is equivalent to a[2], which is 25."),
        mcq('What does 2[a] evaluate to in C for int a[3] = {5, 15, 25};?', ["Compile Error", "25", "5", "Address"], 1, "2[a] translates to *(2 + a) == *(a + 2) == 25."),
        mcq('Which statement causes a compile error for int a[3]?', ["int *p = a;", "printf(\"%d\", *a);", "a++;", "*(a + 1) = 9;"], 2, "An array name is a constant base address, not an assignable lvalue."),
    ],
    "swapping-two-numbers-using-pointers": [
        mcq('After int a=10, b=20; swap(&a, &b); what does printf("%d %d", a, b); print?', ["10 20", "20 10", "20 20", "10 10"], 1, "swap(&a, &b) exchanges values in RAM via pointers p1 and p2."),
        mcq('What happens if swap() only runs int *t = p1; p1 = p2; p2 = t; without *?', ["Swaps a and b", "a and b stay unchanged in main()", "Compile error", "Zeros a and b"], 1, "Only local pointer copies inside swap() trade addresses."),
        mcq('What happens if you call swap(&x, &x) using the XOR trick without temp?', ["Works fine", "x becomes 0!", "Doubles x", "Compile error"], 1, "x ^ x is 0, wiping out the shared memory box!"),
    ],
    "structures-and-memory-layout": [
        mcq('Which operator accesses a struct member through a pointer ptr?', [". (dot)", "-> (arrow)", "::", "&"], 1, "Use ptr->member (equivalent to (*ptr).member)."),
        mcq('What punctuation is mandatory after the closing brace of struct Student { ... }?', ["Colon", "Semicolon ;", "Comma", "Nothing"], 1, "Struct declarations must end with a semicolon."),
        mcq('Can you write if (s1 == s2) for two struct Student variables in C?', ["Yes", "No, compile error—compare fields individually", "Only if same size", "Compares addresses"], 1, "C does not support == directly on structs."),
    ],
    "array-of-structures-student-record": [
        mcq('For struct Student cls[2] = {{1,88},{2,95}}; what does cls[1].marks print?', ["1", "88", "2", "95"], 3, "cls[1] is the second record; .marks is 95."),
        mcq('Which syntax correctly accesses the roll of the first student?', ["cls.roll[0]", "cls[0].roll", "cls->0.roll", "*cls.roll"], 1, "Index the array first (cls[0]), then access member (.roll)."),
        mcq('How many bytes does struct { int r; int m; } a[3]; use (4-byte int)?', ["8", "12", "24", "32"], 2, "3 structs * 8 bytes each = 24 bytes."),
    ],
    "union-vs-structure-memory-sharing": [
        mcq('For union Data { int i; char c; }; (4B int, 1B char), what is sizeof(union Data)?', ["5", "4", "1", "8"], 1, "A union's size equals its largest member (4 bytes)."),
        mcq('If d.i = 65; in union Data { int i; char c; }; what does printf("%c", d.c); print on little-endian?', ["Nothing", "A", "65", "Error"], 1, "d.c shares the low byte at 0x1000, reading 65 as ASCII 'A'."),
        mcq('How many union fields can hold independent values simultaneously?', ["All of them", "Only one at a time", "Two", "Zero"], 1, "All union members overlap at the exact same RAM address."),
    ],
    "enum-and-typedef": [
        mcq('Given enum L { LOW = 1, MED, HIGH }; what is HIGH?', ["2", "3", "0", "4"], 1, "Auto-increment assigns LOW=1, MED=2, HIGH=3."),
        mcq('What does enum default to if the first constant has no explicit value?', ["1", "0", "-1", "Garbage"], 1, "The first enumerator defaults to 0."),
        mcq('With typedef int* IPtr; what are a and b in IPtr a, b;?', ["Both int*", "a is int*, b is int", "Both int", "Error"], 0, "typedef creates a real type alias, so both a and b become int*."),
    ],
    "dynamic-memory-malloc-and-calloc": [
        mcq('Which function initializes all allocated Heap bytes to 0?', ["malloc()", "calloc()", "free()", "sizeof()"], 1, "calloc(n, size) zero-initializes every allocated byte."),
        mcq('Where does memory returned by malloc() reside?', ["Stack", "Heap", "ROM", "CPU Cache only"], 1, "Dynamic allocations always live on the Heap segment."),
        mcq('What does malloc() return when the OS cannot allocate requested RAM?', ["0", "-1", "NULL", "Garbage"], 2, "Failed allocations return NULL."),
    ],
    "realloc-and-free-preventing-memory-leaks": [
        mcq('What bug occurs if you allocate with malloc() in a loop and never call free()?', ["Syntax error", "Memory Leak", "Stack Overflow", "Compile warning"], 1, "Unfreed heap blocks remain locked until process exit."),
        mcq('Why set arr = NULL; immediately after free(arr);?', ["Frees more RAM", "Prevents dangling pointer use & double-free crashes", "Required by gcc", "Resets Heap"], 1, "free(NULL) is safe and prevents accessing freed memory."),
        mcq('What does realloc(NULL, 16) behave like?', ["Returns NULL", "Frees memory", "Behaves like malloc(16)", "Crashes"], 2, "Passing NULL to realloc allocates a fresh block of 16 bytes."),
    ],
    "file-handling-fopen-fprintf-fscanf": [
        mcq('Which fopen() mode erases existing file content when opening?', ["\"r\"", "\"w\"", "\"a\"", "\"r+\""], 1, "\"w\" truncates existing files to zero length before writing."),
        mcq('What does fopen("missing.txt", "r") return?', ["Creates file", "NULL", "0", "-1"], 1, "Opening a nonexistent file in read mode returns NULL."),
        mcq('Which function flushes buffered file data and releases the OS file handle?', ["fflush()", "fclose()", "free()", "feof()"], 1, "fclose(fp) flushes buffers and closes the stream."),
    ],
    "command-line-arguments-argc-argv": [
        mcq('If you run ./app 15 25, what is argc?', ["2", "3", "1", "4"], 1, "./app (0), 15 (1), and 25 (2) -> argc is 3."),
        mcq('What is always stored in argv[0]?', ["First number", "Program/executable name", "NULL", "argc"], 1, "argv[0] holds the invoked program name."),
        mcq('Which function converts string argv[1] into an int?', ["itoa()", "atoi()", "strlen()", "strcmp()"], 1, "atoi() (ASCII to Integer) parses numeric strings into int."),
    ],
}


C_ERROR_MODULE = {
    "title": "Common C Errors Decoder",
    "slug": "common-c-errors-decoder",
    "order": 9,
    "university_tags": "MAKAUT 1st/2nd Sem, B.Sc CS, Diploma",
    "description": "Visual RAM post-mortems showing why Segmentation Faults, Dangling Pointers, Buffer Overflows, and Wild Pointers crash C programs.",
    "topics": [
        {
            "title": "Segmentation Fault (NULL Dereference)",
            "slug": "c-error-segmentation-fault-null",
            "content_type": "Error Decoder",
            "order": 1,
            "meta_description": "Decode Segmentation Fault (SIGSEGV) in C visually! See what happens in RAM when dereferencing a NULL (0x0000) pointer.",
            "code_snippet": (
                "#include <stdio.h>\n"
                "\n"
                "int main() {\n"
                "    int *ptr = NULL;\n"
                "    // BUG: Dereferencing address 0x0000\n"
                "    *ptr = 42;\n"
                "    printf(\"%d\\n\", *ptr);\n"
                "    return 0;\n"
                "}"
            ),
            "visual_config_json": {
                "steps": [
                    step(1, 4, "ptr at 0x1000 is initialized to NULL (0x0000), a protected invalid memory page.", [blk("0x1000", "ptr", "NULL (0x0)", "int*")], ""),
                    step(2, 6, "CRASH! *ptr = 42 tries to write into protected address 0x0000 -> OS raises SIGSEGV!", [blk("0x1000", "ptr", "NULL -> CRASH!", "int*")], "Segmentation fault (core dumped)", "SIGSEGV: Access Violation at 0x0000 (ERROR)"),
                    step(3, 6, "FIX: Always guard with `if (ptr != NULL)` or point ptr to a valid variable like `&x` before dereferencing.", [blk("0x1000", "ptr", "0x1004", "int*", "0x1004"), blk("0x1004", "x", "42", "int")], "42"),
                ]
            },
            "english_explanation": """
<h2>Decoding Segmentation Faults (<code>SIGSEGV</code>) in C</h2>
<p>Few error messages terrify college students more than <code>Segmentation fault (core dumped)</code>. Yet inside our RAM Memory X-Ray View, the cause is crystal clear: your program tried to read or write a <strong>protected or unmapped memory address</strong>—most commonly <code>NULL</code> (<code>0x0000</code>).</p>
<h3>Real-Life Analogy: Trying to Unlock House #0 That Doesn't Exist</h3>
<p>The operating system reserves address <code>0x0000</code> specifically as a non-existent sentinel so no valid variable ever lives there. When you execute <code>*ptr = 42;</code> while <code>ptr</code> holds <code>NULL</code>, the CPU's Memory Management Unit (MMU) catches the illegal write and immediately kills your process with signal <code>SIGSEGV</code> to protect the OS and other programs.</p>
<h3>Top 3 Causes in College Labs</h3>
<ul>
  <li><strong>Missing <code>&amp;</code> in <code>scanf("%d", x)</code>:</strong> Passes <code>0</code> instead of <code>&amp;x</code>.</li>
  <li><strong>Dereferencing <code>NULL</code> from <code>malloc()</code> or <code>fopen()</code>:</strong> Calling <code>fscanf(fp, ...)</code> when <code>fopen()</code> returned <code>NULL</code>.</li>
  <li><strong>Way-out-of-bounds array index:</strong> Writing to <code>arr[50000]</code> beyond the stack page.</li>
</ul>
<h3>How to Fix It &amp; Exam Viva Strategy</h3>
<p>Always check <code>if (ptr != NULL)</code> before dereferencing pointers returned by <code>malloc()</code>, <code>calloc()</code>, or <code>fopen()</code>, and compile with <code>gcc -Wall -Wextra -g</code> so AddressSanitizer or GDB pinpoints the exact crashing line. In our RAM Memory X-Ray View, look closely at Step 2 versus Step 3: as soon as <code>ptr</code> points to a real stack variable <code>x</code> at <code>0x1004</code> instead of <code>0x0000</code>, the write succeeds safely and prints <code>42</code>. When external examiners ask why segmentation faults happen at runtime rather than compile time, explain that the compiler sees valid C pointer syntax (<code>*ptr = 42</code>), while only the CPU's virtual memory hardware catches the illegal <code>0x0000</code> address during execution.</p>
""".strip(),
            "bengali_explanation": """
<p>সি প্রোগ্রামিংয়ের সবচেয়ে পরিচিত ক্র্যাশ হলো <strong>Segmentation Fault (SIGSEGV)</strong>। সহজ ভাষায়, তোমার প্রোগ্রাম এমন কোনো RAM ঠিকানা পড়তে বা লিখতে চেষ্টা করেছে যার অনুমতি অপারেটিং সিস্টেম দেয়নি—বিশেষ করে <code>NULL (0x0000)</code> ঠিকানা! উপরের কোডে <code>ptr</code>-এর মান <code>NULL</code> রেখেই <code>*ptr = 42;</code> চালালে সিপিইউ অবৈধ মেমোরি অ্যাক্সেস ধরে ফেলে এবং প্রোগ্রাম তৎক্ষণাৎ বন্ধ করে দেয়। কলেজের ল্যাবে মূলত ৩ কারণে এটি ঘটে: <code>scanf()</code>-এ <code>&amp;</code> ভুলে যাওয়া, <code>fopen()</code> বা <code>malloc()</code> থেকে পাওয়া <code>NULL</code> পয়েন্টার চেক না করা, অথবা অ্যারের সীমার অনেক বাইরে লেখা। ডিরেফারেন্স করার আগে <code>if (ptr != NULL)</code> চেক করলে এবং বৈধ ভ্যারিয়েবলের ঠিকানা দিলে এটি সহজেই এড়ানো যায়।</p>
""".strip(),
            "viva_questions": [
                {"question": "What triggers a Segmentation Fault (SIGSEGV) in C?", "answer": "Attempting to read or write an invalid or protected RAM address, such as dereferencing a NULL or wild pointer."},
                {"question": "Why does the OS kill the program on NULL dereference?", "answer": "Address 0x0000 is intentionally left unmapped by the OS virtual memory system so invalid pointer usage is caught immediately."},
                {"question": "Which compiler flag helps locate the exact line causing a segfault?", "answer": "Compiling with -g (debug symbols) and -fsanitize=address (AddressSanitizer), or inspecting with gdb."},
            ],
            "quiz_json": [
                mcq("What happens when *ptr = 42 executes while ptr == NULL?", ["Prints 42", "Assigns 0", "Segmentation Fault (SIGSEGV)", "Compile error"], 2, "Address 0x0000 is unmapped, causing an immediate access violation."),
                mcq("Which fix prevents NULL pointer dereference crashes?", ["Use float*", "Check if (ptr != NULL) first", "Use register", "Omit return 0"], 1, "Guarding with if (ptr != NULL) avoids invalid memory writes."),
                mcq("Which common scanf typo causes a segfault?", ["scanf(\"%d\", &x);", "scanf(\"%d\", x);", "scanf(\"%f\", &y);", "scanf(\" %c\", &c);"], 1, "Omitting & passes x's value as a memory address."),
            ],
        },
        {
            "title": "Dangling Pointer After free()",
            "slug": "c-error-dangling-pointer-free",
            "content_type": "Error Decoder",
            "order": 2,
            "meta_description": "See what a Dangling Pointer looks like in RAM after free(p) and how setting p = NULL prevents use-after-free bugs.",
            "code_snippet": (
                "#include <stdio.h>\n"
                "#include <stdlib.h>\n"
                "\n"
                "int main() {\n"
                "    int *p = (int*)malloc(sizeof(int));\n"
                "    *p = 99;\n"
                "    free(p);\n"
                "    // BUG: p still holds freed 0x5000!\n"
                "    printf(\"%d\\n\", *p);\n"
                "    return 0;\n"
                "}"
            ),
            "visual_config_json": {
                "steps": [
                    step(1, 5, "malloc() reserves 0x5000 on the Heap and stores 0x5000 inside p.", [blk("0x1000", "p", "0x5000", "int*", "0x5000"), blk("0x5000", "heap block", "?", "heap int")], ""),
                    step(2, 6, "*p = 99 writes 99 safely into 0x5000.", [blk("0x1000", "p", "0x5000", "int*", "0x5000"), blk("0x5000", "heap block", "99", "heap int")], ""),
                    step(3, 7, "free(p) returns 0x5000 to the OS, yet p STILL holds 0x5000 (DANGLING!).", [blk("0x1000", "p", "0x5000 (dangling)", "int*", "0x5000"), blk("0x5000", "freed block", "freed", "heap int")], "", "Use-After-Free Risk!"),
                    step(4, 9, "ERROR: Reading *p accesses freed memory (undefined behavior / corrupted data!). Fix: add `p = NULL;` right after `free(p);`.", [blk("0x1000", "p", "NULL (safe)", "int*")], "Undefined / Crash without p = NULL;", "FIX: p = NULL after free(p)"),
                ]
            },
            "english_explanation": """
<h2>Decoding Dangling Pointers &amp; Use-After-Free Bugs</h2>
<p>A <strong>dangling pointer</strong> is a pointer that still holds the RAM address of a memory block that has already been deallocated—either by calling <code>free(p)</code> on Heap memory or by returning the address of a local Stack variable after its function exits.</p>
<h3>Real-Life Analogy: Checking Out of a Hotel Yet Keeping the Room Key</h3>
<p>Calling <code>free(p)</code> is like checking out of Hotel Room <code>0x5000</code>. The hotel immediately hands that room to another guest (another <code>malloc()</code> call!). If you keep your old keycard (<code>p</code> still storing <code>0x5000</code>) and barge back in with <code>*p</code>, you overwrite or read someone else's data!</p>
<h3>Why <code>free(p)</code> Does Not Automatically Zero <code>p</code></h3>
<p>Because <code>free()</code> receives <code>p</code> by value (a copy of the address), C cannot modify your caller variable <code>p</code> inside <code>free()</code>. Therefore, <code>p</code> remains dangling at <code>0x5000</code> unless <em>you</em> explicitly clear it.</p>
<h3>The Golden Fix &amp; RAM Walkthrough</h3>
<ul>
  <li>Always write two lines together: <code>free(p); p = NULL;</code> so any accidental subsequent check of <code>if (p != NULL)</code> catches it cleanly and calling <code>free(p)</code> a second time becomes a harmless no-op.</li>
  <li>Never return the address of a local non-static variable (<code>int x = 5; return &amp;x;</code>) because <code>x</code>'s stack frame vanishes as soon as the function returns.</li>
  <li>Notice in the RAM Memory X-Ray View that during Step 3, <code>p</code>'s orange pointer arrow still aims at the released block <code>0x5000</code>—showing visually why use-after-free bugs are so treacherous. Clearing <code>p = NULL</code> removes that stale arrow immediately and keeps your heap allocator healthy in long-running programs.</li>
</ul>
""".strip(),
            "bengali_explanation": """
<p>কোনো ডাইনামিক মেমোরি ব্লক <code>free(p)</code> দিয়ে ছেড়ে দেওয়ার পরেও যদি পয়েন্টারটি পুরোনো ঠিকানা (<code>0x5000</code>) ধরে রাখে, তবে তাকে <strong>Dangling Pointer</strong> বলে। অনেকটা হোটেল রুম ছেড়ে দেওয়ার পরেও চাবি নিজের পকেটে রেখে দেওয়ার মতো! চাবি দিয়ে পরে আবার <code>*p</code> ব্যবহার করলে অন্যের ডেটা নষ্ট হতে পারে বা প্রোগ্রাম ক্র্যাশ করতে পারে—একে Use-After-Free বাগ বলে। মনে রাখবে, <code>free(p)</code> শুধু মেমোরি মুক্ত করে, <code>p</code>-এর মান নিজে থেকে মুছে দেয় না। তাই <code>free(p);</code> লেখার ঠিক পরের লাইনেই <code>p = NULL;</code> লিখে দেওয়া উচিত, যাতে পয়েন্টারটি আর ভুল ঠিকানা নির্দেশ না করে এবং ডাবল-ফ্রি এরর না ঘটে।</p>
""".strip(),
            "viva_questions": [
                {"question": "What is a dangling pointer in C?", "answer": "A pointer that continues to hold the address of memory that has already been freed or whose stack frame went out of scope."},
                {"question": "Does calling free(p) automatically set p to NULL?", "answer": "No, free() receives p by value and only releases the Heap block; you must explicitly set p = NULL afterward."},
                {"question": "How else can a dangling pointer arise besides free()?", "answer": "Returning the address of a local stack variable from a function after the function exits."},
            ],
            "quiz_json": [
                mcq("After free(p), what value does p hold if you do not assign NULL?", ["0", "NULL", "The old freed address (dangling)", "-1"], 2, "free() does not modify the caller's pointer variable."),
                mcq("What happens if you call free(p) twice on a non-NULL pointer?", ["Safe no-op", "Double-free heap corruption / crash", "Frees twice as much RAM", "Returns 0"], 1, "Double-free corrupts heap metadata; setting p = NULL prevents it."),
                mcq("Which practice eliminates dangling pointers after deallocation?", ["free(p); p = NULL;", "p++;", "realloc(p, 0);", "sizeof(p);"], 0, "Setting p = NULL ensures p no longer references freed memory."),
            ],
        },
        {
            "title": "Buffer Overflow / Off-by-One Write",
            "slug": "c-error-buffer-overflow-off-by-one",
            "content_type": "Error Decoder",
            "order": 3,
            "meta_description": "Visualize Stack Buffer Overflow in C! See how writing a[3] = 99 on int a[3] silently corrupts adjacent RAM variable admin.",
            "code_snippet": (
                "#include <stdio.h>\n"
                "\n"
                "int main() {\n"
                "    int a[3] = {1, 2, 3};\n"
                "    int flag = 0;\n"
                "    // BUG: Valid indices are 0..2, NOT 3!\n"
                "    a[3] = 99;\n"
                "    printf(\"flag=%d\\n\", flag);\n"
                "    return 0;\n"
                "}"
            ),
            "visual_config_json": {
                "steps": [
                    step(1, 5, "a[0..2] sit at 0x1000..0x1008, and neighboring variable flag sits right after at 0x100C.", [blk("0x1000", "a[0]", "1"), blk("0x1004", "a[1]", "2"), blk("0x1008", "a[2]", "3"), blk("0x100C", "flag", "0")], ""),
                    step(2, 7, "OVERFLOW! a[3] computes 0x1000 + 3*4 = 0x100C, silently overwriting neighboring `flag` with 99!", [blk("0x1000", "a[0]", "1"), blk("0x1004", "a[1]", "2"), blk("0x1008", "a[2]", "3"), blk("0x100C", "flag (corrupted!)", "99")], "", "Buffer Overflow at 0x100C (ERROR)"),
                    step(3, 8, "printf() prints corrupted flag=99! FIX: always keep loop/index < array size (0..2).", [blk("0x1000", "a[0]", "1"), blk("0x1004", "a[1]", "2"), blk("0x1008", "a[2]", "3"), blk("0x100C", "flag (corrupted!)", "99")], "flag=99"),
                ]
            },
            "english_explanation": """
<h2>Decoding Buffer Overflows &amp; Off-by-One Bugs in C</h2>
<p>Because C prioritizes raw speed over safety checks, it performs <strong>zero automatic array bounds checking</strong>. Writing past the end of an array—even by a single slot (an <strong>off-by-one error</strong> like writing <code>a[3]</code> on an array of size <code>3</code>)—spills directly into neighboring RAM boxes, silently corrupting unrelated variables or return addresses.</p>
<h3>Real-Life Analogy: Overflowing Water Into Your Neighbor's Locker</h3>
<p>In RAM, variables sit side by side without brick walls between them. If <code>a[0..2]</code> occupies <code>0x1000..0x1008</code> and <code>flag</code> sits next door at <code>0x100C</code>, writing to <code>a[3]</code> computes <code>0x1000 + 12 = 0x100C</code> and overwrites <code>flag</code> without any compiler error!</p>
<h3>Why Buffer Overflows Are Dangerous</h3>
<ul>
  <li><strong>Silent data corruption:</strong> Variables change values mysteriously even though you never assigned to them.</li>
  <li><strong>Security vulnerabilities:</strong> Overwriting function return addresses on the stack via unchecked string functions like <code>gets()</code> or <code>strcpy()</code> is one of the oldest security exploits in computing.</li>
</ul>
<h3>How to Prevent It &amp; Lab Viva Tips</h3>
<p>Always use strict <code>&lt;</code> bounds (<code>for (i = 0; i &lt; 3; i++)</code>) rather than <code>&lt;= 3</code>, and prefer bounded functions like <code>fgets()</code> and <code>snprintf()</code> over <code>gets()</code> and <code>sprintf()</code>. In our RAM Memory X-Ray View, Step 2 highlights how <code>a[3] = 99;</code> maps straight onto <code>flag</code>'s memory box (<code>0x100C</code>), turning <code>flag</code> from <code>0</code> to <code>99</code> even though <code>flag</code> was never touched! When compiling in college labs, passing <code>-fsanitize=address</code> to GCC catches out-of-bounds array writes on the exact offending line immediately during testing.</p>
""".strip(),
            "bengali_explanation": """
<p>সি ভাষা অ্যারের সীমানা (Bounds Checking) নিজে থেকে যাচাই করে না। তাই ৩ ঘরের একটি অ্যারে <code>int a[3]</code>-এ ভুল করে <code>a[3] = 99;</code> লিখলে কোনো কম্পাইল এরর আসে না—বরং মেমোরির ঠিক পাশের ঠিকানায় (<code>0x100C</code>) থাকা অন্য ভ্যারিয়েবল (যেমন <code>flag</code>) নষ্ট হয়ে যায়! একে <strong>Buffer Overflow</strong> বা Off-by-One বাগ বলে। পরীক্ষায় লুপ চালানোর সময় <code>i &lt;= 3</code> লিখলেই এই ভুলটি বেশি হয়। এটি আটকাতে সবসময় শূন্য-ভিত্তিক ইনডেক্সে <code>i &lt; N</code> ব্যবহার করবে, অ্যারের শেষ উপাদানটি হলো <code>N-1</code> তা মনে রাখবে এবং স্ট্রিং ইনপুটের জন্য অনিরাপদ <code>gets()</code>-এর বদলে <code>fgets()</code> ব্যবহার করবে।</p>
""".strip(),
            "viva_questions": [
                {"question": "Why doesn't C throw an IndexOutOfBoundsException like Java when accessing a[3] on int a[3]?", "answer": "C omits runtime bounds checks for maximum performance and simply computes base + index * sizeof(type), accessing adjacent RAM."},
                {"question": "What is an off-by-one error?", "answer": "Iterating or indexing one element too far (often writing <= N instead of < N on 0-indexed arrays)."},
                {"question": "Why was gets() removed from the C11 standard?", "answer": "Because gets() reads until newline without knowing the destination buffer size, guaranteeing buffer overflow vulnerabilities."},
            ],
            "quiz_json": [
                mcq("For int a[3], which index triggers an off-by-one buffer overflow?", ["a[0]", "a[1]", "a[2]", "a[3]"], 3, "Valid indices for size 3 are 0, 1, and 2."),
                mcq("Which safer function replaces deprecated gets(buf)?", ["scanf(\"%s\", buf)", "fgets(buf, sizeof(buf), stdin)", "strcpy(buf, stdin)", "puts(buf)"], 1, "fgets() enforces the maximum buffer size."),
                mcq("What happens when writing a[3] overwrites an adjacent stack variable?", ["Compile error", "Silent corruption or crash (undefined behavior)", "Resizes array automatically", "Ignored safely"], 1, "C writes straight into adjacent RAM."),
            ],
        },
        {
            "title": "Uninitialized Wild Pointer Crash",
            "slug": "c-error-uninitialized-wild-pointer",
            "content_type": "Error Decoder",
            "order": 4,
            "meta_description": "Learn what a Wild Pointer is in C, why int *p; *p = 10; writes to random garbage RAM, and how NULL initialization fixes it.",
            "code_snippet": (
                "#include <stdio.h>\n"
                "\n"
                "int main() {\n"
                "    int *p; // BUG: Wild pointer (garbage addr!)\n"
                "    *p = 10;\n"
                "    printf(\"%d\\n\", *p);\n"
                "    return 0;\n"
                "}"
            ),
            "visual_config_json": {
                "steps": [
                    step(1, 4, "int *p is uninitialized, so it contains random leftover RAM bits (e.g. 0x7FA3) — a Wild Pointer!", [blk("0x1000", "p (wild!)", "0x7FA3 (?)", "int*")], "", "Wild Pointer: Garbage Address"),
                    step(2, 5, "CRASH! *p = 10 tries to write 10 to random unowned address 0x7FA3 -> Undefined / Crash!", [blk("0x1000", "p (wild!)", "0x7FA3 -> CRASH", "int*")], "Segmentation fault / Undefined behavior", "Illegal Write at 0x7FA3 (ERROR)"),
                    step(3, 5, "FIX: Initialize pointers at declaration (`int *p = &x;` or `int *p = NULL;`).", [blk("0x1000", "p", "0x1004", "int*", "0x1004"), blk("0x1004", "x", "10", "int")], "10"),
                ]
            },
            "english_explanation": """
<h2>Decoding Uninitialized Wild Pointers in C</h2>
<p>When you declare a local pointer <code>int *p;</code> inside a function without assigning it an initial value, C does <em>not</em> set it to <code>NULL</code>. Instead, <code>p</code> contains random leftover bits from whatever function previously used that stack slot—making it a <strong>wild pointer</strong> aimed at an unpredictable memory address.</p>
<h3>Real-Life Analogy: Firing an Arrow Blindfolded</h3>
<p>If a pointer initialized to <code>NULL</code> is an arrow pointing safely at the ground (<code>0x0000</code>), a wild pointer is an arrow aimed blindfolded at a random house in the city. Writing <code>*p = 10;</code> might crash immediately—or worse, corrupt another variable silently and crash much later!</p>
<h3>Wild Pointer vs. NULL Pointer vs. Dangling Pointer</h3>
<ul>
  <li><strong>Wild Pointer:</strong> Never initialized (<code>int *p;</code>).</li>
  <li><strong>NULL Pointer:</strong> Explicitly initialized to nothing (<code>int *p = NULL;</code>), safe to test with <code>if (p != NULL)</code>.</li>
  <li><strong>Dangling Pointer:</strong> Once pointed to valid RAM, but that RAM was later freed or popped.</li>
</ul>
<h3>How to Prevent Wild Pointers &amp; Exam Checklist</h3>
<p>Never declare a bare pointer without initializing it right away—either point it to an existing variable (<code>int *p = &amp;x;</code>), allocate heap memory (<code>malloc</code>), or set it to <code>NULL</code>. Look at Step 1 in our RAM Memory X-Ray View: <code>p</code> already holds garbage hex digits like <code>0x7FA3</code> before line 5 even runs, so dereferencing it sends the CPU straight into unowned memory. Compiling with <code>gcc -Wall -Wuninitialized</code> warns you about uninitialized wild pointers before you even execute the binary, saving hours of frustrating lab debugging.</p>
""".strip(),
            "bengali_explanation": """
<p>কোনো পয়েন্টার ডিক্লেয়ার করার সময় যদি তাকে কোনো বৈধ ঠিকানা বা <code>NULL</code> না দেওয়া হয় (যেমন <code>int *p;</code>), তবে তার ভেতরে RAM-এর পুরোনো অজানা গারবেজ (Garbage) ঠিকানা থেকে যায়। এই ধরনের অজানা ঠিকানাধারী পয়েন্টারকে <strong>Wild Pointer</strong> বলে। এরপর <code>*p = 10;</code> লিখলে প্রোগ্রাম এলোমেলো কোনো মেমোরি ঠিকানায় লেখার চেষ্টা করে ক্র্যাশ করে বা অন্য ডেটা নষ্ট করে ফেলে। তাই পয়েন্টার তৈরি করার সাথে সাথেই তাকে কোনো ভ্যারিয়েবলের ঠিকানা (<code>&amp;x</code>), <code>malloc()</code> অথবা অন্তত <code>NULL</code> দিয়ে ইনিশিয়ালাইজ করা উচিত, যাতে ভুল করেও কোনো অজানা ঠিকানায় লেখা না হয় এবং ডিবাগিং সহজ থাকে।</p>
""".strip(),
            "viva_questions": [
                {"question": "What is a wild pointer and how do you avoid creating one?", "answer": "An uninitialized pointer holding random garbage memory bits; avoid it by always initializing pointers to a valid address or NULL."},
                {"question": "Contrast a wild pointer with a dangling pointer.", "answer": "A wild pointer was never initialized; a dangling pointer was initialized to valid memory that was later freed or went out of scope."},
                {"question": "Does global pointer int *gp; become a wild pointer if uninitialized?", "answer": "No—global and static variables are automatically zero-initialized by C, so gp starts as NULL."},
            ],
            "quiz_json": [
                mcq("What does local declaration int *p; contain before assignment?", ["NULL", "0x1000", "Random garbage bits (wild pointer)", "Address of main"], 2, "Local stack variables are not zero-initialized in C."),
                mcq("Which initialization prevents a wild pointer safely?", ["int *p;", "int *p = NULL;", "int *p = 10;", "*p = NULL;"], 1, "Initializing to NULL ensures you can test if (p != NULL)."),
                mcq("What is the initial value of a global pointer int *gp; outside main()?", ["Garbage", "NULL", "0x1000", "Compile error"], 1, "Global/static pointers default to NULL."),
            ],
        },
    ],
}
