"""Paper 1 Sections C and D practice questions on the site's own skeleton programs (bank/skeletons.py):
TH Treasure Hunt and PD Parcel Depot.  Section C (kind "skelc") asks about the code; Section D (kind "skeld") asks for
changes, marked point by point with marks for the test evidence, as AQA does."""
from gen.model import Q, P


def c(qid, group, title, text, marks, ms, d=2):
    return Q(qid, "skeleton", kind="skelc", group=group, title=title, parts=[P(text, marks, ms, d=d)])


def dtask(qid, group, title, text, points, test, d=3):
    marks = len(points) + 1
    return Q(qid, "skeleton", kind="skeld", group=group, title=title, parts=[
        P(text + "<br><b>Evidence that you need to provide:</b> your PROGRAM SOURCE CODE for every subroutine you changed or added, and SCREEN CAPTURE(S) "
          "showing " + test + ".", marks, points + ["1 mark: screen capture(s) showing the requested test with the correct result"], d=d, lines=16)])


QUESTIONS = [
    # ================================================================== TH Section C
    c("THC-01", "TH", "Identifiers", "State the name of a class in the Treasure Hunt program that inherits from another class, and the name of the class it inherits from.", 1,
      ["TrapCell inherits from Cell (both needed)"], 1),
    c("THC-02", "TH", "Overriding", "Name two methods that are overridden in the subclass of <b>Cell</b>, and explain what overriding means.", 3,
      ["Dig", "GetSymbol", "Overriding: the subclass provides its own version of a method with the same name (and parameters) as one in the base class, which replaces it for objects of the subclass"], 2),
    c("THC-03", "TH", "Private attributes", "In class <b>Grid</b>, the attributes have names starting with two underscores, for example `__Cells`. Explain why.", 2,
      ["They are private: they can only be accessed from inside the class", "So other code must use Grid's methods (encapsulation), preventing accidental or invalid changes"], 2),
    c("THC-04", "TH", "Protected attributes", "In class <b>Cell</b>, `_HasTreasure` and `_Dug` start with a single underscore. Explain why they were not made private (two underscores).", 2,
      ["TrapCell needs to access / change _Dug (in Dig and GetSymbol)", "A single underscore marks them as protected: available to subclasses; a double underscore would be name-mangled so TrapCell could not use it"], 3),
    c("THC-05", "TH", "Local variables", "Identify one local variable in the subroutine <b>ShowHighScores</b>.", 1, ["Scores / ScoreFile / Line / Parts / Count / Index / Name / Score (any one)"], 1),
    c("THC-06", "TH", "A constant", "Identify one named constant in the program and explain why using it makes the program easier to change.", 2,
      ["GRID_SIZE / MAX_DIGS / HIGH_SCORE_FILE", "The value is set in one place, so changing it there changes it everywhere it is used"], 1),
    c("THC-07", "TH", "The distance", "Describe how <b>DistanceToNearest</b> calculates the value it returns, and state what it returns when every treasure has been found.", 3,
      ["For each treasure location that has not been dug, the distance is |row difference| + |column difference|", "The smallest such distance is kept (Nearest updated when smaller)",
       "Returns −1 if all treasures have been dug"], 2),
    c("THC-08", "TH", "Exception handling", "Explain the purpose of the `try` and `except` in the method `__GetCoordinate`, and what happens if the user enters 9.", 3,
      ["int() raises ValueError if the input is not a whole number; except catches it so the program does not crash and shows a message",
       "9 is a valid integer so no exception, but it is out of range (≥ grid size)", "So the while loop repeats and asks again until a value 0-5 is entered"], 3),
    c("THC-09", "TH", "Sorting the high scores", "Name the sorting algorithm used in <b>ShowHighScores</b> and state the order the scores are sorted into.", 2,
      ["Bubble sort", "Descending order of score (highest first)"], 1),
    c("THC-10", "TH", "Placing treasure", "Explain why the treasure is placed using a `while` loop rather than a `for` loop that runs three times.", 2,
      ["A random location may already have treasure", "The loop repeats until the required number of different locations has been found, so a fixed number of iterations would not guarantee 3 treasures"], 2),
    c("THC-11", "TH", "Traps and treasure", "Explain why a trap can never be placed on a square that holds treasure.", 2,
      ["The trap loop checks `not ... HasTreasure()` before replacing the cell", "Replacing a treasure cell with a new TrapCell would destroy the treasure (the treasure would be lost but still listed in __TreasureLocations)"], 3),
    c("THC-12", "TH", "File handling", "Explain why the high-score file is opened with mode \"a\" in <b>SaveScore</b> and what would happen if \"w\" were used.", 2,
      ["\"a\" appends the new score to the end of the file, keeping earlier scores", "\"w\" would overwrite the file, so only the latest score would be kept"], 1),
    c("THC-13", "TH", "Scoring", "A player finds treasure on their first dig. State how many points they score and show how you worked it out.", 2,
      ["DigsLeft is reduced from 10 to 9 before scoring", "10 × (9 + 1) = 100 points"], 2),
    c("THC-14", "TH", "Composition", "Explain the relationship between <b>Grid</b> and <b>Cell</b>, and why it is described as composition rather than aggregation.", 2,
      ["A Grid contains Cell objects (has-a relationship)", "The cells are created by the Grid and cannot exist without it: they are destroyed with it (composition)"], 4),
    c("THC-15", "TH", "Isinstance", "Explain what `isinstance(self.__Cells[Row][Column], TrapCell)` does in <b>IsTrap</b>.", 1,
      ["Returns True if the cell object is a TrapCell (an instance of that class), otherwise False"], 2),
    # ================================================================== TH Section D
    dtask("THD-01", "TH", "Validate the player's name",
          "Change <b>Main</b> so that the player's name must be 1 to 10 characters long and contain no commas. If the name is invalid an error message is "
          "displayed and the name is entered again.",
          ["1 mark: loop around the name input", "1 mark: length test 1 to 10", "1 mark: comma test", "1 mark: error message for an invalid name", "1 mark: loop ends only on a valid name"],
          "a name containing a comma being rejected and then a valid name accepted", 2),
    dtask("THD-02", "TH", "Show the number of moves",
          "Change the program so that, at the end of a game, the message also shows how many digs the player used (traps count as three digs) and the score "
          "saved in the file is followed by the number of digs used, e.g. `Ada,190,6`. <b>ShowHighScores</b> must still work.",
          ["1 mark: digs used calculated (MAX_DIGS − DigsLeft, or a counter)", "1 mark: digs used shown in the end-of-game message", "1 mark: SaveScore takes an extra parameter",
           "1 mark: the value written to the file after a comma", "1 mark: Play passes the value to SaveScore", "1 mark: ShowHighScores still reads name and score correctly (uses Parts[0] and Parts[1])"],
          "a complete game followed by option 2", 3),
    dtask("THD-03", "TH", "A hint option",
          "Add a hint option. At the start of a turn the player may enter H instead of a row; a hint costs 2 digs and displays the row of one undiscovered "
          "treasure. A hint is not allowed if the player has fewer than 3 digs left.",
          ["1 mark: input read as a string before converting to a row", "1 mark: H (or h) detected", "1 mark: check that at least 3 digs are left, with a message if not",
           "1 mark: DigsLeft reduced by 2", "1 mark: new Grid method to get an undiscovered treasure", "1 mark: method returns / finds the row of a treasure not yet dug",
           "1 mark: row displayed to the player", "1 mark: normal coordinate input still works when H is not entered"],
          "a hint being used, and a hint being refused when fewer than 3 digs are left", 4),
    dtask("THD-04", "TH", "A bonus cell",
          "Create a new class <b>BonusCell</b> that inherits from <b>Cell</b>. Digging a bonus cell gives the player 3 extra digs. It is shown as `+` once dug "
          "(or when revealed). Change <b>Grid</b> so one bonus cell is placed at random on a square with no treasure and no trap, and change <b>Game</b> so the "
          "extra digs are added.",
          ["1 mark: class BonusCell inherits from Cell", "1 mark: constructor calls the base constructor", "1 mark: Dig overridden: sets _Dug and returns False",
           "1 mark: GetSymbol overridden: '+' when dug or revealed, '.' otherwise", "1 mark: Grid places exactly one BonusCell in a loop", "1 mark: placement avoids treasure and traps",
           "1 mark: Grid method IsBonus (or similar) using isinstance", "1 mark: PlayTurn checks for a bonus cell before the treasure test", "1 mark: DigsLeft increased by 3 with a message",
           "1 mark: a bonus cell already dug does not give digs again"],
          "the grid revealed (with a fixed seed or temporary display) and the bonus cell being dug", 4),
    dtask("THD-05", "TH", "Save and load a game",
          "Add a menu option 4 that loads a game saved in <i>save.txt</i>, and allow the player to enter S instead of a row to save the current game and end it. "
          "The file must hold the player's name, score, digs left, treasures found and, for every cell, whether it holds treasure, is a trap and has been dug.",
          ["1 mark: S detected at the row prompt", "1 mark: file opened for writing", "1 mark: name, score, digs left and found written", "1 mark: every cell written (loop over rows and columns)",
           "1 mark: cell type and dug state written in a format that can be read back", "1 mark: the game ends after saving", "1 mark: menu option 4 added",
           "1 mark: file read back and the attributes restored", "1 mark: cells recreated as Cell or TrapCell with the right state", "1 mark: treasure locations rebuilt",
           "1 mark: loaded game continues correctly", "1 mark: missing file handled with a message"],
          "a game being saved after two digs, then loaded and continued", 5),
    dtask("THD-06", "TH", "Variable grid size",
          "Change the program so that before each game the player chooses a grid size from 4 to 9 (validated). The number of treasures is the grid size "
          "divided by 2 (rounded down) and the number of traps is the grid size − 4. The game ends when all treasures are found.",
          ["1 mark: size input with validation loop 4 to 9", "1 mark: size passed to Game", "1 mark: Grid created with the chosen size", "1 mark: treasures = size // 2",
           "1 mark: traps = size − 4", "1 mark: number of treasures stored in Game", "1 mark: Play loop uses the stored number instead of 3", "1 mark: works for size 4 (0 traps) without an infinite loop"],
          "a game with grid size 4", 3),
    dtask("THD-07", "TH", "Top five without duplicates",
          "Change <b>ShowHighScores</b> so that each player's name appears at most once in the top five, showing their best score.",
          ["1 mark: structure to keep each player's best score (dictionary or list check)", "1 mark: new name added", "1 mark: existing name updated only when the score is higher",
           "1 mark: sorted by score descending", "1 mark: at most five lines output", "1 mark: names and scores output correctly"],
          "a file in which one player has three scores", 3),
    # ================================================================== PD Section C
    c("PDC-01", "PD", "Class variable", "In class <b>Parcel</b>, `NextNumber` is declared outside any method. Explain the purpose of `NextNumber` and why it belongs to the class rather than to each object.", 3,
      ["It gives each new parcel the next ID number (P001, P002 ...)", "It is a class (static) variable shared by every Parcel object", "If it belonged to each object every parcel would start at 1 and IDs would not be unique"], 3),
    c("PDC-02", "PD", "zfill", "State the parcel ID given to the 7th parcel created and explain the role of `zfill(3)`.", 2,
      ["P007", "zfill pads the number string with leading zeros to 3 characters"], 1),
    c("PDC-03", "PD", "Circular queue", "Explain how the expression `(self.__Rear + 1) % self.__Capacity` in <b>Enqueue</b> makes the queue circular.", 2,
      ["It adds 1 to the rear pointer", "When the pointer reaches the capacity, MOD makes it wrap round to 0, so space freed at the front of the array is reused"], 2),
    c("PDC-04", "PD", "Initial values", "Explain why `__Rear` is initialised to −1 rather than 0.", 1, ["So that the first Enqueue increments it to 0 and stores the first item at index 0"], 2),
    c("PDC-05", "PD", "Full and empty", "Explain why <b>ParcelQueue</b> keeps a `__Size` attribute instead of comparing the front and rear pointers to decide whether it is full or empty.", 2,
      ["In a circular queue the pointers are in the same relative positions when the queue is full and when it is empty", "So a count is needed to tell the two apart"], 4),
    c("PDC-06", "PD", "Stacks", "Identify the data structure that the list `__Load` in class <b>Van</b> is used as, and the methods that act as its push and pop operations.", 3,
      ["A stack (last in, first out)", "LoadParcel (append) acts as push", "DeliverParcel (pop) acts as pop"], 2),
    c("PDC-07", "PD", "Weight limit", "State the two conditions that must both be true for <b>CanLoad</b> to return `True`.", 2,
      ["The van holds fewer parcels than its capacity (5)", "The total weight plus the new parcel's weight is at most 60 kg"], 1),
    c("PDC-08", "PD", "A magic number", "The value 60 in <b>CanLoad</b> is written as a literal. Explain why it would be better as a constant and suggest a name for it.", 2,
      ["It is easier to find / change in one place, and its meaning is clear", "e.g. MAX_VAN_WEIGHT = 60 declared with the other constants"], 1),
    c("PDC-09", "PD", "Re-queuing", "In <b>__LoadVans</b>, a parcel that does not fit in a van is put back with `Enqueue`. Explain the effect this has on the order of the queue.", 2,
      ["The parcel goes to the rear of the queue, not back to the front", "So it loses its place: parcels that arrived later will be loaded before it"], 3),
    c("PDC-10", "PD", "Private methods", "Explain why `__ParcelsArrive`, `__LoadVans` and `__Deliver` are private methods while `RunStep` is public.", 2,
      ["The three methods are only used inside Depot, as steps of RunStep (information hiding)", "Code outside the class only needs to call RunStep, so it cannot call the steps in the wrong order"], 3),
    c("PDC-11", "PD", "Delivery timing", "State the time steps on which parcels are delivered in a run of 10 steps, and explain how the program decides this.", 2,
      ["Steps 3, 6 and 9", "__Time % 3 == 0 is checked (time is a multiple of 3)"], 1),
    c("PDC-12", "PD", "Seeds", "Explain why the program asks for a seed and calls `random.seed`.", 2,
      ["The same seed produces the same sequence of random numbers", "So a run can be repeated exactly, e.g. for testing or comparing changes"], 2),
    c("PDC-13", "PD", "Express parcels", "Describe how the program decides whether a new parcel is an express parcel, and state the probability that a parcel is express.", 2,
      ["random.randint(1, 10) == 1 is passed as the Express argument", "Probability 1/10 (0.1)"], 2),
    c("PDC-14", "PD", "Input validation", "Explain how <b>GetNumberOfSteps</b> deals with an input of `abc` and with an input of `0`.", 2,
      ["abc: isdigit() is False so Steps stays 0 and the loop asks again", "0: is a digit but Steps < 1 so the loop condition is still true and it asks again"], 2),
    c("PDC-15", "PD", "Aggregation", "Describe the relationship between <b>Depot</b> and <b>Van</b>, and the relationship between <b>Van</b> and <b>Parcel</b>.", 2,
      ["Depot has Vans: composition (the depot creates its vans and they do not exist without it)", "Van holds Parcels: aggregation (parcels exist independently and are moved between queue and van)"], 4),
    # ================================================================== PD Section D
    dtask("PDD-01", "PD", "Validate the seed",
          "Change <b>Main</b> so that the seed, if one is entered, must be a whole number from 1 to 9999. An invalid seed gives an error message and the user is asked again.",
          ["1 mark: loop around the seed input", "1 mark: empty input still allowed (no seed)", "1 mark: digits-only / integer conversion check", "1 mark: range 1 to 9999 checked",
           "1 mark: error message and re-entry for an invalid seed"],
          "the seed 0 being rejected and then the seed 42 accepted", 2),
    dtask("PDD-02", "PD", "Express parcels jump the queue",
          "Change <b>ParcelQueue</b> and <b>__ParcelsArrive</b> so that an express parcel is placed at the front of the queue instead of the rear. Add a method "
          "<b>EnqueueFront</b> to <b>ParcelQueue</b>.",
          ["1 mark: method EnqueueFront with a parameter", "1 mark: full queue rejected (returns False)", "1 mark: front pointer decremented", "1 mark: wraps round when it goes below 0 (MOD / test)",
           "1 mark: item stored at the new front", "1 mark: size incremented", "1 mark: __ParcelsArrive calls EnqueueFront for express parcels and Enqueue otherwise"],
          "a run (with a seed) in which an express parcel arrives and is loaded before parcels already waiting", 4),
    dtask("PDD-03", "PD", "Busiest step statistics",
          "Change the program so that the summary also shows the largest number of parcels that were waiting in the queue at the end of any step, and the "
          "step at which it first happened.",
          ["1 mark: attributes for the largest size and its step initialised in the constructor", "1 mark: queue size checked at the end of every RunStep",
           "1 mark: values updated only when the size is larger (first occurrence kept)", "1 mark: Summary outputs both values", "1 mark: values correct for a run"],
          "a run of 20 steps with the seed 7", 2),
    dtask("PDD-04", "PD", "A third, larger van",
          "Create a class <b>LargeVan</b> that inherits from <b>Van</b>. A large van carries up to 8 parcels and 100 kg. Change <b>Depot</b> so that it has the two "
          "ordinary vans and one large van called Van3, and give the depot's constants sensible names.",
          ["1 mark: class LargeVan inherits from Van", "1 mark: constructor calls the base constructor with capacity 8", "1 mark: weight limit stored as an attribute / constant (not a literal)",
           "1 mark: CanLoad overridden (or Van changed to use a weight attribute) to allow 100 kg", "1 mark: Depot creates Van3 as a LargeVan", "1 mark: ordinary vans keep the 60 kg limit",
           "1 mark: constants named for the large van capacity and weight", "1 mark: Summary reports all three vans"],
          "a run of 15 steps with the seed 3 showing Van3 in the summary", 4),
    dtask("PDD-05", "PD", "Log deliveries to a file",
          "Change the program so that every delivered parcel is written to the text file <i>deliveries.txt</i> as one line: time step, van name, parcel ID, weight "
          "and whether it was express, separated by commas. The file is emptied at the start of each run. Add a menu at the start: 1 run a simulation, 2 show "
          "the total weight delivered by each van from the file, 3 quit.",
          ["1 mark: file created / emptied at the start of a run", "1 mark: line appended for each delivery", "1 mark: all five values in the right order with commas",
           "1 mark: Express written as text (e.g. Y/N or True/False)", "1 mark: menu loop with options 1-3", "1 mark: option 1 runs the existing simulation",
           "1 mark: option 2 reads every line of the file", "1 mark: lines split and weight converted to a number", "1 mark: totals kept per van (dictionary / list)",
           "1 mark: totals output", "1 mark: missing file handled with a message"],
          "a run of 12 steps followed by option 2", 5),
    dtask("PDD-06", "PD", "Rejected parcels are retried",
          "Change the program so that parcels turned away because the queue is full are kept in a list and tried again at the start of the next step, before "
          "new parcels arrive. A parcel turned away three times is returned to the sender and counted separately in the summary.",
          ["1 mark: list of turned-away parcels stored in Depot", "1 mark: a count of attempts kept for each parcel (attribute or dictionary)",
           "1 mark: retries happen before new arrivals each step", "1 mark: parcels that now fit are enqueued and removed from the list",
           "1 mark: attempts incremented when a retry fails", "1 mark: parcel returned after three failed attempts", "1 mark: returned parcels counted", "1 mark: Summary shows the returned count",
           "1 mark: list modified safely while looping (copy / new list)"],
          "a run with a small queue capacity (e.g. QUEUE_CAPACITY = 2) in which a parcel is returned to the sender", 5),
    dtask("PDD-07", "PD", "Choose the lightest van",
          "Change <b>__LoadVans</b> so that each parcel at the front of the queue is loaded onto whichever van that can take it currently has the lowest total "
          "weight. Loading stops when no van can take the parcel at the front. Add any methods you need to <b>Van</b>.",
          ["1 mark: Van method returning its total weight", "1 mark: loop while the queue is not empty", "1 mark: front parcel removed (or examined)", "1 mark: every van checked with CanLoad",
           "1 mark: van with the lowest weight among those that can load it chosen", "1 mark: parcel loaded onto that van", "1 mark: if no van can take it, it is returned to the front of the queue and loading stops"],
          "a run of 10 steps with the seed 11", 4),
]
