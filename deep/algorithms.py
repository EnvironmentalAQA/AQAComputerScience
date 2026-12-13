"""A* deep dives: algorithms for AQA Computer Science 7517 (animated step by step)."""
from _svg import *

# ---------------------------------------------------------------- Dijkstra
N = {"A": (90, 190), "B": (270, 80), "C": (270, 300), "D": (470, 80), "E": (470, 300), "F": (650, 190)}
E = [("A", "B", 4), ("A", "C", 2), ("B", "C", 1), ("B", "D", 5), ("C", "D", 8), ("C", "E", 10), ("D", "E", 2), ("D", "F", 6), ("E", "F", 2)]
PATH = {("A", "C"), ("B", "C"), ("B", "D"), ("D", "E"), ("E", "F")}
DIST = {"A": ["0"] * 7, "B": ["∞", "4", "3", "3", "3", "3", "3"], "C": ["∞", "2", "2", "2", "2", "2", "2"],
        "D": ["∞", "∞", "10", "8", "8", "8", "8"], "E": ["∞", "∞", "12", "12", "10", "10", "10"], "F": ["∞", "∞", "∞", "∞", "14", "12", "12"]}
VISIT = {"A": 2, "C": 3, "B": 4, "D": 5, "E": 6, "F": 7}


def _dist_labels(n):
    x, y = N[n]
    out, cur, start = [], None, 1
    for i, d in enumerate(DIST[n] + [None]):
        if d != cur:
            if cur is not None:
                out.append(g(text(x, y - 40 if y < 190 else y + 42, cur, 15, weight="700", fill=C["purple"]), s=f"{start}-{i}"))
            cur, start = d, i + 1
    if n in ("A", "F"):
        out = [o.replace(f"{y - 40 if y < 190 else y + 42}", str(y - 42)) for o in out]
    return "".join(out)


def _edge(a, b, w):
    (x1, y1), (x2, y2) = N[a], N[b]
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    hl = "7" if (a, b) in PATH else None
    return (line(x1, y1, x2, y2, "ink", 2, arrow=False) +
            g(line(x1, y1, x2, y2, "green", 7, arrow=False, opacity=".55"), only="7" if hl else "99") +
            f'<rect x="{mx - 12}" y="{my - 11}" width="24" height="22" rx="5" fill="var(--card,#fff)"/>' + text(mx, my, str(w), 14, weight="700"))


DIJ = svg(760, 380,
    *[_edge(a, b, w) for a, b, w in E],
    *[g(circle(x, y, 24, "grey", "", fo=.12), s="1") for n, (x, y) in N.items()],
    *[g(circle(x, y, 24, "green", "", fo=.55), s=str(VISIT[n])) for n, (x, y) in N.items()],
    *[text(x, y, n, 17, weight="700") for n, (x, y) in N.items()],
    *[_dist_labels(n) for n in N],
    *[pulse(*N[n], 28, only=str(VISIT[n])) for n in N],
)
DIJ_CAPS = [
    "Set every node's tentative distance to <b>∞</b> except the start node A, which is <b>0</b>. All nodes are unvisited.",
    "Visit the unvisited node with the <b>smallest</b> distance: A (0). Update its neighbours: B = 0 + 4 = 4, C = 0 + 2 = 2. Mark A visited.",
    "Smallest unvisited is C (2). B via C = 2 + 1 = 3 < 4, so <b>update B to 3</b>. D = 2 + 8 = 10, E = 2 + 10 = 12. Mark C visited.",
    "Next is B (3). D via B = 3 + 5 = 8 < 10, so update D to 8. Mark B visited.",
    "Next is D (8). E via D = 8 + 2 = 10 < 12: update. F = 8 + 6 = 14. Mark D visited.",
    "Next is E (10). F via E = 10 + 2 = 12 < 14: update. Mark E visited.",
    "Visit F (12): done. Follow the stored <b>previous node</b> back from F to get the shortest path A → C → B → D → E → F, length 12.",
]

