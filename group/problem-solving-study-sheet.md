# Problem Solving

This is the next entry in the agreed fixed-order running study pack, following Introduction to Computer Science, Elementary Mathematics I, Elementary Mathematics II, and Communication in English I. It is general first-year revision material, not a claim about an institution-specific syllabus or assessment.

## 1. Understanding a problem

**Problem solving** is the process of understanding a task, designing a method that produces the required result, checking that method, and expressing it so a person or computer can carry it out.

A reliable workflow:
1. **Understand:** restate the goal; identify available information, constraints, assumptions, and exceptional cases.
2. **Specify:** list inputs, required outputs, and any rules linking them.
3. **Decompose:** divide the task into smaller parts with clear responsibilities.
4. **Design:** choose steps and decisions; write pseudocode or draw a flowchart.
5. **Desk-check:** trace sample values by hand, including boundaries and each decision path.
6. **Implement and test:** translate the design into a programming language if required, then compare actual results with expected results.
7. **Improve:** correct errors, simplify where appropriate, and document purpose and assumptions.

Solve the stated problem, not a similar one. Check value ranges, units, invalid inputs, empty cases, and what should happen when no valid result exists.

## 2. Algorithms

An **algorithm** is a finite, ordered, unambiguous set of steps for solving a problem or class of problems. A **program** is an implementation of an algorithm in a programming language that a computer can execute. One algorithm may be expressed in many languages.

A good algorithm has:
- **Input:** zero or more clearly defined values.
- **Output:** one or more useful results.
- **Definiteness:** each step has a clear interpretation.
- **Finiteness:** it finishes after a finite number of steps for intended inputs.
- **Effectiveness:** each step is basic enough to carry out.
- **Correctness:** it meets the specification for all inputs covered by it.

Algorithms can be described in plain language, pseudocode, or flowcharts. A description must make sequence, choices, repetition, and stopping conditions clear.

A **trace table** records variable and output values as the algorithm runs. Use columns for important variables and rows for steps or loop passes. Tracing helps catch faulty updates, wrong branches, and loops that fail to stop.

## 3. Decomposition and design

**Problem decomposition** divides a complex task into smaller parts that can be understood, designed, and checked separately. For example, a result-reporting task may have parts for input validation, calculation, classification, and output.

- **Top-down design:** start with the whole task and repeatedly split it into simpler sub-tasks.
- **Stepwise refinement:** replace a broad instruction with precise steps until each is implementable.
- **Abstraction:** focus on what matters at the current level and temporarily ignore irrelevant detail.
- **Module:** a named, relatively self-contained part of a solution with a clear purpose and defined inputs and outputs.

Good decomposition avoids needless duplication and makes testing easier. Keep module responsibilities and interfaces clear; excessive dependence between parts makes change and testing harder.

## 4. Flowcharts

A **flowchart** is a diagram that shows an algorithm’s order and control flow. Use these common symbols consistently:

| Shape | Meaning |
|---|---|
| Oval or rounded terminal | Start or end |
| Rectangle | Process, calculation, or assignment |
| Parallelogram | Input or output |
| Diamond | Decision; outgoing paths are labelled e.g. Yes/No or True/False |
| Arrow | Direction of control flow |
| Small circle | Connector between separated chart sections |

**Conventions:** show a clear start and end; connect steps with arrows; make direction easy to follow (often top-to-bottom or left-to-right); label every decision branch; avoid crossing lines where possible; and ensure every path has a valid next step or ends. A loop has a return arrow to an earlier step. A connector helps keep a large diagram readable without changing its logic.

## 5. Pseudocode

**Pseudocode** describes an algorithm in a structured, language-independent way. It resembles program logic but does not require the exact punctuation or keywords of a particular programming language.

```text
START
    INPUT value
    total ← value + 1
    OUTPUT total
END
```

Memorable conventions:
- Write `INPUT` and `OUTPUT` explicitly.
- `←` means assignment: store the right-hand value in the variable on the left. Thus `total ← total + value` updates `total`; it is not an algebraic equality.
- Use comparison operators (`=`, `≠`, `<`, `≤`, `>`, `≥`) in conditions; programming-language spellings can differ.
- Indent blocks consistently and close them clearly with matching words such as `ENDIF` and `ENDWHILE`.
- Use meaningful variable names and initialize values before using them.

### Selection and loops

```text
IF condition THEN
    action
ELSE
    alternative_action
ENDIF
```
`ELSE` is optional; one branch is selected according to the condition.

```text
WHILE condition DO
    actions
ENDWHILE
```
`WHILE` tests before each pass, so its body can run zero times. The loop must make its condition false eventually unless indefinite repetition is intended.

```text
REPEAT
    actions
UNTIL condition
```
`REPEAT ... UNTIL` tests after the body, so the body runs at least once; it stops when the condition becomes true. Do not confuse its stopping condition with that of `WHILE`.

```text
FOR count ← start TO finish
    actions
ENDFOR
```
A counter-controlled loop is useful when the repetition range is known. State whether the final value is included if the convention is unclear.

