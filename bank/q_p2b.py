"""Paper 2 practice questions: 4.8 consequences, 4.9 communication and networking, 4.10 databases, 4.11 big data,
4.12 functional programming."""
from gen.model import Q, P, T, lv

QUESTIONS = [
    # ================================================================== 4.8 consequences (extended answers, level marked)
    Q("CQ-01", "consequences", title="Facial recognition in public spaces", parts=[
        P(r"A city council plans to install cameras with automatic facial recognition in its shopping centre to identify people with outstanding arrest "
          r"warrants. Discuss the ethical, legal and moral issues the council should consider.", 12,
          lv(12) + ["AO1: individual privacy: everyone is scanned, not only suspects; consent is not given", "AO1: legal: data protection law – biometric data is special-category data; lawful basis, retention, security",
                    "AO1: false positives/negatives; algorithmic bias against some ethnic groups or genders in training data", "AO1: who has access; risk of function creep (tracking protesters, commercial use)",
                    "AO2: benefits – catching wanted people, deterring crime, public safety", "AO2: the scale of monitoring is possible only because of cheap computing and storage; legislation lags behind the technology",
                    "AO2: a justified conclusion weighing safeguards (human review, deletion of non-matches, transparency) against harms"], d=3)]),
    Q("CQ-02", "consequences", title="Self-driving vehicles", parts=[
        P(r"Discuss the issues raised by the use of software to make decisions in self-driving vehicles, including who is responsible when one is involved in an accident.", 12,
          lv(12) + ["AO1: software decides in real time with no human; decisions in unavoidable accidents (whose safety is prioritised) are moral choices made in advance by developers",
                    "AO1: responsibility – manufacturer, software developer, owner, or 'driver'; current law built around human drivers", "AO1: data collected about journeys and passengers; privacy and access by insurers / police",
                    "AO1: security – vehicles could be hacked", "AO2: benefits – fewer accidents from human error, mobility for those unable to drive, efficiency",
                    "AO2: job losses for professional drivers", "AO2: conclusion on regulation, testing and transparency of decision-making"], d=3)]),
    Q("CQ-03", "consequences", title="Data collected by apps", parts=[
        P(r"A free fitness app collects users' location, heart rate and sleep data and sells summaries to advertisers. Discuss the issues this raises.", 12,
          lv(12) + ["AO1: informed consent – terms and conditions are long and rarely read", "AO1: 'free' services funded by personal data; users are the product",
                    "AO1: health data is sensitive; summaries may be de-anonymised by combining datasets", "AO1: data protection law – purpose limitation, right of access / erasure",
                    "AO2: data could be used by insurers or employers to discriminate", "AO2: security breaches expose data of millions at once", "AO2: benefits to users and to research; conclusion"], d=2)]),
    Q("CQ-04", "consequences", title="Censorship and the internet", parts=[
        P(r"Some governments block websites and monitor citizens' internet use. Discuss the ethical and legal issues of internet censorship and surveillance, and the role of computer scientists.", 12,
          lv(12) + ["AO1: freedom of expression vs protection from harmful / illegal content", "AO1: cultural and legal differences between countries; content legal in one country illegal in another",
                    "AO1: methods – DNS blocking, IP blocking, deep packet inspection; bypassed with VPNs / Tor", "AO1: bulk data collection; legislation allowing interception",
                    "AO2: computer scientists build the tools and can choose what systems they build; professional codes of conduct", "AO2: ability to monitor huge populations cheaply is new", "AO2: justified conclusion"], d=4)]),
    Q("CQ-05", "consequences", title="Short answers on legislation", parts=[
        P(r"Name the UK legislation that makes unauthorised access to computer material an offence, and describe two other offences under it.", 3,
          ["Computer Misuse Act 1990", "Unauthorised access with intent to commit further offences", "Unauthorised modification of computer material (e.g. spreading viruses / deleting files)"], d=1),
        P(r"Explain why legislation about computing often lags behind the technology.", 2, ["Technology develops faster than laws can be drafted and passed", "Lawmakers may not understand new technology / the internet crosses national borders"], d=2),
    ]),
    # ================================================================== 4.9.1 communication
    Q("CM-01", "communication", title="Serial and parallel transmission", parts=[
        P(r"Explain why serial transmission is used for long-distance communication rather than parallel transmission.", 3,
          ["Parallel wires suffer from skew: bits arrive at different times over long distances", "Crosstalk / interference between parallel wires", "Serial needs fewer wires so is cheaper and can run at higher frequencies"], d=2),
        P(r"Describe asynchronous serial transmission, including the role of start and stop bits.", 3,
          ["Data is sent one character/byte at a time with no shared clock", "A start bit signals the start of a byte and synchronises the receiver's clock", "A stop bit (or bits) marks the end and gives time before the next byte"], d=2),
    ]),
    Q("CM-02", "communication", title="Bit rate, baud rate and bandwidth", parts=[
        P(r"A signal changes state 2400 times per second and each signal change represents 4 bits. State the baud rate and the bit rate.", 2, ["2400 baud", "9600 bits per second"], d=2),
        P(r"Explain the relationship between bandwidth and bit rate.", 2, ["Bit rate is directly proportional to bandwidth", "A greater range of frequencies allows more data to be transmitted per second"], d=2),
        P(r"Explain what latency is and how it differs from bit rate.", 2, ["Latency is the time delay between sending and the start of receiving", "Bit rate is how much data is sent per second; a fast link can still have high latency"], d=2),
    ]),
    # ================================================================== 4.9.2 networks
    Q("NW-01", "networks", title="Topologies", parts=[
        P(r"Compare a physical star topology with a bus topology.", 4,
          ["Star: each computer connected by its own cable to a central switch", "Star: a failed cable affects only one computer; better performance (no shared medium collisions)",
           "Bus: one backbone cable shared by all devices, with terminators", "Bus: cheaper (less cable) but a backbone fault stops the whole network; performance falls with traffic"], d=1),
        P(r"Explain how a network can be physically wired as a star but behave as a logical bus.", 2, ["The central device is a hub that repeats every signal to all ports", "So all devices share the medium and see all traffic, as on a bus"], d=3),
    ]),
    Q("NW-02", "networks", title="Wireless networking", parts=[
        P(r"Describe how CSMA/CA with RTS/CTS is used to avoid collisions on a wireless network.", 4,
          ["A node listens to check whether the channel is idle", "If busy it waits a random back-off period and checks again", "When idle it sends a request to send (RTS) to the access point",
           "The access point replies with clear to send (CTS) and other nodes wait; the data is sent and an acknowledgement returned"], d=3),
        P(r"Describe two methods of securing a wireless network.", 4, ["WPA2/WPA3 encryption of transmitted data with a strong key", "MAC address allow list (whitelisting) so only known devices can connect",
                                                                        "Disable SSID broadcast so the network is not advertised", "(each method described)"], d=2),
        P(r"Explain the difference between peer-to-peer and client-server networks.", 2, ["Client-server: central servers provide services / resources requested by clients", "Peer-to-peer: each computer has equal status and both provides and uses resources"], d=1),
    ]),
    # ================================================================== 4.9.3 internet
    Q("IN-01", "internet", title="Packet switching and routing", parts=[
        P(r"Describe how a file is sent across the internet using packet switching.", 4,
          ["The data is split into packets", "Each packet has a header with source and destination IP addresses, a sequence number and a time to live", "Packets are routed independently, possibly by different routes, by routers",
           "At the destination they are reassembled in order using sequence numbers; missing packets are re-requested"], d=2),
        P(r"Explain the difference between a router and a gateway.", 2, ["A router forwards packets between networks that use the same protocols", "A gateway joins networks that use different protocols, translating between them"], d=3),
    ]),
    Q("IN-02", "internet", title="Domain names and URLs", parts=[
        P(r"Describe how a domain name is resolved to an IP address.", 4,
          ["The browser / OS checks its cache first", "The request goes to a DNS server (resolver)", "If not known the query passes up the hierarchy: root server, then top-level domain server, then authoritative server for the domain",
           "The IP address is returned to the client (and cached)"], d=2),
        P(r"For the URL `https://www.example.org/news/index.html`, identify the protocol, the fully qualified domain name and the path.", 3, ["https", "www.example.org", "/news/index.html"], d=1),
    ]),
    Q("IN-03", "internet", title="Firewalls and malware", parts=[
        P(r"Describe how a firewall uses packet filtering and stateful inspection.", 4,
          ["Packet filtering checks each packet's header against rules", "Rules on source / destination IP addresses and port numbers (protocols) decide whether packets are allowed or dropped",
           "Stateful inspection tracks the state of connections", "Packets are allowed only if they belong to a legitimate established connection / the payload is examined"], d=3),
        P(r"Explain the difference between a virus, a worm and a trojan, and one way of reducing the threat of each.", 3,
          ["Virus attaches to a file and needs a host / the user to run it; anti-virus software", "Worm self-replicates across networks without a host file; patch vulnerabilities / firewalls",
           "Trojan pretends to be legitimate software; only install software from trusted sources / user education"], d=1),
        P(r"Explain how symmetric and asymmetric encryption differ, and how a digital signature is created.", 4,
          ["Symmetric: one shared secret key for both encryption and decryption", "Asymmetric: a public key encrypts, the matching private key decrypts",
           "Signature: a hash (digest) of the message is calculated", "The digest is encrypted with the sender's private key; the receiver decrypts it with the sender's public key and compares hashes"], d=3),
    ]),
    # ================================================================== 4.9.4 TCP/IP
    Q("TC-01", "tcpip", title="The TCP/IP stack", parts=[
        P(r"Name the four layers of the TCP/IP stack and describe the role of each when a web page is requested.", 4,
          ["Application: HTTP(S) request formed by the browser", "Transport: TCP splits data into segments, adds port numbers and sequence numbers, establishes the connection",
           "Network (internet): IP adds source and destination IP addresses; routes packets", "Link: adds MAC addresses / frames for the physical network hardware"], d=2),
        P(r"Explain what a socket is.", 2, ["The combination of an IP address and a port number", "Identifies one end of a connection / a specific process on a specific host"], d=2),
        P(r"State the well-known port number for HTTP and for HTTPS.", 2, ["HTTP 80", "HTTPS 443"], d=1),
    ]),
    Q("TC-02", "tcpip", title="IP addressing", parts=[
        P(r"A computer has the IP address 192.168.20.37 and subnet mask 255.255.255.0. State the network identifier and the host identifier.", 2, ["Network 192.168.20.0", "Host 37"], d=2),
        P(r"Explain how the subnet mask is used to decide whether a destination is on the same network.", 2, ["The mask is ANDed with both the source and destination addresses", "If the network parts are equal the destination is local; otherwise packets go to the router / gateway"], d=3),
        P(r"Explain why IPv6 was introduced, and the difference between public and private (non-routable) IP addresses.", 4,
          ["IPv4's 32-bit addresses (about 4.3 billion) are running out", "IPv6 uses 128-bit addresses", "Public addresses are unique on the internet and routable",
           "Private addresses (e.g. 192.168.x.x) are used within a LAN, reused in many networks and not routed on the internet"], d=2),
    ]),
    Q("TC-03", "tcpip", title="NAT, DHCP and protocols", parts=[
        P(r"Explain how network address translation (NAT) allows several devices on a home network to share one public IP address.", 3,
          ["The router replaces each outgoing packet's private source address (and port) with its public address and a port", "It records the mapping in a translation table",
           "Replies are matched to the table and forwarded to the correct private address"], d=3),
        P(r"Describe the purpose of DHCP.", 2, ["Automatically assigns an IP address (and subnet mask, gateway, DNS server) to a device joining the network", "From a pool, for a limited lease period"], d=1),
        P(r"State the purpose of each protocol: FTP, SMTP, POP3, SSH.", 4, ["FTP: transferring files between client and server", "SMTP: sending email / transferring between mail servers",
                                                                          "POP3: retrieving email from a server (downloaded to the client)", "SSH: secure (encrypted) remote access / command line to a computer"], d=1),
    ]),
    Q("TC-04", "tcpip", title="Client-server models", parts=[
        P(r"Explain what an API is and how a REST API uses HTTP methods to work with a database.", 4,
          ["API: a set of protocols / functions that lets programs communicate", "REST: resources identified by URLs", "GET retrieves, POST creates, PUT updates, DELETE deletes",
           "These map to SQL SELECT, INSERT, UPDATE and DELETE on the server; results returned as JSON / XML"], d=3),
        P(r"Compare JSON and XML for transmitting data.", 3, ["JSON is easier for people to read / more compact", "JSON is quicker to parse and maps directly to objects in many languages",
                                                             "XML is more verbose but can be validated against a schema / is more flexible"], d=2),
        P(r"Explain what is meant by a thin-client network and give one advantage and one disadvantage.", 3,
          ["Processing and storage are done on a central server; clients are low-powered terminals", "Advantage: cheaper clients / central management, backup and security",
           "Disadvantage: depends on the network and server – single point of failure / server must be powerful"], d=2),
    ]),
    # ================================================================== 4.10.1 data modelling
    Q("DM-01", "data-modelling", title="Entity-relationship modelling", intro=r"""A music school records students, teachers and lessons. A student can book many lessons; each lesson is taught by one teacher and attended by one student; a teacher teaches many lessons; each teacher can teach several instruments and each instrument can be taught by several teachers.""",
      parts=[P(r"Draw an entity-relationship diagram for the entities Student, Teacher, Lesson and Instrument.", 4,
               ["Student one-to-many Lesson", "Teacher one-to-many Lesson", "Teacher many-to-many Instrument", "Many-to-many resolved with a link entity (e.g. TeacherInstrument) if shown"], d=2, draw=6),
             P(r"Write entity descriptions for Lesson and the link entity, identifying primary and foreign keys.", 4,
               ["Lesson(<u>LessonID</u>, Date, Time, StudentID, TeacherID)", "StudentID and TeacherID as foreign keys", "TeacherInstrument(<u>TeacherID, InstrumentID</u>)",
                "Composite primary key; each part is a foreign key"], d=3)]),
    Q("DM-02", "data-modelling", title="Normalisation", intro=r"""A shop stores orders in one table:<br>Order(OrderID, OrderDate, CustomerID, CustomerName, CustomerEmail, ProductID, ProductName, Price, Quantity)<br>One order can contain many products.""",
      parts=[P(r"Explain why this table is not in third normal form.", 3,
               ["One order has several products, so order details are repeated for each product (not 2NF: ProductName and Price depend only on ProductID, part of the key OrderID + ProductID)",
                "CustomerName and CustomerEmail depend on CustomerID, a non-key attribute (transitive dependency)", "Redundant data leads to update, insertion and deletion anomalies"], d=3),
             P(r"Normalise the data to third normal form, showing the tables and keys.", 4,
               ["Order(<u>OrderID</u>, OrderDate, CustomerID)", "Customer(<u>CustomerID</u>, CustomerName, CustomerEmail)", "Product(<u>ProductID</u>, ProductName, Price)",
                "OrderLine(<u>OrderID, ProductID</u>, Quantity) with foreign keys"], d=3),
             P(r"Give two advantages of a normalised database.", 2, ["No redundant data so less storage", "No inconsistencies / update anomalies: data changed in one place", "Easier to maintain and change"], d=1)]),
    # ================================================================== 4.10.4 SQL
    Q("SQ-01", "sql", title="Writing SQL queries", intro=r"""A library database has these tables:<br>Book(<u>ISBN</u>, Title, Author, Year, Genre)<br>Member(<u>MemberID</u>, Name, Town)<br>Loan(<u>LoanID</u>, ISBN, MemberID, DateOut, DateDue, Returned)""",
      parts=[P(r"Write an SQL query to list the title and author of every crime book published after 2015, in alphabetical order of title.", 4,
               ["SELECT Title, Author FROM Book", "WHERE Genre = 'Crime'", "AND Year > 2015", "ORDER BY Title (ASC)"], d=1),
             P(r"Write an SQL query to list the name of every member who has a loan that has not been returned, with the title of the book.", 5,
               ["SELECT Member.Name, Book.Title", "FROM Member, Loan, Book (or INNER JOIN)", "Loan.MemberID = Member.MemberID", "Loan.ISBN = Book.ISBN", "AND Returned = False"], d=3),
             P(r"Write SQL to add a new member, 1045, called Sam Patel, from York.", 2, ["INSERT INTO Member (MemberID, Name, Town)", "VALUES (1045, 'Sam Patel', 'York')"], d=1),
             P(r"Write an SQL query to show how many loans each member has had, for members with more than 10 loans.", 4,
               ["SELECT MemberID, COUNT(*) FROM Loan", "GROUP BY MemberID", "HAVING COUNT(*) > 10", "Correct column / join if the name is shown"], d=4)]),
    Q("SQ-02", "sql", title="Defining and changing tables", parts=[
        P(r"Write an SQL statement to create the table Loan(LoanID, ISBN, MemberID, DateOut, DateDue, Returned), with LoanID as primary key and ISBN and MemberID as foreign keys.", 5,
          ["CREATE TABLE Loan (", "LoanID INT (NOT NULL) PRIMARY KEY", "ISBN VARCHAR(13), MemberID INT, DateOut DATE, DateDue DATE, Returned BOOLEAN", "FOREIGN KEY (ISBN) REFERENCES Book(ISBN)", "FOREIGN KEY (MemberID) REFERENCES Member(MemberID)"], d=3),
        P(r"Write SQL to mark every loan due before 1 March 2025 for member 1045 as returned.", 3, ["UPDATE Loan SET Returned = True", "WHERE MemberID = 1045", "AND DateDue < '2025-03-01'"], d=2),
        P(r"Write SQL to delete every member from Leeds from the table Member(MemberID, Name, Town).", 2, ["DELETE FROM Member", "WHERE Town = 'Leeds'"], d=1),
    ]),
    # ================================================================== 4.10.5 client-server databases
    Q("CS-01", "client-server-db", title="Concurrent access", parts=[
        P(r"Explain the problem that can occur when two clients update the same record in a client-server database at the same time.", 2,
          ["Both read the record before either writes", "The second write overwrites the first, so one update is lost"], d=2),
        P(r"Describe three methods that a database management system can use to prevent this problem.", 6,
          ["Record locks: a record being updated is locked", "so other clients cannot change it until the lock is released", "Serialisation: transactions are run one after another (not overlapping)",
           "e.g. requests queued in order", "Timestamp ordering: each transaction gets a timestamp, and read / write timestamps on records", "A transaction is rejected / restarted if it would conflict with a newer one; commitment ordering also acceptable"], d=3),
    ]),
    # ================================================================== 4.11 big data
    Q("BD-01", "big-data", title="Big data", parts=[
        P(r"Describe the three features of big data, often called volume, velocity and variety.", 3,
          ["Volume: too much data to fit on one server", "Velocity: data arrives / must be processed very quickly, often in real time (streaming)", "Variety: many types of data, often unstructured (text, images, video)"], d=1),
        P(r"Explain why relational databases are not suitable for big data and why functional programming is often used to process it.", 4,
          ["Data is unstructured so does not fit rows and columns", "Data is spread over many machines; relational databases do not scale well across servers",
           "Functional programs have no side effects / immutable data, so they are easier to run in parallel across many machines", "Higher-order functions (map, reduce) suit distributed processing"], d=3),
        P(r"Describe how a fact-based model represents data, and the role of graph schemas.", 3,
          ["Each fact is a single, immutable, timestamped piece of information", "Facts are never changed or deleted, only added", "Graph schema: nodes for entities, edges for relationships, properties on nodes"], d=4),
    ]),
    # ================================================================== 4.12 functional programming
    Q("FN-01", "functional", title="Functions and types", parts=[
        P(r"The function `add` has type `add: integer × integer → integer`. State its domain and co-domain and explain what partial application of `add 3` produces.", 3,
          ["Domain: integer × integer (pairs of integers)", "Co-domain: integer", "add 3 is a new function, integer → integer, that adds 3 to its argument"], d=3),
        P(r"Explain what is meant by a higher-order function and by functions being first-class objects.", 2,
          ["A higher-order function takes a function as an argument or returns a function as its result", "First-class: functions can be passed as arguments, returned from functions and assigned to variables"], d=2),
        P(r"Given $f(x) = x + 2$ and $g(x) = 3x$, state the value of $(g \circ f)(4)$ and $(f \circ g)(4)$.", 2, ["(g ∘ f)(4) = g(6) = 18", "(f ∘ g)(4) = f(12) = 14"], d=2),
    ]),
    Q("FN-02", "lists-functional", title="Map, filter and fold", intro=r"""```haskell
nums = [3, 8, 2, 11, 6]
```""", parts=[
        P(r"State the result of each: `map (*2) nums`; `filter (>5) nums`; `foldl (+) 0 nums`.", 3, ["[6, 16, 4, 22, 12]", "[8, 11, 6]", "30"], d=2),
        P(r"State the result of each: `head nums`; `tail nums`; `length (tail nums)`; `null []`.", 4, ["3", "[8, 2, 11, 6]", "4", "True"], d=1),
        P(r"Write one expression using map, filter and fold that gives the sum of the squares of the even numbers in `nums`.", 3,
          ["filter even nums (or filter (\\x -> x `mod` 2 == 0))", "map (^2) applied to the filtered list", "foldl (+) 0 / sum applied: result 104"], d=4),
    ]),
    Q("FN-03", "lists-functional", title="Recursive list functions", parts=[
        P(r"Write a recursive Haskell function `total` that returns the sum of a list of integers, using pattern matching for the empty list.", 3,
          ["total [] = 0", "total (x:xs) =", "x + total xs"], d=3),
        P(r"Explain what is meant by a list being composed of a head and a tail, and why recursion is natural for processing lists in functional languages.", 3,
          ["The head is the first element; the tail is the list of the remaining elements (itself a list)", "A function can process the head and call itself on the tail",
           "There are no loops / mutable counters in pure functional languages; the empty list is the base case"], d=3),
    ]),
]
