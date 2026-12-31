"""Paper 2 practice questions: 4.5 data representation, 4.6 computer systems, 4.7 organisation and architecture."""
from gen.model import Q, P, T, lv

QUESTIONS = [
    # ================================================================== 4.5.1 number systems, bases, units
    Q("NS-01", "number-systems", title="Number sets", parts=[
        P(r"State the most specific number set ($\mathbb{N}$, $\mathbb{Z}$, $\mathbb{Q}$ or $\mathbb{R}$) for each: −7; 0.25; $\sqrt{2}$; 12.", 4,
          [r"−7: integer $\mathbb{Z}$", r"0.25: rational $\mathbb{Q}$", r"$\sqrt{2}$: real $\mathbb{R}$ (irrational)", r"12: natural $\mathbb{N}$"], d=1),
        P(r"Explain the difference between an ordinal number and a cardinal number, with an example of each.", 2,
          ["Ordinal: describes position in an ordered set, e.g. 3rd", "Cardinal (counting): how many items there are, e.g. 3 items"], d=2),
        P(r"Explain why natural numbers are used for counting and real numbers for measurement.", 2, ["Counting gives whole numbers of items", "Measurements can take any value on a continuous scale (and are approximations)"], d=2),
    ]),
    Q("NS-02", "number-systems", title="Converting bases", parts=[
        P(r"Convert the denary number 189 to binary and to hexadecimal.", 2, ["10111101", "BD"], d=1),
        P(r"Convert the hexadecimal number 3F7 to denary, showing your working.", 2, ["3 × 256 + 15 × 16 + 7", "= 1015"], d=1),
        P(r"Explain why hexadecimal is often used to represent binary values.", 2, ["Each hex digit represents exactly four bits so conversion is easy", "Shorter and easier for people to read / less error-prone than binary"], d=1),
    ]),
    Q("NS-03", "number-systems", title="Units of information", parts=[
        P(r"State how many bytes there are in 2 kibibytes and in 2 kilobytes.", 2, ["2048 bytes", "2000 bytes"], d=1),
        P(r"A storage manufacturer advertises a 500 GB drive. Explain why an operating system may report its capacity as about 465 GiB.", 2,
          ["Manufacturers use decimal prefixes: 500 × 10⁹ bytes", "The OS uses binary prefixes: 1 GiB = 2³⁰ bytes, so 500 × 10⁹ / 2³⁰ ≈ 465"], d=3),
        P(r"State how many different values can be represented with 12 bits.", 1, ["4096 (2¹²)"], d=1),
    ]),
    # ================================================================== 4.5.4a binary arithmetic
    Q("BA-01", "binary", title="Two's complement", parts=[
        P(r"Represent −45 as an 8-bit two's complement binary integer.", 2, ["45 = 00101101", "Invert and add 1: 11010011"], d=2),
        P(r"State the range of values that can be stored in 8-bit two's complement.", 1, ["−128 to +127"], d=1),
        P(r"Show how 25 − 45 is calculated using 8-bit two's complement addition, and give the result in denary.", 3,
          ["25 = 00011001", "00011001 + 11010011 = 11101100", "= −20"], d=3),
    ]),
    Q("BA-02", "binary", title="Unsigned binary arithmetic", parts=[
        P(r"Add the unsigned 8-bit binary numbers 01101110 and 01011011, and state whether overflow occurs.", 2, ["11001001", "No overflow for unsigned (result 201 < 256)"], d=1),
        P(r"Multiply the binary numbers 1011 and 110, showing your working.", 2, ["Partial products 0000, 10110, 101100", "Result 1000010 (66)"], d=2),
        P(r"Explain why adding 01101110 and 01011011 would give an incorrect result if the numbers were 8-bit two's complement.", 2,
          ["Both are positive (110 and 91) but the result 11001001 has a 1 in the sign bit", "So it represents a negative number: overflow (201 is outside the range −128 to 127)"], d=3),
    ]),
    Q("BA-03", "binary", title="Fixed-point binary", parts=[
        P(r"An 8-bit fixed-point number has 4 bits before and 4 bits after the binary point (unsigned). Convert 0110.1010 to denary.", 2, ["4 + 2 = 6", "+ 0.5 + 0.125: 6.625"], d=2),
        P(r"Represent 3.1875 in the same format.", 2, ["0011", ".0011 (0011.0011)"], d=2),
        P(r"Explain why 0.1 cannot be represented exactly in this format, and state the closest value.", 2, ["0.1 is not a sum of powers of 2 (it would need infinitely many bits)", "Closest: 0000.0010 = 0.125 (0.025 away; 0.0625 is 0.0375 away)"], d=3),
    ]),
    # ================================================================== 4.5.4b floating point
    Q("FP-01", "floating-point", title="Floating point to denary", intro=r"""A floating-point system uses an 8-bit two's complement mantissa followed by a 4-bit two's complement exponent; the binary point is after the first bit of the mantissa.""",
      parts=[P(r"Convert the number with mantissa 01011000 and exponent 0011 to denary.", 3, ["Mantissa 0.1011 = 0.6875", "Exponent 3", "0.6875 × 2³ = 5.5"], d=2),
             P(r"Convert the number with mantissa 10100000 and exponent 0010 to denary.", 3, ["Mantissa is negative: 1.0100000 = −1 + 0.25 = −0.75", "Exponent 2", "−0.75 × 4 = −3"], d=3),
             P(r"Represent 6.25 in this format, normalised.", 3, ["6.25 = 110.01", "Mantissa 01100100 (0.1100100)", "Exponent 3: 0011"], d=3)]),
    Q("FP-02", "floating-point", title="Normalisation", parts=[
        P(r"Explain why floating-point numbers are normalised.", 2, ["To give the maximum precision for the number of bits in the mantissa", "So each number has a unique representation"], d=2),
        P(r"State how you can tell that a two's complement mantissa is normalised.", 1, ["The first two bits are different (01 for positive, 10 for negative)"], d=2),
        P(r"Normalise the number with 8-bit mantissa 00010110 and 4-bit exponent 0101.", 2, ["Mantissa shifted left 2 places: 01011000", "Exponent reduced by 2: 0011"], d=3),
    ]),
    Q("FP-03", "floating-point", title="Errors, range and precision", parts=[
        P(r"The value 13.1 is stored as 13.0625. Calculate the absolute error and the relative error.", 2, ["Absolute error 0.0375", "Relative error 0.0375 / 13.1 ≈ 0.00286 (0.29%)"], d=2),
        P(r"A fixed number of bits is split between mantissa and exponent. Explain the effect of using more bits for the exponent.", 2,
          ["Greater range of numbers can be represented", "But less precision, since fewer bits are left for the mantissa"], d=2),
        P(r"Explain what underflow is.", 2, ["A calculation result is too small (too close to zero) to be represented", "e.g. the exponent would need to be more negative than the smallest value; the result is set to 0"], d=3),
        P(r"Give two advantages of floating point over fixed point.", 2, ["A much greater range for the same number of bits", "Very small and very large numbers can both be represented with good relative precision"], d=2),
    ]),
    # ================================================================== 4.5.5 coding systems
    Q("CO-01", "coding-systems", title="ASCII and Unicode", parts=[
        P(r"The character code for 'A' in ASCII is 65. State the code for 'G' and for 'a'.", 2, ["71", "97"], d=1),
        P(r"Explain why Unicode was introduced.", 2, ["ASCII (7/8 bits) can only represent 128 / 256 characters", "Unicode can represent the characters of all the world's languages / symbols / emoji"], d=1),
        P(r"Explain the difference between the character '7' and the number 7 when stored in a computer.", 2, ["The character '7' is stored as its character code (55 in ASCII)", "The number 7 is stored in pure binary (00000111) and can be used in arithmetic"], d=2),
    ]),
    Q("CO-02", "coding-systems", title="Error detection", parts=[
        P(r"The 7-bit ASCII code 1010011 is sent with an even parity bit as the most significant bit. State the byte sent and explain one limitation of parity.", 3,
          ["Four 1s, so parity bit 0: 01010011", "Parity cannot detect an even number of bit errors (two flipped bits)", "It cannot tell which bit is wrong / correct it"], d=1),
        P(r"Explain how majority voting detects and corrects errors.", 3, ["Each bit is sent three (an odd number of) times", "The receiver takes the value that appears most often",
                                                                       "Corrects single-bit errors in each group but triples the data sent"], d=2),
        P(r"Explain how a check digit is used with a product barcode.", 2, ["An extra digit calculated from the other digits by an algorithm is added", "The reader recalculates it; a mismatch shows a misread / mistyped code"], d=1),
    ]),
    # ================================================================== 4.5.6a images
    Q("IM-01", "images", title="Bitmap size", parts=[
        P(r"A bitmap image is 1200 × 800 pixels with a colour depth of 24 bits. Calculate its size in megabytes (1 MB = 10⁶ bytes), ignoring metadata.", 3,
          ["1200 × 800 = 960 000 pixels", "× 24 bits = 23 040 000 bits = 2 880 000 bytes", "2.88 MB"], d=1),
        P(r"Explain the effect of halving the colour depth on the image.", 2, ["File size halves", "Fewer colours can be shown (2¹² instead of 2²⁴), so quality may fall"], d=1),
        P(r"State two items of metadata stored with a bitmap.", 2, ["Width", "Height", "Colour depth", "Resolution / creation date / camera details"], d=1),
    ]),
    Q("IM-02", "images", title="Vector graphics", parts=[
        P(r"Explain how a vector graphic is stored.", 2, ["As a list of objects (shapes such as lines, circles, polygons)", "Each with properties, e.g. coordinates, radius, fill colour, line width"], d=1),
        P(r"Compare vector and bitmapped graphics for storing a company logo and a photograph.", 4,
          ["Logo: vector, since it scales without losing quality / pixelating", "Logo as vector usually needs less storage", "Photograph: bitmap, since it has continuous variation of colour that cannot be described as shapes",
           "Bitmap file size depends on resolution and colour depth, not on complexity"], d=2),
    ]),
    # ================================================================== 4.5.6b sound
    Q("SN-01", "sound", title="Sampling sound", parts=[
        P(r"Calculate the size in bytes of a 30-second mono recording sampled at 44 100 Hz with a sample resolution of 16 bits.", 2, ["44 100 × 16 × 30 = 21 168 000 bits", "2 646 000 bytes"], d=1),
        P(r"State Nyquist's theorem and explain its significance.", 2, ["The sampling rate must be at least twice the highest frequency in the signal", "To reproduce the original sound accurately (avoid aliasing)"], d=2),
        P(r"Describe how an analogue sound signal is converted to digital form.", 3, ["A microphone produces an analogue electrical signal", "The ADC measures (samples) the amplitude at regular intervals",
                                                                                     "Each sample is quantised to the nearest value that the sample resolution allows and stored in binary"], d=2),
    ]),
    Q("SN-02", "sound", title="MIDI", parts=[
        P(r"Explain how MIDI represents music.", 2, ["As event messages (instructions), not samples", "e.g. note on/off, pitch, velocity / volume, duration, instrument"], d=1),
        P(r"Give three advantages of MIDI over sampled sound.", 3, ["Much smaller files", "Easy to edit individual notes / change tempo, key or instrument", "Can be played on any MIDI instrument / no loss of quality",
                                                                    "Score can be generated from it"], d=2),
    ]),
    # ================================================================== 4.5.6c compression and encryption
    Q("CE-01", "compression-encryption", title="Compression", parts=[
        P(r"Explain the difference between lossy and lossless compression, with a suitable use of each.", 4,
          ["Lossy permanently removes data (less noticeable detail), so the original cannot be recovered exactly", "Use: photographs / music / video streaming",
           "Lossless allows the original to be reconstructed exactly", "Use: text files / program code / spreadsheets"], d=1),
        P(r"Describe how dictionary-based compression works.", 2, ["Repeated words / sequences are stored once in a dictionary", "The data stores references (indexes) to the dictionary instead of the sequences"], d=2),
        P(r"Encode the bit pattern 0000011111100011 using run-length encoding as (count, value) pairs.", 2, ["(5, 0) (6, 1)", "(3, 0) (2, 1)"], d=1),
    ]),
    Q("CE-02", "compression-encryption", title="Caesar and Vernam ciphers", parts=[
        P(r"Encrypt the word CODE with a Caesar cipher with a shift of 3, and explain why the Caesar cipher is easy to crack.", 3,
          ["FRGH", "Only 25 possible keys so brute force is quick", "Frequency analysis: letter frequencies are preserved"], d=1),
        P(r"Explain why the Vernam cipher offers perfect security, stating the conditions on the key.", 3,
          ["The key (one-time pad) must be truly random, at least as long as the message, used only once (and kept secret)", "The ciphertext is XORed so every plaintext is equally likely",
           "So there is no statistical relationship between plaintext and ciphertext to exploit"], d=3),
        P(r"Explain what is meant by computational security.", 2, ["A cipher that could in theory be cracked", "But not in a reasonable time with current computing power"], d=3),
    ]),
    # ================================================================== 4.6.1 software and translators
    Q("SW-01", "software", title="The operating system", parts=[
        P(r"Explain how an operating system hides the complexity of the hardware from the user.", 2, ["Provides a user interface and an API / system calls", "So programs and users do not need to know how devices work (device drivers handle them)"], d=2),
        P(r"Describe three ways in which an operating system manages resources.", 3, ["Processor scheduling: which process gets the CPU and for how long", "Memory management: allocating memory to processes and protecting it",
                                                                                 "I/O device management (drivers, interrupts)", "File / storage management"], d=1),
        P(r"Give two examples of utility programs.", 2, ["Disk defragmenter", "Backup", "Anti-virus", "Compression", "Disk clean-up"], d=1),
    ]),
    Q("SW-02", "software", title="Translators", parts=[
        P(r"Compare compilers and interpreters.", 4,
          ["A compiler translates the whole source code into object code before it runs", "An interpreter translates and executes one statement at a time",
           "Compiled programs run faster and the source code does not need to be distributed", "Interpreted programs are easier to debug / errors reported line by line; but need the interpreter every time"], d=1),
        P(r"Explain what bytecode is and why some languages compile to bytecode.", 3, ["An intermediate code between source and machine code", "Run by a virtual machine (interpreter) on each platform",
                                                                                 "So the same compiled program runs on any platform with the VM (portability)"], d=2),
        P(r"Explain why assembly language is described as low level and give one reason to use it.", 2, ["Each instruction corresponds to one machine-code instruction / is processor-specific",
                                                                                                      "Used for direct hardware control / small fast code / embedded systems"], d=1),
    ]),
    # ================================================================== 4.6.4 logic gates
    Q("LG-01", "logic-gates", title="Truth tables and circuits", parts=[
        P(r"Complete a truth table for $Q = \overline{A \cdot B} + C$.", 3, ["Correct NAND column for A and B", "Q is 1 whenever C is 1", "Q is 0 only when A = 1, B = 1, C = 0"], d=2,
          figs=[T(["A", "B", "C", "Q"], [["0", "0", "0", ""], ["0", "0", "1", ""], ["0", "1", "0", ""], ["0", "1", "1", ""], ["1", "0", "0", ""], ["1", "0", "1", ""], ["1", "1", "0", ""], ["1", "1", "1", ""]], blank=True)]),
        P(r"Draw a half adder and state the purpose of each output.", 3, ["XOR gate gives the sum", "AND gate gives the carry", "Sum is the least significant bit of A + B; carry is passed to the next column"], d=2, draw=5),
    ]),
    Q("LG-02", "logic-gates", title="Full adders and flip-flops", parts=[
        P(r"Explain how full adders can be combined to add two 4-bit binary numbers.", 2, ["Four full adders in a chain (ripple carry)", "The carry out of each adder is the carry in of the next (more significant) adder"], d=2),
        P(r"Describe the behaviour of an edge-triggered D-type flip-flop and give one use.", 3, ["Has data (D) and clock inputs and an output Q", "On the rising edge of the clock, Q takes the value of D; Q holds its value otherwise",
                                                                                                "Use: storing one bit / registers / memory"], d=3),
    ]),
    # ================================================================== 4.6.5 Boolean algebra
    Q("BL-01", "boolean-algebra", title="Simplifying expressions", parts=[
        P(r"Simplify $A \cdot B + A \cdot \overline{B}$.", 2, [r"$A \cdot (B + \overline{B})$", "= A"], d=2),
        P(r"Use De Morgan's laws to simplify $\overline{\overline{A} + \overline{B}}$.", 2, [r"$\overline{\overline{A}} \cdot \overline{\overline{B}}$", r"$= A \cdot B$"], d=2),
        P(r"Simplify $(A + B) \cdot (A + \overline{B})$, showing each step.", 3, [r"$A \cdot A + A \cdot \overline{B} + B \cdot A + B \cdot \overline{B}$", r"$= A + A \cdot \overline{B} + A \cdot B + 0$", r"$= A$ (absorption)"], d=3),
    ]),
    Q("BL-02", "boolean-algebra", title="From circuit to expression", parts=[
        P(r"A burglar alarm sounds (S = 1) if the system is set (T = 1) and either the door is opened (D = 1) or a window is opened (W = 1), unless the "
          r"override switch (O = 1) is on. Write a Boolean expression for S.", 2, [r"$T \cdot (D + W)$", r"$\cdot \overline{O}$"], d=2),
        P(r"Simplify $\overline{A \cdot \overline{B}} \cdot A$.", 3, [r"De Morgan: $(\overline{A} + B) \cdot A$", r"$= \overline{A} \cdot A + B \cdot A$", r"$= A \cdot B$"], d=4),
    ]),
    # ================================================================== 4.7.1 components
    Q("HW-01", "hardware-components", title="Buses", parts=[
        P(r"Describe the role of the address bus, data bus and control bus.", 3, ["Address bus carries the memory address / I/O port to be accessed (one direction, from the processor)",
                                                                                  "Data bus carries data / instructions between processor, memory and I/O (both ways)", "Control bus carries control signals, e.g. read/write, clock, interrupt, bus request"], d=1),
        P(r"A processor has a 32-bit address bus. State the maximum number of memory locations it can address and explain the effect of widening the data bus.", 3,
          ["2³² (about 4.3 billion) locations", "A wider data bus transfers more bits per cycle", "So data / instructions are fetched faster (fewer transfers)"], d=2),
    ]),
    Q("HW-02", "hardware-components", title="Von Neumann and Harvard", parts=[
        P(r"Explain what is meant by the stored program concept.", 2, ["Machine-code instructions are stored in main memory (with data)", "and are fetched and executed serially by a processor that performs arithmetic and logical operations"], d=1),
        P(r"Compare von Neumann and Harvard architectures and give a use of Harvard architecture.", 3,
          ["Von Neumann: one memory and one bus for both instructions and data", "Harvard: separate memories and buses for instructions and data, so they can be fetched at the same time",
           "Harvard is used in embedded systems / digital signal processors / microcontrollers"], d=2),
    ]),
    # ================================================================== 4.7.3a processor
    Q("PR2-01", "processor", title="The fetch-execute cycle", parts=[
        P(r"Describe the fetch stage of the fetch-execute cycle, referring to the registers used.", 4,
          ["The contents of the PC are copied to the MAR", "The address is sent on the address bus and a read signal on the control bus; the instruction is copied into the MBR",
           "The PC is incremented", "The contents of the MBR are copied to the CIR"], d=2),
        P(r"State the purpose of the status register.", 1, ["Holds bits / flags set by the last operation (e.g. zero, negative, carry, overflow) and interrupt flags"], d=2),
        P(r"Write the fetch stage in register transfer notation.", 2, ["MAR ← [PC]", "MBR ← [Memory]addressed; PC ← [PC] + 1; CIR ← [MBR]"], d=3),
    ]),
    Q("PR2-02", "processor", title="Interrupts", parts=[
        P(r"Describe how a processor deals with an interrupt.", 5,
          ["At the end of the current fetch-execute cycle the processor checks for interrupts", "If one is pending (and has higher priority), the contents of the registers / PC are saved on the stack",
           "The PC is loaded with the address of the interrupt service routine (from the vector)", "The ISR is executed", "The saved values are restored and the original program resumes"], d=3),
        P(r"Give two sources of interrupts.", 2, ["Hardware: e.g. a key pressed / printer out of paper", "Timer (clock)", "Software / program errors such as division by zero", "Power failure"], d=1),
    ]),
    Q("PR2-03", "processor", title="Performance", parts=[
        P(r"Explain how each of these affects processor performance: number of cores; cache memory; clock speed; word length.", 4,
          ["More cores: several instructions / processes run in parallel (if the software allows it)", "Cache: frequently used instructions / data accessed faster than from main memory",
           "Clock speed: more fetch-execute cycles per second", "Word length: more bits processed in one operation"], d=2),
        P(r"Explain why doubling the number of cores does not usually double performance.", 2, ["Not all tasks can be split into parallel parts", "Overhead of co-ordinating cores / sharing memory and buses"], d=3),
    ]),
    # ================================================================== 4.7.3b assembly
    Q("AS-01", "assembly", title="Tracing assembly language", intro=r"""Memory locations 100 and 101 contain 7 and 12. The program uses the AQA instruction set.
```text
      LDR R0, 100
      LDR R1, 101
      CMP R0, R1
      BGT bigger
      STR R1, 102
      B finish
bigger:
      STR R0, 102
finish:
      HALT
```""", parts=[
        P(r"State the value in location 102 when the program halts and describe what the program does.", 2, ["12", "Stores the larger of the values in 100 and 101 in location 102"], d=2),
        P(r"Explain the difference between `ADD R2, R0, #5` and `ADD R2, R0, R1`.", 2, ["#5 is immediate addressing: the value 5 itself is added", "R1: the value held in register R1 is added"], d=2),
    ]),
    Q("AS-02", "assembly", title="Writing assembly language", parts=[
        P(r"Write an assembly language program, using the AQA instruction set, that multiplies the value in location 200 by 8 using a shift, and stores the result in 201.", 3,
          ["LDR R0, 200", "LSL R0, R0, #3", "STR R0, 201 (and HALT)"], d=3),
        P(r"Write an assembly language program that counts down from the value in location 50 to 0, storing each value in location 51 in turn.", 4,
          ["Load the value from 50 into a register", "A label at the top of the loop and STR of the register to 51 inside the loop", "SUB 1 from the register and branch back to the label (B)", "CMP with #0 and BEQ to the end after the store, so 0 is stored before the loop stops; HALT"], d=4),
        P(r"Explain how a logical AND can be used to test whether bit 2 of a register is set.", 2, ["AND with the mask 00000100 (#4)", "The result is non-zero (CMP then BNE) only if bit 2 is 1"], d=3),
    ]),
    Q("AS-03", "assembly", title="Machine code", parts=[
        P(r"A 16-bit instruction has a 6-bit opcode. State how many different instructions are possible and the largest memory address that can be given directly as the operand.", 2,
          ["2⁶ = 64 instructions", "10-bit operand: largest address 1023"], d=2),
        P(r"Explain why a processor's instruction set is specific to that type of processor.", 2, ["Each opcode is decoded by the control unit / circuits of that design", "So machine code written for one processor family will not run on another"], d=2),
    ]),
    # ================================================================== 4.7.4 I/O and storage
    Q("IO-01", "io-storage", title="Secondary storage", parts=[
        P(r"Describe how data is read from a solid-state drive.", 2, ["Data is stored as charge in floating-gate transistors (NAND flash cells) arranged in pages and blocks",
                                                                     "The controller reads the state of the cells electronically; no moving parts"], d=2),
        P(r"Compare hard disks and solid-state drives for a laptop.", 4, ["SSD: faster access / boot times", "SSD: no moving parts so more robust and less power",
                                                                         "HDD: cheaper per gigabyte / larger capacities", "SSD has a limited number of write cycles"], d=1),
        P(r"Describe how data is stored on an optical disc.", 2, ["A laser burns / reads pits and lands on a spiral track", "Changes in reflection are detected as binary"], d=2),
    ]),
    Q("IO-02", "io-storage", title="Input and output devices", parts=[
        P(r"Describe how a laser printer works.", 4, ["The drum is given an electrostatic charge", "A laser draws the page on the drum, changing the charge where the image should be",
                                                     "Charged toner is attracted to the image areas of the drum and is transferred to the paper", "The fuser heats the paper to fix the toner"], d=2),
        P(r"Explain how an RFID tag is read.", 3, ["The reader sends out radio waves", "A passive tag's coil is energised by the waves (induction)", "The tag sends its data back on radio waves to the reader"], d=2),
        P(r"Describe how a barcode reader reads a barcode.", 2, ["Light (laser / LED) shines on the barcode and is reflected (more from white bars)", "A sensor detects the pattern of reflected light, which is converted to digits"], d=2),
    ]),
]
