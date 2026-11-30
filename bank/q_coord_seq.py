"""Pure topics 3-4: straight lines, circles, parametric equations; binomial expansion, sequences and series (spec 3.1-4.8)."""
from gen.model import Q, P

QUESTIONS = [
    # ------------------------------------------------------------------ straight lines
    Q("LIN-01", "straight-lines", title="Perpendicular bisector and a triangle", calc=False, parts=[
        P(r"The points $A$ and $B$ have coordinates $(-2, 5)$ and $(4, -1)$. Find an equation of the perpendicular bisector of $AB$, giving your answer in the form $ax+by+c=0$", 4,
          [r"B1: Midpoint $(1, 2)$", r"M1: Gradient of $AB=-1$ and uses perpendicular gradient $1$", r"M1: Uses their point and gradient: $y-2=1(x-1)$",
           r"A1: $x-y+1=0$"], d=2),
        P(r"The perpendicular bisector meets the $y$-axis at $C$. Find the area of triangle $ABC$.", 3,
          [r"B1ft: $C=(0, 1)$", r"M1: Complete method for the area, e.g. $\frac{1}{2} \times AB \times$ perpendicular height or the shoelace formula", r"A1: Area $=6$"], d=3),
    ]),
    Q("LIN-02", "straight-lines", title="Intersecting perpendicular lines", parts=[
        P(r"The line $l_1$ has equation $3x+4y-12=0$. Find the gradient of $l_1$ and the coordinates of the points where it crosses the axes.", 2,
          [r"B1: Gradient $-\frac{3}{4}$", r"B1: $(4, 0)$ and $(0, 3)$"], d=1),
        P(r"The line $l_2$ passes through $(-1, -2)$ and is perpendicular to $l_1$. Find an equation for $l_2$ in the form $ax+by+c=0$, where $a$, $b$ and $c$ are integers.", 3,
          [r"M1: Gradient $\frac{4}{3}$", r"M1: $y+2=\frac{4}{3}(x+1)$", r"A1: $4x-3y-2=0$"], d=2),
        P(r"Find the coordinates of the point where $l_1$ and $l_2$ intersect.", 3,
          [r"M1: Solves their equations simultaneously", r"A1: $x=1.76$", r"A1: $y=1.68$"], d=2),
    ]),
    Q("LIN-03", "straight-lines", title="Comparing two linear models", parts=[
        P(r"Taxi company A charges £3.50 plus £1.80 per mile. The cost, £$C$, of a journey of $d$ miles is modelled by $C=1.8d+3.5$. Interpret the gradient of the model in context.", 1,
          [r"B1: The cost increases by £1.80 for each extra mile"], d=1),
        P(r"Company B uses the model $C=2.2d+1.5$. Find the length of journey for which both companies charge the same.", 2,
          [r"M1: $1.8d+3.5=2.2d+1.5$", r"A1: $d=5$ miles"], d=1),
        P(r"State which company is cheaper for a journey of 8 miles, showing your working.", 1, [r"B1: A: £17.90, B: £19.10 so company A"], d=1),
        P(r"Give one reason why a linear model might not be suitable for very long journeys.", 1, [r"B1: e.g. fixed-price long-distance fares, discounts, waiting time or traffic not modelled"], d=1),
    ]),
    Q("LIN-04", "straight-lines", title="A right angle and a diameter", also=["circles"], calc=False, parts=[
        P(r"The points $A(1, 3)$, $B(7, 5)$ and $C(k, -1)$ are such that $AB$ is perpendicular to $BC$. Find the value of $k$.", 3,
          [r"M1: Gradient $AB=\frac{1}{3}$", r"M1: Gradient $BC=\frac{-6}{k-7}$ set equal to $-3$", r"A1: $k=9$"], d=2),
        P(r"Find the exact length of $AC$, giving your answer as a simplified surd.", 2, [r"M1: $\sqrt{8^2+4^2}=\sqrt{80}$", r"A1: $4\sqrt{5}$"], d=2),
        P(r"Explain why $AC$ is a diameter of the circle that passes through $A$, $B$ and $C$.", 1, [r"B1: Angle $ABC=90°$ and the angle in a semicircle is a right angle"], d=3),
    ]),
    Q("LIN-05", "straight-lines", title="A parallel line", calc=False, parts=[
        P(r"Find an equation of the line through $(2, -3)$ that is parallel to the line $2x-5y+7=0$. Give your answer in the form $ax+by+c=0$, where $a$, $b$ and $c$ are integers.", 3,
          [r"B1: Gradient $\frac{2}{5}$", r"M1: $y+3=\frac{2}{5}(x-2)$ or $2x-5y=c$ with $(2,-3)$", r"A1: $2x-5y-19=0$"], d=1),
        P(r"Find the coordinates of the point where this line crosses the $x$-axis.", 1, [r"B1ft: $(9.5, 0)$"], d=1),
    ]),
    # ------------------------------------------------------------------ circles
    Q("CIR-01", "circles", title="Centre, radius and a tangent", calc=False, parts=[
        P(r"The circle $C$ has equation $x^2+y^2-6x+4y-12=0$. Find the coordinates of the centre of $C$ and its radius.", 3,
          [r"M1: Completes the square: $(x-3)^2+(y+2)^2=\ldots$", r"A1: Centre $(3, -2)$", r"A1: Radius $5$"], d=1),
        P(r"Show that the point $P(6, 2)$ lies on $C$.", 1, [r"B1: $36+4-36+8-12=0$ (or distance from centre $=5$)"], d=1),
        P(r"Find an equation of the tangent to $C$ at $P$, giving your answer in the form $ax+by+c=0$", 4,
          [r"M1: Gradient of radius $\frac{2-(-2)}{6-3}=\frac{4}{3}$", r"M1: Tangent gradient $-\frac{3}{4}$", r"M1: $y-2=-\frac{3}{4}(x-6)$", r"A1: $3x+4y-26=0$"], d=2),
    ]),
    Q("CIR-02", "circles", title="Tangent lines with a parameter", also=["quadratics"], parts=[
        P(r"The circle $C$ has centre $(-1, 4)$ and passes through the point $(3, 7)$. Find an equation of $C$.", 2,
          [r"M1: $r^2=4^2+3^2$", r"A1: $(x+1)^2+(y-4)^2=25$"], d=1),
        P(r"The line $y=x+k$ is a tangent to $C$. Find the exact possible values of the constant $k$.", 5,
          [r"M1: Substitutes $y=x+k$ into the equation of $C$", r"A1: $2x^2+(2k-6)x+(k-4)^2-24=0$ or equivalent", r"M1: Uses $b^2-4ac=0$",
           r"A1: $k^2-10k-25=0$", r"A1: $k=5 \pm 5\sqrt{2}$"], d=4),
    ]),
    Q("CIR-03", "circles", title="A circle from a diameter", calc=False, parts=[
        P(r"The points $A(2, 6)$ and $B(8, 2)$ are the ends of a diameter of the circle $C$. Find an equation of $C$.", 3,
          [r"B1: Centre $(5, 4)$", r"M1: Radius$^2=3^2+2^2$", r"A1: $(x-5)^2+(y-4)^2=13$"], d=1),
        P(r"Show that the point $D(7, 7)$ lies on $C$.", 1, [r"B1: $2^2+3^2=13$"], d=1),
        P(r"Show that angle $ADB$ is a right angle.", 2, [r"M1: Gradients $DA=\frac{1}{5}$ and $DB=-5$ (or a scalar product)", r"A1: Product $-1$ so perpendicular"], d=2),
    ]),
    Q("CIR-04", "circles", title="Showing a line is a tangent", parts=[
        P(r"The circle $C$ has equation $(x-4)^2+(y-3)^2=20$. Show that the line $y=2x-15$ is a tangent to $C$ and find the coordinates of the point of contact.", 5,
          [r"M1: Substitutes: $(x-4)^2+(2x-18)^2=20$", r"A1: $5x^2-80x+320=0$", r"M1: Solves or uses the discriminant: $x^2-16x+64=0$, $b^2-4ac=0$",
           r"A1: Repeated root so the line is a tangent", r"A1: $(8, 1)$"], d=3),
    ]),
    Q("CIR-05", "circles", title="Circle through a point with centre on y = x", parts=[
        P(r"A circle has centre $(a, a)$ and radius 5. It passes through the point $(0, 1)$. Find the possible values of $a$.", 4,
          [r"M1: $(0-a)^2+(1-a)^2=25$", r"A1: $a^2-a-12=0$", r"M1: Solves", r"A1: $a=4$ or $a=-3$"], d=3),
        P(r"For the positive value of $a$, find the length of the chord the circle cuts off on the $x$-axis.", 3,
          [r"M1: Sets $y=0$: $(x-4)^2+16=25$", r"A1: $x=1$ and $x=7$", r"A1: Length $6$"], d=3),
    ]),
    # ------------------------------------------------------------------ parametric
    Q("PAR-01", "parametric", title="Converting to Cartesian form", calc=False, parts=[
        P(r"A curve has parametric equations $x=2t+1$, $y=t^2-3$. Find a Cartesian equation of the curve.", 2,
          [r"M1: $t=\frac{x-1}{2}$ substituted", r"A1: $y=\frac{(x-1)^2}{4}-3$"], d=1),
        P(r"Find the coordinates of the points where the curve meets the line $y=x-4$", 3,
          [r"M1: $t^2-3=(2t+1)-4$", r"A1: $t=0$ and $t=2$", r"A1: $(1, -3)$ and $(5, 1)$"], d=2),
    ]),
    Q("PAR-02", "parametric", title="An ellipse and its tangent", also=["diff-techniques", "trig-identities"], parts=[
        P(r"A curve has parametric equations $x=3\cos t$, $y=2\sin t$, $0 \leq t<2\pi$. Show that a Cartesian equation of the curve is $\dfrac{x^2}{9}+\dfrac{y^2}{4}=1$", 2,
          [r"M1: Uses $\cos^2 t+\sin^2 t=1$ with $\cos t=\frac{x}{3}$, $\sin t=\frac{y}{2}$", r"A1*: Correct conclusion"], d=2),
        P(r"Find $\dfrac{dy}{dx}$ in terms of $t$.", 2, [r"M1: $\frac{dy}{dx}=\frac{2\cos t}{-3\sin t}$", r"A1: $-\frac{2}{3}\cot t$"], d=2),
        P(r"Find an equation of the tangent to the curve at the point where $t=\frac{\pi}{4}$, giving your answer in the form $ax+by=c\sqrt{2}$", 3,
          [r"B1: Point $\left(\frac{3\sqrt{2}}{2}, \sqrt{2}\right)$", r"M1: $y-\sqrt{2}=-\frac{2}{3}\left(x-\frac{3\sqrt{2}}{2}\right)$", r"A1: $2x+3y=6\sqrt{2}$"], d=3),
    ]),
    Q("PAR-03", "parametric", title="A normal that meets the curve again", also=["diff-techniques"], parts=[
        P(r"The curve $C$ has parametric equations $x=t^2$, $y=2t$. Find a Cartesian equation of $C$.", 2, [r"M1: $t=\frac{y}{2}$", r"A1: $y^2=4x$"], d=1),
        P(r"Find an equation of the normal to $C$ at the point where $t=3$", 4,
          [r"B1: Point $(9, 6)$", r"M1: $\frac{dy}{dx}=\frac{2}{2t}=\frac{1}{t}=\frac{1}{3}$", r"M1: Normal gradient $-3$ with their point", r"A1: $y=-3x+33$"], d=3),
        P(r"The normal meets $C$ again at the point $Q$. Find the coordinates of $Q$.", 4,
          [r"M1: Substitutes the line into $y^2=4x$ (or uses the parameter: $2t=-3t^2+33$)", r"A1: $3y^2+4y-132=0$ or $3t^2+2t-33=0$", r"M1: Solves and rejects the known root",
           r"A1: $Q\left(\frac{121}{9}, -\frac{22}{3}\right)$"], d=4),
    ]),
    Q("PAR-04", "parametric", title="A parametric model of a ball's flight", parts=[
        P(r"The path of a ball is modelled by $x=20t$, $y=15t-4.9t^2$, $t \geq 0$, where $x$ m and $y$ m are the horizontal and vertical distances from the point of projection after $t$ seconds. Find the time at which the ball returns to the level of projection.", 2,
          [r"M1: $t(15-4.9t)=0$", r"A1: $t=3.06$ s"], d=1),
        P(r"Find the horizontal distance travelled in this time.", 1, [r"B1ft: $61.2$ m"], d=1),
        P(r"Find a Cartesian equation for the path.", 2, [r"M1: $t=\frac{x}{20}$ substituted", r"A1: $y=\frac{3}{4}x-\frac{49x^2}{4000}$"], d=2),
        P(r"Find the maximum height of the ball.", 2, [r"M1: $t=\frac{15}{9.8}$ or differentiates their Cartesian equation", r"A1: $11.5$ m"], d=2),
    ]),
    # ------------------------------------------------------------------ binomial expansion
    Q("BIN-01", "binomial", title="Expansion and an estimate", calc=False, parts=[
        P(r"Find the first four terms, in ascending powers of $x$, of the binomial expansion of $(2+x)^5$, giving each term in its simplest form.", 4,
          [r"B1: $32$", r"M1: Correct structure for a term, e.g. $\binom{5}{2}2^3x^2$", r"A1: Two of $80x$, $80x^2$, $40x^3$", r"A1: All correct"], d=1,
          answer=r"$32+80x+80x^2+40x^3$"),
        P(r"Use your expansion to estimate the value of $2.01^5$, giving your answer to 5 decimal places.", 2,
          [r"M1: Substitutes $x=0.01$", r"A1: $32.80804$"], d=2),
    ]),
    Q("BIN-02", "binomial", title="Finding k from a coefficient", parts=[
        P(r"In the binomial expansion of $(1+kx)^8$, where $k$ is a positive constant, the coefficient of $x^2$ is 252. Find the value of $k$.", 3,
          [r"M1: $\binom{8}{2}k^2=252$", r"A1: $28k^2=252$", r"A1: $k=3$"], d=2),
        P(r"Find the coefficient of $x^3$ in the expansion.", 2, [r"M1: $\binom{8}{3}k^3$", r"A1: $1512$"], d=2),
    ]),
    Q("BIN-03", "binomial", title="Approximating a square root", parts=[
        P(r"Find the binomial expansion of $(1-2x)^{\frac{1}{2}}$, in ascending powers of $x$, up to and including the term in $x^3$, simplifying each term.", 4,
          [r"M1: Correct structure for the $x^2$ or $x^3$ term, e.g. $\frac{\frac{1}{2}\left(-\frac{1}{2}\right)}{2!}(-2x)^2$", r"B1: $1-x$",
           r"A1: $-\frac{1}{2}x^2$", r"A1: $-\frac{1}{2}x^3$"], d=3, answer=r"$1-x-\frac{1}{2}x^2-\frac{1}{2}x^3$"),
        P(r"State the range of values of $x$ for which the expansion is valid.", 1, [r"B1: $|x|<\frac{1}{2}$"], d=2),
        P(r"By substituting $x=0.01$ into your expansion, and using $\sqrt{0.98}=\frac{7\sqrt{2}}{10}$, find an approximation for $\sqrt{2}$, giving your answer to 7 decimal places.", 3,
          [r"M1: $1-0.01-0.00005-0.0000005=0.9899495$", r"M1: $\sqrt{2} \approx \frac{10}{7} \times 0.9899495$", r"A1: $1.4142136$"], d=4),
    ]),
    Q("BIN-04", "binomial", title="A negative power", parts=[
        P(r"Find the binomial expansion of $\dfrac{1}{(2-3x)^2}$, in ascending powers of $x$, up to and including the term in $x^2$. Give each coefficient as a simplified fraction.", 5,
          [r"B1: Takes out $2^{-2}=\frac{1}{4}$", r"M1: Expands $\left(1-\frac{3x}{2}\right)^{-2}$ with correct structure", r"A1: $1+3x+\frac{27}{4}x^2$",
           r"M1: Multiplies by their $\frac{1}{4}$", r"A1: $\frac{1}{4}+\frac{3}{4}x+\frac{27}{16}x^2$"], d=3),
        P(r"State the range of values of $x$ for which the expansion is valid.", 1, [r"B1: $|x|<\frac{2}{3}$"], d=2),
    ]),
    Q("BIN-05", "binomial", title="A product of two brackets", calc=False, parts=[
        P(r"Find the first three terms, in ascending powers of $x$, of the binomial expansion of $\left(1-\frac{x}{2}\right)^6$", 3,
          [r"B1: $1-3x$", r"M1: $\binom{6}{2}\left(-\frac{x}{2}\right)^2$", r"A1: $\frac{15}{4}x^2$"], d=1),
        P(r"Hence find the coefficient of $x^2$ in the expansion of $(1+x)\left(1-\frac{x}{2}\right)^6$", 2,
          [r"M1: $\frac{15}{4}+1 \times (-3)$", r"A1: $\frac{3}{4}$"], d=2),
    ]),
    # ------------------------------------------------------------------ sequences and series
    Q("SEQ-01", "sequences-series", title="Arithmetic series", parts=[
        P(r"An arithmetic sequence has first term 7 and common difference 4. Find the 20th term.", 2, [r"M1: $7+19 \times 4$", r"A1: $83$"], d=1),
        P(r"Find the sum of the first 20 terms.", 2, [r"M1: $\frac{20}{2}(7+83)$ or $\frac{20}{2}(14+19 \times 4)$", r"A1: $900$"], d=1),
        P(r"Find the least number of terms for which the sum exceeds 2000", 3,
          [r"M1: $\frac{n}{2}(14+4(n-1))>2000$, i.e. $2n^2+5n-2000>0$", r"M1: Solves the quadratic: $n=30.4\ldots$", r"A1: $n=31$"], d=3),
    ]),
    Q("SEQ-02", "sequences-series", title="Geometric series and the sum to infinity", parts=[
        P(r"A geometric series has first term 80 and common ratio 0.75. Find the sum to infinity.", 2, [r"M1: $\frac{80}{1-0.75}$", r"A1: $320$"], d=1),
        P(r"Find the least value of $n$ for which the sum of the first $n$ terms exceeds 300", 4,
          [r"M1: $\frac{80(1-0.75^n)}{0.25}>300$", r"A1: $0.75^n<\frac{1}{16}$", r"M1: Takes logs: $n>\frac{\ln(1/16)}{\ln 0.75}=9.64\ldots$",
           r"A1: $n=10$"], d=3),
    ]),
    Q("SEQ-03", "sequences-series", title="Finding a ratio from two terms", calc=False, parts=[
        P(r"The second term of a geometric series is 36 and the fifth term is $\frac{32}{3}$. Find the common ratio.", 3,
          [r"M1: $ar=36$ and $ar^4=\frac{32}{3}$", r"M1: Divides: $r^3=\frac{8}{27}$", r"A1: $r=\frac{2}{3}$"], d=2),
        P(r"Find the first term.", 1, [r"B1ft: $a=54$"], d=1),
        P(r"Find the sum to infinity.", 2, [r"M1: $\frac{54}{1-\frac{2}{3}}$", r"A1: $162$"], d=2),
    ]),
    Q("SEQ-04", "sequences-series", title="A recurrence relation", calc=False, parts=[
        P(r"A sequence is defined by $u_{n+1}=ku_n+3$, $u_1=2$, where $k$ is a positive constant. Find $u_2$ and $u_3$ in terms of $k$.", 2,
          [r"B1: $u_2=2k+3$", r"B1: $u_3=2k^2+3k+3$"], d=1),
        P(r"Given that $u_3=12$, find the value of $k$.", 3, [r"M1: $2k^2+3k-9=0$", r"M1: Solves: $(2k-3)(k+3)=0$", r"A1: $k=\frac{3}{2}$ only"], d=2),
        P(r"Find $\displaystyle\sum_{r=1}^{4} u_r$", 2, [r"M1: Finds $u_4=21$", r"A1: $2+6+12+21=41$"], d=2),
    ]),
    Q("SEQ-05", "sequences-series", title="Sigma notation", calc=False, parts=[
        P(r"Find $\displaystyle\sum_{r=1}^{30}(3r+2)$", 3,
          [r"M1: Recognises an arithmetic series with $a=5$, $l=92$ (or $3\sum r+60$)", r"M1: $\frac{30}{2}(5+92)$", r"A1: $1455$"], d=2),
        P(r"Find $\displaystyle\sum_{r=1}^{\infty} 5(0.4)^r$", 3,
          [r"M1: Geometric with $a=2$, $r=0.4$", r"M1: $\frac{2}{1-0.4}$", r"A1: $\frac{10}{3}$"], d=3),
    ]),
    Q("SEQ-06", "sequences-series", title="Modelling a salary", parts=[
        P(r"Amir starts a job on a salary of £24 000. His salary increases by 3% each year. Find his salary in his 5th year, to the nearest pound.", 2,
          [r"M1: $24000 \times 1.03^4$", r"A1: £27 012"], d=1),
        P(r"Find the total he earns over the first 10 years, to the nearest pound.", 3,
          [r"M1: Uses $S_n=\frac{a(r^n-1)}{r-1}$ with $n=10$", r"A1: $\frac{24000(1.03^{10}-1)}{0.03}$", r"A1: £275 133"], d=2),
        P(r"Find the first year in which his salary exceeds £35 000", 3,
          [r"M1: $24000 \times 1.03^{n-1}>35000$", r"M1: Uses logs: $n-1>\frac{\ln(35/24)}{\ln 1.03}=12.76\ldots$", r"A1: The 14th year"], d=3),
    ]),
    Q("SEQ-07", "sequences-series", title="A periodic sequence", calc=False, parts=[
        P(r"A sequence is defined by $u_{n+1}=\dfrac{1}{1-u_n}$, $u_1=2$. Find $u_2$, $u_3$ and $u_4$.", 2, [r"M1: Applies the formula at least once correctly", r"A1: $-1$, $\frac{1}{2}$, $2$"], d=2),
        P(r"State the order of this periodic sequence.", 1, [r"B1: 3"], d=1),
        P(r"Find $\displaystyle\sum_{r=1}^{100} u_r$", 3,
          [r"M1: Sum of one cycle $2-1+\frac{1}{2}=\frac{3}{2}$", r"M1: $33 \times \frac{3}{2}+u_{100}$ with $u_{100}=u_1$", r"A1: $51.5$"], d=4),
    ]),
]
