"""More practice questions: one more for every 7517 theory topic, two more for the thinnest.  Point marked as AQA does;
the consequences essay is level marked."""
from gen.model import Q, P


def S(qid, topic, title, parts):
    return Q(qid, topic, title=title, parts=[P(t, m, ms, d=d) for t, m, ms, d in parts])


QUESTIONS = [
    S("X-SD-1", "software-dev", "Testing a ticket system", [
        ("A program accepts a number of tickets from 1 to 8. Give one example each of normal, boundary and erroneous test data, with the expected outcome.", 3,
         ["Normal: e.g. 4 – accepted", "Boundary: 1 or 8 (accepted) / 0 or 9 (rejected)", "Erroneous: e.g. ‘four’ or 2.5 – rejected with an error message"], 1),
        ("Explain one advantage of an agile approach for developing this system.", 2,
         ["Working versions are shown to the client regularly", "So changes to requirements can be included early / reduces risk of an unsuitable final system"], 2)]),
    S("X-PB-1", "programming-basics", "Loops and selection", [
        ("Explain the difference between definite and indefinite iteration, giving an example of when each would be used.", 4,
         ["Definite: the number of repetitions is known before the loop starts", "e.g. for loop processing every item in an array of 10",
          "Indefinite: repeats until a condition is met", "e.g. while loop repeating input until it is valid"], 1),
        ("State the value of 17 MOD 5 and 17 DIV 5.", 2, ["2", "3"], 1)]),
    S("X-SE-1", "strings-exceptions", "Strings and exceptions", [
        ("Word ← \"COMPUTER\". Using zero-based indexing, state the result of SUBSTRING(2, 4, Word), where the arguments are start and end positions inclusive.", 1, ["MPU"], 2),
        ("Explain how exception handling could be used when a user enters their age.", 3,
         ["The conversion of the input to an integer is placed in a try block", "If a ValueError (non-numeric input) occurs, the except block runs", "It displays a message and asks again rather than crashing"], 2)]),
    S("X-SU-1", "subroutines", "Local variables", [
        ("Explain two advantages of using local variables in subroutines.", 4,
         ["They only exist while the subroutine runs", "So memory is freed afterwards", "They cannot be changed by other parts of the program", "So fewer unexpected side effects / easier debugging"], 2),
        ("State three items stored in a stack frame when a subroutine is called.", 3, ["Return address", "Parameters", "Local variables"], 2)]),
    S("X-RE-1", "recursion", "Tracing recursion", [
        ("FUNCTION F(n): IF n = 0 THEN RETURN 0 ELSE RETURN n + F(n − 1). State the value returned by F(4) and explain how it is calculated.", 3,
         ["10", "F(4) = 4 + F(3) = 4 + 3 + F(2) … down to F(0) = 0 (the base case)", "The returns are added as the calls unwind"], 2),
        ("Explain what would happen if the base case were removed.", 2, ["The function would call itself indefinitely", "Until the stack runs out of memory – stack overflow"], 2)]),
    S("X-PA-1", "paradigms", "Programming paradigms", [
        ("Explain one difference between the procedural and object-oriented paradigms.", 2,
         ["Procedural programs are a sequence of instructions grouped into procedures operating on separate data", "OOP groups data and the methods that act on it into objects (classes)"], 2),
        ("Give one reason why a hierarchy chart is useful when designing a program.", 1, ["Shows how the problem is decomposed into modules and how they relate"], 1)]),
    S("X-OO-1", "oop", "Shapes and inheritance", [
        ("A class Shape has a method Area. Classes Circle and Rectangle inherit from Shape and each define Area. Explain how this demonstrates polymorphism.", 2,
         ["The same method call (Area) can be used on any Shape object", "Each subclass overrides Area so the correct calculation runs for its type"], 2),
        ("Explain the difference between aggregation and composition.", 2,
         ["Aggregation: the contained object can exist independently of the container", "Composition: the contained object is destroyed with the container / cannot exist alone"], 3)]),
    S("X-AR-1", "arrays-records", "2D arrays", [
        ("Scores is a 2D array with 3 rows (students) and 4 columns (tests). Write an algorithm to output the total for each student.", 4,
         ["Outer loop over the 3 rows", "Total set to 0 at the start of each row", "Inner loop over 4 columns adding Scores[row][col]", "Output total after the inner loop"], 2)]),
    S("X-QU-1", "queues", "Circular queue", [
        ("A circular queue is stored in an array of size 6 (indices 0–5). Front = 4, Rear = 5 and it holds 2 items. State the value of Rear after two more items are enqueued and explain why.", 2,
         ["Rear = 1", "Rear wraps round using (Rear + 1) MOD 6: 5 → 0 → 1"], 2),
        ("Give one use of a priority queue in an operating system.", 1, ["Process scheduling – higher priority processes run first"], 1)]),
    S("X-ST-1", "stacks", "Stack operations", [
        ("A stack is empty. Show its contents after: push 5, push 9, pop, push 3, push 7, pop.", 2, ["After the operations: 5, 3 (3 on top)", "Popped values 9 and 7"], 1),
        ("Explain why a stack is used to store return addresses when subroutines are called.", 2,
         ["The most recently called subroutine returns first", "LIFO order means the correct return address is always on top"], 2)]),
    S("X-GR-1", "graphs", "Representing graphs", [
        ("Explain when an adjacency list is more suitable than an adjacency matrix.", 2,
         ["When the graph is sparse (few edges)", "Uses less memory because only existing edges are stored"], 2),
        ("State one difference between a directed and an undirected graph.", 1, ["Edges in a directed graph have a direction (one-way); undirected edges go both ways"], 1)]),
    S("X-TR-1", "trees", "Binary search tree", [
        ("Draw the binary search tree formed by inserting: 50, 30, 70, 20, 40, 60, 80.", 3,
         ["50 at root", "30 left and 70 right of 50", "20, 40 under 30 and 60, 80 under 70 correctly"], 1),
        ("Explain why searching a balanced BST is more efficient than searching an unsorted list.", 2,
         ["Each comparison halves the remaining nodes", "O(log n) compared with O(n)"], 2)]),
    S("X-HT-1", "hash-tables", "Hashing", [
        ("A hash function is key MOD 7. State the index for keys 15 and 22 and explain what happens when 22 is inserted after 15.", 3,
         ["15 → 1", "22 → 1", "Collision: 22 is placed in the next free slot (linear probing) or added to a list at index 1 (chaining)"], 2)]),
    S("X-GT-1", "graph-traversal", "BFS and DFS", [
        ("State the data structure used in breadth-first search and in depth-first search.", 2, ["BFS: queue", "DFS: stack (or recursion)"], 1),
        ("Give one application of breadth-first search.", 1, ["Finding the shortest path in an unweighted graph (e.g. fewest hops in a network / social media connections)"], 1)]),
    S("X-TT-1", "tree-traversal", "Traversals", [
        ("For the BST with root 50, left child 30 (children 20, 40), right child 70 (children 60, 80), give the pre-order, in-order and post-order traversals.", 3,
         ["Pre-order: 50 30 20 40 70 60 80", "In-order: 20 30 40 50 60 70 80", "Post-order: 20 40 30 60 80 70 50"], 2)]),
    S("X-RP-1", "rpn", "Reverse Polish notation", [
        ("Convert (4 + 6) × (9 − 2) to RPN.", 1, ["4 6 + 9 2 − ×"], 2),
        ("Evaluate 8 3 − 2 × using a stack, showing the stack contents.", 3, ["Push 8, push 3", "− pops 3 and 8, pushes 5", "Push 2; × gives 10"], 2)]),
    S("X-SR-1", "searching", "Binary search trace", [
        ("A sorted list holds 3, 8, 12, 19, 25, 31, 40 (indices 0–6). Trace a binary search for 31, giving low, high and mid at each step.", 3,
         ["low 0, high 6, mid 3 (19) – 31 > 19", "low 4, high 6, mid 5 (31)", "Found at index 5"], 2)]),
    S("X-SO-1", "sorting", "Bubble sort", [
        ("Show the list 5, 1, 4, 2 after the first pass of a bubble sort (ascending).", 2, ["Comparisons/swaps shown: 1 5 4 2 → 1 4 5 2 → 1 4 2 5", "Result: 1, 4, 2, 5"], 1),
        ("State the time complexity of bubble sort and merge sort.", 2, ["Bubble sort O(n²)", "Merge sort O(n log n)"], 1)]),
    S("X-DJ-1", "dijkstra", "Dijkstra’s algorithm", [
        ("Explain why Dijkstra’s algorithm always selects the unvisited vertex with the smallest tentative distance.", 2,
         ["That distance cannot be improved by any other route (weights are non-negative)", "So it can be marked as final / visited"], 3),
        ("Give one real-world use of Dijkstra’s algorithm.", 1, ["Satellite navigation route finding / network routing (OSPF)"], 1)]),
    S("X-AB-1", "abstraction", "Abstraction", [
        ("Explain how the London Underground map is an example of abstraction.", 2, ["Unnecessary detail (real distances, streets) is removed", "Only stations, lines and connections are shown – what travellers need"], 1),
        ("Explain the difference between procedural abstraction and functional abstraction.", 2,
         ["Procedural abstraction: the actual values are abstracted away to give a reusable procedure", "Functional abstraction: the computation method is hidden – only inputs and outputs matter"], 3)]),
    S("X-FS-1", "fsm", "Finite state machine", [
        ("An FSM accepts binary strings with an even number of 1s. Describe the states and transitions needed.", 3,
         ["Two states: Even (start and accepting) and Odd", "Input 1 switches between Even and Odd", "Input 0 stays in the same state"], 2)]),
    S("X-RX-1", "regex", "Regular expressions", [
        ("State which of these strings match the regular expression ab*c: ac, abbc, abcb, abc.", 2, ["ac, abbc, abc match", "abcb does not"], 2),
        ("Write a regular expression for strings of one or more 0s followed by a single 1.", 1, ["0+1"], 2)]),
    S("X-BN-1", "bnf", "BNF", [
        ("<digit> ::= 0|1|2|3|4|5|6|7|8|9 and <number> ::= <digit> | <digit><number>. Explain why <number> is recursive and what strings it describes.", 2,
         ["<number> is defined in terms of itself", "So it describes strings of one or more digits"], 2),
        ("Explain why BNF can describe some languages that regular expressions cannot.", 1, ["BNF can describe nested structures such as balanced brackets (context-free languages)"], 3)]),
    S("X-CX-1", "complexity", "Big-O", [
        ("Put these in order from most to least efficient: O(n²), O(log n), O(2ⁿ), O(n).", 1, ["O(log n), O(n), O(n²), O(2ⁿ)"], 1),
        ("Explain what is meant by an intractable problem and how such problems are often approached.", 2,
         ["A problem with no polynomial-time solution (only exponential or worse)", "Heuristics / approximation methods give a good-enough solution in reasonable time"], 2)]),
    S("X-LI-1", "limits", "The halting problem", [
        ("Explain what the halting problem is and why it is important.", 3,
         ["Deciding, for any program and input, whether the program will finish or run forever", "Turing proved no algorithm can solve it in general",
          "So some problems are non-computable – there are limits to what computers can do"], 3)]),
    S("X-TU-1", "turing", "Turing machines", [
        ("State the components of a Turing machine.", 3, ["An infinite tape divided into cells", "A read/write head that moves left or right", "A finite set of states (with a start and halting state) and a transition function"], 1),
        ("Explain the significance of the universal Turing machine.", 2, ["It can simulate any other Turing machine given its description as data", "This is the basis of the stored-program computer"], 3)]),
    S("X-NS-1", "number-systems", "Bases and units", [
        ("Convert binary 11010110 to hexadecimal and denary.", 2, ["D6", "214"], 1),
        ("How many bytes are in 3 MiB?", 1, ["3 × 2²⁰ = 3 145 728 bytes"], 2)]),
    S("X-BI-1", "binary", "Two’s complement range", [
        ("Convert the 8-bit two’s complement number 10110100 to denary.", 2, ["−128 + 32 + 16 + 4", "= −76"], 2),
        ("Explain what overflow is and give an 8-bit two’s complement example.", 2, ["A result is outside the range that can be represented", "e.g. 100 + 50 = 150 > 127, giving a negative result"], 2)]),
    S("X-FP-1", "floating-point", "Normalised floating point", [
        ("A number has an 8-bit two’s complement mantissa 0.1010000 and a 4-bit two’s complement exponent 0011. Calculate its denary value.", 2, ["Exponent = 3, so move point 3 places: 0101.0000", "= 5"], 2),
        ("Explain why floating-point numbers are normalised.", 2, ["To maximise precision for the number of mantissa bits", "Gives a unique representation for each value"], 2)]),
    S("X-CD-1", "coding-systems", "Error detection", [
        ("A system uses even parity. The 7-bit code 1011001 is sent with a parity bit. State the parity bit and explain one limitation of parity.", 2,
         ["Parity bit 0 (four 1s already)", "Cannot detect an even number of bit errors / cannot correct errors"], 2),
        ("Explain why Unicode was introduced.", 1, ["ASCII only has 128 (or 256) characters; Unicode represents characters from all languages and symbols"], 1)]),
    S("X-IM-1", "images", "Bitmap file size", [
        ("Calculate the file size in kilobytes of a 1 024 × 768 image with 24-bit colour depth (1 kB = 1 000 bytes).", 2, ["1024 × 768 × 24 = 18 874 368 bits", "÷ 8 = 2 359 296 bytes ≈ 2 359 kB"], 2),
        ("Explain why a logo might be stored as a vector graphic.", 2, ["It can be scaled to any size without losing quality", "Small file size for simple shapes"], 1)]),
    S("X-SO2-1", "sound", "Sampling", [
        ("A 30-second stereo recording is sampled at 44 100 Hz with 16-bit resolution. Calculate its size in megabytes (1 MB = 10⁶ bytes).", 3,
         ["44 100 × 16 × 2 × 30 = 42 336 000 bits", "÷ 8 = 5 292 000 bytes", "≈ 5.29 MB"], 2),
        ("State Nyquist’s theorem.", 1, ["The sampling rate must be at least twice the highest frequency in the signal"], 1)]),
    S("X-CE-1", "compression-encryption", "Compression and encryption", [
        ("Compress AAAAABBBCCCCCCCD using run-length encoding.", 1, ["5A3B7C1D (or A5B3C7D1)"], 1),
        ("Explain why the Vernam cipher is said to have perfect security.", 2, ["The key is truly random, at least as long as the message and used only once", "So the ciphertext gives no information about the plaintext / every plaintext is equally likely"], 3)]),
    S("X-SW-1", "software", "Translators", [
        ("Compare a compiler and an interpreter.", 4,
         ["Compiler translates the whole program into object code before running", "Compiled code runs faster and source is not needed to run",
          "Interpreter translates and runs one line at a time", "Interpreter makes debugging easier / stops at the first error but runs slower"], 2)]),
    S("X-LG-1", "logic-gates", "Half adder", [
        ("Draw a truth table for a half adder and state which gates produce the sum and carry outputs.", 3,
         ["Truth table: 00→S0 C0, 01→S1 C0, 10→S1 C0, 11→S0 C1", "Sum: XOR gate", "Carry: AND gate"], 2)]),
    S("X-BA-1", "boolean-algebra", "Simplifying expressions", [
        ("Simplify A·B + A·NOT B, naming each law used.", 2, ["A·(B + NOT B) – distributive law", "= A·1 = A – complement and identity laws"], 2),
        ("Use De Morgan’s law to write NOT(A + B) without an OR.", 1, ["NOT A · NOT B"], 2)]),
    S("X-HC-1", "hardware-components", "Buses", [
        ("A processor has a 32-bit address bus. State how many memory locations can be addressed.", 1, ["2³² (4 294 967 296)"], 1),
        ("Explain one advantage of the Harvard architecture.", 2, ["Instructions and data are fetched simultaneously on separate buses", "Faster processing / suits embedded systems"], 2)]),
    S("X-PR-1", "processor", "Fetch–execute cycle", [
        ("Describe the fetch stage of the fetch–execute cycle using register names.", 4,
         ["The contents of the PC are copied to the MAR", "The address is sent along the address bus and the instruction is copied into the MBR", "The PC is incremented",
          "The instruction is copied from the MBR to the CIR"], 2)]),
    S("X-AS-1", "assembly", "Assembly language", [
        ("Explain what LDR R1, #5 and LDR R1, 5 do in AQA assembly language.", 2, ["#5: immediate addressing – loads the value 5 into R1", "5: direct addressing – loads the contents of memory address 5 into R1"], 2),
        ("State the effect of LSL R2, R2, #1 on an unsigned value.", 1, ["Doubles it (shifts all bits left one place)"], 2)]),
    S("X-IO-1", "io-storage", "Choosing storage", [
        ("Explain two reasons why SSDs are used in laptops rather than hard disk drives.", 4,
         ["No moving parts", "So more robust if dropped", "Faster access times", "So the laptop boots and loads programs quickly", "Accept: lower power use (1) for longer battery life (1)"], 2)]),
    S("X-CN-1", "consequences", "Facial recognition", [
        ("Police forces are considering facial recognition cameras in city centres. Give three issues this raises, explaining each.", 6,
         ["Privacy: people are tracked without consent", "This could amount to mass surveillance of innocent people",
          "Accuracy and bias: recognition may be less accurate for some groups", "Leading to wrongful stops or arrests",
          "Legal: biometric data is personal data under data protection law", "It must be stored securely and only for a lawful purpose"], 3)]),
    S("X-CM-1", "communication", "Transmission", [
        ("A signal has a baud rate of 2 000 and each signal change encodes 4 bits. Calculate the bit rate.", 1, ["8 000 bits per second"], 1),
        ("Explain why serial transmission is used for long-distance communication rather than parallel.", 2, ["Parallel wires suffer skew – bits arrive at different times", "Serial needs fewer wires, so cheaper with less crosstalk"], 2)]),
    S("X-NW-1", "networks", "Wireless networks", [
        ("Explain how CSMA/CA with RTS/CTS reduces collisions on a wireless network.", 3,
         ["A device listens to check the channel is idle", "It sends a request to send (RTS) to the access point", "It transmits only after receiving a clear to send (CTS); other devices wait"], 3)]),
    S("X-IN-1", "internet", "Packet switching", [
        ("Describe how a file is sent across the internet using packet switching.", 4,
         ["The file is split into packets", "Each packet has a header with source and destination IP addresses and a sequence number",
          "Routers send packets by the best available route, so they may take different routes", "Packets are reassembled in order at the destination"], 2)]),
    S("X-TC-1", "tcpip", "TCP/IP stack", [
        ("Name the four layers of the TCP/IP stack in order from the top.", 1, ["Application, transport, network (internet), link"], 1),
        ("Explain the role of the transport layer.", 2, ["Splits data into segments and adds port numbers / sequence numbers", "Ensures reliable delivery – acknowledgements and retransmission (TCP)"], 2)]),
    S("X-DM-1", "data-modelling", "Normalisation", [
        ("A table Booking(BookingID, CustomerName, CustomerPhone, RoomNo, RoomType, Date) is not in 3NF. Explain why and suggest a normalised design.", 4,
         ["CustomerPhone depends on the customer, not the booking (transitive dependency)", "RoomType depends on RoomNo, not the booking",
          "Customer(CustomerID, Name, Phone) and Room(RoomNo, RoomType)", "Booking(BookingID, CustomerID, RoomNo, Date) with foreign keys"], 3)]),
    S("X-SQ-1", "sql", "Writing SQL", [
        ("Tables: Student(StudentID, Name, Form) and Result(StudentID, Subject, Mark). Write SQL to list the names and marks of students in form 12B for Computing, highest mark first.", 4,
         ["SELECT Student.Name, Result.Mark", "FROM Student INNER JOIN Result ON Student.StudentID = Result.StudentID (or WHERE join)",
          "WHERE Student.Form = '12B' AND Result.Subject = 'Computing'", "ORDER BY Result.Mark DESC"], 3)]),
    S("X-CS-1", "client-server-db", "Concurrent access", [
        ("Two users edit the same stock record at the same time. Explain how a lost update could occur.", 2,
         ["Both users read the same original value", "The second user’s save overwrites the first user’s change"], 2),
        ("Explain how record locking prevents this and state one problem it can cause.", 3,
         ["The first user to access the record locks it", "Others cannot edit it until the lock is released", "Problem: deadlock if two users each hold a lock the other needs"], 3)]),
    S("X-CS-2", "client-server-db", "Timestamp ordering", [
        ("Explain how timestamp ordering is used to manage concurrent transactions.", 2,
         ["Each transaction is given a timestamp and each record stores read/write timestamps", "A transaction is rolled back if it would conflict with a later transaction’s access"], 3)]),
    S("X-BD-1", "big-data", "Big data", [
        ("Explain the three Vs of big data.", 3, ["Volume: too much data for a single server", "Velocity: data arrives very quickly / in real time", "Variety: data in many forms, often unstructured"], 1),
        ("Explain why functional programming is suited to processing big data.", 2, ["No side effects / immutable data", "So processing can be distributed across many machines in parallel safely"], 3)]),
    S("X-BD-2", "big-data", "Fact-based model", [
        ("Explain one advantage of storing big data using a fact-based model.", 2, ["Facts are immutable and timestamped", "So history is never lost and errors can be corrected by adding new facts"], 3)]),
    S("X-FN-1", "functional", "Function composition", [
        ("f(x) = x² and g(x) = x + 3. State the value of (f ∘ g)(2) and (g ∘ f)(2).", 2, ["(f ∘ g)(2) = f(5) = 25", "(g ∘ f)(2) = g(4) = 7"], 2),
        ("Explain what is meant by partial application.", 2, ["Fixing one or more arguments of a function", "To produce a new function with fewer arguments"], 2)]),
    S("X-FN-2", "functional", "Higher-order functions", [
        ("Explain what a higher-order function is and give an example.", 2, ["A function that takes a function as an argument or returns a function", "e.g. map, filter or fold"], 2)]),
    S("X-LF-1", "lists-functional", "Map, filter, fold", [
        ("L = [3, 6, 2, 8]. State the result of map (*2) L, filter (>4) L and fold (+) 0 L.", 3, ["[6, 12, 4, 16]", "[6, 8]", "19"], 2),
        ("State the head and tail of L.", 2, ["Head: 3", "Tail: [6, 2, 8]"], 1)]),
]
