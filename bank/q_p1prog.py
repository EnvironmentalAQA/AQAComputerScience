"""Paper 1 Section B practice tasks: write a whole program (13 marks: 12 for the code, marked point by point as AQA does,
1 for the test screen capture).  Model answers are in Python."""
from gen.model import Q, P

TEST = "1 mark: screen capture shows the test asked for, with the correct output"


def task(qid, title, text, points, test, d, answer):
    return Q(qid, "writing-programs", kind="prog", title=title, parts=[
        P(text + "<br><b>Evidence that you need to provide:</b> your PROGRAM SOURCE CODE (12 marks) and SCREEN CAPTURE(S) showing " + test + " (1 mark).", 13,
          points + [TEST, "Note: a model answer in Python: " + answer], d=d, lines=22)])


QUESTIONS = [
    task("PR-01", "Perfect numbers",
         "A perfect number equals the sum of its proper factors, e.g. 28 = 1 + 2 + 4 + 7 + 14. Write a program that asks the user for a whole number "
         "greater than 1 (re-prompting until one is entered), then outputs whether it is perfect and lists its proper factors.",
         ["1 mark: prompt and input of the number, converted to integer", "1 mark: validation loop repeats while the number is not greater than 1",
          "1 mark: loop over possible factors from 1 to N − 1 (or N // 2)", "1 mark: factor test using MOD / % (remainder 0)", "1 mark: factors added to a running total",
          "1 mark: factors stored / output as they are found", "1 mark: total compared with N after the loop", "1 mark: correct message for perfect", "1 mark: correct message for not perfect",
          "1 mark: total initialised to 0 before the loop", "1 mark: all factors output (none missed, N itself not included)", "1 mark: program works correctly for any valid input"],
         "the program being run with the input 0 then 28", 2,
         "```python\nN = int(input('Number: '))\nwhile N <= 1:\n    N = int(input('Must be greater than 1: '))\nTotal = 0\nFactors = []\nfor F in range(1, N):\n"
         "    if N % F == 0:\n        Factors.append(F)\n        Total += F\nprint('Factors:', Factors)\nprint('Perfect' if Total == N else 'Not perfect')\n```"),
    task("PR-02", "Collatz sequence",
         "The Collatz sequence starts at a positive whole number n. If n is even the next term is n ÷ 2; if odd it is 3n + 1. It stops at 1. Write a program "
         "that inputs a starting number and outputs every term and the number of steps taken to reach 1. If the number is not positive, output an error message.",
         ["1 mark: input converted to integer", "1 mark: check for positive number with error message", "1 mark: loop while n is not 1", "1 mark: even test using MOD 2",
          "1 mark: n halved using integer division", "1 mark: n = 3n + 1 when odd", "1 mark: each term output", "1 mark: step counter initialised", "1 mark: step counter incremented once per term",
          "1 mark: number of steps output after the loop", "1 mark: starting value output / sequence includes the final 1", "1 mark: correct for an input of 1 (0 steps)"],
         "the program being run with the input 6", 2,
         "```python\nN = int(input('Start: '))\nif N < 1:\n    print('Must be positive')\nelse:\n    Steps = 0\n    print(N)\n    while N != 1:\n        if N % 2 == 0:\n"
         "            N = N // 2\n        else:\n            N = 3 * N + 1\n        Steps += 1\n        print(N)\n    print('Steps:', Steps)\n```"),
    task("PR-03", "Password strength",
         "Write a program that asks for a password and gives it a score: 1 point for each of at least 8 characters, an upper-case letter, a lower-case letter, "
         "a digit, and a character that is none of these. Output the score and 'Weak' (0-2), 'Medium' (3-4) or 'Strong' (5). Repeat until the user enters a "
         "password scoring 5.",
         ["1 mark: password input inside a loop", "1 mark: loop ends only when the score is 5", "1 mark: length test (>= 8)", "1 mark: iteration over each character",
          "1 mark: upper-case test", "1 mark: lower-case test", "1 mark: digit test", "1 mark: other-character test", "1 mark: each category counted once only (flags)",
          "1 mark: score totalled correctly", "1 mark: Weak / Medium / Strong selection with correct boundaries", "1 mark: score and rating output each time"],
         "the program being run with the passwords abc then Abcdef12! ", 3,
         "```python\nScore = 0\nwhile Score < 5:\n    Pw = input('Password: ')\n    Up = Low = Dig = Other = False\n    for C in Pw:\n        if C.isupper(): Up = True\n"
         "        elif C.islower(): Low = True\n        elif C.isdigit(): Dig = True\n        else: Other = True\n    Score = (len(Pw) >= 8) + Up + Low + Dig + Other\n"
         "    Rating = 'Weak' if Score <= 2 else 'Medium' if Score <= 4 else 'Strong'\n    print(Score, Rating)\n```"),
    task("PR-04", "Prime numbers in a range",
         "Write a program that inputs two whole numbers, Low and High (re-prompting if High is less than Low), and outputs every prime number from Low to High "
         "inclusive and how many there are. Use a subroutine IsPrime that returns a Boolean.",
         ["1 mark: both inputs converted to integers", "1 mark: validation loop while High < Low", "1 mark: subroutine IsPrime with a parameter returning a Boolean",
          "1 mark: numbers less than 2 return False", "1 mark: loop testing possible divisors (up to the square root or n − 1)", "1 mark: returns False when a divisor is found",
          "1 mark: returns True when no divisor is found", "1 mark: main loop from Low to High inclusive", "1 mark: IsPrime called for each number", "1 mark: primes output",
          "1 mark: count of primes kept", "1 mark: count output after the loop"],
         "the program being run with Low 10 and High 30", 2,
         "```python\ndef IsPrime(N):\n    if N < 2:\n        return False\n    for D in range(2, int(N ** 0.5) + 1):\n        if N % D == 0:\n            return False\n    return True\n\n"
         "Low = int(input('Low: '))\nHigh = int(input('High: '))\nwhile High < Low:\n    High = int(input('High must be >= Low: '))\nCount = 0\nfor N in range(Low, High + 1):\n"
         "    if IsPrime(N):\n        print(N)\n        Count += 1\nprint(Count, 'primes')\n```"),
    task("PR-05", "Run-length encoding",
         "Write a program that inputs a string of letters and outputs its run-length encoding, where each run of the same letter is written as the letter "
         "followed by the run length, e.g. AAABCCDDDD becomes A3B1C2D4. If the input is empty, output 'Nothing to encode'.",
         ["1 mark: string input", "1 mark: empty-string check with message", "1 mark: current letter initialised to the first character", "1 mark: run count initialised to 1",
          "1 mark: loop over the remaining characters", "1 mark: count incremented when the character matches", "1 mark: on a change, letter and count appended to the output",
          "1 mark: current letter and count reset on a change", "1 mark: count converted to string when concatenated", "1 mark: final run added after the loop",
          "1 mark: encoded string output", "1 mark: works for a single character and for runs of 10 or more"],
         "the program being run with the input AAABCCDDDD", 3,
         "```python\nS = input('Text: ')\nif S == '':\n    print('Nothing to encode')\nelse:\n    Out = ''\n    Cur, Run = S[0], 1\n    for C in S[1:]:\n        if C == Cur:\n"
         "            Run += 1\n        else:\n            Out += Cur + str(Run)\n            Cur, Run = C, 1\n    Out += Cur + str(Run)\n    print(Out)\n```"),
    task("PR-06", "Number guessing with limited goes",
         "Write a program that generates a random whole number from 1 to 100. The user has up to 7 guesses. After each guess output 'Too high', 'Too low' or "
         "'Correct'. Guesses outside 1-100 are rejected and do not count. At the end output either the number of guesses taken or the secret number.",
         ["1 mark: random module used to pick 1-100", "1 mark: loop allowing up to 7 counted guesses", "1 mark: loop ends early when correct", "1 mark: guess input as integer",
          "1 mark: out-of-range guesses rejected with a message", "1 mark: rejected guesses not counted", "1 mark: Too high message", "1 mark: Too low message",
          "1 mark: Correct message", "1 mark: guess counter maintained", "1 mark: number of guesses output on success", "1 mark: secret number output on failure"],
         "a game in which the guess 150 is rejected and the number is found", 2,
         "```python\nimport random\nSecret = random.randint(1, 100)\nGoes = 0\nFound = False\nwhile Goes < 7 and not Found:\n    G = int(input('Guess: '))\n    if G < 1 or G > 100:\n"
         "        print('Out of range')\n        continue\n    Goes += 1\n    if G > Secret: print('Too high')\n    elif G < Secret: print('Too low')\n    else:\n        print('Correct')\n"
         "        Found = True\nprint('Guesses:', Goes) if Found else print('It was', Secret)\n```"),
    task("PR-07", "Binary to denary",
         "Write a program that inputs a binary number as a string, checks that it contains only 0s and 1s and is 1 to 16 characters long (re-prompting if not), "
         "and outputs its denary value. Do not use built-in conversion functions such as int(s, 2).",
         ["1 mark: string input", "1 mark: length check 1 to 16", "1 mark: each character checked to be 0 or 1", "1 mark: re-prompt loop until valid",
          "1 mark: total initialised to 0", "1 mark: loop over the bits", "1 mark: place values (powers of 2) calculated correctly", "1 mark: bit value multiplied by / added for place value",
          "1 mark: processing order consistent (left to right with doubling, or right to left with powers)", "1 mark: total accumulated", "1 mark: result output",
          "1 mark: built-in conversion not used and correct for 1111111111111111 (65535)"],
         "the program being run with 10201 then 101101", 2,
         "```python\ndef Valid(S):\n    return 1 <= len(S) <= 16 and all(C in '01' for C in S)\nB = input('Binary: ')\nwhile not Valid(B):\n    B = input('Invalid, try again: ')\n"
         "Total = 0\nfor C in B:\n    Total = Total * 2 + (1 if C == '1' else 0)\nprint(Total)\n```"),
    task("PR-08", "Palindromes",
         "Write a program that inputs a sentence and outputs whether it is a palindrome, ignoring spaces, punctuation and case (e.g. 'Never odd or even' is a "
         "palindrome). Do not use slicing with a negative step or the reversed function.",
         ["1 mark: sentence input", "1 mark: loop through characters", "1 mark: only letters (and digits) kept", "1 mark: converted to one case",
          "1 mark: cleaned string built up", "1 mark: two indexes (start and end) or a reversed copy built with a loop", "1 mark: characters compared pairwise",
          "1 mark: loop stops at the middle / mismatch ends the check", "1 mark: flag / result variable", "1 mark: palindrome message", "1 mark: not palindrome message",
          "1 mark: works for an empty or one-letter sentence"],
         "the program being run with Never odd or even", 3,
         "```python\nS = input('Sentence: ')\nClean = ''\nfor C in S:\n    if C.isalnum():\n        Clean += C.lower()\nI, J = 0, len(Clean) - 1\nPal = True\nwhile I < J and Pal:\n"
         "    if Clean[I] != Clean[J]:\n        Pal = False\n    I += 1\n    J -= 1\nprint('Palindrome' if Pal else 'Not a palindrome')\n```"),
    task("PR-09", "Exam statistics",
         "Write a program that inputs exam marks (whole numbers 0-100) until the user enters −1, then outputs the number of marks, the mean to one decimal place, "
         "the highest and lowest marks, and how many marks were 70 or more. Marks outside 0-100 (other than −1) are rejected.",
         ["1 mark: loop until −1 entered", "1 mark: marks input as integers", "1 mark: out-of-range marks rejected with a message", "1 mark: count of valid marks",
          "1 mark: running total", "1 mark: highest updated", "1 mark: lowest updated", "1 mark: highest / lowest initialised correctly (first mark, or −1 / 101)",
          "1 mark: count of marks >= 70", "1 mark: mean calculated after the loop", "1 mark: mean rounded / formatted to 1 d.p.", "1 mark: no division by zero if no marks are entered"],
         "the program being run with 55, 102, 80, 70, −1", 2,
         "```python\nCount = Total = High70 = 0\nHigh, Low = -1, 101\nM = int(input('Mark: '))\nwhile M != -1:\n    if 0 <= M <= 100:\n        Count += 1\n        Total += M\n"
         "        High, Low = max(High, M), min(Low, M)\n        if M >= 70: High70 += 1\n    else:\n        print('Invalid')\n    M = int(input('Mark: '))\nif Count:\n"
         "    print(Count, round(Total / Count, 1), High, Low, High70)\nelse:\n    print('No marks')\n```"),
    task("PR-10", "Rock, paper, scissors",
         "Write a program that plays rock, paper, scissors against the computer until either side has won 3 rounds. The user enters R, P or S (any other input "
         "is rejected); the computer chooses at random. After each round output both choices and the winner; at the end output the overall winner.",
         ["1 mark: loop until a side has 3 wins", "1 mark: user choice input and validated as R, P or S", "1 mark: computer choice made at random from the three",
          "1 mark: both choices output", "1 mark: draw detected", "1 mark: all three user-win cases correct", "1 mark: computer-win cases correct (otherwise)",
          "1 mark: user score incremented on a user win", "1 mark: computer score incremented on a computer win", "1 mark: round result output",
          "1 mark: overall winner output", "1 mark: lower-case input accepted / converted"],
         "a complete game", 2,
         "```python\nimport random\nBeats = {'R': 'S', 'P': 'R', 'S': 'P'}\nYou = Cpu = 0\nwhile You < 3 and Cpu < 3:\n    U = input('R, P or S: ').upper()\n    if U not in Beats:\n"
         "        print('Invalid')\n        continue\n    C = random.choice('RPS')\n    print('You', U, 'Computer', C)\n    if U == C: print('Draw')\n    elif Beats[U] == C:\n"
         "        You += 1; print('You win the round')\n    else:\n        Cpu += 1; print('Computer wins the round')\nprint('You win!' if You == 3 else 'Computer wins!')\n```"),
    task("PR-11", "Times-table tester",
         "Write a program that asks 10 random multiplication questions using numbers from 2 to 12, tells the user after each whether they were right (giving the "
         "correct answer if not), and finally outputs the score out of 10 and a list of the questions answered wrongly. Non-numeric answers count as wrong.",
         ["1 mark: loop of exactly 10 questions", "1 mark: two random numbers 2-12 each time", "1 mark: question displayed", "1 mark: answer input",
          "1 mark: non-numeric answers handled without crashing (exception handling / isdigit)", "1 mark: answer compared with the product", "1 mark: right message",
          "1 mark: wrong message with the correct answer", "1 mark: score incremented when right", "1 mark: wrong questions stored", "1 mark: score output out of 10",
          "1 mark: wrong questions output at the end"],
         "a run in which at least one answer is wrong, including one non-numeric answer", 2,
         "```python\nimport random\nScore = 0\nWrong = []\nfor Q in range(10):\n    A, B = random.randint(2, 12), random.randint(2, 12)\n    Ans = input(f'{A} x {B} = ')\n"
         "    if Ans.strip().lstrip('-').isdigit() and int(Ans) == A * B:\n        Score += 1; print('Correct')\n    else:\n        print('Wrong, it is', A * B)\n"
         "        Wrong.append(f'{A} x {B}')\nprint(Score, '/ 10')\nprint('Wrong:', Wrong)\n```"),
    task("PR-12", "Anagram checker",
         "Write a program that inputs two words and outputs whether they are anagrams of each other (the same letters in a different order, ignoring case). "
         "Use a list or dictionary of letter counts rather than sorting. Words containing anything other than letters are rejected and re-entered.",
         ["1 mark: two words input", "1 mark: validation that each contains only letters, with re-entry", "1 mark: case ignored", "1 mark: letter-count structure created (26 zeros / dictionary)",
          "1 mark: counts increased for the first word", "1 mark: counts decreased (or separately counted) for the second word", "1 mark: index / key derived from the letter correctly",
          "1 mark: counts compared / checked all zero", "1 mark: anagram message", "1 mark: not an anagram message", "1 mark: identical words handled as the question requires",
          "1 mark: sorting not used"],
         "the program being run with Listen and Silent", 3,
         "```python\ndef GetWord(P):\n    W = input(P)\n    while not W.isalpha():\n        W = input('Letters only: ')\n    return W.lower()\nA, B = GetWord('First: '), GetWord('Second: ')\n"
         "Counts = [0] * 26\nfor C in A: Counts[ord(C) - 97] += 1\nfor C in B: Counts[ord(C) - 97] -= 1\nprint('Anagrams' if all(N == 0 for N in Counts) else 'Not anagrams')\n```"),
]
