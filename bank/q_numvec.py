"""Pure topics 9-10: numerical methods; vectors (spec 9.1-10.5)."""
from gen.model import Q, P, T

QUESTIONS = [
    # ------------------------------------------------------------------ numerical methods
    Q("NUM-01", "numerical", title="Change of sign and iteration", parts=[
        P(r"$f(x)=x^3-3x-5$. Show that the equation $f(x)=0$ has a root $\alpha$ in the interval $[2, 3]$", 2,
          [r"M1: Evaluates $f(2)=-3$ and $f(3)=13$", r"A1: Sign change and $f$ continuous, so a root in $[2, 3]$"], d=1),
        P(r"Using the iteration formula $x_{n+1}=\sqrt[3]{3x_n+5}$ with $x_0=2$, find the values of $x_1$, $x_2$ and $x_3$, giving your answers to 4 decimal places.", 3,
          [r"M1: Attempts the iteration at least once", r"A1: $x_1=2.2240$", r"A1: $x_2=2.2684$, $x_3=2.2770$"], d=2),
        P(r"By choosing a suitable interval, show that $\alpha=2.279$ correct to 3 decimal places.", 2,
          [r"M1: Evaluates $f(2.2785)$ and $f(2.2795)$", r"A1: $-0.0065$ and $0.0061$: sign change, so $\alpha=2.279$ (3 d.p.)"], d=3),
    ]),
    Q("NUM-02", "numerical", title="Newton–Raphson", parts=[
        P(r"$g(x)=x^3-3x+1$. Show that $g(x)=0$ has a root in the interval $[0.3, 0.4]$", 2,
          [r"M1: $g(0.3)=0.127$ and $g(0.4)=-0.136$", r"A1: Sign change, $g$ continuous, so a root in the interval"], d=1),
        P(r"Taking $x_0=0.3$, apply the Newton–Raphson method once to $g(x)$ to find a second approximation to the root. Give your answer to 4 decimal places.", 3,
          [r"B1: $g'(x)=3x^2-3$", r"M1: $x_1=0.3-\frac{0.127}{-2.73}$", r"A1: $0.3465$"], d=2),
        P(r"Explain why $x_0=1$ cannot be used as a first approximation with the Newton–Raphson method.", 1, [r"B1: $g'(1)=0$: the tangent is horizontal and never meets the $x$-axis"], d=2),
    ]),
    Q("NUM-03", "numerical", title="The trapezium rule", parts=[
        P(r"The table shows values of $y=\sqrt{1+x^3}$, to 5 decimal places. Complete the table.", 1, [r"B1: $1.41421$ and $2.09165$"], d=1,
          figs=[T(["$x$", "0", "0.5", "1", "1.5", "2"], [["$y$", "1", "1.06066", "", "", "3"]], blank=True)]),
        P(r"Use the trapezium rule with all the values in the table to estimate $\displaystyle\int_0^2\sqrt{1+x^3}\,\mathrm{d}x$, giving your answer to 3 decimal places.", 3,
          [r"B1: $h=0.5$ used, i.e. $\frac{0.5}{2}$", r"M1: $\{1+3+2(1.06066+1.41421+2.09165)\}$", r"A1: $3.283$"], d=2),
        P(r"Given that the curve is convex on $[0, 2]$, state whether your answer is an overestimate or an underestimate, giving a reason.", 2,
          [r"M1: Refers to the trapezia lying above the curve (or to convexity)", r"A1: Overestimate"], d=3),
    ]),
    Q("NUM-04", "numerical", title="A cobweb iteration", parts=[
        P(r"The iteration $x_{n+1}=2+\dfrac{1}{x_n}$ is used with $x_0=2$. Find $x_1$, $x_2$ and $x_3$, giving $x_3$ to 4 decimal places.", 2, [r"M1: Applies the formula", r"A1: $2.5$, $2.4$, $2.4167$"], d=1),
        P(r"The sequence converges to $\beta$. Find the exact value of $\beta$.", 3, [r"M1: Sets $\beta=2+\frac{1}{\beta}$", r"M1: Solves $\beta^2-2\beta-1=0$", r"A1: $\beta=1+\sqrt{2}$"],
          d=3),
        P(r"State whether a diagram of this iteration would be a staircase or a cobweb, giving a reason.", 1, [r"B1: Cobweb: the iterates alternate above and below $\beta$ (gradient of $g$ negative)"], d=3),
    ]),
    Q("NUM-05", "numerical", title="When a change of sign misleads", parts=[
        P(r"Explain why there is a change of sign in $h(x)=\dfrac{1}{x-2}$ over the interval $[1, 3]$ but no root of $h(x)=0$ in the interval.", 2,
          [r"M1: $h(1)=-1$, $h(3)=1$", r"A1: $h$ is not continuous: there is an asymptote at $x=2$"], d=2),
        P(r"Explain why the equation $(x-1)^2=0$ has a root in $[0, 2]$ even though $(x-1)^2$ does not change sign over the interval.", 1,
          [r"B1: The curve touches the $x$-axis at $x=1$ (repeated root) without crossing it"], d=2),
        P(r"Show that $x\mathrm{e}^x=2$ has a root between $0.8$ and $0.9$", 2, [r"M1: Evaluates $x\mathrm{e}^x-2$ at both: $-0.220$ and $0.214$", r"A1: Sign change and continuous, so a root"], d=1),
    ]),
    # ------------------------------------------------------------------ vectors
    Q("VEC-01", "vectors", title="Magnitude and unit vectors", calc=False, parts=[
        P(r"$\mathbf{a}=2\mathbf{i}-3\mathbf{j}+\mathbf{k}$ and $\mathbf{b}=-\mathbf{i}+4\mathbf{j}+2\mathbf{k}$. Find $|\mathbf{a}|$, giving your answer as a surd.", 1, [r"B1: $\sqrt{14}$"], d=1),
        P(r"Find $\mathbf{a}+2\mathbf{b}$", 2, [r"M1: Adds components with $2\mathbf{b}=-2\mathbf{i}+8\mathbf{j}+4\mathbf{k}$", r"A1: $5\mathbf{j}+5\mathbf{k}$"], d=1),
        P(r"Find a unit vector in the direction of $\mathbf{b}$.", 2, [r"M1: $|\mathbf{b}|=\sqrt{21}$", r"A1: $\frac{1}{\sqrt{21}}(-\mathbf{i}+4\mathbf{j}+2\mathbf{k})$"], d=2),
    ]),
    Q("VEC-02", "vectors", title="A parallelogram in 3D", calc=False, parts=[
        P(r"Relative to a fixed origin $O$, the points $A$ and $B$ have position vectors $3\mathbf{i}-\mathbf{j}+2\mathbf{k}$ and $5\mathbf{i}+3\mathbf{j}-2\mathbf{k}$. Find $\overrightarrow{AB}$ and the distance $AB$.", 3,
          [r"B1: $\overrightarrow{AB}=2\mathbf{i}+4\mathbf{j}-4\mathbf{k}$", r"M1: $\sqrt{2^2+4^2+4^2}$", r"A1: $6$"], d=1),
        P(r"The point $D$ has position vector $\mathbf{i}+2\mathbf{j}+\mathbf{k}$. Find the position vector of the point $C$ such that $ABCD$ is a parallelogram.", 3,
          [r"M1: Uses $\overrightarrow{BC}=\overrightarrow{AD}$ (or $\overrightarrow{DC}=\overrightarrow{AB}$)", r"A1: $\overrightarrow{AD}=-2\mathbf{i}+3\mathbf{j}-\mathbf{k}$", r"A1: $3\mathbf{i}+6\mathbf{j}-3\mathbf{k}$"], d=2),
    ]),
    Q("VEC-03", "vectors", title="Collinear points", calc=False, parts=[
        P(r"The points $A$, $B$ and $C$ have position vectors $\mathbf{i}+2\mathbf{j}$, $4\mathbf{i}+8\mathbf{j}$ and $6\mathbf{i}+12\mathbf{j}$. Show that $A$, $B$ and $C$ are collinear.", 3,
          [r"M1: Finds two of $\overrightarrow{AB}=3\mathbf{i}+6\mathbf{j}$, $\overrightarrow{AC}=5\mathbf{i}+10\mathbf{j}$", r"M1: Shows one is a multiple of the other: $\overrightarrow{AC}=\frac{5}{3}\overrightarrow{AB}$",
           r"A1: Parallel with a common point $A$, so collinear"], d=2),
        P(r"The point $P$ lies on $AB$ with $AP:PB=1:2$. Find the position vector of $P$.", 2, [r"M1: $\overrightarrow{OA}+\frac{1}{3}\overrightarrow{AB}$", r"A1: $2\mathbf{i}+4\mathbf{j}$"], d=2),
    ]),
    Q("VEC-04", "vectors", title="Vector proof in a triangle", calc=False, parts=[
        P(r"In triangle $OAB$, $\overrightarrow{OA}=\mathbf{a}$ and $\overrightarrow{OB}=\mathbf{b}$. $M$ is the midpoint of $AB$ and $P$ lies on $OM$ with $OP:PM=2:1$. Find $\overrightarrow{OP}$ in terms of $\mathbf{a}$ and $\mathbf{b}$.", 2,
          [r"M1: $\overrightarrow{OM}=\frac{1}{2}(\mathbf{a}+\mathbf{b})$", r"A1: $\overrightarrow{OP}=\frac{1}{3}(\mathbf{a}+\mathbf{b})$"], d=2),
        P(r"$Q$ is the midpoint of $OA$. Prove that $B$, $P$ and $Q$ are collinear.", 3,
          [r"M1: $\overrightarrow{BQ}=\frac{1}{2}\mathbf{a}-\mathbf{b}$", r"M1: $\overrightarrow{BP}=\frac{1}{3}\mathbf{a}-\frac{2}{3}\mathbf{b}$",
           r"A1: $\overrightarrow{BP}=\frac{2}{3}\overrightarrow{BQ}$: parallel with common point $B$, so collinear"], d=4),
    ]),
    Q("VEC-05", "vectors", title="Magnitude, direction and parallel vectors", parts=[
        P(r"Find the magnitude of $\mathbf{v}=5\mathbf{i}-12\mathbf{j}$ and the angle $\mathbf{v}$ makes with the positive $x$-direction.", 2,
          [r"B1: $13$", r"B1: $67.4°$ below the positive $x$-axis (or $-67.4°$, $292.6°$)"], d=1),
        P(r"The vector $3\mathbf{i}+k\mathbf{j}$ is parallel to $6\mathbf{i}-4\mathbf{j}$. Find $k$.", 2, [r"M1: $\frac{k}{3}=\frac{-4}{6}$", r"A1: $k=-2$"], d=1),
        P(r"Find the possible values of $\lambda$ for which $|\mathbf{i}+\lambda\mathbf{j}|=\sqrt{10}$", 2, [r"M1: $1+\lambda^2=10$", r"A1: $\lambda=\pm 3$"], d=1),
    ]),
    Q("VEC-06", "vectors", title="A triangle in three dimensions", also=["trig-basics"], parts=[
        P(r"The points $A$, $B$ and $C$ have coordinates $(2, 0, 1)$, $(4, 3, 7)$ and $(-1, 2, 3)$. Find the lengths $AB$, $AC$ and $BC$, giving exact answers.", 3,
          [r"M1: Uses Pythagoras in 3D on a difference of position vectors", r"A1: $AB=7$", r"A1: $AC=\sqrt{17}$, $BC=\sqrt{42}$"], d=2),
        P(r"Find the size of angle $BAC$, giving your answer to one decimal place.", 3,
          [r"M1: Cosine rule: $\cos A=\frac{49+17-42}{2(7)\sqrt{17}}$", r"A1: $\cos A=0.4158\ldots$", r"A1: $65.4°$"], d=3),
    ]),
]