### Example: sum n input values

```text
START
    INPUT n
    sum ← 0
    FOR i ← 1 TO n
        INPUT value
        sum ← sum + value
    ENDFOR
    OUTPUT sum
END
```
This assumes `n` is a positive integer. If zero or invalid values are allowed, specify how they are handled. Initializing `sum` to zero is essential; otherwise its starting value is unknown.

## 6. Logic and Boolean conditions

A **proposition** is a statement with one truth value: True (T) or False (F). A **Boolean variable** stores one of those values. Conditions in algorithms are evaluated as true or false to control a decision or loop.

For propositions `P` and `Q`:
- `NOT P` (¬P) reverses P’s truth value.
- `P AND Q` (P ∧ Q) is true only when both are true.
- `P OR Q` (P ∨ Q) is true when at least one is true; this is inclusive OR.
- `P XOR Q` is true when exactly one is true.
- `P → Q` (“if P, then Q”) is false only when P is true and Q is false.
- `P ↔ Q` is true when P and Q have the same value.

| P | Q | NOT P | P AND Q | P OR Q | P XOR Q | P → Q | P ↔ Q |
|---|---|---|---|---|---|---|---|
| T | T | F | T | T | F | T | T |
| T | F | F | F | T | T | F | F |
| F | T | T | F | T | T | T | F |
| F | F | T | F | F | F | T | T |

For `n` independent propositions a truth table has `2ⁿ` rows. With two propositions, list all four combinations so none is missed.

Useful rules:
- **De Morgan’s laws:** `NOT (P AND Q)` = `(NOT P) OR (NOT Q)`; `NOT (P OR Q)` = `(NOT P) AND (NOT Q)`. When negating a compound condition, negate each part and switch AND/OR.
- Parentheses make grouping explicit. A common precedence convention is `NOT`, then `AND`, then `OR`; use parentheses instead of relying on memory when clarity matters.
- `P OR NOT P` is always true (a **tautology**); `P AND NOT P` is always false (a **contradiction**).
- `age ≥ 18 AND has_ID` requires both conditions; with OR, either condition can make the whole expression true.
- Check boundaries: `>` excludes equality; `≥` includes it.

## 7. Testing and common errors

A **test case** is a selected input paired with an expected result. Use ordinary examples, boundary values (smallest/largest allowed), and invalid or unusual values where permitted. For a decision, test each branch. For a loop, check zero passes when possible, one pass, and multiple passes.

Common errors to look for:
- an accumulator or counter is uninitialized or starts with the wrong value;
- an off-by-one error from an unclear loop range or end-point convention;
- a loop condition never becomes false or becomes false too early;
- `OR` is used where both conditions must hold, or `AND` where either is enough;
- a compound condition is negated without switching AND and OR;
- assignment is confused with comparison;
- empty/invalid input or division by zero is not considered;
- only the intended path is traced instead of every decision branch.

## 8. Likely revision topics

Be ready to define an algorithm and its properties; identify inputs, outputs, assumptions, and subproblems; decompose a task into modules; write and trace pseudocode with sequence, selection, and loops; draw or interpret flowchart symbols and decision paths; build truth tables; negate compound conditions with De Morgan’s laws; trace variable values; and select boundary and branch test cases. These are general revision prompts, not a prediction of any institution’s exam paper or grading.

## 9. Practice: 10 short questions with model answers

1. **Define an algorithm and name four properties of a good one.**  
   **Answer:** A finite, ordered method for solving a problem; it should have clear input/output, unambiguous steps, terminate, and produce correct results.

2. **State the input and output for finding the average of three marks.**  
   **Answer:** Inputs are the three marks; output is `(mark1 + mark2 + mark3) / 3`, subject to the allowed mark range.

3. **Name the flowchart shapes for a decision, calculation, and input/output.**  
   **Answer:** Diamond; rectangle; parallelogram.

4. **What does `count ← count + 1` mean?**  
   **Answer:** Add one to the current value of `count` and store the result back in `count`.

5. **Give one key difference between `WHILE` and `REPEAT ... UNTIL`.**  
   **Answer:** `WHILE` tests before its body and may run zero times; `REPEAT ... UNTIL` tests after and runs at least once.

6. **How many rows are needed for three independent propositions in a truth table?**  
   **Answer:** `2³ = 8` rows.

7. **Evaluate `P AND Q` and `P OR Q` when P is False and Q is True.**  
   **Answer:** `P AND Q` is False; `P OR Q` is True.

8. **Rewrite `NOT (P OR Q)` using De Morgan’s law.**  
   **Answer:** `(NOT P) AND (NOT Q)`.

9. **A loop processes values 1 through 5 inclusively. How many passes should it make, and what error should be checked?**  
   **Answer:** Five passes; check for an off-by-one error that skips 5 or processes an extra value.

10. **Give two useful test cases for a program accepting an integer from 1 to 100 inclusive.**  
    **Answer:** Test the boundary values 1 and 100; also try an invalid value such as 0 or 101 if invalid-input handling is specified.
