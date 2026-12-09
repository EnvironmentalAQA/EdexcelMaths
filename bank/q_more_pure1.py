"""More Pure practice questions (added 2026-12-09), topics 1-5 of the specification: proof, algebra and functions,
coordinate geometry, sequences and series. Every answer was checked with sympy."""
from gen.model import Q, P

QUESTIONS = [
    # ------------------------------------------------------------------ proof
    Q("PRF-21", "proof", title="Proof by contradiction: irrationality", calc=False, parts=[
        P(r"Prove by contradiction that $\sqrt{3}$ is irrational.", 5,
          [r"B1: Assumes $\sqrt{3}=\frac{a}{b}$ with $a$, $b$ integers with no common factor",
           r"M1: Squares: $a^2=3b^2$, so $a^2$ is a multiple of 3",
           r"A1: Deduces $a$ is a multiple of 3 (since 3 is prime), writes $a=3c$",
           r"M1: $9c^2=3b^2 \Rightarrow b^2=3c^2$, so $b$ is a multiple of 3",
           r"A1*: Contradiction: $a$ and $b$ share the factor 3, so $\sqrt{3}$ is irrational"], d=4),
    ]),
    Q("PRF-22", "proof", title="Proof by exhaustion and counter-example", calc=False, parts=[
        P(r"Prove that for all integers $n$, $n^2+n$ is even.", 3,
          [r"M1: Considers $n$ even, $n=2k$: $4k^2+2k=2(2k^2+k)$, even", r"M1: Considers $n$ odd, $n=2k+1$: $(2k+1)^2+2k+1=4k^2+6k+2=2(2k^2+3k+1)$", r"A1: Both cases even, with a conclusion"], d=2),
        P(r"Show that the statement “$2^n+1$ is prime for all positive integers $n$” is false.", 1, [r"B1: Counter-example, e.g. $n=3$: $2^3+1=9=3 \times 3$"], d=1),
        P(r"Prove that the sum of the squares of any two consecutive integers is odd.", 3,
          [r"M1: $n^2+(n+1)^2$", r"A1: $=2n^2+2n+1$", r"A1: $=2(n^2+n)+1$, which is odd"], d=2),
    ]),
    Q("PRF-23", "proof", title="Proof with inequalities", calc=False, parts=[
        P(r"Prove that $x^2-6x+10>0$ for all real values of $x$.", 3,
          [r"M1: Completes the square: $(x-3)^2+1$", r"A1: States $(x-3)^2 \geq 0$", r"A1: So $(x-3)^2+1 \geq 1>0$ for all $x$"], d=2),
        P(r"Prove by contradiction that there is no greatest odd integer.", 3,
          [r"B1: Assume there is a greatest odd integer $n$", r"M1: Consider $n+2$, which is odd", r"A1: $n+2>n$, contradicting the assumption, so there is no greatest odd integer"], d=2),
    ]),
    # ------------------------------------------------------------------ indices and surds
    Q("ALG-21", "indices-surds", title="Rationalising and indices", calc=False, parts=[
        P(r"Express $\dfrac{5+\sqrt{3}}{2-\sqrt{3}}$ in the form $a+b\sqrt{3}$, where $a$ and $b$ are integers.", 3,
          [r"M1: Multiplies numerator and denominator by $2+\sqrt{3}$", r"M1: Denominator $4-3=1$; numerator $10+5\sqrt{3}+2\sqrt{3}+3$", r"A1: $13+7\sqrt{3}$"], d=2),
        P(r"Solve $4^{x+1}=8^{2x-1}$", 3, [r"M1: Writes both sides as powers of 2: $2^{2x+2}=2^{6x-3}$", r"M1: Equates powers: $2x+2=6x-3$", r"A1: $x=\frac{5}{4}$"], d=2),
        P(r"Expand and simplify $(3-2\sqrt{5})^2$", 2, [r"M1: Three or four terms of the expansion", r"A1: $29-12\sqrt{5}$"], d=1),
    ]),
    Q("ALG-22", "indices-surds", title="Simplifying expressions with indices", calc=False, parts=[
        P(r"Write $\dfrac{6x^3-2\sqrt{x}}{4x^2}$ in the form $ax^p+bx^q$", 3, [r"M1: Divides each term by $4x^2$", r"A1: $\frac{3}{2}x$", r"A1: $-\frac{1}{2}x^{-\frac{3}{2}}$"], d=2),
        P(r"Given that $y=2^x$, express $8^{x}+4^{x+1}$ in terms of $y$.", 2, [r"M1: $8^x=y^3$ or $4^{x+1}=4y^2$", r"A1: $y^3+4y^2$"], d=2),
        P(r"Simplify fully $\sqrt{75}-\sqrt{12}+\sqrt{48}$", 2, [r"M1: Two of $5\sqrt{3}$, $2\sqrt{3}$, $4\sqrt{3}$", r"A1: $7\sqrt{3}$"], d=1),
    ]),
    Q("ALG-23", "indices-surds", title="A surd area problem", calc=False, parts=[
        P(r"A rectangle has length $(4+\sqrt{2})$ cm and area $(14+3\sqrt{2})$ cm$^2$. Find its width in the form $(a+b\sqrt{2})$ cm.", 4,
          [r"M1: Width $=\frac{14+3\sqrt{2}}{4+\sqrt{2}}$", r"M1: Multiplies by $\frac{4-\sqrt{2}}{4-\sqrt{2}}$", r"A1: $\frac{56-14\sqrt{2}+12\sqrt{2}-6}{14}=\frac{50-2\sqrt{2}}{14}$", r"A1: $\frac{25}{7}-\frac{1}{7}\sqrt{2}$"], d=3),
    ]),
    # ------------------------------------------------------------------ quadratics
    Q("QUA-21", "quadratics", title="Equal roots and completing the square", calc=False, parts=[
        P(r"The equation $x^2+kx+(k+3)=0$ has equal roots. Find the possible values of $k$.", 3, [r"M1: Uses $b^2-4ac=0$: $k^2-4(k+3)=0$", r"M1: Solves $k^2-4k-12=0$", r"A1: $k=6$ or $k=-2$"], d=2),
        P(r"Write $2x^2-8x+3$ in the form $a(x+b)^2+c$", 3, [r"B1: $a=2$", r"M1: $2(x-2)^2 \ldots$", r"A1: $2(x-2)^2-5$"], d=1),
        P(r"Hence state the coordinates of the turning point of $y=2x^2-8x+3$ and the equation of its line of symmetry.", 2, [r"B1: $(2, -5)$", r"B1ft: $x=2$"], d=1),
    ]),
    Q("QUA-22", "quadratics", title="Modelling with a quadratic", parts=[
        P(r"A ball is thrown so that its height, $h$ metres, $t$ seconds after release is modelled by $h=1.5+12t-4.9t^2$. Find the time at which the ball hits the ground.", 3,
          [r"M1: Sets $h=0$ and uses the quadratic formula", r"A1: $t=\frac{12+\sqrt{144+29.4}}{9.8}$", r"A1: $t=2.57$ s (reject the negative root)"], d=2),
        P(r"By completing the square, find the maximum height of the ball.", 3, [r"M1: $-4.9(t^2-\frac{120}{49}t)+1.5$", r"M1: $-4.9(t-\frac{60}{49})^2+1.5+\frac{360}{49}$", r"A1: Maximum height $8.85$ m"], d=3),
        P(r"Give one limitation of the model.", 1, [r"B1: e.g. ignores air resistance / the ball's size / only valid until it hits the ground"], d=1),
    ]),
    # ------------------------------------------------------------------ equations and inequalities
    Q("EQN-21", "equations-inequalities", title="Line and circle", calc=False, parts=[
        P(r"Solve the simultaneous equations $y=2x-1$ and $x^2+y^2=13$", 5,
          [r"M1: Substitutes: $x^2+(2x-1)^2=13$", r"A1: $5x^2-4x-12=0$", r"M1: Solves their quadratic: $(5x+6)(x-2)=0$", r"A1: $x=2$, $x=-\frac{6}{5}$", r"A1: $y=3$, $y=-\frac{17}{5}$"], d=2),
        P(r"Interpret your answer geometrically.", 1, [r"B1: The line meets the circle (centre $O$, radius $\sqrt{13}$) at two points, $(2, 3)$ and $(-\frac{6}{5}, -\frac{17}{5})$"], d=1),
    ]),
    Q("EQN-22", "equations-inequalities", title="Quadratic inequalities and regions", calc=False, parts=[
        P(r"Find the set of values of $x$ for which $x^2-5x-14>0$", 3, [r"M1: Critical values from $(x-7)(x+2)=0$", r"A1: $-2$ and $7$", r"A1: $x<-2$ or $x>7$"], d=1),
        P(r"Find the set of values of $x$ for which both $3x-5<2x+1$ and $x^2-5x-14>0$", 2, [r"M1: $x<6$ combined with their answer", r"A1: $x<-2$"], d=2),
        P(r"Sketch and shade the region defined by $y \geq x^2-4$ and $y \leq 2x+4$, stating the coordinates of the points where the boundaries meet.", 3,
          [r"B1: Parabola and line drawn", r"B1: Intersections $(-2, 0)$ and $(4, 12)$", r"B1: Correct region shaded (above the parabola, below the line)"], d=3),
    ]),
    Q("EQN-23", "equations-inequalities", title="Discriminant inequality", calc=False, parts=[
        P(r"The line $y=kx-3$ does not meet the curve $y=x^2+x+1$. Find the set of possible values of $k$.", 5,
          [r"M1: Equates: $x^2+(1-k)x+4=0$", r"M1: Uses $b^2-4ac<0$", r"A1: $(1-k)^2-16<0$", r"M1: Critical values $k=-3$ and $k=5$", r"A1: $-3<k<5$"], d=3),
    ]),
    # ------------------------------------------------------------------ polynomials
    Q("POL-21", "polynomials", title="Factor theorem", calc=False, parts=[
        P(r"$f(x)=2x^3-3x^2-11x+6$. Use the factor theorem to show that $(x-3)$ is a factor of $f(x)$.", 2, [r"M1: Attempts $f(3)$", r"A1: $f(3)=54-27-33+6=0$ so $(x-3)$ is a factor"], d=1),
        P(r"Hence factorise $f(x)$ completely.", 3, [r"M1: Divides by $(x-3)$ to get $2x^2+3x-2$", r"M1: Factorises their quadratic", r"A1: $(x-3)(2x-1)(x+2)$"], d=2),
        P(r"Sketch $y=f(x)$, showing where the curve meets the axes.", 3, [r"B1: Positive cubic shape", r"B1: Crosses the $x$-axis at $-2$, $\frac{1}{2}$ and $3$", r"B1: Crosses the $y$-axis at $(0, 6)$"], d=2),
    ]),
    Q("POL-22", "polynomials", title="Finding unknown coefficients", calc=False, parts=[
        P(r"$f(x)=x^3+ax^2-4x+b$, where $a$ and $b$ are constants. Given that $(x-1)$ is a factor of $f(x)$ and that $f(-2)=12$, find $a$ and $b$.", 5,
          [r"M1: $f(1)=0$: $1+a-4+b=0$", r"M1: $f(-2)=12$: $-8+4a+8+b=12$", r"A1: Two correct equations $a+b=3$ and $4a+b=12$", r"M1: Solves simultaneously", r"A1: $a=3$, $b=0$"], d=2),
        P(r"Hence solve $f(x)=0$", 2, [r"M1: $x(x^2+3x-4)=0$", r"A1: $x=0$, $1$, $-4$"], d=2),
    ]),
    # ------------------------------------------------------------------ graphs and transformations
    Q("GRF-21", "graphs-transformations", title="Modulus graphs", calc=False, parts=[
        P(r"Sketch the graph of $y=|2x-3|$, stating the coordinates of the points where it meets the axes.", 3, [r"B1: V shape with vertex on the $x$-axis", r"B1: Vertex at $(\frac{3}{2}, 0)$", r"B1: Meets the $y$-axis at $(0, 3)$"], d=1),
        P(r"Solve $|2x-3|=x+1$", 3, [r"M1: Solves $2x-3=x+1$", r"M1: Solves $-(2x-3)=x+1$", r"A1: $x=4$ and $x=\frac{2}{3}$"], d=2),
        P(r"Hence find the set of values of $x$ for which $|2x-3|<x+1$", 1, [r"B1ft: $\frac{2}{3}<x<4$"], d=2),
    ]),
    Q("GRF-22", "graphs-transformations", title="Transforming a curve", calc=False, parts=[
        P(r"The curve $y=f(x)$ has a maximum point at $(2, 5)$. State the coordinates of the maximum point on the curve with equation (i) $y=f(x-3)$ (ii) $y=2f(x)$ (iii) $y=f(2x)+1$", 3,
          [r"B1: $(5, 5)$", r"B1: $(2, 10)$", r"B1: $(1, 6)$"], d=1),
        P(r"Describe fully the transformation that maps $y=x^2$ onto $y=(x+3)^2-4$", 2, [r"M1: Translation", r"A1: 3 units in the negative $x$-direction and 4 units in the negative $y$-direction (vector $-3\mathbf{i}-4\mathbf{j}$)"], d=1),
        P(r"Sketch $y=\dfrac{1}{x-2}+3$, stating the equations of its asymptotes.", 3, [r"B1: Correct shape (reciprocal curve, two branches)", r"B1: Vertical asymptote $x=2$", r"B1: Horizontal asymptote $y=3$"], d=2),
    ]),
    # ------------------------------------------------------------------ functions
    Q("FUN-21", "functions", title="Inverse and composite functions", calc=False, parts=[
        P(r"$f(x)=\dfrac{2x+1}{x-3}$, $x \neq 3$. Find $f^{-1}(x)$", 3, [r"M1: Sets $y=\frac{2x+1}{x-3}$ and rearranges: $xy-3y=2x+1$", r"M1: $x(y-2)=3y+1$", r"A1: $f^{-1}(x)=\frac{3x+1}{x-2}$, $x \neq 2$"], d=2),
        P(r"Show that $ff(x)=\dfrac{5x-1}{10-x}$", 3, [r"M1: $\frac{2\left(\frac{2x+1}{x-3}\right)+1}{\frac{2x+1}{x-3}-3}$", r"M1: Multiplies through by $(x-3)$", r"A1*: $\frac{5x-1}{10-x}$"], d=3),
        P(r"$g(x)=x^2+1$, $x \in \mathbb{R}$. Find $fg(1)$ and state the range of $g$.", 2, [r"B1: $fg(1)=f(2)=-5$", r"B1: $g(x) \geq 1$"], d=1),
    ]),
    Q("FUN-22", "functions", title="Domain, range and modulus functions", calc=False, parts=[
        P(r"$h(x)=3-\mathrm{e}^{2x}$, $x \in \mathbb{R}$. State the range of $h$.", 1, [r"B1: $h(x)<3$"], d=1),
        P(r"Find $h^{-1}(x)$ and state its domain.", 3, [r"M1: $\mathrm{e}^{2x}=3-y$", r"A1: $h^{-1}(x)=\frac{1}{2}\ln(3-x)$", r"B1ft: Domain $x<3$"], d=2),
        P(r"Solve $h(x)=-6$, giving your answer in the form $\ln k$", 2, [r"M1: $\mathrm{e}^{2x}=9$", r"A1: $x=\ln 3$"], d=2),
    ]),
    # ------------------------------------------------------------------ partial fractions
    Q("PFR-21", "partial-fractions", title="Repeated factor", calc=False, parts=[
        P(r"Express $\dfrac{3x^2+x+2}{(x+1)(x-1)^2}$ in partial fractions.", 4,
          [r"B1: Correct form $\frac{A}{x+1}+\frac{B}{x-1}+\frac{C}{(x-1)^2}$", r"M1: Multiplies through and substitutes / compares coefficients", r"A1: Two of $A=1$, $B=2$, $C=3$", r"A1: All three correct"], d=2),
        P(r"Hence find $\displaystyle\int \frac{3x^2+x+2}{(x+1)(x-1)^2}\,dx$", 3, [r"M1: Integrates to obtain log terms", r"A1ft: $\ln|x+1|+2\ln|x-1|$", r"A1ft: $-\frac{3}{x-1}+c$"], d=3),
    ]),
    Q("PFR-22", "partial-fractions", title="Improper fraction", calc=False, parts=[
        P(r"Express $\dfrac{2x^2+3x-4}{x^2+x-2}$ in the form $A+\dfrac{B}{x+2}+\dfrac{C}{x-1}$", 4,
          [r"B1: $A=2$", r"M1: Remainder $x$, so $\frac{x}{(x+2)(x-1)}$ split into partial fractions", r"A1: $B=\frac{2}{3}$", r"A1: $C=\frac{1}{3}$"], d=3),
        P(r"Hence find the exact value of $\displaystyle\int_{2}^{4} \frac{2x^2+3x-4}{x^2+x-2}\,dx$", 4,
          [r"M1: $2x+\frac{2}{3}\ln(x+2)+\frac{1}{3}\ln(x-1)$", r"M1: Applies limits 4 and 2", r"A1: $4+\frac{2}{3}\ln\frac{6}{4}+\frac{1}{3}\ln 3$", r"A1: $4+\frac{1}{3}\ln\frac{27}{4}$ (or equivalent)"], d=4),
    ]),
    # ------------------------------------------------------------------ straight lines
    Q("LIN-21", "straight-lines", title="Perpendicular bisector", calc=False, parts=[
        P(r"The points $A$ and $B$ have coordinates $(2, 5)$ and $(6, -3)$. Find an equation of the perpendicular bisector of $AB$, in the form $ax+by+c=0$", 4,
          [r"B1: Midpoint $(4, 1)$", r"B1: Gradient of $AB=-2$", r"M1: Uses gradient $\frac{1}{2}$ with their midpoint", r"A1: $x-2y-2=0$"], d=2),
        P(r"The perpendicular bisector meets the $y$-axis at $C$. Find the area of triangle $ABC$.", 3, [r"B1: $C=(0, -1)$", r"M1: Uses $\frac{1}{2} \times AB \times$ (distance from $C$ to midpoint) or the shoelace method", r"A1: Area $=20$"], d=3),
    ]),
    Q("LIN-22", "straight-lines", title="Modelling with a straight line", parts=[
        P(r"The cost, £$C$, of hiring a van for $d$ days is a linear function of $d$. Hiring for 3 days costs £165 and for 7 days costs £325. Find an equation for $C$ in terms of $d$.", 3,
          [r"M1: Gradient $\frac{325-165}{7-3}=40$", r"M1: Uses a point to find the intercept", r"A1: $C=40d+45$"], d=1),
        P(r"Interpret the gradient and the intercept in context.", 2, [r"B1: £40 is the cost per day", r"B1: £45 is a fixed charge (e.g. insurance or booking fee)"], d=1),
        P(r"Find the point of intersection of $y=3x-4$ and $2x+5y=31$", 2, [r"M1: Substitutes: $2x+15x-20=31$", r"A1: $(3, 5)$"], d=1),
    ]),
    Q("LIN-23", "straight-lines", title="Parallel and perpendicular lines", calc=False, parts=[
        P(r"The line $l_1$ has equation $3x-4y+12=0$. Find the gradient of $l_1$ and the coordinates of the points where it meets the axes.", 3, [r"B1: Gradient $\frac{3}{4}$", r"B1: $(-4, 0)$", r"B1: $(0, 3)$"], d=1),
        P(r"The line $l_2$ is perpendicular to $l_1$ and passes through $(6, 1)$. Find the distance from $(6, 1)$ to the point where $l_1$ and $l_2$ meet.", 4,
          [r"M1: $l_2$: $y-1=-\frac{4}{3}(x-6)$", r"M1: Solves simultaneously with $l_1$", r"A1: Intersection $(\frac{72}{25}, \frac{129}{25})$", r"A1: Distance $=\frac{26}{5}$"], d=3),
    ]),
    # ------------------------------------------------------------------ circles
    Q("CIR-21", "circles", title="Centre, radius and tangent", calc=False, parts=[
        P(r"The circle $C$ has equation $x^2+y^2-6x+4y-12=0$. Find the centre and radius of $C$.", 3, [r"M1: $(x-3)^2+(y+2)^2=\ldots$", r"A1: Centre $(3, -2)$", r"A1: Radius $5$"], d=1),
        P(r"Verify that $P(6, 2)$ lies on $C$ and find an equation of the tangent to $C$ at $P$.", 4,
          [r"B1: $36+4-36+8-12=0$", r"M1: Gradient of radius $\frac{4}{3}$", r"M1: Tangent gradient $-\frac{3}{4}$ with $P$", r"A1: $3x+4y-26=0$"], d=2),
    ]),
    Q("CIR-22", "circles", title="Circle through three points", calc=False, parts=[
        P(r"The points $A(1, 2)$, $B(7, 2)$ and $D(1, 10)$ lie on a circle. Show that $AB$ is perpendicular to $AD$ and hence find the equation of the circle.", 5,
          [r"M1: $AB$ is horizontal and $AD$ is vertical (or gradient product)", r"A1: So angle $BAD=90°$", r"M1: $BD$ is a diameter (angle in a semicircle)", r"A1: Centre $(4, 6)$, radius $5$", r"A1: $(x-4)^2+(y-6)^2=25$"], d=3),
        P(r"Find the range of values of $k$ for which the line $y=k$ meets the circle at two points.", 2, [r"M1: Uses centre and radius", r"A1: $1<k<11$"], d=2),
    ]),
    # ------------------------------------------------------------------ parametric equations
    Q("PAR-21", "parametric", title="Converting to Cartesian form", calc=False, parts=[
        P(r"A curve has parametric equations $x=t^2-1$, $y=2t+3$. Find a Cartesian equation of the curve in the form $x=f(y)$", 3,
          [r"M1: $t=\frac{y-3}{2}$", r"M1: Substitutes into $x$", r"A1: $x=\frac{(y-3)^2}{4}-1$"], d=2),
        P(r"Find $\dfrac{dy}{dx}$ in terms of $t$ and the equation of the tangent at the point where $t=2$", 4,
          [r"M1: $\frac{dy}{dx}=\frac{2}{2t}$", r"A1: $\frac{1}{t}$", r"M1: At $t=2$: point $(3, 7)$, gradient $\frac{1}{2}$", r"A1: $y=\frac{1}{2}x+\frac{11}{2}$"], d=2),
    ]),
    Q("PAR-22", "parametric", title="Trigonometric parametric equations", calc=False, parts=[
        P(r"A curve has parametric equations $x=3\cos t$, $y=2\sin t$, $0 \leq t<2\pi$. Show that the Cartesian equation is $\dfrac{x^2}{9}+\dfrac{y^2}{4}=1$", 2, [r"M1: Uses $\cos^2 t+\sin^2 t=1$", r"A1*: $\left(\frac{x}{3}\right)^2+\left(\frac{y}{2}\right)^2=1$"], d=2),
        P(r"Find the equation of the normal to the curve at the point where $t=\frac{\pi}{4}$", 5,
          [r"M1: $\frac{dy}{dx}=\frac{2\cos t}{-3\sin t}$", r"A1: $-\frac{2}{3}$ at $t=\frac{\pi}{4}$", r"B1: Point $(\frac{3\sqrt{2}}{2}, \sqrt{2})$", r"M1: Normal gradient $\frac{3}{2}$ with their point", r"A1: $y=\frac{3}{2}x-\frac{5\sqrt{2}}{4}$"], d=3),
    ]),
    Q("PAR-23", "parametric", title="Parametric modelling", parts=[
        P(r"The path of a model glider is given by $x=8t$, $y=20+6t-t^2$, where $x$ and $y$ are in metres and $t$ is the time in seconds. Find the greatest height of the glider.", 3,
          [r"M1: $\frac{dy}{dt}=6-2t=0$", r"A1: $t=3$", r"A1: Greatest height $29$ m"], d=2),
        P(r"Find the horizontal distance travelled when the glider lands.", 3, [r"M1: Solves $20+6t-t^2=0$", r"A1: $t=3+\sqrt{29}=8.39$", r"A1: $x=67.1$ m"], d=3),
    ]),
    # ------------------------------------------------------------------ binomial expansion
    Q("BIN-21", "binomial", title="Positive integer index", calc=False, parts=[
        P(r"Find the first four terms, in ascending powers of $x$, of the binomial expansion of $(2-3x)^5$", 4,
          [r"B1: $32$", r"M1: Correct binomial coefficients with powers of $2$ and $(-3x)$", r"A1: $-240x+720x^2$", r"A1: $-1080x^3$"], d=1),
        P(r"Use your expansion to estimate $1.97^5$, stating the value of $x$ that you use.", 2, [r"M1: $x=0.01$ substituted", r"A1: $29.671$ (accept $29.67$)"], d=2),
    ]),
    Q("BIN-22", "binomial", title="Fractional and negative index", calc=False, parts=[
        P(r"Find the binomial expansion of $\sqrt{1+4x}$ up to and including the term in $x^3$, and state the values of $x$ for which it is valid.", 5,
          [r"M1: $1+\frac{1}{2}(4x)+\frac{\frac{1}{2}(-\frac{1}{2})}{2!}(4x)^2+\ldots$", r"A1: $1+2x$", r"A1: $-2x^2$", r"A1: $+4x^3$", r"B1: $|x|<\frac{1}{4}$"], d=2),
        P(r"Find the first three terms of the expansion of $\dfrac{1}{(2-x)^2}$ in ascending powers of $x$.", 4,
          [r"M1: Writes as $\frac{1}{4}(1-\frac{x}{2})^{-2}$", r"M1: Expands $(1-\frac{x}{2})^{-2}$", r"A1: $\frac{1}{4}+\frac{1}{4}x$", r"A1: $+\frac{3}{16}x^2$"], d=3),
    ]),
    # ------------------------------------------------------------------ sequences and series
    Q("SEQ-21", "sequences-series", title="Arithmetic series", parts=[
        P(r"An arithmetic series has first term 7 and common difference 4. The sum of the first $n$ terms is 900. Find $n$.", 4,
          [r"M1: $\frac{n}{2}(14+4(n-1))=900$", r"A1: $2n^2+5n-900=0$", r"M1: Solves their quadratic", r"A1: $n=20$ only"], d=2),
        P(r"Find $\displaystyle\sum_{r=1}^{20}(3r+2)$", 2, [r"M1: Recognises an arithmetic series with $a=5$, $l=62$", r"A1: $670$"], d=1),
    ]),
    Q("SEQ-22", "sequences-series", title="Geometric series in context", parts=[
        P(r"A geometric series has first term 24 and common ratio $\frac{3}{4}$. Find the sum to infinity and the sum of the first 10 terms.", 3, [r"B1: $S_\infty=96$", r"M1: $\frac{24(1-0.75^{10})}{1-0.75}$", r"A1: $90.6$"], d=1),
        P(r"Find the smallest value of $n$ for which the sum of the first $n$ terms exceeds 95.", 4,
          [r"M1: $96(1-0.75^n)>95$", r"M1: $0.75^n<\frac{1}{96}$", r"M1: Uses logs: $n>\frac{\ln(1/96)}{\ln 0.75}$", r"A1: $n=16$"], d=3),
    ]),
    Q("SEQ-23", "sequences-series", title="Recurrence relations", calc=False, parts=[
        P(r"A sequence is defined by $u_{n+1}=ku_n-3$, $u_1=2$. Find $u_3$ in terms of $k$.", 2, [r"M1: $u_2=2k-3$", r"A1: $u_3=2k^2-3k-3$"], d=1),
        P(r"Given that $u_3=6$, find the possible values of $k$.", 2, [r"M1: $2k^2-3k-9=0$", r"A1: $k=3$ or $k=-\frac{3}{2}$"], d=2),
        P(r"The sequence $v_n$ is defined by $v_n=(-1)^n$. Describe the sequence and find $\displaystyle\sum_{n=1}^{51} v_n$", 2, [r"B1: Periodic (period 2) / oscillating between $-1$ and $1$", r"B1: $-1$"], d=2),
    ]),
]
