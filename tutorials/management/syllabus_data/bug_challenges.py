"""Curated 'Fix This Bug!' 2-4 line interactive debugging challenges for C, C++, and DSA topics."""

BUG_CHALLENGES = {
    # --- C Programming ---
    "variables-and-data-types": {
        "broken_code": "int score = 95\nfloat avg = score / 2;\nprintf(\"%f\", avg);",
        "hint": "Line 1 is missing the statement terminator, and integer division discards decimals unless 2.0 is used!",
        "expected_fix_substring": "int score = 95;",
    },
    "input-output-scanf-printf": {
        "broken_code": "int age;\nscanf(\"%d\", age);\nprintf(\"Age = %d\", age);",
        "hint": "scanf() needs the memory address of age (&age), not its value!",
        "expected_fix_substring": "&age",
    },
    "if-else-ladder-leap-year": {
        "broken_code": "int x = 10;\nif (x = 5) {\n    printf(\"Five\");\n}",
        "hint": "Single '=' is assignment; comparison requires '=='.",
        "expected_fix_substring": "x == 5",
    },
    "for-loop-dry-run": {
        "broken_code": "int sum = 0;\nfor (int i = 1; i <= 5; i++); {\n    sum += i;\n}",
        "hint": "Remove the stray semicolon ';' immediately after for (...)!",
        "expected_fix_substring": "i++) {",
    },
    "1d-arrays-contiguous-ram-memory": {
        "broken_code": "int a[4] = {10, 20, 30, 40};\nfor (int i = 0; i <= 4; i++) {\n    printf(\"%d \", a[i]);\n}",
        "hint": "Valid indices for a[4] are 0 to 3. Change '<= 4' to '< 4' to avoid out-of-bounds access.",
        "expected_fix_substring": "i < 4",
    },
    "linear-search-program": {
        "broken_code": "for (int i = 0; i < 4; i++) {\n    if (arr[i] = key) return i;\n}",
        "hint": "Use '==' instead of '=' inside the if condition!",
        "expected_fix_substring": "arr[i] == key",
    },
    "2d-matrix-addition": {
        "broken_code": "for (int i = 0; i < 2; i++) {\n    for (int j = 0; j < 2; j++)\n        c[i][j] = a[i][j] + b[j][i];\n}",
        "hint": "Matrix addition adds matching coordinates (i, j) from b, not transposed (j, i)!",
        "expected_fix_substring": "b[i][j]",
    },
    "strings-and-null-terminator": {
        "broken_code": "char word[5] = {'C', 'o', 'd', 'e'};\n// Add missing string terminator at index 4\nword[4] = '0';",
        "hint": "C strings end with the null character '\\0' (ASCII 0), not digit character '0'!",
        "expected_fix_substring": "'\\0'",
    },
    "pointer-basics-address-of": {
        "broken_code": "int x = 25;\nint *ptr = x;\nprintf(\"%d\", *ptr);",
        "hint": "A pointer stores an address! Use '&x' (address-of x) instead of x.",
        "expected_fix_substring": "&x",
    },
    "swapping-two-numbers-using-pointers": {
        "broken_code": "void swap(int *a, int *b) {\n    int tmp = *a;\n    *a = *b;\n    b = tmp;\n}",
        "hint": "Line 4 assigns tmp to the pointer b instead of dereferencing '*b = tmp;'.",
        "expected_fix_substring": "*b = tmp;",
    },
    "c-error-segmentation-fault-null": {
        "broken_code": "int *p = NULL;\n*p = 42;\nprintf(\"%d\", *p);",
        "hint": "Never dereference NULL! Point p to a valid variable like 'int v = 0; int *p = &v;' or allocate memory before writing *p.",
        "expected_fix_substring": "&",
    },
    # --- C++ Programming ---
    "cpp-references-vs-pointers": {
        "broken_code": "int a = 10;\nint &ref;\nref = a;",
        "hint": "A C++ reference must be initialized at the moment it is declared: 'int &ref = a;'.",
        "expected_fix_substring": "&ref = a;",
    },
    "cpp-class-and-object-ram-layout": {
        "broken_code": "class Box {\n    int side = 5;\n};\nBox b; cout << b.side;",
        "hint": "Class members are private by default in C++. Add 'public:' before 'int side = 5;'.",
        "expected_fix_substring": "public:",
    },
    "cpp-new-delete-vs-malloc-free": {
        "broken_code": "int *arr = new int[5];\narr[0] = 99;\ndelete arr;",
        "hint": "Memory allocated with new[] must be freed using array 'delete[] arr;'.",
        "expected_fix_substring": "delete[] arr;",
    },
    "cpp-std-vector-dynamic-resizing": {
        "broken_code": "vector<int> v = {10, 20};\nv.push(30);\ncout << v.size();",
        "hint": "std::vector appends elements using 'push_back(30)', not 'push(30)'.",
        "expected_fix_substring": "push_back(30)",
    },
    "cpp-error-memory-leak-delete": {
        "broken_code": "void work() {\n    int *p = new int(10);\n    return;\n}",
        "hint": "Add 'delete p;' before returning so heap memory isn't leaked!",
        "expected_fix_substring": "delete p;",
    },
    # --- DSA ---
    "dsa-bubble-sort": {
        "broken_code": "for (int j = 0; j < n - i; j++) {\n    if (a[j] > a[j + 1])\n        swap(a[j], a[j + 1]);\n}",
        "hint": "When j equals n - 1, a[j + 1] goes out of bounds! Stop at 'n - 1 - i'.",
        "expected_fix_substring": "n - 1 - i",
    },
    "dsa-selection-sort": {
        "broken_code": "int min_idx = i;\nfor (int j = i + 1; j < n; j++) {\n    if (a[j] > a[min_idx]) min_idx = j;\n}",
        "hint": "To sort ascending, find the SMALLEST element using '<', not '>'!",
        "expected_fix_substring": "a[j] < a[min_idx]",
    },
    "dsa-insertion-sort": {
        "broken_code": "while (j >= 0 && a[j] > key) {\n    a[j + 1] = a[j]; j--;\n}\na[j] = key;",
        "hint": "After the while loop stops at j, key belongs one slot right at 'a[j + 1] = key;'.",
        "expected_fix_substring": "a[j + 1] = key;",
    },
    "dsa-binary-search": {
        "broken_code": "while (low < high) {\n    mid = low + (high - low) / 2;\n    if (a[mid] == target) return mid;\n}",
        "hint": "When only 1 element remains (low == high), 'low < high' exits early! Use 'low <= high'.",
        "expected_fix_substring": "low <= high",
    },
    "dsa-singly-linked-list-traversal": {
        "broken_code": "struct Node *cur = head;\nwhile (cur != NULL) {\n    printf(\"%d \", cur->data);\n    cur++;\n}",
        "hint": "Linked list nodes aren't contiguous! Advance with 'cur = cur->next;', not 'cur++;'.",
        "expected_fix_substring": "cur = cur->next;",
    },
    "dsa-linked-list-insert": {
        "broken_code": "head = nw;\nnw->next = head;\n// Goal: insert nw before old head!",
        "hint": "Link 'nw->next = head;' BEFORE setting 'head = nw;', otherwise you create a self-loop!",
        "expected_fix_substring": "nw->next = head;\nhead = nw;",
    },
    "dsa-reverse-linked-list": {
        "broken_code": "while (cur != NULL) {\n    cur->next = prev;\n    nxt = cur->next;\n    prev = cur; cur = nxt;\n}",
        "hint": "Save 'nxt = cur->next;' BEFORE reversing 'cur->next = prev;'!",
        "expected_fix_substring": "nxt = cur->next;\n    cur->next = prev;",
    },
    "dsa-bfs-graph-traversal": {
        "broken_code": "int u = q.front();\ncout << u << \" \";\n// Forgot to remove u from queue!",
        "hint": "Call 'q.pop();' after reading q.front() so BFS advances instead of looping forever!",
        "expected_fix_substring": "q.pop();",
    },
}
