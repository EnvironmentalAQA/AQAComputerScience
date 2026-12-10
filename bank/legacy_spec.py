"""Old-specification papers that still test the current 7517 content.

The legacy AQA A-level Computing specification (2510, examined to 2016) had COMP1 (on-screen: problem solving,
programming, data representation and practical exercise, with a skeleton program), COMP2 (computer components, the
stored program concept and the Internet), COMP3 (problem solving, programming, operating systems, databases and
networking) and COMP4 (coursework, no paper).  AQA has taken the papers off its site, so they come from the Internet
Archive's copies of AQA's own filestore.  Each question is matched to the current 7517 topics and kept only if most of
its marks fit them; content 7517 dropped (Prolog, linked lists, simulation, OS scheduling and memory management, the
OSI model, Huffman and Gray codes) and the old skeleton programs are left out by OFFSPEC.
"""
BOARD = "AQA"
SPEC = "7517"
OLD_SPEC = "AQA A-level Computing 2510 (to 2016)"
LAYOUT = "aqa"
SOURCES = [
    ("url", "https://web.archive.org/web/20130612165546id_/http://filestore.aqa.org.uk/subjects/AQA-COMP1-W-QP-JUN11.PDF", "COMP1", "QP", "JUN11"),
    ("url", "https://web.archive.org/web/20130613001738id_/http://filestore.aqa.org.uk/subjects/AQA-COMP1-W-MS-JUN11.PDF", "COMP1", "MS", "JUN11"),
    ("url", "https://web.archive.org/web/20130612165528id_/http://filestore.aqa.org.uk/subjects/AQA-COMP1-QP-JUN12.PDF", "COMP1", "QP", "JUN12"),
    ("url", "https://web.archive.org/web/20131102081111id_/http://filestore.aqa.org.uk/subjects/AQA-COMP1-W-MS-JUN12.PDF", "COMP1", "MS", "JUN12"),
    ("url", "https://web.archive.org/web/20140601220901id_/http://filestore.aqa.org.uk/subjects/AQA-COMP1-QP-JUN13.PDF", "COMP1", "QP", "JUN13"),
    ("url", "https://web.archive.org/web/20140701073559id_/http://filestore.aqa.org.uk/subjects/AQA-COMP1-W-MS-JUN13.PDF", "COMP1", "MS", "JUN13"),
    ("url", "https://web.archive.org/web/20150528135243id_/http://filestore.aqa.org.uk/subjects/AQA-COMP1-QP-JUN14.PDF", "COMP1", "QP", "JUN14"),
    ("url", "https://web.archive.org/web/20150616071403id_/http://filestore.aqa.org.uk/subjects/AQA-COMP1-W-MS-JUN14.PDF", "COMP1", "MS", "JUN14"),
    ("url", "https://web.archive.org/web/20160508101940id_/http://filestore.aqa.org.uk/subjects/AQA-COMP1-QP-JUN15.PDF", "COMP1", "QP", "JUN15"),
    ("url", "https://web.archive.org/web/20160615084144id_/http://filestore.aqa.org.uk/subjects/AQA-COMP1-W-MS-JUN15.PDF", "COMP1", "MS", "JUN15"),
    ("url", "https://web.archive.org/web/20130512084155id_/http://filestore.aqa.org.uk/subjects/AQA-COMP2-W-QP-JAN10.PDF", "COMP2", "QP", "JAN10"),
    ("url", "https://web.archive.org/web/20130512121849id_/http://filestore.aqa.org.uk/subjects/AQA-COMP2-W-MS-JAN10.PDF", "COMP2", "MS", "JAN10"),
    ("url", "https://web.archive.org/web/20130512115545id_/http://filestore.aqa.org.uk/subjects/AQA-COMP2-W-QP-JAN11.PDF", "COMP2", "QP", "JAN11"),
    ("url", "https://web.archive.org/web/20130512115542id_/http://filestore.aqa.org.uk/subjects/AQA-COMP2-W-MS-JAN11.PDF", "COMP2", "MS", "JAN11"),
    ("url", "https://web.archive.org/web/20130418231122id_/http://filestore.aqa.org.uk/subjects/AQA-COMP2-QP-JAN12.PDF", "COMP2", "QP", "JAN12"),
    ("url", "https://web.archive.org/web/20130418231133id_/http://filestore.aqa.org.uk/subjects/AQA-COMP2-W-MS-JAN12.PDF", "COMP2", "MS", "JAN12"),
    ("url", "https://web.archive.org/web/20160328214637id_/http://filestore.aqa.org.uk/subjects/AQA-COMP2-QP-JAN13.PDF", "COMP2", "QP", "JAN13"),
    ("url", "https://web.archive.org/web/20160328214643id_/http://filestore.aqa.org.uk/subjects/AQA-COMP2-W-MS-JAN13.PDF", "COMP2", "MS", "JAN13"),
    ("url", "https://web.archive.org/web/20130418231126id_/http://filestore.aqa.org.uk/subjects/AQA-COMP2-QP-JUN12.PDF", "COMP2", "QP", "JUN12"),
    ("url", "https://web.archive.org/web/20130418033058id_/http://filestore.aqa.org.uk/subjects/AQA-COMP2-W-MS-JUN12.PDF", "COMP2", "MS", "JUN12"),
    ("url", "https://web.archive.org/web/20150922003525id_/http://filestore.aqa.org.uk/subjects/AQA-COMP2-QP-JUN13.PDF", "COMP2", "QP", "JUN13"),
    ("url", "https://web.archive.org/web/20160328065755id_/http://filestore.aqa.org.uk/subjects/AQA-COMP2-W-MS-JUN13.PDF", "COMP2", "MS", "JUN13"),
    ("url", "https://web.archive.org/web/20150824134825id_/http://filestore.aqa.org.uk/subjects/AQA-COMP2-QP-JUN14.PDF", "COMP2", "QP", "JUN14"),
    ("url", "https://web.archive.org/web/20160328214648id_/http://filestore.aqa.org.uk/subjects/AQA-COMP2-W-MS-JUN14.PDF", "COMP2", "MS", "JUN14"),
    ("url", "https://web.archive.org/web/20160509165859id_/http://filestore.aqa.org.uk/subjects/AQA-COMP2-QP-JUN15.PDF", "COMP2", "QP", "JUN15"),
    ("url", "https://web.archive.org/web/20160615084154id_/http://filestore.aqa.org.uk/subjects/AQA-COMP2-W-MS-JUN15.PDF", "COMP2", "MS", "JUN15"),
    ("url", "https://web.archive.org/web/20130626214953id_/http://filestore.aqa.org.uk/subjects/AQA-COMP3-W-QP-JUN11.PDF", "COMP3", "QP", "JUN11"),
    ("url", "https://web.archive.org/web/20130627040310id_/http://filestore.aqa.org.uk/subjects/AQA-COMP3-W-MS-JUN11.PDF", "COMP3", "MS", "JUN11"),
    ("url", "https://web.archive.org/web/20140124180627id_/http://filestore.aqa.org.uk/subjects/AQA-COMP3-QP-JUN12.PDF", "COMP3", "QP", "JUN12"),
    ("url", "https://web.archive.org/web/20151211010746id_/http://filestore.aqa.org.uk/subjects/AQA-COMP3-W-MS-JUN12.PDF", "COMP3", "MS", "JUN12"),
    ("url", "https://web.archive.org/web/20140701053738id_/http://filestore.aqa.org.uk/subjects/AQA-COMP3-QP-JUN13.PDF", "COMP3", "QP", "JUN13"),
    ("url", "https://web.archive.org/web/20151123142238id_/http://filestore.aqa.org.uk/subjects/AQA-COMP3-W-MS-JUN13.PDF", "COMP3", "MS", "JUN13"),
    ("url", "https://web.archive.org/web/20151128225327id_/http://filestore.aqa.org.uk/subjects/AQA-COMP3-QP-JUN14.PDF", "COMP3", "QP", "JUN14"),
    ("url", "https://web.archive.org/web/20151123041721id_/http://filestore.aqa.org.uk/subjects/AQA-COMP3-W-MS-JUN14.PDF", "COMP3", "MS", "JUN14"),
    ("url", "https://web.archive.org/web/20160509165906id_/http://filestore.aqa.org.uk/subjects/AQA-COMP3-QP-JUN15.PDF", "COMP3", "QP", "JUN15"),
    ("url", "https://web.archive.org/web/20160615152120id_/http://filestore.aqa.org.uk/subjects/AQA-COMP3-W-MS-JUN15.PDF", "COMP3", "MS", "JUN15"),
]
UNITS = {
    "COMP1": "COMP1 · Problem solving, programming, data representation and practical exercise (on-screen)",
    "COMP2": "COMP2 · Computer components, the stored program concept and the Internet",
    "COMP3": "COMP3 · Problem solving, programming, operating systems, databases and networking",
}
OFFSPEC = [
    r"skeleton program|preliminary material|electronic answer document|EAD",
    r"prolog|logic programming|declarative language .*facts|linked list|free ?space list",
    r"simulation|queue simulation|event[- ]driven simulation",
    r"scheduling|round[- ]robin|paging|segmentation|virtual memory|multi-?programming|batch (processing|operating)",
    r"osi|seven[- ]layer|huffman|gray code|hamming|sign and magnitude",
    r"program source code|screen ?capture|stepper role|user-defined subroutine|named constant been used|when a game is saved|repetition structure",
    r"(?-i:[A-Z][a-z]+[A-Z][a-zA-Z]+)",   # CamelCase identifiers come from the old skeleton programs
    r"magnetic tape|punched|sound card|wimp",
]
UNIT_TOPICS = {
    "COMP1": ['software-dev', 'writing-programs', 'programming-basics', 'strings-exceptions', 'subroutines', 'recursion', 'paradigms', 'oop', 'arrays-records', 'queues', 'stacks', 'graphs', 'trees', 'hash-tables', 'graph-traversal', 'tree-traversal', 'rpn', 'searching', 'sorting', 'dijkstra', 'abstraction', 'fsm', 'regex', 'bnf', 'complexity', 'limits', 'turing', 'number-systems', 'binary', 'coding-systems', 'images', 'sound', 'logic-gates', 'boolean-algebra'],
    "COMP2": ['number-systems', 'binary', 'floating-point', 'coding-systems', 'images', 'sound', 'compression-encryption', 'software', 'logic-gates', 'boolean-algebra', 'hardware-components', 'processor', 'assembly', 'io-storage', 'consequences', 'communication', 'networks', 'internet', 'tcpip', 'data-modelling', 'sql', 'client-server-db', 'big-data', 'functional', 'lists-functional'],
    "COMP3": ['software-dev', 'writing-programs', 'programming-basics', 'strings-exceptions', 'subroutines', 'recursion', 'paradigms', 'oop', 'arrays-records', 'queues', 'stacks', 'graphs', 'trees', 'hash-tables', 'graph-traversal', 'tree-traversal', 'rpn', 'searching', 'sorting', 'dijkstra', 'abstraction', 'fsm', 'regex', 'bnf', 'complexity', 'limits', 'turing', 'number-systems', 'binary', 'floating-point', 'coding-systems', 'images', 'sound', 'compression-encryption', 'software', 'logic-gates', 'boolean-algebra', 'hardware-components', 'processor', 'assembly', 'io-storage', 'consequences', 'communication', 'networks', 'internet', 'tcpip', 'data-modelling', 'sql', 'client-server-db', 'big-data', 'functional', 'lists-functional'],
}
EXTRA_KW = {
    "writing-programs": [(r"write a program|program source code", 4)],
    "consequences": [(r"computer misuse|data protection|copyright|social|ethical", 4)],
}
EXPECT_TOTAL = {"COMP1": 100, "COMP2": 60, "COMP3": 100}