# ---------------------------------------------------------------- tree traversal
TN = {"F": (380, 50), "B": (220, 130), "G": (540, 130), "A": (130, 220), "D": (310, 220), "I": (630, 220), "C": (250, 310), "E": (370, 310), "H": (570, 310)}
TE = [("F", "B"), ("F", "G"), ("B", "A"), ("B", "D"), ("D", "C"), ("D", "E"), ("G", "I"), ("I", "H")]
INORD = ["A", "B", "C", "D", "E", "F", "G", "H", "I"]
TREE = svg(760, 360,
    *[line(*TN[a], *TN[b], "ink", 2, arrow=False) for a, b in TE],
    *[circle(x, y, 22, "blue", n, 16, fo=.15) for n, (x, y) in TN.items()],
    *[g(circle(*TN[n], 22, "orange", "", fo=.6), text(*TN[n], n, 16, weight="700"), text(TN[n][0] + 26, TN[n][1] - 22, str(i + 1), 13, weight="700", fill=C["red"]), s=str(i + 1))
      for i, n in enumerate(INORD)],
    *[pulse(*TN[n], 26, only=str(i + 1)) for i, n in enumerate(INORD)],
    *[g(text(380, 352, "in-order so far: " + " ".join(INORD[:i + 1]), 15, weight="700", fill=C["orange"]), only=str(i + 1)) for i in range(9)],
)
TREE_CAPS = [f"In-order = <b>left subtree, node, right subtree</b>. Output {n}." + (" A has no left child, so it is output first." if n == "A" else "") for n in INORD]
TREE_CAPS[5] = "Output F, the root: its whole left subtree has been output. Now traverse the right subtree."
TREE_CAPS[8] = "Output I. In-order traversal of a <b>binary search tree</b> gives the values in <b>sorted order</b>: A B C D E F G H I."

# ---------------------------------------------------------------- binary search
ARR = [3, 8, 12, 17, 21, 26, 30, 37, 41, 46, 52, 58, 63, 70, 77]
STEPS = [(0, 14, 7), (8, 14, 11), (8, 10, 9), (8, 8, 8)]  # target 41


def _bs_step(k, lo, hi, mid):
    out = []
    for i, v in enumerate(ARR):
        x = 50 + i * 46
        inside = lo <= i <= hi
        col = "orange" if i == mid else ("blue" if inside else "grey")
        out.append(box(x + 20, 150, 40, 40, str(v), col, 14, r=5, fo=.5 if i == mid else (.15 if inside else .05)))
    out.append(text(50 + lo * 46 + 20, 200, "low", 12, weight="700", fill=C["blue"]))
    out.append(text(50 + hi * 46 + 20, 218, "high", 12, weight="700", fill=C["blue"]))
    out.append(text(50 + mid * 46 + 20, 112, "mid", 13, weight="700", fill=C["orange"]))
    return g(*out, only=str(k))


BS = svg(760, 260,
    *[text(50 + i * 46 + 20, 80, str(i), 11, cls="mu") for i in range(15)],
    text(380, 30, "Find 41 in a sorted list of 15 items", 15, weight="700"),
    *[_bs_step(k + 1, *st) for k, st in enumerate(STEPS)],
)
BS_CAPS = [
    "low = 0, high = 14, mid = (0 + 14) DIV 2 = 7. list[7] = 37 < 41, so the target must be to the <b>right</b>: low = mid + 1 = 8.",
    "low = 8, high = 14, mid = 11. list[11] = 58 > 41, so the target is to the <b>left</b>: high = mid − 1 = 10.",
    "low = 8, high = 10, mid = 9. list[9] = 46 > 41: high = 8.",
    "low = high = 8, mid = 8. list[8] = 41: <b>found</b> after 4 comparisons. A linear search would need 9. Each comparison halves the search space: O(log n).",
]

