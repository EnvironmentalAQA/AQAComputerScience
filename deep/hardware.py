"""A* deep dives: the processor (fetch–decode–execute) and floating point for AQA Computer Science 7517."""
from _svg import *

REG = {"PC": (170, 70), "MAR": (170, 160), "MBR": (170, 250), "CIR": (170, 340), "ACC": (390, 340)}
VALS = {  # register -> value per step 1..7
    "PC": ["100", "100", "101", "101", "101", "101", "101"],
    "MAR": ["", "100", "100", "100", "100", "200", "200"],
    "MBR": ["", "", "", "LDA 200", "LDA 200", "LDA 200", "42"],
    "CIR": ["", "", "", "", "LDA 200", "LDA 200", "LDA 200"],
    "ACC": ["", "", "", "", "", "", "42"],
}


def _reg(name):
    x, y = REG[name]
    out = [box(x, y, 150, 50, "", "blue", fo=.1), text(x - 90, y, name, 15, "end", weight="700")]
    cur, start = None, 1
    vals = VALS[name] + [None]
    for i, v in enumerate(vals):
        if v != cur:
            if cur:
                out.append(g(text(x, y, cur, 16, weight="700"), s=f"{start}-{i}"))
            cur, start = v, i + 1
    return "".join(out)


MEM = [("100", "LDA 200"), ("101", "ADD 201"), ("…", ""), ("200", "42"), ("201", "17")]
FDE = svg(800, 420,
    *[_reg(r) for r in REG],
    box(390, 110, 150, 90, "Control|Unit", "purple", 15), box(390, 230, 150, 70, "ALU", "orange", 15),
    g(text(390, 160, "decodes: opcode LDA,|operand 200", 11, weight="700", fill=C["purple"]), only="5"),
    text(670, 40, "Main memory", 15, weight="700"),
    *[g(box(670, 90 + i * 56, 200, 46, "", "teal", fo=.1), text(595, 90 + i * 56, a, 13, "start", weight="700", fill=C["teal"]), text(710, 90 + i * 56, v, 15, weight="700"))
      for i, (a, v) in enumerate(MEM)],
    # buses
    g(line(250, 160, 565, 90, "red", 3), text(420, 112, "address bus", 12, weight="700", fill=C["red"], transform="rotate(-11 420 112)"), only="1"),
    g(line(250, 160, 565, 258, "red", 3), text(470, 186, "address bus", 12, weight="700", fill=C["red"]), only="6"),
    g(line(565, 90, 250, 250, "green", 3), text(470, 205, "data bus", 12, weight="700", fill=C["green"]), only="3"),
    g(line(565, 258, 250, 250, "green", 3), text(470, 275, "data bus", 12, weight="700", fill=C["green"]), only="7"),
    g(line(170, 275, 170, 315, "blue", 3), only="4"), g(line(250, 250, 310, 340, "blue", 3), only="7"),
    g(text(250, 70, "+1", 18, "start", weight="700", fill=C["gold"]), only="2"),
    g(text(470, 395, "control bus: memory read signal", 12, weight="700", fill=C["purple"]), only="3 7"),
    g(box(670, 90, 200, 46, "", "gold", fo=.35, under=False), only="1 3"), g(box(670, 258, 200, 46, "", "gold", fo=.35, under=False), only="6 7"),
)
FDE_CAPS = [
    "<b>Fetch.</b> The address in the <b>PC</b> (100) is copied to the <b>MAR</b>, and sent along the <b>address bus</b> to memory.",
    "The <b>PC is incremented</b> (to 101) so it points to the next instruction.",
    "The control unit sends a <b>memory read</b> signal on the control bus. The contents of address 100 travel along the <b>data bus</b> into the <b>MBR</b>.",
    "The instruction is copied from the MBR to the <b>CIR</b>.",
    "<b>Decode.</b> The control unit decodes the instruction in the CIR: <b>opcode</b> LDA (load), <b>operand</b> 200 (an address).",
    "<b>Execute.</b> The operand 200 is copied to the MAR and sent on the address bus…",
    "…the data at address 200 (42) comes back via the data bus to the MBR and is copied into the <b>accumulator</b>. Then the cycle repeats with the instruction at 101.",
]

FP = svg(800, 250,
    text(400, 24, "8-bit mantissa (two's complement) and 4-bit exponent (two's complement)", 14, weight="700"),
    *[box(60 + i * 52, 90, 46, 46, b, "blue" if i else "red", 18, r=4, fo=.15) for i, b in enumerate("01101000")],
    text(60, 130, "0.", 12, cls="mu"), line(83, 70, 83, 112, "red", 3, arrow=False),
    *[text(60 + i * 52, 60, w, 11, cls="mu") for i, w in enumerate(["−1", "½", "¼", "⅛", "1/16", "1/32", "1/64", "1/128"])],
    *[box(530 + i * 52, 90, 46, 46, b, "green", 18, r=4, fo=.15) for i, b in enumerate("0011")],
    *[text(530 + i * 52, 60, w, 11, cls="mu") for i, w in enumerate(["−8", "4", "2", "1"])],
    text(240, 160, "mantissa = ½ + ¼ + 1/16 = 0.8125", 14, weight="700", fill=C["blue"]),
    text(608, 160, "exponent = 2 + 1 = 3", 14, weight="700", fill=C["green"]),
    text(400, 205, "value = 0.8125 × 2³ = 6.5   (binary point moves 3 places right: 0110.1000)", 15, weight="700"),
    text(400, 232, "normalised: first two bits differ (01…) so no precision is wasted", 13, cls="mu"),
)

