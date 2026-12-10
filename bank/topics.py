"""AQA A-level Computer Science (7517) topic tree, from the specification (version 1.6), section 4.

Papers (100 marks, 2 hours 30 minutes, 40% each):
  7517/1 On-screen exam (Electronic Answer Document; skeleton program and preliminary material released in advance):
         4.1 programming, 4.2 data structures, 4.3 algorithms, 4.4 theory of computation, 4.13 problem solving.
         Section A (about 37 marks): short questions and programming; Section B (13): write a program;
         Section C (about 13): questions about the skeleton program; Section D (about 37): modify the skeleton program.
  7517/2 Written exam: 4.5 data representation, 4.6 computer systems, 4.7 organisation and architecture,
         4.8 consequences of computing, 4.9 networking, 4.10 databases, 4.11 Big Data, 4.12 functional programming.
  NEA (20%): the computing practical project (see nea.html).

The school lists the course as "7617D (Python)": AQA's A-level code is 7517 (7516 is the AS) and 7517D is the
Python version of the Paper 1 entry.

`kw` are (regex, weight) pairs used to sort the real AQA questions into topics (gen/pastidx.py).
"""

SECTIONS = [
    {"n": 0, "name": "Skeleton program and problem solving", "short": "Problem solving", "papers": (1,), "letter": "4.13", "group": "Paper 1"},
    {"n": 1, "name": "Fundamentals of programming", "short": "Programming", "papers": (1,), "letter": "4.1", "group": "Paper 1"},
    {"n": 2, "name": "Fundamentals of data structures", "short": "Data structures", "papers": (1,), "letter": "4.2", "group": "Paper 1"},
    {"n": 3, "name": "Fundamentals of algorithms", "short": "Algorithms", "papers": (1,), "letter": "4.3", "group": "Paper 1"},
    {"n": 4, "name": "Theory of computation", "short": "Theory", "papers": (1,), "letter": "4.4", "group": "Paper 1"},
    {"n": 5, "name": "Fundamentals of data representation", "short": "Data representation", "papers": (2,), "letter": "4.5", "group": "Paper 2"},
    {"n": 6, "name": "Fundamentals of computer systems", "short": "Computer systems", "papers": (2,), "letter": "4.6", "group": "Paper 2"},
    {"n": 7, "name": "Computer organisation and architecture", "short": "Architecture", "papers": (2,), "letter": "4.7", "group": "Paper 2"},
    {"n": 8, "name": "Consequences of uses of computing", "short": "Consequences", "papers": (2,), "letter": "4.8", "group": "Paper 2"},
    {"n": 9, "name": "Fundamentals of communication and networking", "short": "Networking", "papers": (2,), "letter": "4.9", "group": "Paper 2"},
    {"n": 10, "name": "Fundamentals of databases", "short": "Databases", "papers": (2,), "letter": "4.10", "group": "Paper 2"},
    {"n": 11, "name": "Big Data", "short": "Big Data", "papers": (2,), "letter": "4.11", "group": "Paper 2"},
    {"n": 12, "name": "Fundamentals of functional programming", "short": "Functional", "papers": (2,), "letter": "4.12", "group": "Paper 2"},
]
MODULES = SECTIONS
OPTIONS, OPTION_NAME, OPTION_GROUP = {}, {}, {}
HEADING = {}

PAPERS = {
    1: {"code": "7517/1", "name": "Paper 1", "long": "On-screen exam: programming, data structures, algorithms, theory of computation", "marks": 100,
        "time": "2 hours 30 minutes", "minutes": 150, "sections": (0, 1, 2, 3, 4),
        "layout": "Section A (about 37 marks): short questions and programming; Section B (13): write a program; "
                  "Section C (about 13): questions on the skeleton program; Section D (about 37): modify the skeleton program."},
    2: {"code": "7517/2", "name": "Paper 2", "long": "Written exam: data representation, systems, architecture, networking, databases, Big Data, functional programming",
        "marks": 100, "time": "2 hours 30 minutes", "minutes": 150, "sections": (5, 6, 7, 8, 9, 10, 11, 12),
        "layout": "Compulsory short-answer and extended-answer questions, including a 12-mark extended answer (often on consequences of computing)."},
}
for _p in PAPERS.values():
    _p["modules"] = _p["sections"]
