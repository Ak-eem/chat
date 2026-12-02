# Programming Fundamentals — Study Sheet

This is a general first-year revision guide to core programming ideas. Examples use Python and JavaScript; names, syntax, and runtime details may differ between languages. It is not an institution-specific syllabus or exam-format claim.

## 1. Programs, variables, and assignment

A **program** is a set of instructions written in a language that a computer can execute. A **variable** is a name used to refer to a value so a program can read it, use it, or assign another value to it. Assignment stores or binds a value; it is not the same thing as mathematical equality. In both examples, `=` assigns, while comparisons use a different operator.

```python
student = "Ada"
score = 12
score = score + 3       # read the old value, add 3, assign the result
print(student, score)   # Ada 15
```

```javascript
let student = "Ada";
let score = 12;
score = score + 3;
console.log(student, score); // Ada 15
```

Use descriptive names such as `total_price` or `studentName`; avoid names that obscure meaning. Identifiers are generally case-sensitive (`score` and `Score` are different names). In JavaScript, `let` declares a reassigned binding, while `const` declares a binding that cannot be reassigned. A `const` array or object can still have its contents mutated. Python does not use `let`/`const` declarations.

## 2. Data types and values

A **data type** describes the kind of value and the operations that make sense for it. Common beginner-level types include:

- **Integer:** whole numbers, such as `7` or `-2`.
- **Floating-point number:** a number with a fractional part, such as `3.5`. Binary floating point can represent some decimal fractions approximately.
- **String:** text, usually written in quotes, such as `hello`.
- **Boolean:** either true or false; Python spells these `True` and `False`, JavaScript spells them `true` and `false`.
- **Null/absence values:** Python uses `None`; JavaScript has `null` and also `undefined` for an unassigned/missing value.
- **Collection:** a value holding other values. Python lists and JavaScript arrays are common ordered collections.

Both Python and JavaScript are dynamically typed: a variable can be assigned values of different types at different times. Operations still have type rules. Convert deliberately when needed: `int("8")` in Python and `Number("8")` in JavaScript produce numeric values. Do not assume adding text to a number performs arithmetic; `+` may concatenate strings in JavaScript, and mixing incompatible types can raise an error in Python. In JavaScript, `typeof null` is the historical string `object`; `null` itself is still the null value.

## 3. Expressions and operators

An **expression** combines values, variables, and operators to produce a value. Arithmetic operators commonly include `+`, `-`, `*`, `/`, and remainder (`%`). Comparisons include `<`, `<=`, `>`, `>=`, equality, and inequality. Comparisons produce a Boolean result. Logical operators combine conditions: Python uses `and`, `or`, `not`; JavaScript uses `&&`, `||`, `!`.

Use parentheses when they make the intended order clear. Equality syntax differs: Python uses `==` for value equality; JavaScript commonly uses `===` and `!==` to compare without implicit type conversion. Do not confuse assignment (`=`) with equality comparison (`==` or `===`).

## 4. Control structures

A control structure determines the order in which instructions run. The three basic forms are:

1. **Sequence:** instructions run in order.
2. **Selection:** choose a path based on a condition, usually `if` / `else`.
3. **Iteration:** repeat instructions using a loop.

### Selection example

```python
if score >= 10:
    result = "pass"
else:
    result = "review"
```

```javascript
if (score >= 10) {
  result = "pass";
} else {
  result = "review";
}
```

The condition must evaluate to true or false. Python marks blocks by indentation; JavaScript uses braces. Python can use `elif`; JavaScript uses `else if`.

### Repetition example

```python
for number in range(1, 4):   # 1, 2, 3; the stop value 4 is excluded
    print(number)
```

```javascript
for (let number = 1; number < 4; number += 1) {
  console.log(number);
}
```

A `while` loop repeats while its condition remains true. Make sure its state can change so it eventually stops; otherwise it may be an infinite loop. `break` exits the nearest loop; `continue` skips to its next iteration. Python's `range(start, stop)` includes `start` but excludes `stop`.

## 5. Functions

A **function** is a named, reusable block of code that can receive inputs and optionally send a result back. A **parameter** is a name in the function definition; an **argument** is a value supplied when calling it. `return` sends a value to the caller and ends that function call. Printing a value displays it; returning a value makes it available for further computation.