# ---------------------------------------------------------------- merge sort
MS_LEVELS = [
    [[38, 27, 43, 3, 9, 82, 10, 19]],
    [[38, 27, 43, 3], [9, 82, 10, 19]],
    [[38, 27], [43, 3], [9, 82], [10, 19]],
    [[38], [27], [43], [3], [9], [82], [10], [19]],
    [[27, 38], [3, 43], [9, 82], [10, 19]],
    [[3, 27, 38, 43], [9, 10, 19, 82]],
    [[3, 9, 10, 19, 27, 38, 43, 82]],
]


def _ms_row(lists, y, color, s):
    total = sum(len(l) for l in lists)
    gap = 26
    w = 40
    width = total * w + gap * (len(lists) - 1)
    x = 380 - width / 2
    out = []
    for l in lists:
        for v in l:
            out.append(box(x + w / 2, y, w - 4, 32, str(v), color, 14, r=4, fo=.2))
            x += w
        x += gap
    return g(*out, s=s)


MS = svg(760, 470,
    *[_ms_row(l, 40 + i * 64, "blue" if i < 3 else ("purple" if i == 3 else "green"), str(i + 1)) for i, l in enumerate(MS_LEVELS)],
    g(text(30, 130, "divide", 13, "start", weight="700", fill=C["blue"]), s="2"),
    g(text(30, 360, "merge", 13, "start", weight="700", fill=C["green"]), s="5"),
)
MS_CAPS = [
    "Start with an unsorted list of 8 items.",
    "<b>Divide</b> the list in half.",
    "Keep dividing each sublist in half…",
    "…until every sublist has <b>one item</b>: a list of one item is already sorted. That took log₂8 = 3 levels.",
    "<b>Merge</b> pairs of sublists: compare the front items of each and take the smaller each time, giving sorted lists of 2.",
    "Merge again to make sorted lists of 4. E.g. merging [27, 38] and [3, 43]: take 3, then 27, then 38, then 43.",
    "Final merge gives the sorted list. Each level does about n comparisons and there are log n levels: <b>O(n log n)</b> in every case, using extra memory for the sublists.",
]

# ---------------------------------------------------------------- RPN evaluation with a stack
TOKENS = ["5", "1", "2", "+", "4", "×", "+", "3", "−"]
STACKS = [[5], [5, 1], [5, 1, 2], [5, 3], [5, 3, 4], [5, 12], [17], [17, 3], [14]]


def _stack(st, k):
    out = []
    for i, v in enumerate(st):
        out.append(box(560, 330 - i * 44, 90, 38, str(v), "teal", 16, r=4, fo=.25))
    out.append(text(560, 330 - (len(st) - 1) * 44, "← top", 12, cls="mu", transform="translate(70 0)"))
    return g(*out, only=str(k))


RPN = svg(760, 380,
    text(250, 40, "Expression in RPN (postfix)", 14, weight="700"),
    *[box(60 + i * 46, 90, 40, 40, t, "blue", 16, r=5, fo=.12) for i, t in enumerate(TOKENS)],
    *[g(box(60 + i * 46, 90, 40, 40, t, "orange", 16, r=5, fo=.6), only=str(i + 1)) for i, t in enumerate(TOKENS)],
    '<path d="M500,120 L500,355 L620,355 L620,120" stroke="#6b7280" stroke-width="3" fill="none"/>', text(560, 375, "stack", 13, weight="700"),
    *[_stack(st, k + 1) for k, st in enumerate(STACKS)],
    g(text(250, 200, "1 + 2 = 3", 18, weight="700", fill=C["red"]), only="4"),
    g(text(250, 200, "3 × 4 = 12", 18, weight="700", fill=C["red"]), only="6"),
    g(text(250, 200, "5 + 12 = 17", 18, weight="700", fill=C["red"]), only="7"),
    g(text(250, 200, "17 − 3 = 14", 18, weight="700", fill=C["red"]), only="9"),
    g(text(250, 260, "infix: 5 + (1 + 2) × 4 − 3", 15, weight="700", fill=C["green"]), only="9"),
)
RPN_CAPS = [
    "Read tokens left to right. <b>Operand → push</b>. Push 5.", "Push 1.", "Push 2.",
    "<b>Operator → pop two</b>, apply, push the result. Pop 2 and 1; 1 + 2 = 3; push 3. (The first popped item is the <b>right</b> operand.)",
    "Push 4.", "Pop 4 and 3; 3 × 4 = 12; push 12.", "Pop 12 and 5; 5 + 12 = 17; push 17.", "Push 3.",
    "Pop 3 and 17; 17 − 3 = 14. One item remains: the answer, <b>14</b>. No brackets or precedence rules were needed.",
]

