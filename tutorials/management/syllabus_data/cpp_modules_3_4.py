from .c_quizzes_and_errors import mcq
from .helpers import blk, step

CPP_MODULES_3_4 = [
    {
        "title": "Inheritance & Polymorphism",
        "slug": "cpp-inheritance-and-polymorphism",
        "order": 3,
        "university_tags": "MAKAUT 1st/2nd Sem, B.Sc CS, Diploma",
        "description": "Reuse classes via inheritance, overload operators, and see how virtual functions and vptrs enable runtime polymorphism.",
        "topics": [
            {
                "title": "Single & Multilevel Inheritance",
                "slug": "cpp-single-multilevel-inheritance",
                "content_type": "Concept",
                "order": 1,
                "meta_description": "Visualize C++ Base and Derived class memory layout! See constructor chaining and inherited fields inside RAM.",
                "code_snippet": (
                    "#include <iostream>\n"
                    "using namespace std;\n"
                    "\n"
                    "class Animal { public: int legs = 4; };\n"
                    "class Dog : public Animal {\n"
                    "public:\n"
                    "    int age = 3;\n"
                    "};\n"
                    "\n"
                    "int main() {\n"
                    "    Dog d;\n"
                    "    cout << \"Legs=\" << d.legs << \" Age=\" << d.age << endl;\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 11, "Dog d constructs Base part (Animal::legs = 4 at 0x1000) first, then Derived part (Dog::age = 3 at 0x1004).", [blk("0x1000", "d.legs (Base)", "4", "object"), blk("0x1004", "d.age (Derived)", "3", "object")], ""),
                        step(2, 12, "d accesses both inherited legs and its own age, printing Legs=4 Age=3.", [blk("0x1000", "d.legs (Base)", "4", "object"), blk("0x1004", "d.age (Derived)", "3", "object")], "Legs=4 Age=3"),
                    ]
                },
                "english_explanation": """
<h2>Code Reuse via Single &amp; Multilevel Inheritance</h2>
<p><strong>Inheritance</strong> allows a new class (the <strong>Derived / Child</strong> class) to inherit properties and behaviors from an existing class (the <strong>Base / Parent</strong> class) without duplicating code. In C++, <code>class Dog : public Animal</code> models an "is-a" relationship: every <code>Dog</code> is an <code>Animal</code> that adds its own specialized attributes.</p>
<h3>Real-Life Analogy: Vehicle &rarr; Car &rarr; ElectricCar</h3>
<p>Every vehicle has wheels and speed (Base). A Car inherits those traits and adds doors (Single Inheritance). An ElectricCar inherits from Car and adds battery capacity (Multilevel Inheritance).</p>
<h3>RAM Layout &amp; Constructor Chaining Order</h3>
<ul>
  <li><strong>Base subobject sits first in RAM:</strong> Inside <code>Dog d</code>, <code>Animal</code>'s fields occupy the lower addresses (<code>0x1000</code>), followed directly by <code>Dog</code>'s own fields (<code>0x1004</code>).</li>
  <li><strong>Constructor &rarr; Destructor order:</strong> Constructors always run <strong>Top-Down</strong> (Base first, then Derived), while Destructors always run <strong>Bottom-Up</strong> (Derived first, then Base).</li>
  <li><strong>Public vs. Private inheritance:</strong> Public inheritance preserves <code>public</code> and <code>protected</code> access; private inheritance turns all inherited members <code>private</code> inside the child.</li>
</ul>
<h3>Common College Exam Mistakes</h3>
<ul>
  <li><strong>Omitting <code>public</code> in <code>class Dog : Animal</code>:</strong> Default inheritance for <code>class</code> is <code>private</code>, making inherited members inaccessible from <code>main()</code>!</li>
  <li><strong>Expecting Derived classes to access Base <code>private</code> fields:</strong> Private members are inherited in RAM size, yet remain hidden from Derived code—use <code>protected</code> or Base getters.</li>
</ul>
""".strip(),
                "bengali_explanation": """
<p>আগের তৈরি একটি ক্লাসের (Base/Parent Class) বৈশিষ্ট্য ও ফাংশন নতুন আরেকটি ক্লাসে (Derived/Child Class) পুনরায় ব্যবহার করার পদ্ধতিকে <strong>Inheritance</strong> বলে। যেমন <code>class Dog : public Animal</code> লিখলে <code>Dog</code> স্বয়ংক্রিয়ভাবে <code>Animal</code>-এর <code>legs</code> পেয়ে যায়। আর একটি চাইল্ড ক্লাস থেকে আরেকটি ক্লাস তৈরি হলে তাকে Multilevel Inheritance বলে। মেমোরিতে একটি <code>Dog</code> অবজেক্টের ভেতরে প্রথমে প্যারেন্ট ক্লাসের অংশ (<code>0x1000</code>) এবং তার ঠিক পরেই চাইল্ড ক্লাসের অংশ (<code>0x1004</code>) তৈরি হয়। মনে রাখবে, কনস্ট্রাক্টর সবসময় প্যারেন্ট থেকে চাইল্ডের দিকে চলে, কিন্তু ডেস্ট্রাক্টর চাইল্ড থেকে প্যারেন্টের দিকে ধ্বংস হয়। <code>: public</code> লিখতে ভুললে সব প্রাইভেট হয়ে যায়।</p>
""".strip(),
                "viva_questions": [
                    {"question": "In what order are Base and Derived constructors and destructors called?", "answer": "Constructors run Base first then Derived; Destructors run Derived first then Base."},
                    {"question": "What is the default inheritance visibility when you write class B : A without public/private?", "answer": "Private inheritance for class (and public inheritance for struct)."},
                    {"question": "Does a Derived object contain Base's private variables in RAM?", "answer": "Yes, sizeof(Derived) includes Base's private variables in RAM, even though Derived methods cannot access them directly by name."},
                ],
                "quiz_json": [
                    mcq("In class B : public A {}; which constructor runs first when creating B obj;?", ["B's constructor", "A's constructor", "Both simultaneously", "Only B"], 1, "Base class A initializes before Derived class B."),
                    mcq("What is the default inheritance mode in class Child : Parent {}?", ["public", "protected", "private", "virtual"], 2, "C++ classes default to private inheritance."),
                    mcq("Which type of inheritance forms a chain A -> B -> C?", ["Multiple", "Multilevel", "Hierarchical", "Hybrid"], 1, "A -> B -> C is Multilevel Inheritance."),
                ],
            },
            {
                "title": "Compile-Time Polymorphism (Operator Overloading)",
                "slug": "cpp-operator-overloading",
                "content_type": "Lab Program",
                "order": 2,
                "meta_description": "Learn C++ Operator Overloading with a Complex Number addition lab program (c1 + c2) and trace object RAM creation.",
                "code_snippet": (
                    "#include <iostream>\n"
                    "using namespace std;\n"
                    "\n"
                    "class Complex {\n"
                    "public:\n"
                    "    int r, i;\n"
                    "    Complex(int a=0, int b=0) : r(a), i(b) {}\n"
                    "    Complex operator+(const Complex &o) {\n"
                    "        return Complex(r + o.r, i + o.i);\n"
                    "    }\n"
                    "};\n"
                    "\n"
                    "int main() {\n"
                    "    Complex c1(2, 3), c2(4, 5);\n"
                    "    Complex c3 = c1 + c2;\n"
                    "    cout << c3.r << \"+\" << c3.i << \"i\" << endl;\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 14, "Construct c1 (2+3i at 0x1000..0x1004) and c2 (4+5i at 0x1008..0x100C).", [blk("0x1000", "c1.r,i", "2, 3", "object"), blk("0x1008", "c2.r,i", "4, 5", "object")], ""),
                        step(2, 8, "c1 + c2 invokes c1.operator+(c2), adding real (2+4=6) and imag (3+5=8).", [blk("0x1000", "c1.r,i", "2, 3", "object"), blk("0x1008", "c2.r,i", "4, 5", "object"), blk("0x1010", "c3.r,i", "6, 8", "object")], ""),
                        step(3, 16, "Prints 6+8i.", [blk("0x1000", "c1.r,i", "2, 3", "object"), blk("0x1008", "c2.r,i", "4, 5", "object"), blk("0x1010", "c3.r,i", "6, 8", "object")], "6+8i"),
                    ]
                },
                "english_explanation": """
<h2>Operator Overloading: Teaching <code>+</code> to Add Objects</h2>
<p>In C, <code>+</code> only works on built-in numbers—you cannot add two structs with <code>c1 + c2</code>. C++ empowers you through <strong>Operator Overloading</strong>: giving existing operators like <code>+</code>, <code>-</code>, <code>==</code>, or <code>&lt;&lt;</code> custom meanings for user-defined classes so mathematical types like Complex Numbers, Vectors, and Matrices read naturally.</p>
<h3>Real-Life Analogy: The "+" Button Working on Numbers and Playlists</h3>
<p>Your brain knows "+" on numbers means arithmetic addition, while "+" on strings means concatenation. When you write <code>c1 + c2</code> on Complex objects, C++ translates it cleanly into a normal method call: <code>c1.operator+(c2)</code>.</p>
<h3>Rules &amp; Operators That CANNOT Be Overloaded</h3>
<ul>
  <li><strong>Cannot create brand-new operator symbols:</strong> You can overload existing operators (like <code>+</code>, <code>*</code>, <code>[]</code>), not invent new ones like <code>**</code>.</li>
  <li><strong>5 forbidden operators (Top Viva Question!):</strong> You CANNOT overload <code>::</code> (scope resolution), <code>.</code> (member access), <code>.*</code> (pointer-to-member), <code>?:</code> (ternary), or <code>sizeof</code>.</li>
  <li><strong>Precedence &amp; arity never change:</strong> <code>*</code> still binds tighter than <code>+</code>, and binary <code>+</code> still takes two operands.</li>
</ul>
<h3>Common College Exam Mistakes</h3>
<ul>
  <li><strong>Passing right-hand operand by value instead of <code>const Complex &amp;o</code>:</strong> Copying large objects on every addition wastes RAM; passing by <code>const&amp;</code> avoids copying and prevents accidental mutation.</li>
</ul>
""".strip(),
                "bengali_explanation": """
<p>সি-তে <code>+</code> বা <code>==</code> অপারেটর শুধু সাধারণ সংখ্যার ওপর কাজ করে, কিন্তু সি++-এ <strong>Operator Overloading</strong> ব্যবহার করে আমরা নিজের তৈরি ক্লাসের অবজেক্টও (যেমন দুটি Complex Number বা Matrix) সরাসরি <code>c1 + c2</code> লিখে যোগ করতে পারি! কম্পাইলার ভেতরে ভেতরে <code>c1 + c2</code>-কে <code>c1.operator+(c2)</code> ফাংশন কলে বদলে দেয় (এটি Compile-Time Polymorphism)। তবে ভাইভার জন্য মনে রাখবে: সি++-এ ৫টি অপারেটর কখনোই ওভারলোড করা যায় না—<code>::</code> (Scope Resolution), <code>.</code> (Dot), <code>.*</code>, <code>?:</code> (Ternary) এবং <code>sizeof</code>। আর অপারেটর ওভারলোড করলে তার Precedence বা কাজের নিয়ম কখনো বদলায় না।</p>
""".strip(),
                "viva_questions": [
                    {"question": "Name the 5 operators in C++ that CANNOT be overloaded.", "answer": "Scope resolution (::), member dot (.), pointer-to-member (.*), ternary (?:), and sizeof (plus typeid)."},
                    {"question": "How does the compiler translate c1 + c2 when operator+ is a member function?", "answer": "It translates c1 + c2 into c1.operator+(c2), passing c1 as 'this' and c2 as the argument."},
                    {"question": "Can operator overloading change operator precedence or associativity?", "answer": "No, precedence, associativity, and operand count (arity) remain fixed by the C++ grammar."},
                ],
                "quiz_json": [
                    mcq("Which of the following operators CANNOT be overloaded in C++?", ["+", "==", "::", "[]"], 2, "Scope resolution :: cannot be overloaded."),
                    mcq("As a member function, how is c1 + c2 interpreted by C++?", ["operator+(c1, c2)", "c1.operator+(c2)", "c2.operator+(c1)", "Add(c1,c2)"], 1, "Left operand c1 becomes 'this', right operand c2 becomes the parameter."),
                    mcq("Why pass (const Complex &o) into operator+?", ["Required syntax", "Avoids copying o and prevents modifying it", "Allows overloading ::", "Makes it virtual"], 1, "const reference avoids copy overhead safely."),
                ],
            },
            {
                "title": "Virtual Functions & Runtime Polymorphism",
                "slug": "cpp-virtual-functions-runtime-polymorphism",
                "content_type": "Concept",
                "order": 3,
                "meta_description": "Visualize C++ Virtual Functions, vtable, and vptr in RAM! See how Base* ptr dispatches to Derived::speak() at runtime.",
                "code_snippet": (
                    "#include <iostream>\n"
                    "using namespace std;\n"
                    "\n"
                    "class Shape { public: virtual void draw() { cout << \"Shape\\n\"; } };\n"
                    "class Circle : public Shape {\n"
                    "public:\n"
                    "    void draw() override { cout << \"Circle\\n\"; }\n"
                    "};\n"
                    "\n"
                    "int main() {\n"
                    "    Circle c;\n"
                    "    Shape *ptr = &c;\n"
                    "    ptr->draw();\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 11, "Circle c allocates hidden vptr (0x1000) pointing to Circle's vtable (Circle::draw).", [blk("0x1000", "c.vptr", "Circle vtable", "vptr")], ""),
                        step(2, 12, "Base pointer Shape *ptr (0x1010) points to Circle c at 0x1000.", [blk("0x1000", "c.vptr", "Circle vtable", "vptr"), blk("0x1010", "ptr", "0x1000", "Shape*", "0x1000")], ""),
                        step(3, 13, "Dynamic dispatch follows c.vptr -> invokes Circle::draw() instead of Shape::draw(), printing Circle!", [blk("0x1000", "c.vptr", "Circle vtable", "vptr"), blk("0x1010", "ptr", "0x1000", "Shape*", "0x1000")], "Circle"),
                    ]
                },
                "english_explanation": """
<h2>Runtime Polymorphism: <code>virtual</code> Functions, <code>vtable</code> &amp; <code>vptr</code></h2>
<p>Suppose you have a Base pointer <code>Shape *ptr = &amp;c;</code> pointing to a <code>Circle</code> object. Without the <code>virtual</code> keyword, calling <code>ptr-&gt;draw()</code> uses static binding—looking only at the pointer's declared type (<code>Shape*</code>) and printing <code>"Shape"</code>! Adding <strong><code>virtual</code></strong> enables <strong>Runtime Polymorphism (Dynamic Dispatch)</strong> so C++ inspects the <em>actual object</em> in RAM and calls <code>Circle::draw()</code>.</p>
<h3>Real-Life Analogy: Universal Remote Control</h3>
<p>A universal remote (<code>Shape* ptr</code>) has a single "Play/Draw" button. At runtime, pointing it at a TV versus a Soundbar dispatches to that specific device's own behavior automatically.</p>
<h3>How C++ Implements Virtual Dispatch in RAM</h3>
<ul>
  <li><strong><code>vtable</code> (Virtual Table):</strong> The compiler creates one lookup table per polymorphic class mapping virtual functions to their actual implementation addresses.</li>
  <li><strong><code>vptr</code> (Virtual Pointer):</strong> Every object of a polymorphic class embeds a hidden pointer (<code>c.vptr</code> at <code>0x1000</code>) pointing to its class's <code>vtable</code>—slightly increasing <code>sizeof(object)</code> by one pointer size!</li>
</ul>
<h3>Common College Exam Mistakes</h3>
<ul>
  <li><strong>Forgetting a <code>virtual</code> destructor in Base classes:</strong> Deleting a <code>Derived</code> object through a <code>Base*</code> pointer without a <code>virtual ~Shape()</code> skips <code>Circle</code>'s destructor and leaks resources!</li>
  <li><strong>Missing <code>override</code> keyword:</strong> Always mark overridden methods with <code>override</code> so the compiler catches signature typos immediately.</li>
</ul>
""".strip(),
                "bengali_explanation": """
<p>একটি প্যারেন্ট ক্লাসের পয়েন্টার (<code>Shape *ptr</code>) যখন চাইল্ড ক্লাসের অবজেক্টকে (<code>Circle c</code>) নির্দেশ করে, তখন সাধারণ ফাংশন কল করলে কম্পাইলার পয়েন্টারের টাইপ দেখে প্যারেন্টের ফাংশনই চালিয়ে দেয়। কিন্তু বেস ক্লাসে ফাংশনটির আগে <strong><code>virtual</code></strong> কিওয়ার্ড লিখলে রান-টাইমে অবজেক্টের আসল ধরন দেখে চাইল্ড ক্লাসের ফাংশন (<code>Circle::draw()</code>) চলে—একেই <strong>Runtime Polymorphism</strong> বলে। এর পেছনে RAM-এ প্রতিটি অবজেক্টের ভেতর একটি গোপন পয়েন্টার (<strong><code>vptr</code></strong>) থাকে, যা ওই ক্লাসের ফাংশন টেবিলকে (<strong><code>vtable</code></strong>) নির্দেশ করে। মনে রাখবে, বেস ক্লাসে ভার্চুয়াল ফাংশন থাকলে ডেস্ট্রাক্টরকেও অবশ্যই <code>virtual</code> করা উচিত।</p>
""".strip(),
                "viva_questions": [
                    {"question": "What happens in ptr->draw() if virtual is omitted from Shape::draw()?", "answer": "Early/static binding occurs based on the pointer's static type (Shape*), so Shape::draw() runs instead of Circle::draw()."},
                    {"question": "Explain vtable and vptr in one sentence.", "answer": "A vtable is a per-class lookup table of virtual function pointers, and a vptr is a hidden pointer inside each polymorphic object pointing to its class's vtable."},
                    {"question": "Why should a polymorphic base class always have a virtual destructor?", "answer": "So that deleting a derived object via a Base* pointer calls the Derived destructor first before the Base destructor, preventing leaks."},
                ],
                "quiz_json": [
                    mcq("What does ptr->draw() print if Shape::draw() is virtual and ptr points to Circle?", ["Shape", "Circle", "Both", "Compile error"], 1, "Virtual dispatch resolves to the actual runtime object type (Circle)."),
                    mcq("Which hidden member is added to objects of a class containing virtual functions?", ["static counter", "vptr", "friend pointer", "stack frame"], 1, "Each polymorphic object stores a vptr pointing to its class vtable."),
                    mcq("Which keyword asks the compiler to verify a derived function actually overrides a base virtual method?", ["static", "virtual", "override", "inline"], 2, "override catches accidental signature mismatches at compile time."),
                ],
            },
            {
                "title": "Abstract Classes & Pure Virtual Functions",
                "slug": "cpp-abstract-classes-pure-virtual",
                "content_type": "Concept",
                "order": 4,
                "meta_description": "Understand C++ Abstract Classes and Pure Virtual Functions (= 0), interface design, and why abstract classes cannot be instantiated.",
                "code_snippet": (
                    "#include <iostream>\n"
                    "using namespace std;\n"
                    "\n"
                    "class Pay { public: virtual void pay(int amt) = 0; };\n"
                    "class UPI : public Pay {\n"
                    "public:\n"
                    "    void pay(int amt) override { cout << \"UPI:\" << amt << endl; }\n"
                    "};\n"
                    "\n"
                    "int main() {\n"
                    "    Pay *p = new UPI();\n"
                    "    p->pay(250);\n"
                    "    delete p;\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 11, "Pay is abstract (= 0), so you cannot write `Pay x;` — instead `new UPI()` allocates a concrete UPI object on the Heap (0x5000) pointed to by Pay* p.", [blk("0x1000", "p", "0x5000", "Pay*", "0x5000"), blk("0x5000", "UPI obj", "vptr -> UPI::pay", "heap object")], ""),
                        step(2, 12, "p->pay(250) invokes UPI::pay(250) and prints UPI:250.", [blk("0x1000", "p", "0x5000", "Pay*", "0x5000"), blk("0x5000", "UPI obj", "vptr -> UPI::pay", "heap object")], "UPI:250"),
                        step(3, 13, "delete p frees the Heap UPI object cleanly.", [blk("0x1000", "p", "freed", "Pay*")], "UPI:250"),
                    ]
                },
                "english_explanation": """
<h2>Interfaces &amp; Contracts: Abstract Classes and Pure Virtual Functions (<code>= 0</code>)</h2>
<p>What if a base class like <code>Pay</code> or <code>Shape</code> represents a general concept that has no sensible default implementation for <code>pay()</code> or <code>area()</code>? By appending <strong><code>= 0</code></strong> to a virtual method (<code>virtual void pay(int amt) = 0;</code>), you create a <strong>pure virtual function</strong>, automatically turning its class into an <strong>Abstract Class</strong>.</p>
<h3>Real-Life Analogy: A Power Socket Standard (Interface Contract)</h3>
<p>A wall socket standard defines the exact contract (230V, 3 pins) without generating electricity itself. You cannot plug into an "abstract specification"—you plug into a concrete implementation (<code>UPI</code>, <code>Card</code>) that fulfills the contract.</p>
<h3>Rules of Abstract Classes in C++</h3>
<ul>
  <li><strong>Cannot instantiate directly:</strong> Writing <code>Pay obj;</code> triggers a compile-time error because pure virtual slots in its <code>vtable</code> are incomplete!</li>
  <li><strong>Pointers &amp; references still work:</strong> You <em>can</em> declare <code>Pay *p = new UPI();</code> or <code>Pay &amp;r</code> to achieve clean interface-based polymorphism.</li>
  <li><strong>Derived classes must override:</strong> If a child class forgets to override <em>all</em> pure virtual functions from its parent, that child class also stays abstract!</li>
</ul>
<h3>Common College Exam Mistakes</h3>
<ul>
  <li><strong>Thinking an abstract class cannot have constructors or data members:</strong> In C++, an abstract class <em>can</em> hold normal fields, constructors, and concrete methods—having even <strong>one</strong> pure virtual function makes it abstract.</li>
</ul>
""".strip(),
                "bengali_explanation": """
<p>কখনো কখনো বেস ক্লাসে কোনো ফাংশনের সাধারণ কোড লেখা সম্ভব হয় না—যেমন একটি সাধারণ <code>Pay</code> ক্লাসে পেমেন্টের ধরন নির্দিষ্ট করা যায় না, কিন্তু নিয়ম বেঁধে দেওয়া যায় যে প্রতিটি চাইল্ড ক্লাসে <code>pay()</code> ফাংশন থাকতেই হবে। এর জন্য <code>virtual void pay(int amt) = 0;</code> লেখা হয়—একে <strong>Pure Virtual Function</strong> বলে। যে ক্লাসে অন্তত একটি Pure Virtual Function থাকে, তাকে <strong>Abstract Class</strong> বলে। মনে রাখবে, Abstract Class-এর সরাসরি কোনো অবজেক্ট (যেমন <code>Pay x;</code>) তৈরি করা যায় না, তবে এর পয়েন্টার বা রেফারেন্স দিয়ে চাইল্ড ক্লাসের (যেমন <code>UPI</code>) অবজেক্টকে নির্দেশ করা যায়। চাইল্ড ক্লাস ফাংশনটি ওভাররাইড না করলে সেটিও Abstract হয়ে থাকে।</p>
""".strip(),
                "viva_questions": [
                    {"question": "How is an Abstract Class defined in C++?", "answer": "Any class containing at least one pure virtual function (declared with = 0) is an Abstract Class."},
                    {"question": "Can we create a pointer to an Abstract Class even though we cannot instantiate it?", "answer": "Yes! Base *p = new Derived(); is the primary way C++ achieves interface polymorphism."},
                    {"question": "Can an Abstract Class contain a constructor and normal member variables?", "answer": "Yes, abstract classes can have constructors, normal variables, and non-pure methods alongside pure virtual functions."},
                ],
                "quiz_json": [
                    mcq("What makes a C++ class an Abstract Class?", ["Using the abstract keyword", "Having at least one pure virtual function (= 0)", "Having only private members", "Having no constructor"], 1, "C++ has no 'abstract' keyword; = 0 marks a pure virtual function."),
                    mcq("What happens if you write Pay obj; where Pay is an Abstract Class?", ["Creates empty object", "Compilation error", "Runtime segfault", "Calls UPI"], 1, "Abstract classes cannot be instantiated directly."),
                    mcq("What happens if Derived inherits Pay and fails to override pay()?", ["Calls Pay::pay", "Derived also becomes an Abstract Class", "Prints 0", "Runtime crash"], 1, "Every pure virtual function must be overridden for Derived to be concrete."),
                ],
            },
        ],
    },
    {
        "title": "Dynamic Memory, Smart Pointers & Templates",
        "slug": "cpp-dynamic-memory-templates-raii",
        "order": 4,
        "university_tags": "B.Sc CS, Diploma, MAKAUT 1st/2nd Sem",
        "description": "Allocate Heap objects cleanly with new & delete, build type-independent Templates, and prevent leaks automatically via RAII unique_ptr.",
        "topics": [
            {
                "title": "new & delete vs malloc & free",
                "slug": "cpp-new-delete-vs-malloc-free",
                "content_type": "Concept",
                "order": 1,
                "meta_description": "Compare C++ new/delete against C's malloc/free! See why new invokes constructors and delete invokes destructors on the Heap.",
                "code_snippet": (
                    "#include <iostream>\n"
                    "using namespace std;\n"
                    "\n"
                    "int main() {\n"
                    "    int *p = new int(42);\n"
                    "    int *arr = new int[2]{10, 20};\n"
                    "    cout << *p << \" \" << arr[1] << endl;\n"
                    "    delete p;\n"
                    "    delete[] arr;\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 5, "new int(42) allocates 4 bytes on Heap (0x5000), initializes it to 42, and links stack ptr p.", [blk("0x1000", "p", "0x5000", "int*", "0x5000"), blk("0x5000", "heap *p", "42", "heap int")], ""),
                        step(2, 6, "new int[2]{10, 20} allocates Heap array at 0x5020..0x5024 linked to arr.", [blk("0x1000", "p", "0x5000", "int*", "0x5000"), blk("0x1008", "arr", "0x5020", "int*", "0x5020"), blk("0x5000", "heap *p", "42", "heap int"), blk("0x5020", "heap arr[0..1]", "10, 20", "heap int[]")], ""),
                        step(3, 7, "Prints 42 20.", [blk("0x1000", "p", "0x5000", "int*", "0x5000"), blk("0x1008", "arr", "0x5020", "int*", "0x5020"), blk("0x5000", "heap *p", "42", "heap int"), blk("0x5020", "heap arr[0..1]", "10, 20", "heap int[]")], "42 20"),
                        step(4, 9, "delete p and delete[] arr release both Heap blocks safely.", [blk("0x1000", "p", "deleted", "int*"), blk("0x1008", "arr", "deleted", "int*")], "42 20"),
                    ]
                },
                "english_explanation": """
<h2>Modern Heap Allocation: <code>new</code> &amp; <code>delete</code> vs. <code>malloc</code> &amp; <code>free</code></h2>
<p>While C++ supports C's <code>malloc()</code> and <code>free()</code>, C++ introduces operators <strong><code>new</code></strong> and <strong><code>delete</code></strong> specifically designed for type safety and object lifecycles. Unlike <code>malloc()</code>—which merely hands you raw uninitialized bytes—<code>new</code> calculates byte size automatically, returns the exact pointer type without casting, and <strong>calls the object's constructor</strong>.</p>
<h3>Real-Life Analogy: Buying Raw Bricks vs. Ordering a Furnished Cabin</h3>
<p><code>malloc()</code> delivers an empty plot of raw bytes; <code>new</code> builds the house and runs the constructor setup before handing you the keys. Likewise, <code>delete</code> runs the destructor cleanup before returning RAM to the Heap.</p>
<h3>Why <code>new</code> / <code>delete</code> Beat <code>malloc</code> / <code>free</code> in C++</h3>
<ul>
  <li><strong>Constructors &amp; Destructors:</strong> <code>malloc</code> NEVER calls constructors and <code>free</code> NEVER calls destructors!</li>
  <li><strong>Type safety:</strong> <code>new int(42)</code> returns <code>int*</code> directly (no <code>sizeof</code> math or <code>(int*)</code> cast).</li>
  <li><strong>Failure behavior:</strong> <code>malloc</code> returns <code>NULL</code>; <code>new</code> throws <code>std::bad_alloc</code> exception on failure.</li>
</ul>
<h3>Common College Exam Mistakes</h3>
<ul>
  <li><strong>Using <code>delete arr;</code> instead of <code>delete[] arr;</code>:</strong> Arrays allocated with <code>new[]</code> MUST be freed with <code>delete[]</code>—mismatching them causes heap corruption and skips array element destructors!</li>
  <li><strong>Mixing <code>malloc</code> with <code>delete</code> or <code>new</code> with <code>free</code>:</strong> Never cross-pair C and C++ allocators.</li>
</ul>
""".strip(),
                "bengali_explanation": """
<p>সি-তে রান-টাইমে Heap মেমোরি নেওয়ার জন্য <code>malloc()</code> এবং ছাড়ার জন্য <code>free()</code> ছিল, কিন্তু সি++-এ এর বদলে আরও নিরাপদ ও শক্তিশালী <strong><code>new</code></strong> এবং <strong><code>delete</code></strong> অপারেটর রয়েছে। এদের সবচেয়ে বড় সুবিধা হলো: <code>new</code> শুধু মেমোরি দেয় না, সাথে সাথে অবজেক্টের <strong>Constructor</strong> কল করে দেয়; আর <code>delete</code> মেমোরি ছাড়ার আগে <strong>Destructor</strong> কল করে দেয়—যা <code>malloc/free</code> করতে পারে না! এছাড়া <code>new int(42)</code> লিখলে <code>sizeof()</code> বা টাইপ কাস্টিং করতে হয় না। মনে রাখবে, <code>new int[2]</code> দিয়ে অ্যারে নিলে ছাড়ার সময় অবশ্যই <code>delete[] arr;</code> ব্যবহার করতে হবে, নাহলে মেমোরি নষ্ট হবে।</p>
""".strip(),
                "viva_questions": [
                    {"question": "State two major advantages of C++ 'new' over C 'malloc'.", "answer": "new automatically calls the object's constructor and returns a properly typed pointer without needing sizeof() or casting."},
                    {"question": "Why must we pair new[] with delete[] instead of plain delete?", "answer": "delete[] knows the array length so it invokes the destructor for every element in the array before freeing the Heap block."},
                    {"question": "What does 'new' do on allocation failure vs 'malloc'?", "answer": "malloc returns NULL, whereas new throws a std::bad_alloc exception (unless using new(nothrow))."},
                ],
                "quiz_json": [
                    mcq("Which pair is mandatory for a dynamically allocated array in C++?", ["new[] and free()", "new[] and delete[]", "malloc() and delete[]", "new[] and delete"], 1, "Arrays created with new T[n] must be released with delete[]."),
                    mcq("Which feature does 'new' execute that 'malloc' skips?", ["Heap allocation", "Constructor invocation", "Pointer return", "Byte alignment"], 1, "malloc only allocates raw bytes without calling constructors."),
                    mcq("What does int *p = new int(42); store at the Heap address?", ["Garbage", "0", "42", "4"], 2, "Parentheses initialize the allocated int to 42."),
                ],
            },
            {
                "title": "Dynamic Objects & Arrays of Objects",
                "slug": "cpp-dynamic-objects-and-arrays",
                "content_type": "Lab Program",
                "order": 2,
                "meta_description": "Allocate C++ objects dynamically on the Heap with new and access members using the arrow operator (->) in RAM X-Ray View.",
                "code_snippet": (
                    "#include <iostream>\n"
                    "using namespace std;\n"
                    "\n"
                    "class Node {\n"
                    "public:\n"
                    "    int val;\n"
                    "    Node(int v = 0) : val(v) {}\n"
                    "};\n"
                    "\n"
                    "int main() {\n"
                    "    Node *n1 = new Node(10);\n"
                    "    Node *n2 = new Node(20);\n"
                    "    cout << n1->val << \" \" << n2->val << endl;\n"
                    "    delete n1; delete n2;\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 11, "new Node(10) constructs Heap object at 0x5000 and links Stack pointer n1 (0x1000).", [blk("0x1000", "n1", "0x5000", "Node*", "0x5000"), blk("0x5000", "Node1.val", "10", "heap object")], ""),
                        step(2, 12, "new Node(20) constructs second Heap object at 0x5020 linked to n2 (0x1008).", [blk("0x1000", "n1", "0x5000", "Node*", "0x5000"), blk("0x1008", "n2", "0x5020", "Node*", "0x5020"), blk("0x5000", "Node1.val", "10", "heap object"), blk("0x5020", "Node2.val", "20", "heap object")], ""),
                        step(3, 13, "Arrow operator n1->val and n2->val read Heap nodes, printing 10 20.", [blk("0x1000", "n1", "0x5000", "Node*", "0x5000"), blk("0x1008", "n2", "0x5020", "Node*", "0x5020"), blk("0x5000", "Node1.val", "10", "heap object"), blk("0x5020", "Node2.val", "20", "heap object")], "10 20"),
                        step(4, 14, "delete n1; delete n2; cleanly destruct and free both Heap objects.", [blk("0x1000", "n1", "deleted", "Node*"), blk("0x1008", "n2", "deleted", "Node*")], "10 20"),
                    ]
                },
                "english_explanation": """
<h2>Allocating Dynamic Objects on the Heap in C++</h2>
<p>Every Linked List, Tree, and Graph lab in C++ relies on allocating <code>Node</code> objects dynamically on the Heap using <code>new Node(10)</code> and linking them through pointers. Unlike stack objects—which vanish the instant a loop iteration or helper function ends—Heap objects created with <code>new</code> survive across function calls until you explicitly run <code>delete</code>.</p>
<h3>Real-Life Analogy: Renting Warehouse Units Linked by Map Pins</h3>
<p>Stack objects are like items inside your backpack (discarded when you leave the room). Heap objects are rented warehouse units (<code>0x5000</code>, <code>0x5020</code>) that persist until you cancel the lease with <code>delete</code>, accessed via Stack map-pin pointers (<code>n1</code>, <code>n2</code>).</p>
<h3>Accessing Members via Arrow (<code>-&gt;</code>)</h3>
<ul>
  <li>Because <code>n1</code> is a <strong>pointer</strong> (<code>Node*</code>) rather than an object, writing <code>n1.val</code> fails! Use <code>n1-&gt;val</code> (shorthand for <code>(*n1).val</code>).</li>
  <li>When allocating a dynamic array of objects (<code>Node *arr = new Node[5];</code>), your class <em>must</em> have a default constructor (such as <code>Node(int v = 0)</code>) so every element initializes cleanly!</li>
</ul>
<h3>Common College Exam Mistakes</h3>
<ul>
  <li><strong>Missing default constructor for <code>new Node[5]</code>:</strong> If you define <code>Node(int v)</code> with no default value, <code>new Node[5]</code> fails to compile.</li>
  <li><strong>Forgetting <code>delete</code> on Heap nodes:</strong> Leaks Heap RAM until program exit.</li>
</ul>
""".strip(),
                "bengali_explanation": """
<p>লিঙ্কড লিস্ট (Linked List) বা বাইনারি ট্রির (Binary Tree) মতো ডেটা স্ট্রাকচার তৈরি করতে ফাংশন শেষ হওয়ার পরেও অবজেক্টকে RAM-এ টিকিয়ে রাখতে হয়। এজন্য <strong><code>Node *n1 = new Node(10);</code></strong> লিখে Heap মেমোরিতে ডাইনামিক অবজেক্ট তৈরি করা হয়। এখানে <code>n1</code> নিজে স্ট্যাকের <code>0x1000</code> ঠিকানায় থাকে এবং Heap-এর <code>0x5000</code> ঠিকানার অবজেক্টকে নির্দেশ করে। যেহেতু <code>n1</code> একটি পয়েন্টার, তাই ডট (<code>.</code>) না দিয়ে তীর চিহ্ন বা Arrow Operator (<code>n1-&gt;val</code>) দিয়ে মান পড়তে হয়। আর অবজেক্টের অ্যারে (<code>new Node[5]</code>) বানাতে হলে ক্লাসে অবশ্যই একটি ডিফল্ট কনস্ট্রাক্টর থাকতে হবে এবং শেষে <code>delete</code> করতে হবে।</p>
""".strip(),
                "viva_questions": [
                    {"question": "Why is a default constructor required when writing Node *arr = new Node[5];?", "answer": "Because new[] constructs all 5 array elements immediately without passing per-element arguments."},
                    {"question": "What does n1->val expand to?", "answer": "(*n1).val — dereferencing pointer n1 first, then accessing member val."},
                    {"question": "Why can't Linked List nodes be created simply as local stack variables inside an insert() function?", "answer": "Local stack variables are destroyed as soon as insert() returns, leaving dangling pointers; Heap nodes survive until deleted."},
                ],
                "quiz_json": [
                    mcq("For Node *n1 = new Node(10); how do you access val?", ["n1.val", "n1->val", "n1::val", "&n1.val"], 1, "Pointers to objects use the -> arrow operator."),
                    mcq("Which constructor allows Node *arr = new Node[3]; to compile?", ["Node(int v)", "Node(int v = 0)", "Only private Node()", "Destructor ~Node()"], 1, "A default (zero-arg or all-defaulted) constructor is needed for array allocation."),
                    mcq("Where does the object created by new Node(10) live?", ["Stack Frame", "Heap Segment", "Code Segment", "ROM"], 1, "new always allocates on the Heap."),
                ],
            },
            {
                "title": "Function & Class Templates",
                "slug": "cpp-function-and-class-templates",
                "content_type": "Concept",
                "order": 3,
                "meta_description": "Write generic, reusable C++ code with Function Templates and Class Templates! See how the compiler stamps out int and double versions.",
                "code_snippet": (
                    "#include <iostream>\n"
                    "using namespace std;\n"
                    "\n"
                    "template <typename T>\n"
                    "T getMax(T a, T b) {\n"
                    "    return (a > b) ? a : b;\n"
                    "}\n"
                    "\n"
                    "int main() {\n"
                    "    int m1 = getMax(3, 7);\n"
                    "    double m2 = getMax(2.5, 1.8);\n"
                    "    cout << m1 << \" \" << m2 << endl;\n"
                    "    return 0;\n"
                    "}"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 10, "getMax(3, 7) deduces T=int, compiles int getMax<int>(3, 7), and stores 7 in m1 (0x1000).", [blk("0x1000", "m1", "7", "int")], ""),
                        step(2, 11, "getMax(2.5, 1.8) deduces T=double and stores 2.5 in m2 (0x1008).", [blk("0x1000", "m1", "7", "int"), blk("0x1008", "m2", "2.5", "double")], ""),
                        step(3, 12, "cout prints 7 2.5.", [blk("0x1000", "m1", "7", "int"), blk("0x1008", "m2", "2.5", "double")], "7 2.5"),
                    ]
                },
                "english_explanation": """
<h2>Generic Programming with C++ Templates (<code>template &lt;typename T&gt;</code>)</h2>
<p>Suppose you need a <code>getMax()</code> function for <code>int</code>, <code>double</code>, and <code>char</code>. Writing three nearly identical overloaded copies violates DRY (Don't Repeat Yourself). C++ <strong>Templates</strong> let you write one generic blueprint parameterized by type <code>T</code>, and the compiler automatically stamps out exact, type-safe native machine code for each type you actually call!</p>
<h3>Real-Life Analogy: A Cookie Cutter for Any Dough</h3>
<p>A template is a cookie cutter: you design the shape once (<code>template &lt;typename T&gt;</code>), and depending on whether you pass chocolate (<code>int</code>) or vanilla (<code>double</code>), it produces the exact typed function at compile time with zero runtime overhead.</p>
<h3>How Templates Power the C++ STL</h3>
<ul>
  <li>Containers like <code>std::vector&lt;int&gt;</code> and <code>std::pair&lt;string, int&gt;</code> are all built as <strong>Class Templates</strong>.</li>
  <li><code>typename</code> and <code>class</code> are interchangeable inside <code>template &lt;typename T&gt;</code>.</li>
  <li>If a template is never instantiated for a type, the compiler doesn't even generate binary code for it!</li>
</ul>
<h3>Common College Exam Mistakes</h3>
<ul>
  <li><strong>Mixing types in one template parameter:</strong> Calling <code>getMax(3, 2.5)</code> when both parameters use <code>T</code> fails type deduction (ambiguous <code>int</code> vs <code>double</code>). Fix with <code>getMax&lt;double&gt;(3, 2.5)</code> or two template types <code>template &lt;typename T, typename U&gt;</code>.</li>
</ul>
""".strip(),
                "bengali_explanation": """
<p>একই লজিক দিয়ে <code>int</code>, <code>double</code> এবং <code>char</code>—সব ধরনের ডেটার জন্য কাজ করতে চাইলে বারবার ফাংশন ওভারলোড না করে সি++-এর <strong>Templates</strong> ব্যবহার করা হয়। এটি জেনেরিক প্রোগ্রামিংয়ের (Generic Programming) মূল ভিত্তি। যেমন <code>template &lt;typename T&gt;</code> লিখলে <code>T</code> একটি প্লেসহোল্ডার টাইপ হিসেবে কাজ করে। যখন <code>getMax(3, 7)</code> কল হয়, কম্পাইলার স্বয়ংক্রিয়ভাবে <code>T</code>-কে <code>int</code> ধরে নেয়; আবার <code>getMax(2.5, 1.8)</code> দিলে <code>double</code> ধরে কোড জেনারেট করে। পুরো C++ STL লাইব্রেরি (যেমন <code>vector&lt;int&gt;</code>) এই টেমপ্লেটের ওপর ভিত্তি করেই তৈরি। তবে এক প্যারামিটারে দু'রকম টাইপ যেমন <code>getMax(3, 2.5)</code> দিলে এরর আসবে।</p>
""".strip(),
                "viva_questions": [
                    {"question": "When are template functions instantiated in C++ — compile time or runtime?", "answer": "Strictly at compile time! The compiler generates separate specialized machine code for each distinct type used."},
                    {"question": "Is there any difference between template <typename T> and template <class T>?", "answer": "No, typename and class are completely interchangeable in template parameter declarations."},
                    {"question": "Why does getMax(3, 4.5) fail for template <typename T> T getMax(T a, T b)?", "answer": "Because T cannot simultaneously be deduced as both int and double; pass getMax<double>(3, 4.5) explicitly."},
                ],
                "quiz_json": [
                    mcq("When does C++ generate the concrete functions from a template?", ["At runtime", "At compile time", "During preprocessing only", "Never"], 1, "Templates are instantiated statically at compile time."),
                    mcq("What happens if you call getMax(5, 3.2) on template<typename T> T getMax(T, T)?", ["Returns 5.0", "Returns 5", "Compilation error: conflicting deduced types for T", "Runtime crash"], 2, "Template deduction does not implicitly convert 5 to double unless T is explicit."),
                    mcq("Which STL feature relies heavily on Class Templates?", ["printf", "std::vector<T>", "goto", "#define"], 1, "All STL containers like vector<T>, map<K,V>, and stack<T> are class templates."),
                ],
            },
            {
                "title": "RAII & unique_ptr Ownership",
                "slug": "cpp-raii-and-unique-ptr",
                "content_type": "Concept",
                "order": 4,
                "meta_description": "Eliminate memory leaks in modern C++ with RAII and std::unique_ptr! Watch automatic Heap cleanup in RAM X-Ray View.",
                "code_snippet": (
                    "#include <iostream>\n"
                    "#include <memory>\n"
                    "using namespace std;\n"
                    "\n"
                    "int main() {\n"
                    "    unique_ptr<int> ptr = make_unique<int>(77);\n"
                    "    cout << \"Val=\" << *ptr << endl;\n"
                    "    return 0;\n"
                    "} // ~unique_ptr() calls delete automatically!"
                ),
                "visual_config_json": {
                    "steps": [
                        step(1, 6, "make_unique<int>(77) allocates 77 on Heap (0x5000) owned exclusively by stack smart pointer ptr (0x1000).", [blk("0x1000", "ptr (unique)", "0x5000", "unique_ptr*", "0x5000"), blk("0x5000", "heap *ptr", "77", "heap int")], ""),
                        step(2, 7, "*ptr dereferences 0x5000 and prints Val=77.", [blk("0x1000", "ptr (unique)", "0x5000", "unique_ptr*", "0x5000"), blk("0x5000", "heap *ptr", "77", "heap int")], "Val=77"),
                        step(3, 9, "Scope exits: ~unique_ptr() runs automatically and deletes 0x5000 with ZERO memory leaks!", [blk("0x1000", "ptr", "auto-deleted", "unique_ptr*")], "Val=77"),
                    ]
                },
                "english_explanation": """
<h2>Zero Memory Leaks with RAII &amp; <code>std::unique_ptr</code></h2>
<p>Manually calling <code>delete</code> after every <code>new</code> is notoriously error-prone—if an early <code>return</code> or exception happens first, <code>delete</code> gets skipped and Heap memory leaks! Modern C++ solves this cleanly using <strong>RAII (Resource Acquisition Is Initialization)</strong> via smart pointers in <code>&lt;memory&gt;</code>, led by <code>std::unique_ptr</code>.</p>
<h3>Real-Life Analogy: Automatic Key-Card Checkout</h3>
<p>Instead of remembering to return a hotel key manually, <code>unique_ptr</code> wraps the Heap pointer inside a tiny Stack object whose destructor (<code>~unique_ptr()</code>) guarantees <code>delete</code> runs automatically the instant the function finishes.</p>
<h3>How <code>std::unique_ptr</code> Enforces Exclusive Ownership</h3>
<ul>
  <li><strong>No accidental copies:</strong> Writing <code>unique_ptr&lt;int&gt; p2 = ptr;</code> fails to compile! Only one <code>unique_ptr</code> can own a Heap block at a time, preventing double-free bugs.</li>
  <li><strong>Ownership transfer via <code>std::move</code>:</strong> You can transfer ownership explicitly with <code>auto p2 = std::move(ptr);</code>, setting <code>ptr</code> safely to <code>nullptr</code>.</li>
  <li><strong>Zero overhead:</strong> <code>unique_ptr</code> compiles down to the exact same size and speed as a raw pointer.</li>
</ul>
<h3>Common College &amp; Interview Mistakes</h3>
<ul>
  <li><strong>Forgetting <code>#include &lt;memory&gt;</code>:</strong> Required for <code>unique_ptr</code>, <code>shared_ptr</code>, and <code>make_unique</code> (C++14+).</li>
</ul>
""".strip(),
                "bengali_explanation": """
<p>ম্যানুয়ালি <code>new</code>-এর পর <code>delete</code> লিখতে ভুলে গেলে প্রোগ্রামে Memory Leak হয়। আধুনিক সি++-এ এই সমস্যা চিরতরে দূর করতে <strong>RAII (Resource Acquisition Is Initialization)</strong> এবং স্মার্ট পয়েন্টার <strong><code>std::unique_ptr</code></strong> (<code>&lt;memory&gt;</code> হেডারে) ব্যবহার করা হয়। এটি স্ট্যাকের একটি স্মার্ট র‍্যাপারের ভেতরে Heap ঠিকানা (<code>0x5000</code>) ধরে রাখে। এর সুবিধা হলো, ফাংশন বা স্কোপ শেষ হওয়া মাত্রই <code>unique_ptr</code>-এর ডেস্ট্রাক্টর নিজে থেকেই <code>delete</code> করে দেয়! এটি একক মালিকানা (Exclusive Ownership) মেনে চলে, তাই ভুল করে কপি করা যায় না—শুধু <code>std::move()</code> দিয়ে মালিকানা হস্তান্তর করা যায়।</p>
""".strip(),
                "viva_questions": [
                    {"question": "What does RAII stand for in C++?", "answer": "Resource Acquisition Is Initialization — tying resource cleanup (memory, files, locks) to a stack object's destructor so leaks cannot happen."},
                    {"question": "Why does copying a std::unique_ptr fail to compile?", "answer": "Because unique_ptr enforces sole ownership of the Heap resource to prevent double-free bugs; ownership must be moved with std::move()."},
                    {"question": "When should you use std::shared_ptr instead of std::unique_ptr?", "answer": "When multiple owners need shared lifetime management via reference counting; otherwise prefer lightweight unique_ptr by default."},
                ],
                "quiz_json": [
                    mcq("Which header defines std::unique_ptr and std::make_unique?", ["<vector>", "<memory>", "<stdlib.h>", "<pointer>"], 1, "<memory> provides C++ smart pointers."),
                    mcq("What happens when a unique_ptr goes out of scope?", ["Memory leaks", "Its destructor automatically calls delete", "Must call free()", "Throws error"], 1, "RAII guarantees automatic Heap cleanup on scope exit."),
                    mcq("How do you transfer ownership from unique_ptr p1 to p2?", ["p2 = p1;", "p2 = std::move(p1);", "p2 = &p1;", "copy(p1, p2);"], 1, "unique_ptr is move-only, not copyable."),
                ],
            },
        ],
    },
]