REQUIRED_PRACTICALS = []

# (code, slug, name, section, summary, keywords)
_T = [
    # ---------------------------------------------------------------- 4.13 + skeleton
    ("4.13", "software-dev", "Systematic approach to problem solving", 0,
     "Analysis (requirements, data modelling), design (algorithms, data structures, user interface, modular structure), implementation, testing "
     "(normal, boundary and erroneous data) and evaluation against the requirements.",
     [(r"\btest data|normal data|boundary|erroneous|invalid data", 5), (r"analysis|requirements|evaluat", 3), (r"design|prototyp|modular", 2), (r"test", 1.5)]),
    ("4.13.B", "writing-programs", "Writing a program (Section B)", 0,
     "Section B of Paper 1: write a complete program from a description - input, validation, iteration, selection, string and arithmetic operations - "
     "then test it and paste the code and a screen capture into the Electronic Answer Document.",
     [(r"write a program|develop a program|create a program", 6), (r"screen ?capture|screenshot|evidence", 3), (r"program code", 2)]),
    ("4.13.S", "skeleton", "The skeleton program (Sections C and D)", 0,
     "Sections C and D of Paper 1: questions about the skeleton program and preliminary material released before the exam (identifiers, structures, "
     "how a subroutine works, why it was written that way), then tasks that add or change features in it.",
     [(r"skeleton program", 8), (r"preliminary material", 6), (r"modify|amend|change the|extend the", 2), (r"subroutine|class|method", 1)]),
    # ---------------------------------------------------------------- 4.1
    ("4.1.1a", "programming-basics", "Data types, operators and constructs", 1,
     "Data types (integer, real/float, Boolean, character, string, date/time, pointer, records, arrays, user-defined types); variable declaration, constants, "
     "assignment; sequence, selection, iteration (definite and indefinite), nested structures; meaningful identifiers; arithmetic (including DIV, MOD, "
     "exponentiation, rounding, truncation), relational and Boolean operations.",
     [(r"data type|integer|real|boolean|char(acter)?\b|\bstring\b", 1.5), (r"iteration|selection|loop|definite|indefinite|nested", 3), (r"\bdiv\b|\bmod\b|integer division|modulo|truncat", 4),
      (r"constant|variable|identifier|assignment", 2.5), (r"trace table|dry run|trace the", 3)]),
    ("4.1.1b", "strings-exceptions", "String handling, random numbers and exceptions", 1,
     "String operations (length, position, substring, concatenation, character code conversion, string to integer/real and back); random number generation; "
     "exception handling (try/except); reading and writing text files.",
     [(r"substring|concatenat|length of|character code|ascii value|string conversion|string-handling", 5), (r"random number|random", 4), (r"exception|try|catch|except", 5),
      (r"text file|read(ing)? from (a|the) file|write to (a|the) file", 4)]),
    ("4.1.1c", "subroutines", "Subroutines, parameters and scope", 1,
     "Procedures and functions, advantages of subroutines; parameters and arguments (passing by value and by reference); returning values; local and global "
     "variables and why local variables are good practice; the stack frame (return address, parameters, local variables).",
     [(r"subroutine|procedure|function", 2), (r"parameter|argument|by reference|by value", 5), (r"local variable|global variable|scope", 6), (r"stack frame|return address", 7),
      (r"advantages? of (using )?subroutines", 6)]),
    ("4.1.1d", "recursion", "Recursion", 1,
     "Recursive subroutines: the base case, the general case, why the base case must be reachable; tracing recursive calls; stack overflow; recursion "
     "compared with iteration.",
     [(r"recurs", 8), (r"base case|general case", 8), (r"stack overflow", 5), (r"calls itself", 6)]),
    ("4.1.2a", "paradigms", "Programming paradigms and structured programming", 1,
     "Procedural, object-oriented, functional and declarative paradigms; structured programming: hierarchy charts, modular design, the advantages of the "
     "structured approach.",
     [(r"paradigm", 7), (r"hierarchy chart", 8), (r"structured (programming|approach)", 7), (r"procedural", 3)]),
    ("4.1.2b", "oop", "Object-oriented programming", 1,
     "Classes, objects, instantiation, encapsulation, inheritance, aggregation (composition and association), polymorphism, overriding, abstract, virtual "
     "and static methods; public, private and protected access; class diagrams; design principles (encapsulate what varies, favour composition over "
     "inheritance, program to interfaces).",
     [(r"\bclass(es)?\b", 2), (r"object", 1.5), (r"inherit", 7), (r"encapsulat", 7), (r"polymorph|overrid", 7), (r"aggregation|composition|association", 6),
      (r"instantiat|constructor", 6), (r"private|public|protected", 5), (r"class diagram", 8), (r"abstract method|virtual method|static method", 7)]),
    # ---------------------------------------------------------------- 4.2
    ("4.2.1", "arrays-records", "Arrays, records, files and abstract data types", 2,
     "Single- and multi-dimensional arrays; fields, records and files (text and binary); static and dynamic data structures; abstract data types.",
     [(r"two-dimensional|2d array|multi-dimensional|array", 2.5), (r"record|field", 2.5), (r"binary file|text file", 3), (r"static|dynamic (data )?structure", 6),
      (r"abstract data type", 6)]),
    ("4.2.2", "queues", "Queues", 2,
     "Linear, circular and priority queues; enqueue, dequeue, isEmpty and isFull; front and rear pointers; implementing queues with arrays; uses of queues.",
     [(r"queue", 6), (r"enqueue|dequeue", 8), (r"circular|priority queue|linear queue", 6), (r"front pointer|rear pointer", 7)]),
    ("4.2.3", "stacks", "Stacks", 2,
     "Push, pop, peek/top, isEmpty, isFull; the stack pointer; stack overflow and underflow; implementing a stack with an array; uses (call stack, undo, "
     "evaluating Reverse Polish).",
     [(r"\bstacks?\b", 6), (r"\bpush|\bpop\b|peek", 7), (r"stack pointer|overflow|underflow", 4)]),
    ("4.2.4", "graphs", "Graphs", 2,
     "Graphs as a data structure: vertices/nodes, edges/arcs, weighted, directed and undirected graphs; adjacency matrix and adjacency list and when each is "
     "appropriate; typical uses.",
     [(r"\bgraph\b", 3), (r"adjacency (matrix|list)", 8), (r"vertex|vertices|node|edge|arc", 2.5), (r"weighted|directed|undirected", 4)]),
    ("4.2.5", "trees", "Trees and binary trees", 2,
     "Trees as connected, undirected graphs with no cycles; rooted trees; binary trees and binary search trees; representing a binary tree with arrays of "
     "left and right pointers; uses.",
     [(r"binary (search )?tree", 8), (r"\btree\b", 4), (r"root|leaf|child|parent", 2), (r"left pointer|right pointer", 6)]),
    ("4.2.6", "hash-tables", "Hash tables, dictionaries and vectors", 2,
     "Hashing algorithms, collisions and rehashing (open addressing, chaining); load factor; dictionaries (key-value pairs) and their uses; vectors as lists, "
     "functions and arrays, vector addition, scalar multiplication, dot product, convex combination.",
     [(r"hash", 8), (r"collision|rehash|chaining", 6), (r"dictionar|key[- ]value", 6), (r"vector|dot product|scalar", 6)]),
    # ---------------------------------------------------------------- 4.3
    ("4.3.1", "graph-traversal", "Graph traversal", 3,
     "Breadth-first search (using a queue; shortest path in an unweighted graph) and depth-first search (using a stack or recursion; navigating a maze); "
     "tracing each.",
     [(r"breadth[- ]first", 8), (r"depth[- ]first", 8), (r"traversal|traverse", 3), (r"visited", 3)]),
    ("4.3.2", "tree-traversal", "Tree traversal", 3,
     "Pre-order, in-order and post-order traversal of a binary tree and their uses (copying a tree, outputting in order, Reverse Polish / emptying a tree).",
     [(r"pre-?order|in-?order|post-?order", 8), (r"traversal", 3)]),
    ("4.3.3", "rpn", "Reverse Polish notation", 3,
     "Converting between infix and Reverse Polish (postfix) notation; evaluating RPN with a stack; why RPN is used (no brackets, simple to evaluate by "
     "machine, interpreters for bytecode).",
     [(r"reverse polish|postfix|\brpn\b", 9), (r"infix", 6)]),
    ("4.3.4", "searching", "Searching algorithms", 3,
     "Linear search O(n), binary search O(log n) on a sorted list, binary tree search; tracing and writing them.",
     [(r"linear search", 8), (r"binary search", 8), (r"search", 2)]),
    ("4.3.5", "sorting", "Sorting algorithms", 3,
     "Bubble sort O(n²) and merge sort O(n log n): tracing, writing and comparing them.",
     [(r"bubble sort", 8), (r"merge sort", 8), (r"\bsort", 3)]),
    ("4.3.6", "dijkstra", "Dijkstra's shortest path algorithm", 3,
     "Tracing Dijkstra's algorithm on a weighted graph; uses (routing, satellite navigation); limitation with negative weights.",
     [(r"dijkstra", 10), (r"shortest path", 5)]),
    # ---------------------------------------------------------------- 4.4
    ("4.4.1", "abstraction", "Abstraction and automation", 4,
     "Problem-solving and logical reasoning; following and writing algorithms; representational abstraction, abstraction by generalisation, information "
     "hiding, procedural, functional, data and problem abstraction; decomposition and composition; automation (models, algorithms, data structures).",
     [(r"abstraction", 7), (r"information hiding", 8), (r"decomposition|composition", 5), (r"automation", 6), (r"logic puzzle|deduc", 3)]),
    ("4.4.2a", "fsm", "Finite state machines", 4,
     "FSMs with and without output (Mealy machines); state transition diagrams and tables; accepting states; tracing input strings.",
     [(r"finite state|\bfsm\b|state transition", 8), (r"mealy", 8), (r"accepting state|start state", 6)]),
    ("4.4.2b", "regex", "Sets, regular expressions and regular languages", 4,
     "Set notation and set comprehension; finite, infinite and countable sets; cardinality; Cartesian product; subset, union, intersection, difference; "
     "regular expressions (*, +, ?, |, brackets) and their equivalence to FSMs; regular languages.",
     [(r"regular expression", 9), (r"regular language", 8), (r"\bset\b|subset|union|intersection|cartesian|cardinality|countabl|set comprehension", 4)]),
    ("4.4.3", "bnf", "Context-free languages: BNF and syntax diagrams", 4,
     "Backus-Naur Form and syntax diagrams; recursive definitions; why BNF can describe languages that regular expressions cannot.",
     [(r"backus|\bbnf\b", 9), (r"syntax diagram", 9), (r"production rule|terminal|non-terminal", 5)]),
    ("4.4.4a", "complexity", "Comparing algorithms and Big-O", 4,
     "Time and space complexity; functions (linear, polynomial, exponential, logarithmic); permutations; Big-O notation O(1), O(log n), O(n), O(n log n), "
     "O(n²), O(2ⁿ); deriving the order of an algorithm.",
     [(r"big-?o|\bo\(|order of (time )?complexity|time complexity|space complexity", 8), (r"exponential|logarithmic|polynomial", 4), (r"permutation", 4)]),
    ("4.4.4b", "limits", "Limits of computation and the Halting problem", 4,
     "Tractable and intractable problems; heuristic methods; computable and non-computable problems; the Halting problem and why it matters.",
     [(r"halting problem", 10), (r"intractable|tractable", 8), (r"heuristic", 6), (r"non-computable|computable", 7)]),
    ("4.4.5", "turing", "Turing machines", 4,
     "The Turing machine: finite alphabet, infinite tape, read/write head, finite set of states, transition function, halting states; transition rules and "
     "state diagrams; the universal Turing machine and its importance.",
     [(r"turing machine", 10), (r"\btape\b|read/write head|transition (function|rule)", 6), (r"universal turing", 9)]),
    # ---------------------------------------------------------------- 4.5
    ("4.5.1", "number-systems", "Number systems, bases and units", 5,
     "Natural, integer, rational, irrational, real and ordinal numbers; counting and measurement; binary, decimal and hexadecimal and converting between "
     "them; bits, bytes, kibi- / mebi- / gibi- and kilo- / mega- prefixes.",
     [(r"hexadecimal|\bhex\b", 6), (r"natural number|rational|irrational|ordinal|real number", 7), (r"kibi|mebi|gibi|tebi|kilobyte|megabyte|bits and bytes", 6),
      (r"number base|denary|decimal", 3)]),
    ("4.5.4a", "binary", "Binary arithmetic, two's complement and fixed point", 5,
     "Unsigned binary and its range; binary addition and multiplication; two's complement (range, subtraction); fixed-point binary numbers with a fractional "
     "part.",
     [(r"two'?s complement", 8), (r"fixed[- ]point", 8), (r"unsigned binary|binary addition|binary multiplication|binary subtraction", 7), (r"\bbinary\b", 2)]),
    ("4.5.4b", "floating-point", "Floating point, errors, range and precision", 5,
     "Floating-point form (mantissa and exponent, both two's complement); normalisation; rounding errors; absolute and relative errors; range versus "
     "precision of fixed and floating point; underflow and overflow.",
     [(r"floating[- ]point", 8), (r"mantissa|exponent", 7), (r"normalis", 8), (r"absolute error|relative error|rounding error", 7), (r"underflow|overflow", 5),
      (r"precision|range", 2)]),
    ("4.5.5", "coding-systems", "Character codes and error checking", 5,
     "ASCII and Unicode and why Unicode was introduced; character form of a decimal digit; parity bits, majority voting, checksums and check digits.",
     [(r"ascii|unicode", 7), (r"parity", 8), (r"majority voting", 9), (r"checksum|check digit", 8), (r"error (checking|detection|correction)", 5)]),
    ("4.5.6a", "images", "Bitmapped and vector graphics", 5,
     "Pixels, resolution, colour depth, image size (width × height), storage requirements, metadata; vector graphics (objects and properties); comparing "
     "vector and bitmapped graphics.",
     [(r"bitmap", 7), (r"vector graphic", 8), (r"pixel|resolution|colour depth", 6), (r"metadata", 4), (r"image", 2)]),
    ("4.5.6b", "sound", "Sound, MIDI and analogue/digital conversion", 5,
     "Analogue and digital data and signals; ADC and DAC; sampling rate, sample resolution and file size; Nyquist's theorem; MIDI and its advantages.",
     [(r"sampl(e|ing) (rate|resolution)", 8), (r"nyquist", 9), (r"\bmidi\b", 9), (r"analogue|\badc\b|\bdac\b|digital to analogue|analogue to digital", 6), (r"sound", 3)]),
    ("4.5.6c", "compression-encryption", "Compression and encryption", 5,
     "Lossy and lossless compression; run-length encoding; dictionary-based methods; Caesar cipher and Vernam cipher (one-time pad, perfect security); "
     "computational security.",
     [(r"compress", 6), (r"run[- ]length|\brle\b|dictionary[- ]based", 8), (r"lossy|lossless", 7), (r"caesar|vernam|one-time pad|cipher", 8), (r"encrypt", 4)]),
    # ---------------------------------------------------------------- 4.6
    ("4.6.1", "software", "Hardware, software and translators", 6,
     "Hardware and software; system and application software; operating systems (resource management, hiding complexity), utility programs, libraries; "
     "low-level and high-level languages; machine code and assembly language; assemblers, compilers and interpreters; bytecode.",
     [(r"operating system", 6), (r"utility|library program|system software|application software", 6), (r"compiler|interpreter|assembler|bytecode|translator", 7),
      (r"low-level|high-level|machine code|imperative", 4)]),
    ("4.6.4", "logic-gates", "Logic gates and circuits", 6,
     "NOT, AND, OR, XOR, NAND and NOR gates; truth tables; drawing and interpreting circuits; half adder and full adder; edge-triggered D-type flip-flop.",
     [(r"logic (gate|circuit)", 7), (r"truth table", 6), (r"half adder|full adder|flip-?flop", 9), (r"\bnand\b|\bnor\b|\bxor\b", 6)]),
    ("4.6.5", "boolean-algebra", "Boolean algebra", 6,
     "Boolean identities and De Morgan's laws; simplifying Boolean expressions.",
     [(r"boolean (algebra|expression|identit)", 8), (r"de morgan", 9), (r"simplif", 5)]),
    # ---------------------------------------------------------------- 4.7
    ("4.7.1", "hardware-components", "Internal components and the stored program concept", 7,
     "Processor, main memory, address, data and control buses, I/O controllers; Harvard versus von Neumann architecture; the stored program concept.",
     [(r"\bbus(es)?\b|address bus|data bus|control bus", 7), (r"von neumann|harvard", 9), (r"stored program", 9), (r"main memory|i/o controller", 4)]),
    ("4.7.3a", "processor", "The processor, the fetch-execute cycle and performance", 7,
     "ALU, control unit, clock, registers (PC, CIR, MAR, MBR, SR, general purpose); the fetch-execute cycle in register transfer notation; interrupts and the "
     "ISR; factors affecting performance (cores, cache, clock speed, word length, bus widths).",
     [(r"fetch[- ]execute|fetch-decode", 9), (r"program counter|\bmar\b|\bmbr\b|\bcir\b|status register|registers?", 5), (r"interrupt", 7),
      (r"clock speed|cache|cores?\b|word length", 5), (r"\balu\b|control unit", 5)]),
    ("4.7.3b", "assembly", "Instruction sets, addressing and assembly language", 7,
     "Opcode and operand; immediate and direct addressing; the AQA assembly language instructions (LDR, STR, ADD, SUB, MOV, CMP, B, BEQ, BNE, BGT, BLT, AND, "
     "ORR, EOR, MVN, LSL, LSR, HALT); tracing and writing assembly programs; masking.",
     [(r"assembly", 6), (r"opcode|operand", 7), (r"immediate addressing|direct addressing|addressing mode", 8), (r"\bldr\b|\bstr\b|\bcmp\b|\bbeq\b|\bbne\b|\bhalt\b|\blsl\b", 6)]),
    ("4.7.4", "io-storage", "Input/output devices and secondary storage", 7,
     "Barcode readers, digital cameras, laser printers, RFID; hard disk, optical disk and solid-state drive: how they work and how to compare them.",
     [(r"barcode|rfid|laser printer|digital camera", 8), (r"hard (disk|drive)|solid[- ]state|\bssd\b|optical", 7), (r"secondary storage", 6)]),
    # ---------------------------------------------------------------- 4.8
    ("4.8", "consequences", "Moral, ethical, legal and cultural issues", 8,
     "How computing transforms the way information is created, stored and shared; surveillance, data collection, privacy, monopolies, automated decision "
     "making, AI; legislation (Data Protection Act / UK GDPR, Computer Misuse Act, Copyright Designs and Patents Act, RIPA); the challenges of keeping law up "
     "to date. Usually the 12-mark extended answer on Paper 2.",
     [(r"ethical|moral|legal|cultural", 6), (r"privacy|surveillance|personal data", 5), (r"legislation|data protection|computer misuse|copyright|gdpr", 7),
      (r"discuss the (issues|challenges)|individuals|society", 3)]),
    # ---------------------------------------------------------------- 4.9
    ("4.9.1", "communication", "Communication methods and basics", 9,
     "Serial and parallel transmission; synchronous and asynchronous transmission (start and stop bits); baud rate, bit rate, bandwidth, latency; protocols.",
     [(r"serial|parallel transmission", 7), (r"synchronous|asynchronous|start bit|stop bit", 7), (r"baud rate|bit rate|bandwidth|latency", 7)]),
    ("4.9.2", "networks", "Networks, topologies and wireless", 9,
     "Physical star and bus topologies; logical topology; peer-to-peer and client-server networking; Wi-Fi, SSIDs, WPA/WPA2, MAC address allow-lists, "
     "CSMA/CA with and without RTS/CTS.",
     [(r"star topology|bus topology|topology", 7), (r"peer-to-peer|client-server", 6), (r"wi-?fi|wireless|ssid|wpa", 6), (r"csma|rts/cts|collision avoidance", 9)]),
    ("4.9.3", "internet", "The Internet and Internet security", 9,
     "Packet switching, routers and gateways; URLs, domain names, DNS, IP addresses; firewalls (packet filtering, proxies, stateful inspection); "
     "symmetric and asymmetric encryption, digital certificates and signatures; worms, trojans and viruses.",
     [(r"packet switch|router|gateway", 6), (r"\bdns\b|domain name|\burl\b", 6), (r"firewall|proxy|stateful", 8), (r"symmetric|asymmetric|public key|private key|digital (signature|certificate)", 7),
      (r"worm|trojan|virus|malware", 7)]),
    ("4.9.4", "tcpip", "TCP/IP, protocols and addressing", 9,
     "The TCP/IP stack (application, transport, network, link layers); sockets and ports; FTP, HTTP(S), POP3, SMTP, SSH; IP addresses, subnet masks, IPv4 "
     "and IPv6; public and private addresses; DHCP, NAT, port forwarding; client-server model, WebSocket, CRUD and REST; thin and thick clients.",
     [(r"tcp/ip|transport layer|application layer|link layer|network layer", 7), (r"\bport\b|socket", 5), (r"\bhttp|\bftp|\bsmtp|\bpop3|\bssh", 6), (r"subnet", 8),
      (r"ipv4|ipv6|ip address", 5), (r"dhcp|\bnat\b|port forwarding", 8), (r"rest|crud|websocket|json|xml", 6), (r"thin client|thick client", 8)]),
    # ---------------------------------------------------------------- 4.10
    ("4.10.1", "data-modelling", "Data modelling, relational databases and normalisation", 10,
     "Entity relationship diagrams and entity descriptions; relational databases, attributes, primary, composite and foreign keys; normalisation to third "
     "normal form and why it matters.",
     [(r"entity|relationship diagram|\ber diagram", 6), (r"primary key|foreign key|composite key", 7), (r"normalis|third normal form|\b3nf\b", 8), (r"relational database", 5)]),
    ("4.10.4", "sql", "SQL", 10,
     "SELECT ... FROM ... WHERE, ORDER BY, joins across tables, INSERT, UPDATE, DELETE, CREATE TABLE with data types and keys.",
     [(r"\bsql\b", 7), (r"\bselect\b|\bwhere\b|order by|inner join", 5), (r"insert into|update|delete from|create table", 6)]),
    ("4.10.5", "client-server-db", "Client-server databases and concurrency", 10,
     "Client-server databases; problems of concurrent access (lost update) and solutions: record locks, serialisation, timestamp ordering, commitment "
     "ordering.",
     [(r"concurren", 8), (r"record lock|serialis|timestamp ordering|commitment ordering", 9), (r"lost update", 8)]),
    # ---------------------------------------------------------------- 4.11
    ("4.11", "big-data", "Big Data", 11,
     "Volume, velocity and variety; unstructured data; distributing processing across machines; functional programming for distributed code; fact-based "
     "models and graph schemas.",
     [(r"big data", 10), (r"volume|velocity|variety", 4), (r"fact-based|graph schema", 9), (r"distributed|across (multiple|many) (servers|machines)", 5)]),
    # ---------------------------------------------------------------- 4.12
    ("4.12.1", "functional", "The functional paradigm", 12,
     "Function type (domain, co-domain); functions as first-class objects; function application; partial function application; composition of functions; "
     "higher-order functions map, filter and fold/reduce.",
     [(r"functional programming|functional language", 6), (r"first-class|higher-order", 8), (r"partial function application|function application|composition", 7),
      (r"\bmap\b|\bfilter\b|\bfold|reduce", 6), (r"domain|co-?domain", 6)]),
    ("4.12.3", "lists-functional", "Lists in functional programming", 12,
     "Lists as head and tail; returning head and tail, testing for an empty list, length, constructing, prepending and appending.",
     [(r"\bhead\b|\btail\b", 7), (r"empty list|prepend|append", 5), (r"\blist\b", 2)]),
]

TOPICS = []
for i, (code, slug, name, sec, summary, kw) in enumerate(_T):
    s = next(x for x in SECTIONS if x["n"] == sec)
    TOPICS.append({"code": code, "slug": slug, "name": name, "module": sec, "section": s["name"], "summary": summary, "kw": kw, "papers": s["papers"],
                   "order": i, "option": None, "group": s["group"], "rps": []})
BY_SLUG = {t["slug"]: t for t in TOPICS}
assert len(BY_SLUG) == len(TOPICS)
