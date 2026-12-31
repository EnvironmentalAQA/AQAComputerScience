"""Paper 1 Section A practice questions: 4.1 programming and 4.2 data structures (code in Python)."""
from gen.model import Q, P, T

QUESTIONS = [
    # ================================================================== 4.1.1a programming basics
    Q("PB-01", "programming-basics", title="Tracing a loop", intro=r"""The subroutine `Mystery` is shown.
```python
def Mystery(N):
    Total = 0
    Count = 1
    while Count <= N:
        if Count % 3 == 0:
            Total = Total + Count
        Count = Count + 1
    return Total
```""", parts=[
        P(r"Complete a trace table for the call `Mystery(7)`, showing the values of `Count` and `Total` and the value returned.", 4,
          ["Count takes the values 1, 2, 3, 4, 5, 6, 7, 8 in order", "Total stays 0 until Count = 3, then becomes 3", "Total becomes 9 when Count = 6",
           "Returned value 9"], d=2, figs=[T(["Count", "Total"], [["", ""], ["", ""], ["", ""], ["", ""], ["", ""], ["", ""], ["", ""], ["", ""]], blank=True)]),
        P(r"Describe the purpose of `Mystery`.", 1, ["Returns the sum of the multiples of 3 from 1 to N (inclusive)"], d=2),
        P(r"State the type of iteration used and explain why a definite (count-controlled) loop could have been used instead.", 2,
          ["Indefinite / condition-controlled iteration (while loop)", "The number of repetitions (N) is known before the loop starts, so a for loop over 1..N would work"], d=3),
    ]),
    Q("PB-02", "programming-basics", title="Integer division and modulus", parts=[
        P(r"State the values of `17 // 5` and `17 % 5` in Python.", 2, ["3", "2"], d=1),
        P(r"A program stores a length of time in seconds in the variable `Seconds`. Write Python statements that output it as minutes and remaining "
          r"seconds, for example `135` is output as `2 min 15 s`.", 3,
          ["Integer division by 60 to get minutes (Seconds // 60)", "Modulus 60 to get the remaining seconds (Seconds % 60)",
           "Output in the required format, converting numbers to strings / using print with separators"], d=2),
        P(r"Explain the difference between rounding and truncating a real number, using 7.68 to one decimal place as an example.", 2,
          ["Rounding gives the nearest value: 7.7", "Truncation removes the extra digits without rounding: 7.6"], d=2),
    ]),
    Q("PB-03", "programming-basics", title="Boolean conditions", parts=[
        P(r"A cinema allows a customer in if they are at least 15, or if they are at least 12 and accompanied by an adult. Write a single Python Boolean "
          r"expression using the variables `Age` (integer) and `WithAdult` (Boolean) that is `True` when the customer may enter.", 3,
          ["Age >= 15 tested", "(Age >= 12 and WithAdult) tested", "Combined with or (brackets correct / precedence correct)"], d=2),
        P(r"State the value of `not (A or B) == (not A and not B)` for every combination of Boolean `A` and `B`, and name the law it illustrates.", 2,
          ["Always True", "De Morgan's law"], d=3),
    ]),
    Q("PB-04", "programming-basics", title="Constants and meaningful identifiers", parts=[
        P(r"Explain two advantages of using a named constant such as `VAT_RATE = 0.2` instead of writing `0.2` throughout a program.", 2,
          ["The value only has to be changed in one place if it changes, reducing errors", "Makes the code easier to read / understand because the name explains the value",
           "Prevents the value being changed accidentally while the program runs"], d=1),
        P(r"Explain why meaningful identifiers make a program easier to maintain.", 2,
          ["Other programmers (or the author later) can work out what each variable / subroutine is for", "So errors are found more quickly / changes are made more safely"], d=1),
    ]),
    Q("PB-05", "programming-basics", title="Nested loops", intro=r"""```python
for Row in range(1, 4):
    Line = ""
    for Column in range(1, Row + 1):
        Line = Line + str(Row * Column) + " "
    print(Line)
```""", parts=[
        P(r"State exactly what is output when the code runs.", 3, ["Line 1: 1", "Line 2: 2 4", "Line 3: 3 6 9"], d=2),
        P(r"State how many times the statement inside the inner loop is executed in total, and explain how you worked it out.", 2,
          ["6", "Inner loop runs 1, 2 and 3 times for rows 1, 2 and 3: 1 + 2 + 3"], d=2),
    ]),
    Q("PB-06", "programming-basics", title="Data types", parts=[
        P(r"For each value, state the most appropriate data type: the number of students in a class; the average mark; whether a student has paid; "
          r"a student's postcode.", 4, ["Integer", "Real / float", "Boolean", "String"], d=1),
        P(r"Explain why a telephone number should be stored as a string rather than an integer.", 2,
          ["It may begin with 0, which would be lost as an integer / may contain spaces or +", "No arithmetic is ever done on it"], d=1),
    ]),
    # ================================================================== 4.1.1b strings, random, exceptions
    Q("SE-01", "strings-exceptions", title="Validating a username", parts=[
        P(r"A username must be 5 to 12 characters long and start with a letter. Write a Python function `ValidUsername(Name)` that returns `True` if "
          r"`Name` is valid and `False` otherwise.", 5,
          ["Function header with one parameter and returns a Boolean", "Length found with len()", "Length checked between 5 and 12 inclusive",
           "First character checked as a letter (isalpha() / comparison with 'A'-'Z' and 'a'-'z')", "Correct True / False returned in all cases"], d=3),
        P(r"Give one example each of normal, boundary and erroneous test data for `ValidUsername`, stating the expected result.", 3,
          ["Normal: e.g. 'alice99' → True", "Boundary: e.g. 'abcde' (5 characters) or a 12-character name → True; or 4 / 13 characters → False",
           "Erroneous: e.g. '9lives' / '' → False"], d=2),
    ]),
    Q("SE-02", "strings-exceptions", title="Caesar shift with character codes", parts=[
        P(r"Write a Python function `Shift(Letter, Key)` that returns the upper-case letter `Key` places later in the alphabet, wrapping from Z back to A. "
          r"For example `Shift('Y', 3)` returns `'B'`.", 4,
          ["ord() used to get the character code", "Subtract ord('A') to give 0-25", "Add Key and use % 26 to wrap", "chr() of result + ord('A') returned"], d=3),
        P(r"Explain why the program uses `% 26`.", 1, ["So that values past Z wrap round to the start of the alphabet / stay in the range 0 to 25"], d=2),
    ]),
    Q("SE-03", "strings-exceptions", title="Exception handling", intro=r"""```python
Total = 0
for Count in range(5):
    Number = int(input("Enter a number: "))
    Total = Total + Number
print(Total / 5)
```""", parts=[
        P(r"Describe what happens if the user enters `seven`.", 2, ["A ValueError / run-time error occurs when int() is applied to the string", "The program crashes / stops with an error message"], d=2),
        P(r"Rewrite the loop so that an invalid entry displays an error message and asks again, using exception handling.", 4,
          ["try block around the conversion", "except ValueError (or except) catches the error", "Error message output", "Loop repeats until a valid integer is entered, so 5 valid numbers are summed"], d=3),
        P(r"Explain what is meant by exception handling.", 2, ["An exception is an (unexpected) error / event during execution", "Handling it means code runs to deal with it so the program can continue instead of crashing"], d=2),
    ]),
    Q("SE-04", "strings-exceptions", title="Random numbers and files", parts=[
        P(r"Write Python code that simulates rolling two six-sided dice 1000 times and outputs how many times the total was 7.", 4,
          ["random module imported", "Loop that runs 1000 times", "Two random integers 1-6 generated (randint(1, 6)) and added", "Counter incremented when total is 7 and output after the loop"], d=2),
        P(r"Explain why computer-generated random numbers are described as pseudo-random.", 2,
          ["They are produced by an algorithm from a seed", "So the sequence is deterministic / can be repeated with the same seed"], d=3),
    ]),
    # ================================================================== 4.1.1c subroutines
    Q("SR-01", "subroutines", title="Advantages of subroutines", parts=[
        P(r"State three advantages of using subroutines. For each advantage, explain how it is achieved.", 3,
          ["Code reuse: a subroutine written once can be called many times", "Easier testing / debugging: each subroutine can be tested on its own",
           "Easier to understand / maintain: the program is decomposed into smaller named parts", "Team working: different programmers can write different subroutines",
           "Libraries: subroutines can be reused in other programs"], d=1),
    ]),
    Q("SR-02", "subroutines", title="Local and global variables", intro=r"""```python
Count = 0

def AddItem(Basket, Item):
    global Count
    Basket.append(Item)
    Count = Count + 1
    Message = Item + " added"
    return Message
```""", parts=[
        P(r"Identify one local variable and one parameter in `AddItem`.", 2, ["Local: Message", "Parameter: Basket or Item"], d=1),
        P(r"Explain why it is good practice to use local variables rather than global variables.", 3,
          ["A local variable only exists while the subroutine runs / is only accessible in that subroutine", "So it cannot be changed accidentally by other parts of the program (fewer side effects)",
           "Subroutines are self-contained, so easier to test, reuse and the same identifier can be used elsewhere", "Memory is freed when the subroutine ends"], d=2),
        P(r"Rewrite `AddItem` so that it does not use a global variable, and show how it would be called.", 3,
          ["Count passed in as a parameter", "New count returned (with the message)", "Call assigns the returned values, e.g. Message, Count = AddItem(Basket, Item, Count)"], d=3),
    ]),
    Q("SR-03", "subroutines", title="The stack frame", parts=[
        P(r"Describe what is stored in a stack frame when a subroutine is called and why each item is needed.", 3,
          ["Return address: so execution continues from the right place when the subroutine ends", "Parameters: the values passed to the subroutine",
           "Local variables: storage for the subroutine's own variables"], d=2),
        P(r"Explain what happens to the stack frame when the subroutine finishes.", 2, ["It is popped off the call stack", "Control passes to the return address / local variables are lost"], d=2),
    ]),
    Q("SR-04", "subroutines", title="Functions and procedures", parts=[
        P(r"Explain the difference between a function and a procedure.", 2, ["A function returns a value (to the calling routine)", "A procedure performs a task but does not return a value"], d=1),
        P(r"Write a Python function `Largest(Numbers)` that returns the largest value in a non-empty list, without using `max`.", 4,
          ["Function with a parameter and a return statement", "Largest initialised to the first element", "Loop over every element comparing with the current largest",
           "Largest updated when a bigger value is found and returned at the end"], d=2),
    ]),
    # ================================================================== 4.1.1d recursion
    Q("RC-01", "recursion", title="A recursive function", intro=r"""```python
def Calc(N):
    if N == 0:
        return 0
    else:
        return N % 10 + Calc(N // 10)
```""", parts=[
        P(r"State the value returned by `Calc(482)` and show the calls made.", 3, ["Calc(482) = 2 + Calc(48)", "Calc(48) = 8 + Calc(4); Calc(4) = 4 + Calc(0); Calc(0) = 0", "Returned value 14"], d=2),
        P(r"Identify the base case and explain why a recursive subroutine needs one.", 2, ["N == 0 (returns 0)", "Without a base case it would call itself forever / until stack overflow"], d=2),
        P(r"State the purpose of `Calc`.", 1, ["Returns the sum of the digits of N"], d=2),
        P(r"Write an iterative version of `Calc`.", 3, ["Loop while N > 0", "Add N % 10 to a running total", "N = N // 10 each time; total returned"], d=3),
    ]),
    Q("RC-02", "recursion", title="Recursion and the call stack", parts=[
        P(r"Explain how the call stack is used when a recursive subroutine runs.", 3,
          ["Each call pushes a new stack frame (return address, parameters, locals)", "Frames build up until the base case is reached",
           "Frames are popped in reverse order as each call returns its result to the one below"], d=3),
        P(r"Explain why a recursive solution may fail where an iterative one succeeds, and give one advantage of recursion.", 3,
          ["Too many recursive calls use up the stack memory: stack overflow", "Iteration uses constant stack space / no call overhead",
           "Advantage: some problems (trees, divide and conquer) are expressed more naturally / with less code"], d=3),
    ]),
    Q("RC-03", "recursion", title="Writing a recursive subroutine", parts=[
        P(r"Write a recursive Python function `Power(Base, Exponent)` that returns `Base` raised to the non-negative integer `Exponent`, "
          r"without using `**` or `pow`.", 4,
          ["Base case: Exponent == 0 returns 1", "General case multiplies Base by a recursive call", "Recursive call uses Exponent - 1", "Result returned"], d=3),
    ]),
    # ================================================================== 4.1.2a paradigms
    Q("PA-01", "paradigms", title="Structured programming", parts=[
        P(r"Explain what is meant by the structured approach to programming.", 2,
          ["Programs are designed top-down / decomposed into modules (subroutines)", "Using only sequence, selection and iteration (block structures) with clear interfaces between modules"], d=1),
        P(r"Describe the purpose of a hierarchy chart.", 2, ["Shows how a program is broken down into modules / subroutines", "Shows which modules call which (the relationships between them)"], d=1),
        P(r"Give two advantages of the structured approach.", 2,
          ["Easier to understand / maintain", "Modules can be tested independently", "Modules can be reused", "Work can be shared between programmers"], d=1),
    ]),
    Q("PA-02", "paradigms", title="Comparing paradigms", parts=[
        P(r"Name the programming paradigm described: (i) a program is a set of objects that send messages to each other; (ii) a program is made of "
          r"functions with no side effects; (iii) a program is a sequence of instructions that change the state of variables.", 3,
          ["Object-oriented", "Functional", "Procedural / imperative"], d=1),
    ]),
    # ================================================================== 4.1.2b OOP
    Q("OO-01", "oop", title="A class with inheritance", intro=r"""```python
class Account:
    def __init__(self, Owner, Balance):
        self._Owner = Owner
        self._Balance = Balance

    def Withdraw(self, Amount):
        if Amount <= self._Balance:
            self._Balance -= Amount
            return True
        return False

class SavingsAccount(Account):
    def __init__(self, Owner, Balance, Rate):
        super().__init__(Owner, Balance)
        self.__Rate = Rate

    def AddInterest(self):
        self._Balance += self._Balance * self.__Rate
```""", parts=[
        P(r"Identify the base class and the subclass.", 1, ["Base class Account and subclass SavingsAccount (both needed)"], d=1),
        P(r"Explain what is meant by inheritance, using the code.", 2, ["A subclass takes on the attributes and methods of its base class",
                                                                        "SavingsAccount has _Owner, _Balance and Withdraw without redefining them, and adds __Rate / AddInterest"], d=1),
        P(r"Explain why the attributes are not public, and the significance of the single underscore used in `_Balance`.", 3,
          ["Encapsulation: attributes can only be changed through the class's methods", "So invalid changes (e.g. a negative balance) are prevented",
           "Single underscore indicates protected: accessible to subclasses (SavingsAccount uses it) but not intended for outside code"], d=3),
        P(r"Write a method `Withdraw` for a new subclass `CurrentAccount` that overrides the base method to allow an overdraft of up to 100.", 3,
          ["Class CurrentAccount inherits from Account", "Method Withdraw with the same signature overrides the base version", "Allows withdrawal when Amount <= _Balance + 100; updates balance and returns True / False"], d=3),
    ]),
    Q("OO-02", "oop", title="Polymorphism and aggregation", parts=[
        P(r"Explain what is meant by polymorphism, with an example.", 2, ["Objects of different classes respond to the same method call in their own way",
                                                                         "e.g. Shape subclasses Circle and Square each have their own Area method; calling Area on any Shape gives the right result"], d=2),
        P(r"A <b>Library</b> object contains a list of <b>Book</b> objects. The books continue to exist if the library is deleted. State the type of "
          r"relationship and explain how it differs from composition.", 3,
          ["Aggregation (association aggregation)", "In aggregation the contained objects can exist independently of the container",
           "In composition the contained objects are destroyed with the containing object / cannot exist without it"], d=3),
        P(r"State the design principle 'favour composition over inheritance' and give one reason for it.", 2,
          ["Build classes by containing objects of other classes rather than extending them", "More flexible / looser coupling / avoids deep, fragile hierarchies"], d=4),
    ]),
    Q("OO-03", "oop", title="Class diagrams", parts=[
        P(r"Draw a class diagram for a class <b>Pet</b> with private attributes Name (string) and Age (integer), a public constructor and public methods "
          r"GetName and Birthday, and a subclass <b>Dog</b> with a private attribute Breed and a public method Bark.", 4,
          ["Three-compartment box for Pet: name, attributes, methods", "- for private attributes with types; + for public methods",
           "Dog box with Breed (private) and Bark (public)", "Inheritance arrow (unfilled triangle) from Dog to Pet"], d=2, draw=8),
        P(r"Explain what a constructor is.", 1, ["A method called when an object is instantiated, which initialises its attributes"], d=1),
    ]),
    Q("OO-04", "oop", title="Abstract, virtual and static methods", parts=[
        P(r"Explain the difference between an abstract method and a virtual method.", 2,
          ["An abstract method has no implementation in the base class and must be overridden in subclasses", "A virtual method has an implementation in the base class that may be overridden"], d=4),
        P(r"Explain what a static method is and give an example of when one would be used.", 2,
          ["A method that belongs to the class rather than an object / can be called without instantiating an object", "e.g. a utility method that converts units / counts objects created"], d=4),
    ]),
    # ================================================================== 4.2.1 arrays, records, files
    Q("AR-01", "arrays-records", title="A two-dimensional array", intro=r"""A 2D list `Seats` stores the seats in a small theatre: `Seats[Row][Column]` is `True` when the seat is sold.
There are 8 rows (0-7) and 12 seats in each row (0-11).""", parts=[
        P(r"Write a Python function `SoldInRow(Seats, Row)` that returns how many seats are sold in the given row.", 3,
          ["Counter initialised to 0", "Loop over the 12 columns of the row", "Counter incremented when Seats[Row][Column] is True and returned"], d=2),
        P(r"Write Python code that outputs the number of the row with the most unsold seats.", 4,
          ["Loop over all 8 rows", "Unsold count for each row calculated (12 - sold, or counting False)", "Best row / maximum updated when larger", "Row number output after the loop"], d=3),
    ]),
    Q("AR-02", "arrays-records", title="Static and dynamic structures", parts=[
        P(r"Explain the difference between a static and a dynamic data structure, and give one advantage of each.", 4,
          ["Static: fixed size set when created; dynamic: can grow and shrink at run time", "Static advantage: memory allocated in advance / fast direct access / no overflow of heap",
           "Dynamic advantage: memory only used as needed / no fixed maximum", "Dynamic uses the heap and pointers (may be slower / more memory per item)"], d=2),
        P(r"Explain the difference between a text file and a binary file.", 2,
          ["A text file stores data as characters (human-readable, e.g. ASCII/Unicode)", "A binary file stores data in the same binary form as in memory (not readable as text, often smaller)"], d=2),
    ]),
    Q("AR-03", "arrays-records", title="Records in a file", parts=[
        P(r"Each line of the text file <i>scores.txt</i> holds a record in the form `Name,Score`, for example `Ravi,42`. Write a Python subroutine that "
          r"reads the file and returns the name of the player with the highest score.", 5,
          ["File opened for reading", "Loop through every line", "Line split on the comma into name and score", "Score converted to integer and compared with best so far",
           "Best name returned (file closed / with used)"], d=3),
    ]),
    # ================================================================== 4.2.2 queues
    Q("QU-01", "queues", title="Circular queues", parts=[
        P(r"Explain why, when implemented using a fixed-length array, a circular queue is usually considered better than a linear queue.", 2,
          ["In a linear queue, space at the front freed by dequeuing cannot be reused (without shuffling all items forward)", "A circular queue wraps the rear pointer round, so freed space is reused"], d=2),
        P(r"Describe the steps needed to remove (dequeue) an item from a circular queue implemented using a fixed-length array.", 5,
          ["Check whether the queue is empty (e.g. size = 0) and report an error if so", "Read the item at the front pointer", "Increment the front pointer",
           "If the front pointer passes the end of the array, set it to 0 (or use MOD array length)", "Decrement the size / count of items; return the item"], d=3),
    ]),
    Q("QU-02", "queues", title="Priority queues", parts=[
        P(r"Explain how a priority queue differs from an ordinary queue.", 2, ["Each item has a priority", "Items are removed in priority order (highest first); equal priorities are FIFO"], d=2),
        P(r"Describe one way of implementing a priority queue with an array, and one use of priority queues in computing.", 3,
          ["Insert each item in position according to its priority (shuffling lower-priority items back)", "So dequeue always takes the front item",
           "Use: scheduling processes in an operating system / print jobs / Dijkstra's algorithm"], d=3),
    ]),
    Q("QU-03", "queues", title="Tracing a circular queue", intro=r"""A circular queue is held in an array of size 5 (indices 0-4). It is empty with Front = 0 and Rear = 4 (so the first enqueue goes to index 0).""",
      parts=[P(r"Show the contents of the array and the values of Front, Rear and Size after: Enqueue A, Enqueue B, Enqueue C, Dequeue, Enqueue D, Enqueue E, Enqueue F, Dequeue.", 4,
               ["A, B, C at indices 0-2; first dequeue removes A (Front = 1)", "D at 3, E at 4; F wraps to index 0 (Rear = 0)", "Second dequeue removes B: Front = 2",
                "Final: [F, B(dequeued), C, D, E] with Front = 2, Rear = 0, Size = 4"], d=3)]),
    # ================================================================== 4.2.3 stacks
    Q("ST-01", "stacks", title="Stack operations", parts=[
        P(r"A stack is implemented with a list `Items` of fixed maximum size `MaxSize` and an integer `Top` (−1 when empty). Write Python functions `Push(Item)` "
          r"and `Pop()` that report overflow and underflow.", 6,
          ["Push checks for full (Top == MaxSize - 1) and reports overflow", "Push increments Top", "Push stores Item at Items[Top]",
           "Pop checks for empty (Top == -1) and reports underflow", "Pop reads Items[Top]", "Pop decrements Top and returns the item"], d=3),
        P(r"Give two uses of stacks in computing.", 2, ["Storing return addresses / stack frames of subroutine calls", "Undo in applications", "Evaluating Reverse Polish expressions",
                                                       "Backtracking / depth-first search"], d=1),
    ]),
    Q("ST-02", "stacks", title="Peek and the difference from a queue", parts=[
        P(r"Explain the difference between the pop and peek operations.", 2, ["Pop removes the top item and returns it", "Peek returns the top item without removing it"], d=1),
        P(r"The letters of a word are pushed onto an empty stack one by one, then popped off and output. Explain what is output and why.", 2,
          ["The word reversed", "A stack is last in, first out, so the last letter pushed is the first popped"], d=1),
    ]),
    Q("ST-03", "stacks", title="Matching brackets", parts=[
        P(r"Describe an algorithm that uses a stack to check whether the brackets `(`, `[` and `{` in an expression are correctly matched.", 5,
          ["Scan the expression one character at a time", "Push every opening bracket", "On a closing bracket, if the stack is empty the expression is invalid",
           "Otherwise pop and check that the popped bracket is the matching type; invalid if not", "At the end the expression is valid only if the stack is empty"], d=4),
    ]),
    # ================================================================== 4.2.4 graphs
    Q("GR-01", "graphs", title="Adjacency matrix and list", intro=r"""An undirected, weighted graph has vertices A, B, C, D and E with edges A–B 4, A–C 2, B–C 5, B–D 10, C–E 3, D–E 4.""",
      parts=[P(r"Represent the graph as an adjacency matrix.", 3, ["5 × 5 matrix with A-E labels", "Weights in the correct cells", "Matrix symmetrical (both directions) with blanks / ∞ / 0 where no edge"], d=2),
             P(r"Represent the graph as an adjacency list.", 2, ["Each vertex listed with its neighbours", "With weights, e.g. A: B4, C2; B: A4, C5, D10 ..."], d=2),
             P(r"Explain when an adjacency list is a better choice than an adjacency matrix.", 2, ["When the graph is sparse (few edges relative to vertices)", "Uses less memory since only existing edges are stored"], d=2)]),
    Q("GR-02", "graphs", title="Graph terminology", parts=[
        P(r"Explain the difference between a directed and an undirected graph, and between a graph and a tree.", 4,
          ["Directed: edges have a direction / can only be followed one way", "Undirected: edges can be traversed both ways",
           "A tree is a connected, undirected graph with no cycles", "A graph may have cycles / need not be connected"], d=2),
        P(r"Give two examples of problems that can be modelled with a graph.", 2, ["Road / rail networks and route finding", "Computer networks", "Social networks", "Dependencies / task scheduling", "Web page links"], d=1),
    ]),
    # ================================================================== 4.2.5 trees
    Q("TR-01", "trees", title="Building a binary search tree", parts=[
        P(r"Draw the binary search tree produced when these values are inserted in order: 50, 30, 70, 20, 40, 60, 80, 35.", 3,
          ["50 at the root with 30 left and 70 right", "20 and 40 under 30; 60 and 80 under 70", "35 as the left child of 40"], d=2, draw=6),
        P(r"State the maximum number of comparisons needed to search for a value in this tree and explain why.", 2, ["4", "The longest path from the root (50-30-40-35) has 4 nodes"], d=3),
        P(r"Explain why the order of insertion matters for the efficiency of searching.", 2, ["Inserting sorted data makes an unbalanced tree that is effectively a linked list", "Search becomes O(n) instead of O(log n)"], d=3),
    ]),
    Q("TR-02", "trees", title="Representing a binary tree with arrays", intro=r"""A binary tree is stored in three arrays: `Data`, `Left` and `Right`. Index 0 is the root and −1 means no child.
<br>Data = [M, F, T, B, H, P, W] · Left = [1, 3, 5, −1, −1, −1, −1] · Right = [2, 4, 6, −1, −1, −1, −1]""", parts=[
        P(r"Draw the tree.", 2, ["M root with F left and T right", "B and H under F; P and W under T"], d=2, draw=5),
        P(r"Describe how a new value K would be added to the tree in the arrays.", 3,
          ["Compare with the root and follow left (smaller) or right (larger) pointers: M → F → H", "Store K in the next free position (index 7) with Left and Right −1",
           "Set the pointer of its parent (Right of H, index 4) to 7"], d=3),
    ]),
    # ================================================================== 4.2.6 hash tables, dictionaries, vectors
    Q("HT-01", "hash-tables", title="Hashing", parts=[
        P(r"A hash table has 11 slots (0-10). The hashing function is the sum of the character codes of the key MOD 11. Explain what a collision is and "
          r"describe how open addressing (linear probing) deals with it.", 4,
          ["A collision: two different keys hash to the same slot", "With open addressing, the next slot is checked (wrapping round)", "Until an empty slot is found where the item is stored",
           "When searching, probe from the hashed slot until the key or an empty slot is found"], d=3),
        P(r"Explain why the load factor of a hash table should be kept low, and what is done when it gets too high.", 3,
          ["Load factor = items / slots", "As it rises, collisions become more frequent so searching slows (clustering)", "Rehash: create a larger table and re-insert every item"], d=3),
        P(r"State one property of a good hashing algorithm.", 1, ["Fast to calculate", "Spreads keys evenly / few collisions", "Always gives the same result for the same key / uses all slots"], d=2),
    ]),
    Q("HT-02", "hash-tables", title="Dictionaries", parts=[
        P(r"Write Python code that uses a dictionary to count how often each word appears in the string `Text`, then outputs each word and its count.", 4,
          ["Empty dictionary created and the text split into words", "Loop over the words", "If the word is a key, increment its count; otherwise add it with value 1",
           "Loop over the dictionary outputting key and value"], d=2),
        P(r"Explain why a dictionary is often implemented using a hash table.", 2, ["Values are looked up by key", "Hashing gives (near) constant-time access to the value for a key"], d=3),
    ]),
    Q("HT-03", "hash-tables", title="Vectors", parts=[
        P(r"Vectors $\mathbf{a} = [3, 4]$ and $\mathbf{b} = [1, -2]$. Calculate $\mathbf{a} + \mathbf{b}$, $2\mathbf{a}$ and the dot product $\mathbf{a} \cdot \mathbf{b}$.", 3,
          ["[4, 2]", "[6, 8]", "3 × 1 + 4 × (−2) = −5"], d=2),
        P(r"State one use of the dot product, and describe how a vector can be represented in a programming language.", 2,
          ["Finding the angle between two vectors / testing whether they are perpendicular (dot product 0) / parity", "As a list / one-dimensional array of numbers (or a dictionary / function from index to value)"], d=3),
        P(r"Explain what is meant by a convex combination of two vectors $\mathbf{u}$ and $\mathbf{v}$.", 2,
          [r"$\alpha\mathbf{u} + \beta\mathbf{v}$ where $\alpha, \beta \geq 0$", r"and $\alpha + \beta = 1$ (it lies on the line segment between them)"], d=4),
    ]),
]
