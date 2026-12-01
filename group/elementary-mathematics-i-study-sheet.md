# Elementary Mathematics I — Study Sheet

This is general revision material based on the requested topic list. No institution-specific syllabus, exam format, or predicted questions were provided; the final section lists broadly useful assessment-style skills, not guaranteed exam content.

## 1. Sets

A **set** is a well-defined collection of distinct objects, called elements. `x ∈ A` means `x` is in set `A`; `x ∉ A` means it is not. `∅` is the empty set, and `U` is the universal set for the discussion. `A ⊆ B` means every element of `A` is also in `B`.

- **Union:** `A ∪ B` contains elements in `A`, in `B`, or in both.
- **Intersection:** `A ∩ B` contains elements common to both sets.
- **Difference:** `A \ B` contains elements of `A` that are not in `B`.
- **Complement:** `A'` (or `Aᶜ`) contains elements of `U` that are not in `A`.
- **Disjoint sets:** `A ∩ B = ∅`.
- **Power set:** `P(A)` is the set of all subsets of `A`; if `|A| = n`, then `|P(A)| = 2ⁿ`.

For finite sets:

- `|A ∪ B| = |A| + |B| − |A ∩ B|`.
- If `A` and `B` are disjoint, `|A ∪ B| = |A| + |B|`.
- De Morgan's laws: `(A ∪ B)' = A' ∩ B'` and `(A ∩ B)' = A' ∪ B'`.

When using a Venn diagram, count each region once. The overlap is subtracted in the two-set union formula because it is otherwise counted twice.

## 2. Functions

A **function** `f: A → B` assigns each input in its **domain** `A` exactly one output in its **codomain** `B`. The **range** (or image) is the set of outputs actually attained, and is a subset of the codomain. `f(x)` denotes the output corresponding to input `x`.

- To evaluate `f(a)`, substitute `a` for every occurrence of the input variable and simplify.
- A function is **one-to-one (injective)** if different inputs always have different outputs.
- A function is **onto (surjective)** if every element of its codomain is attained.
- An inverse function `f⁻¹` exists as a function on the range when `f` is one-to-one. To find it, write `y=f(x)`, solve for `x` in terms of `y`, then exchange the variable names. The inverse reverses input and output; it is not the reciprocal `1/f(x)`.
- A composite function is `(f ∘ g)(x)=f(g(x))`; apply the inside function first.

Check the domain before simplifying: a denominator cannot be zero, and an even root of a real number requires a non-negative radicand. For example, the real domain of `1/(x−2)` excludes `x=2`.

## 3. Surds

A **surd** is an irrational root left in exact radical form, such as `√2`. Simplify by taking out perfect-square factors:

- `√(ab)=√a√b` for non-negative real `a,b`.
- `√(k²a)=|k|√a`; when `k≥0`, this is `k√a`.
- Like surds combine: `p√a + q√a = (p+q)√a`. Unlike surds generally cannot be combined.
- Multiply surds using `√a√b=√(ab)` for non-negative radicands.
- A conjugate pair has the form `(a+b√c)` and `(a−b√c)`; their product is `a²−b²c`.

To **rationalise** a denominator, multiply numerator and denominator by a suitable factor. For a binomial denominator containing a square root, use its conjugate. Example pattern: multiply a fraction with denominator `a+√b` by `(a−√b)/(a−√b)` and simplify, checking that the multiplier is not zero.

## 4. Indices (powers)

For non-zero bases where the expressions are defined:

- `aᵐ × aⁿ = aᵐ⁺ⁿ`
- `aᵐ ÷ aⁿ = aᵐ⁻ⁿ` (`a ≠ 0`)
- `(aᵐ)ⁿ = aᵐⁿ`
- `(ab)ⁿ = aⁿbⁿ`; `(a/b)ⁿ = aⁿ/bⁿ` (`b ≠ 0`)
- `a⁰ = 1` (`a ≠ 0`); `a⁻ⁿ = 1/aⁿ` (`a ≠ 0`)
- `a^(1/n)=ⁿ√a`; for real even roots use `a≥0`.
- `a^(m/n)=ⁿ√(aᵐ)` when the real root is defined.

A frequent error is adding exponents when adding powers: the index laws apply to multiplication or division of like bases, not to sums such as `aᵐ+aⁿ`.

## 5. Logarithms

`log_b(x)=y` means exactly `bʸ=x`. For real logarithms, require `b>0`, `b≠1`, and `x>0`.

- `log_b(MN)=log_b M + log_b N`
- `log_b(M/N)=log_b M − log_b N`
- `log_b(Mᵏ)=k log_b M`
- `log_b 1=0`; `log_b b=1`
- Change of base: `log_b x = (log_a x)/(log_a b)` for valid bases and arguments.