DEEP = [
    dict(topic="processor", title="The fetch–decode–execute cycle, register by register",
         intro="Six-mark FDE answers are marked on <b>named registers, named buses and the order of transfers</b>. Watch each transfer, then reproduce it in register transfer notation.",
         blocks=[
             ("anim", "Executing LDA 200 (load the value at address 200 into the accumulator)", FDE, FDE_CAPS),
             ("table", ["Stage", "Register transfer notation"], [
                 ["Fetch", "MAR ← [PC]; PC ← [PC] + 1; MBR ← [Memory]<sub>addressed</sub>; CIR ← [MBR]"],
                 ["Decode", "Control unit decodes [CIR] into opcode and operand"],
                 ["Execute (LDA addr)", "MAR ← operand; MBR ← [Memory]<sub>addressed</sub>; ACC ← [MBR]"],
             ]),
             ("tip", "The PC is incremented <b>during fetch</b>, not after execution. A <b>branch</b> instruction changes the PC during execute, which is how jumps work."),
             ("h", "What affects processor performance"),
             ("table", ["Factor", "Why it helps", "Limit"], [
                 ["Clock speed", "More FDE cycles per second", "Heat; memory may not keep up"],
                 ["Number of cores", "Several instructions processed simultaneously", "Only if software is written to run in parallel"],
                 ["Cache size", "Frequently used data/instructions fetched faster than from RAM", "Larger caches are slower and costly"],
                 ["Word length", "More bits processed in one operation", "Software must use it"],
                 ["Address bus width", "More addressable memory (2ⁿ locations)", ""],
                 ["Data bus width", "More bits transferred per fetch", ""],
             ]),
             ("model", "Describe the fetch stage of the fetch–decode–execute cycle.", 4, [
                 "The address in the PC is copied to the MAR.",
                 "The address is sent along the address bus to main memory, with a read signal on the control bus.",
                 "The instruction at that address is sent along the data bus and copied into the MBR; the PC is incremented.",
                 "The instruction is copied from the MBR into the CIR.",
             ]),
             ("pitfalls", [
                 "Saying the PC “fetches” the instruction. Registers hold values; the transfers are done under control-unit signals.",
                 "Mixing up MAR (an <b>address</b>) and MBR (<b>data or instruction</b>).",
                 "Saying data travels on the address bus.",
             ]),
             ("check", [
                 ("Why is the address bus unidirectional but the data bus bidirectional?", "Only the processor sends addresses to memory; data travels both ways (reads and writes)."),
                 ("How does an interrupt affect the cycle?", "At the end of a cycle the processor checks for interrupts; if one has a higher priority, the registers (including PC) are saved to the stack, the ISR runs, then they are restored."),
             ]),
         ]),
    dict(topic="floating-point", title="Floating point: convert, normalise, compare",
         intro="Floating point questions are pure method. Learn the three procedures below and check every one by converting back.",
         blocks=[
             ("fig", FP, "A floating point number: the mantissa holds the significant bits, the exponent says how far to move the binary point."),
             ("steps", [
                 ("Binary to denary", "Write the mantissa with the point after the sign bit (0.1101000). Move the point by the exponent (right if positive): 0110.1000 = 6.5."),
                 ("Denary to binary (e.g. −3.75)", "Write +3.75 in fixed point: 011.11. Two's complement for negative: 100.01. Normalise: move point so it starts 1.0: 1.0001, moved 2 places left, so exponent = +2 (0010). Mantissa 10001000, exponent 0010."),
                 ("Normalising", "A positive normalised mantissa starts 0.1; a negative one starts 1.0. To normalise, shift the mantissa left until it does, and <b>subtract</b> the number of shifts from the exponent."),
             ]),
             ("table", ["Change", "Effect"], [
                 ["More mantissa bits", "Greater <b>precision</b>"],
                 ["More exponent bits", "Greater <b>range</b>"],
                 ["Normalisation", "Maximum precision for a given number of bits, and each number has a unique representation"],
             ]),
             ("tip", "Absolute error = |true value − stored value|; relative error = absolute error ÷ true value. The same absolute error matters more for a small number than for a large one, so relative error is the fairer comparison: a common 2-mark explanation."),
             ("pitfalls", [
                 "Forgetting the mantissa's sign bit has place value −1.",
                 "Moving the point the wrong way for a negative exponent (it moves <b>left</b>).",
                 "Leaving a negative mantissa as 1.1…: that is <b>not</b> normalised.",
             ]),
             ("check", [
                 ("Normalise mantissa 00011000, exponent 0011.", "Shift left 2 places: 01100000; exponent 3 − 2 = 1: 0001."),
                 ("What is the largest positive value with an 8-bit mantissa and 4-bit exponent?", "Mantissa 0.1111111 = 127/128, exponent 0111 = 7: 127/128 × 2⁷ = 127."),
             ]),
         ]),
]