DEEP = [
    dict(topic="dijkstra", title="Dijkstra's algorithm, one visit at a time",
         intro="Exam questions give a graph and ask you to complete a trace table. The A* skill is applying the rule precisely: <b>always visit the unvisited node with the smallest tentative distance</b>, and only update when the new route is <b>shorter</b>.",
         blocks=[
             ("anim", "Shortest paths from A (purple = current tentative distance, green = visited)", DIJ, DIJ_CAPS),
             ("table", ["Step", "Visit", "A", "B", "C", "D", "E", "F"], [
                 ["0", "-", "0", "∞", "∞", "∞", "∞", "∞"], ["1", "A", "0", "4 (A)", "2 (A)", "∞", "∞", "∞"],
                 ["2", "C", "0", "3 (C)", "2", "10 (C)", "12 (C)", "∞"], ["3", "B", "0", "3", "2", "8 (B)", "12", "∞"],
                 ["4", "D", "0", "3", "2", "8", "10 (D)", "14 (D)"], ["5", "E", "0", "3", "2", "8", "10", "12 (E)"],
                 ["6", "F", "0", "3", "2", "8", "10", "12"],
             ]),
             ("tip", "Store the <b>previous node</b> (in brackets above) each time you update a distance. Without it you know the length of the shortest path but cannot reconstruct the route, which is a common follow-up question."),
             ("steps", [
                 ("Data structures", "A priority queue (or a list you search for the minimum) of unvisited nodes, a distance table and a previous-node table."),
                 ("What AQA asks", "You must be able to trace the algorithm and complete a table like the one above; you are not expected to recall the steps of the algorithm or its complexity."),
                 ("Limitation", "Dijkstra's algorithm fails with <b>negative edge weights</b>, because a visited node's distance is assumed final."),
                 ("Uses", "Routing (e.g. link-state routing protocols), sat-nav, network latency."),
             ]),
             ("pitfalls", [
                 "Visiting nodes in alphabetical or adjacency order instead of smallest distance.",
                 "Overwriting a distance with a <b>larger</b> value.",
                 "Updating the distance of a node that has already been visited.",
             ]),
             ("check", [
                 ("Why is Dijkstra's algorithm described as greedy?", "At each step it commits to the locally best choice (the closest unvisited node) and never revisits that decision."),
                 ("What is the shortest path from A to D, and its length?", "A → C → B → D, length 8."),
             ]),
         ]),
    dict(topic="tree-traversal", title="Tree traversals with a worked tree",
         intro="Three traversals, one tree. The animation shows <b>in-order</b>; the table gives all three so you can check yourself.",
         blocks=[
             ("anim", "In-order traversal of a binary search tree", TREE, TREE_CAPS),
             ("table", ["Traversal", "Rule", "Output for this tree", "Use"], [
                 ["Pre-order", "node, left, right", "F B A D C E G I H", "Copying a tree"],
                 ["In-order", "left, node, right", "A B C D E F G H I", "Outputting the contents of a binary search tree in ascending order"],
                 ["Post-order", "left, right, node", "A C E D B H I G F", "Emptying a tree; infix to RPN conversion (postfix from an expression tree)"],
             ]),
             ("tip", "Quick exam method: draw a line round the outside of the tree starting left of the root. Mark a dot on the <b>left</b> of each node for pre-order, <b>underneath</b> for in-order, on the <b>right</b> for post-order; output nodes in the order the line passes the dots."),
             ("model", "Write a recursive algorithm for a post-order traversal.", 4, [
                 "SUBROUTINE PostOrder(node)",
                 "IF node has a left child THEN PostOrder(left child)",
                 "IF node has a right child THEN PostOrder(right child)",
                 "OUTPUT node's value; ENDSUBROUTINE (output after both recursive calls).",
             ]),
             ("check", [
                 ("Insert J into the tree. Where does it go?", "J > F → right to G; J > G → right to I; J > I → I's right child (empty), so J becomes I's right child."),
                 ("Why do recursive traversals use a stack?", "Each call's return address and local variables are pushed onto the call stack and popped on return."),
             ]),
         ]),
    dict(topic="searching", title="Binary search, traced",
         intro="Trace questions are marked line by line: show <b>low, high, mid</b> and the comparison for every iteration.",
         blocks=[
             ("anim", "Binary search for 41", BS, BS_CAPS),
             ("table", ["Search", "Needs sorted data?", "Time complexity", "Notes"], [
                 ["Linear", "No", "O(n)", "Works on any list; simple"],
                 ["Binary", "Yes", "O(log n)", "Halves the search space each comparison"],
                 ["Binary tree search", "Data in a BST", "O(log n) if balanced, O(n) if not", "Unbalanced trees degrade into lists"],
             ]),
             ("model", "Explain why binary search has time complexity O(log n).", 2, [
                 "Each comparison halves the number of items still to be searched.",
                 "So the maximum number of comparisons grows with log₂ n (e.g. 1,000,000 items need at most 20).",
             ]),
             ("pitfalls", [
                 "Forgetting <b>+1 / −1</b> when moving low or high, which can cause an infinite loop.",
                 "Using binary search on unsorted data.",
             ]),
             ("check", [("What is the maximum number of comparisons to search 1000 items?", "10, since 2¹⁰ = 1024 ≥ 1000.")]),
         ]),
    dict(topic="sorting", title="Merge sort: divide, then conquer",
         intro="AQA expects you to <b>trace</b> merge sort and to <b>justify</b> its O(n log n) complexity, compared with bubble sort's O(n²).",
         blocks=[
             ("anim", "Merge sort on 8 items", MS, MS_CAPS),
             ("table", ["", "Bubble sort", "Merge sort"], [
                 ["Time (worst)", "O(n²)", "O(n log n)"], ["Time (best)", "O(n) with an early-exit flag", "O(n log n)"],
                 ["Extra memory", "None (in place)", "O(n) for the sublists"], ["Good for", "Tiny or nearly-sorted lists", "Large lists"],
             ]),
             ("model", "Explain why merge sort has a time complexity of O(n log n).", 3, [
                 "The list is repeatedly halved, so there are log₂ n levels of division.",
                 "At each level, merging all the sublists requires about n comparisons/moves.",
                 "Total work ≈ n × log n.",
             ]),
             ("check", [("How many passes might bubble sort need for n items, and why can it stop early?", "Up to n − 1 passes; if a pass makes no swaps, the list is sorted, so a flag can end it early.")]),
         ]),
    dict(topic="rpn", title="Evaluating Reverse Polish with a stack",
         intro="RPN questions test the <b>stack</b>: trace every push and pop, and remember the order of operands.",
         blocks=[
             ("anim", "Evaluating 5 1 2 + 4 × + 3 −", RPN, RPN_CAPS),
             ("steps", [
                 ("Infix to RPN", "Put brackets around every operation in precedence order, then move each operator to just after its closing bracket and drop the brackets: (5 + ((1 + 2) × 4)) − 3 → 5 1 2 + 4 × + 3 −."),
                 ("Why computers use RPN", "No brackets or precedence rules are needed, and it maps directly onto a stack, so it is simple and fast for interpreters and stack-based machines."),
             ]),
             ("pitfalls", ["Applying the operator as (first popped) − (second popped). It is <b>second popped OP first popped</b>.", "Leaving more than one item on the stack (the expression was invalid)."]),
             ("check", [("Convert (8 − 3) × (2 + 4) to RPN and evaluate.", "8 3 − 2 4 + × = 5 × 6 = 30.")]),
         ]),
]