The product, quotient, and power laws require positive logarithm arguments. To solve a logarithmic equation, first record the domain restrictions, combine or rewrite logs only using valid laws, convert to exponential form, solve, then reject any candidate outside the original domain.

## 6. Quadratic expressions and equations

A quadratic equation has form `ax²+bx+c=0`, with `a≠0`.

- **Factorisation:** if `ax²+bx+c` factors into linear factors, set each factor equal to zero.
- **Quadratic formula:** `x = (−b ± √(b²−4ac))/(2a)`.
- **Discriminant:** `Δ=b²−4ac`. If `Δ>0`, there are two distinct real roots; if `Δ=0`, one repeated real root; if `Δ<0`, no real roots (and two complex conjugate roots).
- **Completing the square:** `x²+px+q = (x+p/2)² + q−p²/4`.
- For roots `r₁,r₂`: `r₁+r₂=−b/a` and `r₁r₂=c/a`.

To solve, put the equation in standard form first. Verify a proposed root by substitution. Do not divide by an expression involving the variable without considering whether it could be zero.

## 7. Sequences and series

A **sequence** is an ordered list of terms; a **series** is their sum.

### Arithmetic progression (AP)
The difference between consecutive terms is a constant `d`.

- `Tₙ = a+(n−1)d`, where `a` is the first term.
- `Sₙ = n/2 [2a+(n−1)d] = n/2(a+Tₙ)`.

### Geometric progression (GP)
The ratio of consecutive terms is a constant `r`.

- `Tₙ = arⁿ⁻¹`.
- For `r≠1`, `Sₙ = a(rⁿ−1)/(r−1)`, equivalently `a(1−rⁿ)/(1−r)`.
- For `r=1`, `Sₙ=na`.
- An infinite geometric series converges to `S∞=a/(1−r)` only when `|r|<1`.

Identify whether the pattern has a constant difference or a constant ratio before choosing a formula. State clearly whether a question asks for a term or a sum.

## Common assessment-style skills to practise

These are general practice priorities inferred only from the topics requested, not a claim about a particular course or exam:

- Use set notation and Venn diagrams; calculate unions, intersections, complements, and finite cardinalities.
- State a function's domain/range where specified; evaluate a function, a composition, or a valid inverse.
- Simplify exact surd expressions, combine like surds, and rationalise simple denominators.
- Apply index laws, including zero, negative, and fractional indices, while noting restrictions.
- Expand, condense, or evaluate logarithms; solve simple log equations and check domains.
- Solve quadratics by factorisation or the formula; use the discriminant and interpret roots.
- Recognise APs and GPs; find a specified term or finite sum, and use the convergence condition for an infinite GP.
- Show intermediate algebra, preserve exact values where practical, and check answers by substitution or by reversing the operation.

## Practice: exactly 10 solved short Q&A

1. **Q:** Let `A={1,2,3,4}` and `B={3,4,5}`. Find `A∪B` and `A∩B`.  
   **A:** `A∪B={1,2,3,4,5}` and `A∩B={3,4}`.

2. **Q:** If `f(x)=2x²−3x+1`, find `f(−2)`.  
   **A:** `2(−2)²−3(−2)+1=8+6+1=15`.

3. **Q:** Simplify `√72−√8`.  
   **A:** `√72=6√2` and `√8=2√2`, so the result is `4√2`.

4. **Q:** Simplify `(2³ × 2⁻¹)/2²`.  
   **A:** Combine exponents: `2^(3−1−2)=2⁰=1`.

5. **Q:** Evaluate `log₂32 + log₂(1/4)`.  
   **A:** `log₂32=5` and `log₂(1/4)=−2`, so the sum is `3`.

6. **Q:** Solve `x²−5x+6=0`.  
   **A:** `(x−2)(x−3)=0`, hence `x=2` or `x=3`.

7. **Q:** How many real roots does `x²+4x+5=0` have?  
   **A:** `Δ=4²−4(1)(5)=−4<0`, so it has no real roots.

8. **Q:** For the AP `7,11,15,…`, find `T₁₂` and `S₁₂`.  
   **A:** `a=7`, `d=4`; `T₁₂=7+11(4)=51`. Then `S₁₂=12/2(7+51)=348`.

9. **Q:** For the GP `3,6,12,…`, find `T₆` and `S₆`.  
   **A:** `a=3`, `r=2`; `T₆=3×2⁵=96`. `S₆=3(2⁶−1)/(2−1)=189`.

10. **Q:** Solve `log₃(x−1)=2`.  
    **A:** Domain requires `x>1`. Convert to exponential form: `x−1=3²=9`, so `x=10`, which satisfies the domain.
