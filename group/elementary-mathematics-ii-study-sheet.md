# Elementary Mathematics II — First-Year Study Sheet

> A general first-year revision sheet for the requested topics. It is not an official MIVA syllabus, course-code list, or exam scheme; no institution-specific coverage is implied.

## 1. Limits

A limit describes the value that a function approaches as its input approaches a point. The function need not actually be defined at that point, or equal the limit there. For a two-sided limit to exist, the left- and right-hand limits must agree.

### Useful laws and methods

If the limits exist, limits preserve sums, differences, constant multiples, products, and quotients (for quotients, the limiting denominator must be nonzero). A direct substitution is the first check. If it gives an indeterminate form such as `0/0`, try:

- Factor and cancel a common factor, then substitute.
- Combine fractions or simplify algebraically.
- Rationalize expressions involving square roots.
- Use standard trigonometric limits, with angles measured in radians:
  - `lim(x→0) sin(x)/x = 1`
  - `lim(x→0) (1 − cos(x))/x² = 1/2`
- For limits as `x → ±∞` of rational functions, compare the highest powers; dividing numerator and denominator by the highest power is often useful.

A function is continuous at `x = a` when `f(a)` exists, `lim(x→a) f(x)` exists, and that limit equals `f(a)`. For a piecewise function, check both one-sided limits at a join.

## 2. Differentiation

The derivative is the instantaneous rate of change of a function; geometrically, it is the slope of the tangent to its graph. It is defined by `f′(x) = lim(h→0) [f(x+h) − f(x)]/h`, when that limit exists.

### Essential rules

- Constant: `d(c)/dx = 0`
- Power: `d(xⁿ)/dx = n xⁿ⁻¹` (where defined)
- Constant multiple and sum: `(c f)′ = c f′`, `(f ± g)′ = f′ ± g′`
- Product: `(fg)′ = f′g + fg′`
- Quotient: `(f/g)′ = (f′g − fg′)/g²`, for `g ≠ 0`
- Chain rule: `d[f(g(x))]/dx = f′(g(x))g′(x)`
- Exponential and logarithmic: `(eˣ)′ = eˣ`; `(aˣ)′ = aˣ ln(a)` for `a > 0`; `(ln|x|)′ = 1/x` for `x ≠ 0`
- Trigonometric (radians): `(sin x)′ = cos x`; `(cos x)′ = −sin x`; `(tan x)′ = sec²x`

For implicit differentiation, differentiate both sides with respect to `x`, treating `y` as a function of `x` (so `d(yⁿ)/dx = n yⁿ⁻¹ dy/dx`). For a stationary point, solve `f′(x)=0`; then use context or the second derivative `f″` to help classify it. Derivatives also give tangent slopes and rates such as velocity from position.

## 3. Integration

Integration reverses differentiation. An indefinite integral is a family of antiderivatives, so always include the constant `C`. A definite integral gives signed accumulated area; area below the horizontal axis contributes negatively. The Fundamental Theorem of Calculus connects the two: if `F′=f`, then `∫ₐᵇ f(x) dx = F(b) − F(a)`.

### Essential rules and methods

- Linearity: `∫(af + bg) dx = a∫f dx + b∫g dx`
- Power rule: `∫xⁿ dx = xⁿ⁺¹/(n+1) + C`, for `n ≠ −1`
- Logarithmic case: `∫(1/x) dx = ln|x| + C`, for `x ≠ 0`
- `∫eˣ dx = eˣ + C`; `∫aˣ dx = aˣ/ln(a) + C` for `a > 0, a ≠ 1`
- `∫sin x dx = −cos x + C`; `∫cos x dx = sin x + C`
- Substitution: set `u = g(x)` when the integrand contains a function and its derivative; convert the differential and bounds if the integral is definite.
- Integration by parts: `∫u dv = uv − ∫v du` (useful for products).

Check an indefinite integral by differentiating your answer. For area between curves, determine which curve is above the other on the interval and integrate `upper − lower`.

## 4. Matrices and determinants

A matrix is a rectangular array of numbers. Matrices can represent linear systems and transformations. Addition requires equal dimensions; multiplication `AB` is defined when the number of columns of `A` equals the number of rows of `B`, and order generally matters (`AB` need not equal `BA`).

For `A = [[a,b],[c,d]]`:

- `det(A) = ad − bc`
- If `det(A) ≠ 0`, `A⁻¹ = (1/det(A)) [[d,−b],[−c,a]]`
- If `det(A) = 0`, the matrix is singular and has no inverse.

For a `3 × 3` determinant, expand along a row or column using signed `2 × 2` minors (sign pattern `+ − +` in the first row); choose a row or column with zeros when possible. A triangular matrix's determinant is the product of its diagonal entries. Swapping two rows changes the determinant's sign; multiplying a row by `k` multiplies the determinant by `k`; adding a multiple of one row to another leaves it unchanged.

To solve `Ax=b`, use elimination/row reduction. If `A` is square and invertible, the solution is `x=A⁻¹b`. Cramer's rule also applies to a square system with nonzero determinant, though row reduction is usually more practical for larger systems.

## 5. Vectors

A vector has both magnitude and direction. In component form, `u=(u₁,u₂,…,uₙ)`. Add or subtract corresponding components and multiply every component by a scalar.

- Magnitude: `|u| = √(u₁² + u₂² + … + uₙ²)`
- Unit vector in the direction of nonzero `u`: `u/|u|`
- Dot product: `u·v = u₁v₁ + … + uₙvₙ = |u||v|cos θ`
- If `u·v=0`, nonzero vectors `u` and `v` are perpendicular.
- Angle: `cos θ = (u·v)/(|u||v|)` for nonzero vectors; check calculator angle mode as needed.
- In three dimensions, `u×v` is perpendicular to both; `|u×v|` is the area of the parallelogram they span (half of that is the triangle area).

For `u=(u₁,u₂,u₃)` and `v=(v₁,v₂,v₃)`,
`u×v = (u₂v₃−u₃v₂, u₃v₁−u₁v₃, u₁v₂−u₂v₁)`.

## High-yield revision topics

Common first-year practice areas for these subjects (not a claim about any particular institution's exam) include simplifying indeterminate limits; checking continuity of piecewise functions; applying product, quotient, and chain rules; tangent slopes and simple stationary-point problems; basic antiderivatives, definite integrals, and substitution; evaluating small determinants and inverses; solving small linear systems; and vector magnitudes, dot products, angles, and perpendicularity.

## Practice: 10 short questions with answers

1. **Find** `lim(x→3) (x²−9)/(x−3)`. **Answer:** `6` (factor and cancel `x−3`).
2. **Find** `lim(x→0) sin(5x)/(2x)`. **Answer:** `5/2`.
3. **Differentiate** `y=(x²+1)eˣ`. **Answer:** `y′=eˣ(x²+2x+1)`.
4. **Differentiate** `y=√(3x+1)`. **Answer:** `y′=3/[2√(3x+1)]`.
5. **Integrate** `3x²−4/x`. **Answer:** `x³−4 ln|x|+C`.
6. **Evaluate** `∫₀² (2x+1) dx`. **Answer:** `6`.
7. **Find the determinant** of `[[2,1],[5,3]]`. **Answer:** `1`.
8. **Multiply** `[[1,2],[0,1]] [[2,1],[3,4]]`. **Answer:** `[[8,9],[3,4]]`.
9. **Find** `(1,2,−1)·(2,0,3)`. **Answer:** `−1`.
10. **Find the magnitude** of `(3,−4,12)`. **Answer:** `13`.