```python
def rectangle_area(width, height):
    return width * height

area = rectangle_area(4, 3)   # 12
```

```javascript
function rectangleArea(width, height) {
  return width * height;
}

const area = rectangleArea(4, 3); // 12
```

A function can call other functions; a function that calls itself is **recursive** and needs a base case that stops the recursion. Variables created inside a function are usually local to that function; understand scope and pass needed inputs explicitly. A function without an explicit return may return `None` in Python or `undefined` in JavaScript.

## 6. Arrays and lists

An **array/list** stores an ordered sequence of values under one variable name. Indexing is zero-based in the examples below: the first element is at index `0`. Use an index within bounds. Python lists use `len(values)` for their length; JavaScript arrays use `values.length`.

```python
scores = [8, 10, 6]
scores[1] = 11
for score in scores:
    print(score)
print(len(scores))
```

```javascript
const scores = [8, 10, 6];
scores[1] = 11;
for (const score of scores) {
  console.log(score);
}
console.log(scores.length);
```

Python lists and JavaScript arrays can grow or shrink. Common operations include reading or updating an element, appending an element (`scores.append(12)` in Python; `scores.push(12)` in JavaScript), and traversing each element. A loop over an array can compute a sum, count matching values, or find a maximum. Keep track of the index or current item, and test empty collections before assuming a first element exists.

## 7. Errors, testing, and readable code

A **syntax error** violates the language's grammar; a **runtime error** occurs while the program runs; a **logic error** lets a program run but produces an incorrect result. Trace a small example by recording variable values after each step. Test ordinary, boundary, and unusual inputs (for example, zero, a negative number, or an empty list where relevant). Use comments to explain intent, and keep indentation and names consistent.

## Memorable facts and syntax

- Assignment: `name = value`; equality test: Python `a == b`, JavaScript usually `a === b`.
- Python uses indentation for blocks; JavaScript uses `{ ... }` braces and normally ends statements with semicolons.
- Python booleans are `True`/`False`; JavaScript booleans are `true`/`false`.
- Both languages use zero-based indexing for lists/arrays: first item `0`, second item `1`.
- Python list length: `len(items)`; JavaScript array length: `items.length`.
- Python function: `def name(parameters):`; JavaScript function: `function name(parameters) { ... }`.
- A `return` value can be stored, compared, or passed to another function; output with `print`/`console.log` alone is not a substitute for returning a value.

## Likely exam-topic revision checklist

These are common introductory programming topics, not a prediction of a particular paper:

- Define a variable, data type, expression, algorithm, and function.
- Trace assignments and arithmetic expressions in order.
- Distinguish assignment from comparison and select suitable operators.
- Read or write a conditional and explain which branch runs.
- Trace `for` / `while` loops, including a loop's stopping condition.
- Write a small function with parameters and a returned result.
- Access, update, traverse, and find the length of a zero-indexed array/list.
- Identify a syntax, runtime, or logic error in a short example.

## Practice: 10 questions with short model answers

1. **What is a variable?** — A named reference to a value that a program can use or update.
2. **What is the value of `x` after `x = 4; x = x + 3`?** — `7`.
3. **Name four common basic data types.** — Integer, floating-point number, string, and Boolean.
4. **What is the difference between `=` and `==` in Python?** — `=` assigns a value; `==` tests whether two values are equal.
5. **What does selection do in a program?** — It chooses which instruction path to execute according to a condition.
6. **How many times does `for i in range(2, 5)` run in Python, and what values does `i` take?** — Three times; `2`, `3`, and `4`.
7. **What is a function parameter?** — A named input listed in a function definition; the supplied value is an argument.
8. **What does `return` do?** — It sends a result back to the caller and ends that function call.
9. **If `items = ["a", "b", "c"]`, what is `items[0]` and how many items are there?** — `"a"`; three items.
10. **Give one difference between a logic error and a syntax error.** — A syntax error breaks language grammar; a logic error runs but gives an unintended result.

---

*Study tip: trace the code on paper, checking each variable's value and the exact condition or loop step before deciding the output.*