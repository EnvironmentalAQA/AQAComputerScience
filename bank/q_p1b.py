"""Paper 1 Section A practice questions: 4.3 algorithms, 4.4 theory of computation, 4.13 problem solving."""
from gen.model import Q, P, T

QUESTIONS = [
    # ================================================================== 4.13 software development
    Q("SD-01", "software-dev", title="Test data for a range check", parts=[
        P(r"A program accepts a percentage mark as a whole number from 0 to 100. Complete the table with one item of test data of each type and the "
          r"expected result.", 3, ["Normal: e.g. 57 – accepted", "Boundary: 0 or 100 (accepted) / −1 or 101 (rejected)", "Erroneous: e.g. 'abc' or 45.5 – rejected with an error message"], d=1,
          figs=[T(["Type of test", "Test data", "Expected result"], [["Normal", "", ""], ["Boundary", "", ""], ["Erroneous", "", ""]], blank=True)]),
        P(r"Explain why boundary data should be tested on both sides of each boundary.", 2,
          ["Off-by-one errors (e.g. < instead of <=) are common", "Testing the last valid and first invalid value shows the condition is exactly right"], d=2),
    ]),
    Q("SD-02", "software-dev", title="Stages of development", parts=[
        P(r"Describe what happens in the analysis stage of developing a solution to a problem.", 3,
          ["The problem is investigated / the client and users are consulted (interviews, observation)", "Requirements are agreed and written as measurable objectives",
           "Data and processes are modelled (e.g. ER diagram, data flow); constraints identified"], d=2),
        P(r"Explain the purpose of prototyping and give one advantage of developing a solution iteratively.", 3,
          ["A prototype is a partial / early version shown to the user", "To get feedback and refine the requirements or design", "Advantage: problems / misunderstandings found early; the user is involved throughout"], d=2),
        P(r"Explain what is evaluated in the evaluation stage.", 2, ["How well the solution meets each of the requirements / objectives", "With feedback from users and possible improvements"], d=1),
    ]),
    Q("SD-03", "software-dev", title="Designing a solution", parts=[
        P(r"A school wants a program to record which students borrow laptops. Describe three things that should be decided in the design stage.", 3,
          ["The algorithms (e.g. in pseudo-code / flowcharts) for each process", "The data structures and file / database design", "The user interface (screens, inputs, outputs)",
           "The modular structure (hierarchy chart) / test plan"], d=1),
    ]),
    # ================================================================== 4.3.1 graph traversal
    Q("GT-01", "graph-traversal", title="Breadth-first and depth-first", intro=r"""A graph has vertices A–G and these edges: A–B, A–C, B–D, B–E, C–F, E–G, F–G. Neighbours are always visited in alphabetical order.""",
      parts=[P(r"State the order in which vertices are visited in a breadth-first traversal starting at A.", 2, ["A, B, C", "D, E, F, G"], d=2),
             P(r"State the order in which vertices are visited in a depth-first traversal starting at A.", 2, ["A, B, D, E", "G, F, C"], d=3),
             P(r"State the data structure used by each traversal and give one application of each.", 4,
               ["Breadth-first uses a queue", "Depth-first uses a stack (or recursion)", "BFS: shortest path in an unweighted graph / finding nearby nodes in a social network",
                "DFS: navigating / solving a maze / detecting cycles"], d=2)]),
    Q("GT-02", "graph-traversal", title="Writing a depth-first traversal", parts=[
        P(r"A graph is stored as a dictionary of adjacency lists, e.g. `Graph = {'A': ['B', 'C'], 'B': ['A', 'D'], ...}`. Write a recursive Python subroutine "
          r"`DFS(Graph, Vertex, Visited)` that outputs every vertex reachable from `Vertex` in depth-first order.", 5,
          ["Vertex added to Visited and output", "Loop through the neighbours of Vertex (Graph[Vertex])", "Each neighbour checked against Visited",
           "Recursive call for each unvisited neighbour", "Visited passed on / shared so no vertex is output twice"], d=4),
    ]),
    Q("GT-03", "graph-traversal", title="Shortest path in an unweighted graph", parts=[
        P(r"Explain why breadth-first search finds the shortest path (fewest edges) between two vertices in an unweighted graph.", 2,
          ["It visits all vertices one edge away, then two edges away, and so on", "So the first time the target is reached it is by a path with the fewest edges"], d=3),
        P(r"Describe how breadth-first search can be adapted to output that path, not just its length.", 3,
          ["Record the predecessor (the vertex it was reached from) for each vertex when it is first visited", "When the target is found, follow the predecessors back to the start",
           "Output the vertices in reverse order (e.g. using a stack)"], d=4),
    ]),
    # ================================================================== 4.3.2 tree traversal
    Q("TT-01", "tree-traversal", title="Three traversals", intro=r"""A binary tree has root * with left child + and right child −. The left child of + is 4 and its right child is 6; the left child of − is 9 and its right child is 2.""",
      parts=[P(r"State the output of a pre-order, an in-order and a post-order traversal of the tree.", 3, ["Pre-order: * + 4 6 − 9 2", "In-order: 4 + 6 * 9 − 2", "Post-order: 4 6 + 9 2 − *"], d=2),
             P(r"State which traversal gives the Reverse Polish form of the expression, and evaluate it.", 2, ["Post-order", "(4 + 6) × (9 − 2) = 70"], d=2),
             P(r"Give one use of in-order traversal of a binary search tree.", 1, ["Outputs the values in ascending (sorted) order"], d=1)]),
    Q("TT-02", "tree-traversal", title="Writing a traversal", parts=[
        P(r"A binary tree is stored in lists `Data`, `Left` and `Right` (−1 means no child; the root is at index 0). Write a recursive Python subroutine "
          r"`InOrder(Node)` that outputs the tree in order.", 4,
          ["Base case: do nothing if Node is −1", "Recursive call on Left[Node] first", "Output Data[Node]", "Recursive call on Right[Node] last"], d=3),
        P(r"Explain how the subroutine would change for a post-order traversal, and give a use of post-order traversal.", 2,
          ["Output Data[Node] after both recursive calls", "Use: deleting / emptying a tree (children before parents) / producing Reverse Polish"], d=3),
    ]),
    # ================================================================== 4.3.3 RPN
    Q("RP-01", "rpn", title="Converting and evaluating", parts=[
        P(r"Convert the infix expression `(8 - 3) * (2 + 4) / 5` into Reverse Polish notation.", 2, ["8 3 − 2 4 + *", "5 / at the end (8 3 − 2 4 + * 5 /)"], d=2),
        P(r"Show how a stack is used to evaluate `6 2 3 + * 4 -`, giving the stack contents after each item is processed.", 4,
          ["6 pushed; 2 pushed; 3 pushed (stack 6, 2, 3)", "+ pops 3 and 2, pushes 5 (stack 6, 5)", "* pops 5 and 6, pushes 30; 4 pushed (30, 4)", "− pops 4 and 30 and pushes 26: result 26"], d=2),
        P(r"Give two advantages of Reverse Polish notation.", 2, ["No brackets are needed / no ambiguity about the order of operations", "Simple to evaluate using a stack (in one left-to-right pass)",
                                                                  "Used by interpreters of bytecode / stack-based machines"], d=2),
    ]),
    Q("RP-02", "rpn", title="RPN to infix", parts=[
        P(r"Convert `a b c * + d e - /` to infix, with brackets where needed.", 2, ["(a + b * c) / (d − e)", "Brackets correct"], d=3),
        P(r"Write a Python function that evaluates an RPN expression given as a list of tokens, for example `['3', '4', '+', '2', '*']`, using the operators "
          r"+, −, * and /.", 5, ["Empty stack (list) created; loop through each token", "Numbers converted and pushed", "On an operator, two values popped",
                                 "Operands applied in the correct order (second popped is the left operand)", "Result pushed; final value popped and returned"], d=4),
    ]),
    # ================================================================== 4.3.4 searching
    Q("SC-01", "searching", title="Binary search", intro=r"""```python
def BinarySearch(Items, Target):
    Low = 0
    High = len(Items) - 1
    while Low <= High:
        Mid = (Low + High) // 2
        if Items[Mid] == Target:
            return Mid
        elif Items[Mid] < Target:
            Low = Mid + 1
        else:
            High = Mid - 1
    return -1
```""", parts=[
        P(r"Complete a trace of `BinarySearch([3, 8, 11, 15, 19, 24, 31, 40], 31)` showing Low, High and Mid.", 3,
          ["Low 0, High 7, Mid 3 (15 < 31)", "Low 4, High 7, Mid 5 (24 < 31)", "Low 6, Mid 6: found, returns 6"], d=2),
        P(r"State the precondition for using a binary search and its time complexity, and compare it with a linear search.", 3,
          ["The list must be sorted", "O(log n)", "Linear search is O(n) but works on unsorted data / is better for very small lists"], d=2),
    ]),
    Q("SC-02", "searching", title="Linear and binary tree search", parts=[
        P(r"Write a Python function `LinearSearch(Items, Target)` that returns the index of the first occurrence of `Target`, or −1.", 3,
          ["Loop through each index of the list", "Compare each item with Target and return the index when equal", "Return −1 after the loop"], d=1),
        P(r"Describe how a value is searched for in a binary search tree and state the time complexity for a balanced tree.", 3,
          ["Start at the root and compare the target with the node", "Go left if smaller, right if larger, until found or a null pointer is reached", "O(log n)"], d=2),
    ]),
    Q("SC-03", "searching", title="Recursive binary search", parts=[
        P(r"Write a recursive Python version of binary search, `BSearch(Items, Target, Low, High)`, that returns the index of `Target` or −1.", 5,
          ["Base case: Low > High returns −1", "Mid calculated", "Returns Mid when found", "Recursive call on the upper half (Mid + 1, High) when the target is larger",
           "Recursive call on the lower half (Low, Mid − 1) otherwise, with the result returned"], d=4),
    ]),
    # ================================================================== 4.3.5 sorting
    Q("SO-01", "sorting", title="Bubble sort", parts=[
        P(r"Show the list `[5, 1, 4, 2, 8]` after each pass of a bubble sort into ascending order.", 3, ["After pass 1: 1 4 2 5 8", "After pass 2: 1 2 4 5 8", "Pass 3 makes no swaps (sorted)"], d=1),
        P(r"Write a Python subroutine for a bubble sort that stops early when a pass makes no swaps.", 5,
          ["Outer loop repeats while a swap was made", "Swapped flag reset at the start of each pass", "Inner loop compares adjacent items",
           "Items swapped when out of order and flag set", "Inner loop range reduced each pass / correct bounds (no index error)"], d=3),
        P(r"State the time complexity of bubble sort in the worst case and the best case (with the early stop).", 2, ["Worst O(n²)", "Best O(n) (already sorted)"], d=3),
    ]),
    Q("SO-02", "sorting", title="Merge sort", parts=[
        P(r"Show how merge sort sorts `[38, 27, 43, 3, 9, 82, 10]`.", 4, ["List repeatedly split into halves until single items", "Pairs merged: [27, 38], [3, 43], [9, 82], [10]",
                                                                        "Merged to [3, 27, 38, 43] and [9, 10, 82]", "Final merge [3, 9, 10, 27, 38, 43, 82]"], d=2),
        P(r"Explain why merge sort is O(n log n).", 2, ["The list is halved log n times", "Each level of merging processes all n items"], d=4),
        P(r"Give one disadvantage of merge sort compared with bubble sort.", 1, ["Needs extra memory for the sublists / is more complex to code / slower on very small or nearly sorted lists"], d=2),
    ]),
    Q("SO-03", "sorting", title="The merge step", parts=[
        P(r"Write a Python function `Merge(A, B)` that merges two sorted lists into one sorted list.", 5,
          ["Result list and index pointers for A and B", "Loop while both lists have items left", "Smaller of the two front items appended and its pointer advanced",
           "Remaining items of whichever list is left over appended", "Result returned"], d=3),
    ]),
    # ================================================================== 4.3.6 Dijkstra
    Q("DJ-01", "dijkstra", title="Tracing Dijkstra's algorithm", intro=r"""A weighted graph has edges S–A 4, S–B 1, B–A 2, A–C 1, B–C 5, C–T 3, B–T 8.""",
      parts=[P(r"Use Dijkstra's algorithm to find the shortest distance from S to every vertex, showing the order in which vertices are finalised.", 4,
               ["S 0 then B 1 finalised", "A updated from 4 to 3 via B; A finalised at 3", "C 4 (via A) finalised", "T 7 (via C) finalised: S-B-A-C-T"], d=3),
             P(r"Give one application of Dijkstra's algorithm and one of its limitations.", 2, ["Satellite navigation / routing packets in networks (OSPF)", "Does not work with negative edge weights"], d=2)]),
    Q("DJ-02", "dijkstra", title="How Dijkstra's algorithm works", parts=[
        P(r"Describe the steps of Dijkstra's algorithm.", 5,
          ["Set the distance of the start to 0 and every other vertex to infinity", "Pick the unvisited vertex with the smallest distance (priority queue)",
           "For each neighbour, calculate the distance via this vertex", "If it is smaller than the current distance, update it (and record the previous vertex)",
           "Mark the vertex visited / finalised and repeat until all are visited or the target is reached"], d=3),
    ]),
    # ================================================================== 4.4.1 abstraction
    Q("AB-01", "abstraction", title="Kinds of abstraction", parts=[
        P(r"Explain what is meant by representational abstraction, using the London Underground map as an example.", 2,
          ["Removing unnecessary detail so only what matters for the problem remains", "The map keeps stations, lines and connections but not true distances or geography"], d=1),
        P(r"Explain the difference between procedural abstraction and functional abstraction.", 2,
          ["Procedural abstraction: a procedure represents a computational method, with the actual values abstracted as parameters", "Functional abstraction: also hides the method; only the result for given inputs matters"], d=4),
        P(r"Explain what is meant by information hiding and give an example from object-oriented programming.", 2,
          ["Hiding the details of an object that do not contribute to its essential characteristics / the implementation", "e.g. private attributes accessed only through public methods (encapsulation)"], d=2),
    ]),
    Q("AB-02", "abstraction", title="Decomposition and automation", parts=[
        P(r"Explain what is meant by decomposition and by composition.", 2, ["Decomposition: breaking a problem into sub-problems that can be solved separately",
                                                                            "Composition: combining procedures / data into compound ones to form the solution"], d=1),
        P(r"Explain what is meant by automation in computer science.", 2, ["Putting models (abstractions of real-world objects) into action to solve problems",
                                                                          "By creating algorithms, implementing them in code and executing them on data structures"], d=3),
        P(r"Explain what problem abstraction (reduction) is.", 2, ["Removing details until the problem is represented in a way that can be solved", "Often because it reduces to a problem that has already been solved"], d=3),
    ]),
    Q("AB-03", "abstraction", title="A logic puzzle", parts=[
        P(r"Four friends – Ann, Ben, Cara and Dev – each own one pet: cat, dog, fish or rabbit. Ben's pet does not have fur. Cara owns the dog or the cat. "
          r"Ann is allergic to cats and dogs. Dev owns the cat. Work out who owns each pet, showing your reasoning.", 3,
          ["Dev owns the cat so Cara owns the dog", "Ben's pet has no fur so Ben owns the fish", "Ann owns the rabbit"], d=2),
    ]),
    # ================================================================== 4.4.2a FSM
    Q("FS-01", "fsm", title="A finite state machine", intro=r"""An FSM has states S0 (start), S1 and S2; S2 is the only accepting state. Transitions: S0 –0→ S0, S0 –1→ S1, S1 –0→ S0, S1 –1→ S2, S2 –0→ S2, S2 –1→ S2.""",
      parts=[P(r"State whether the FSM accepts each of `0110`, `1010` and `0011`.", 3, ["0110 accepted", "1010 rejected", "0011 accepted"], d=2),
             P(r"Describe the language the FSM accepts.", 1, ["All binary strings containing 11 (two consecutive 1s)"], d=3),
             P(r"Draw the state transition table for the FSM.", 2, ["Rows for S0, S1, S2 and columns for input 0 and 1", "All six next states correct"], d=1,
               figs=[T(["Current state", "Input 0", "Input 1"], [["S0", "", ""], ["S1", "", ""], ["S2", "", ""]], blank=True)])]),
    Q("FS-02", "fsm", title="Mealy machines", parts=[
        P(r"Explain how a Mealy machine differs from an FSM without output.", 2, ["Each transition produces an output", "The output depends on the current state and the input; there are no accepting states"], d=2),
        P(r"Design a Mealy machine that reads a binary string and outputs 1 whenever the current bit is different from the previous bit and 0 otherwise "
          r"(output 0 for the first bit). Give its transitions.", 4,
          ["States represent the previous bit (e.g. Start, Last0, Last1)", "From Start: 0/0 → Last0, 1/0 → Last1", "From Last0: 0/0 → Last0, 1/1 → Last1", "From Last1: 1/0 → Last1, 0/1 → Last0"], d=4),
    ]),
    Q("FS-03", "fsm", title="FSM for a vending machine", parts=[
        P(r"A machine sells a drink for 30p and accepts 10p and 20p coins; it does not give change, and any excess is kept. Draw an FSM with states for the "
          r"amount inserted (0, 10, 20, paid) and the transitions for each coin.", 4,
          ["States 0, 10, 20 and Paid (accepting)", "0 –10→ 10, 0 –20→ 20", "10 –10→ 20, 10 –20→ Paid", "20 –10→ Paid, 20 –20→ Paid"], d=2, draw=6),
    ]),
    # ================================================================== 4.4.2b sets and regex
    Q("RX-01", "regex", title="Regular expressions", parts=[
        P(r"Describe the set of strings matched by the regular expression `a(b|c)*d`.", 2, ["Strings that start with a and end with d", "with any number (including zero) of b and c characters between"], d=2),
        P(r"State which of these strings match `10+1?`: `10`, `1001`, `1`, `1000`.", 2, ["10, 1001 and 1000 match", "1 does not"], d=2),
        P(r"Write a regular expression for binary strings that start and end with 1.", 2, ["1(0|1)*1", "…or the single string 1: 1|1(0|1)*1"], d=3),
        P(r"Explain the relationship between regular expressions and finite state machines.", 1, ["Every regular expression has an equivalent FSM (they define the same languages: regular languages)"], d=3),
    ]),
    Q("RX-02", "regex", title="Set notation", parts=[
        P(r"$A = \{1, 2, 3, 4\}$ and $B = \{3, 4, 5\}$. State $A \cup B$, $A \cap B$ and $A \setminus B$, and the cardinality of $A \times B$.", 4,
          [r"$A \cup B = \{1, 2, 3, 4, 5\}$", r"$A \cap B = \{3, 4\}$", r"$A \setminus B = \{1, 2\}$", r"$|A \times B| = 12$"], d=2),
        P(r"Describe the set $\{x \mid x \in \mathbb{N} \wedge x < 10 \wedge x\ \mathrm{MOD}\ 2 = 0\}$ and explain the difference between a finite and a countably infinite set.", 3,
          [r"$\{0, 2, 4, 6, 8\}$ (even natural numbers below 10)", "Finite: a fixed number of elements (natural number cardinality)",
           "Countably infinite: infinite but can be counted off against the natural numbers"], d=3),
    ]),
    Q("RX-03", "regex", title="Regular languages", parts=[
        P(r"Explain what is meant by a regular language and give an example of a language that is not regular.", 3,
          ["A language that can be described by a regular expression / accepted by an FSM", "Example: strings of n 0s followed by n 1s / balanced brackets",
           "Because an FSM has finite memory and cannot count an unbounded number"], d=4),
    ]),
    # ================================================================== 4.4.3 BNF
    Q("BN-01", "bnf", title="Backus-Naur Form", intro=r"""```text
<digit>   ::= 0|1|2|3|4|5|6|7|8|9
<integer> ::= <digit> | <digit><integer>
<real>    ::= <integer>.<integer> | -<integer>.<integer>
```""", parts=[
        P(r"State whether each is a valid `<real>`: `12.5`, `-0.75`, `.5`, `3.`", 2, ["12.5 and -0.75 valid", ".5 and 3. invalid"], d=2),
        P(r"Explain why the rule for `<integer>` is recursive and why recursion is needed.", 2, ["It defines integer in terms of itself", "So integers of any length can be described"], d=2),
        P(r"Explain why BNF is needed to define the syntax of a programming language, rather than regular expressions.", 2,
          ["Regular expressions cannot describe some structures, e.g. nested / balanced brackets", "BNF can describe context-free languages, which include these"], d=4),
    ]),
    Q("BN-02", "bnf", title="Writing BNF and syntax diagrams", parts=[
        P(r"A product code is two upper-case letters followed by one or more digits, for example `AB7` or `QZ2048`. Write BNF rules that define a product code.", 3,
          ["<letter> ::= A|B|...|Z and <digit> ::= 0|...|9", "<digits> ::= <digit> | <digit><digits> (recursion)", "<code> ::= <letter><letter><digits>"], d=3),
        P(r"Draw a syntax diagram for `<digits>`.", 2, ["A path through a digit box", "A loop back so the digit box can be repeated"], d=2, draw=4),
    ]),
    # ================================================================== 4.4.4a complexity
    Q("BO-01", "complexity", title="Big-O of code", intro=r"""```python
def A(N):
    Total = 0
    for I in range(N):
        for J in range(N):
            Total += I * J
    return Total

def B(N):
    Count = 0
    while N > 1:
        N = N // 2
        Count += 1
    return Count
```""", parts=[
        P(r"State the time complexity of `A` and of `B`, with reasons.", 4, ["A is O(n²)", "Because the inner loop runs n times for each of the n outer iterations",
                                                                            "B is O(log n)", "Because N is halved on every iteration"], d=3),
        P(r"Order these complexities from most to least efficient: O(n²), O(1), O(2ⁿ), O(n log n), O(log n), O(n).", 2, ["O(1), O(log n), O(n)", "O(n log n), O(n²), O(2ⁿ)"], d=2),
    ]),
    Q("BO-02", "complexity", title="Exponential growth and permutations", parts=[
        P(r"A brute-force algorithm checks every order in which a delivery driver could visit $n$ towns. State how many orders there are and why this "
          r"makes the algorithm impractical for large $n$.", 3, [r"$n!$ (permutations)", "The number grows faster than exponentially", "e.g. 20 towns gives about 2.4 × 10¹⁸ orders: too many to check in reasonable time"], d=3),
        P(r"Explain the difference between time complexity and space complexity.", 2, ["Time: how the running time grows with input size", "Space: how the memory needed grows with input size"], d=1),
    ]),
    Q("BO-03", "complexity", title="Comparing algorithms", parts=[
        P(r"An O(n²) algorithm takes 2 seconds to process 1000 items. Estimate how long it takes for 4000 items, and how long an O(n log n) algorithm "
          r"taking the same 2 seconds for 1000 items would take for 4000.", 3, ["O(n²): 16 times longer: 32 s", "O(n log n): 4 × (log 4000 / log 1000)", "≈ 4 × 1.2 × 2 ≈ 9.6 s"], d=4),
    ]),
    # ================================================================== 4.4.4b limits
    Q("LM-01", "limits", title="The Halting problem", parts=[
        P(r"Describe the Halting problem.", 2, ["Is it possible to write a program that can tell, for any program and its input,", "whether that program will halt (stop) or run forever? (It is not possible.)"], d=2),
        P(r"Explain the importance of the Halting problem.", 1, ["It shows that some problems cannot be solved by computer (there are non-computable problems)"], d=3),
    ]),
    Q("LM-02", "limits", title="Tractable, intractable and heuristics", parts=[
        P(r"Explain the difference between a tractable and an intractable problem.", 2, ["Tractable: solvable in polynomial time (or better)", "Intractable: has a solution, but no polynomial-time algorithm is known, so it is impractical for large inputs"], d=2),
        P(r"Explain what a heuristic approach is and why it is used for intractable problems.", 2,
          ["A rule of thumb / approximation that finds a good-enough solution", "In a reasonable time, though not guaranteed optimal"], d=2),
        P(r"Name one intractable problem.", 1, ["Travelling salesperson problem (finding the optimal route) / knapsack / timetabling"], d=1),
    ]),
    Q("LM-03", "limits", title="Limits of computation", parts=[
        P(r"Explain how the limits of computation are set by both algorithmic complexity and hardware, giving an example of each.", 4,
          ["Algorithms: some problems need too many steps (e.g. O(2ⁿ) brute force) whatever the hardware", "Some problems are non-computable (Halting problem)",
           "Hardware: memory and processor speed limit the size of problem that can be solved in practice", "e.g. weather forecasting resolution limited by computing power"], d=3),
    ]),
    # ================================================================== 4.4.5 Turing machines
    Q("TM-01", "turing", title="Tracing a Turing machine", intro=r"""A Turing machine has states S0 (start), S1 and SH (halt). Its transition function is:
<br>δ(S0, 0) = (S0, 1, →) · δ(S0, 1) = (S0, 0, →) · δ(S0, □) = (S1, □, ←) · δ(S1, 0) = (S1, 0, ←) · δ(S1, 1) = (S1, 1, ←) · δ(S1, □) = (SH, □, →)
<br>The tape holds □1011□ and the head starts on the first 1 in state S0.""", parts=[
        P(r"State the contents of the tape when the machine halts, and where the head is.", 2, ["□0100□", "The head is on the first symbol (the leftmost 0)"], d=3),
        P(r"Describe what the machine does.", 1, ["Inverts every bit (ones' complement) then returns to the start of the data"], d=3),
    ]),
    Q("TM-02", "turing", title="Turing machine theory", parts=[
        P(r"List the components of a Turing machine.", 4, ["A finite set of states including a start state and halting states", "A finite alphabet of symbols",
                                                         "An infinite tape divided into cells", "A read/write head that moves one cell left or right", "A transition function / rules"], d=1),
        P(r"Explain what is meant by a universal Turing machine and why it is important.", 3,
          ["A Turing machine that can simulate any other Turing machine", "It reads a description of the machine and its input from the tape",
           "It is the theoretical basis of the stored program computer / shows that one machine can carry out any computable task"], d=3),
        P(r"Explain why Turing machines are useful in computer science.", 2, ["They give a formal model of what is computable", "Anything a computer can compute, a Turing machine can (if a problem is not computable by a TM it is not computable at all)"], d=3),
    ]),
]
