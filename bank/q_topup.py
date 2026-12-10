"""Top-up questions (added 2026-12-10): one more for every topic that had seven.  Answers checked in Python."""
from gen.model import Q, P

QUESTIONS = [
    # ================================================================ Pure
    Q("POL-31", "polynomials", title="Factor theorem and remainders", calc=False, parts=[
        P(r"$f(x)=2x^3-3x^2-11x+6$. Use the factor theorem to show that $(x-3)$ is a factor of $f(x)$.", 2, [r"M1: Evaluates $f(3)=54-27-33+6$", r"A1*: $f(3)=0$ so $(x-3)$ is a factor"], d=1),
        P(r"Hence factorise $f(x)$ fully.", 3, [r"M1: Divides to obtain $2x^2+3x-2$", r"M1: Factorises the quadratic", r"A1: $(x-3)(2x-1)(x+2)$"], d=2),
        P(r"Find the remainder when $f(x)$ is divided by $(x+1)$.", 2, [r"M1: Evaluates $f(-1)$", r"A1: $12$"], d=1),
    ]),
    Q("GRF-31", "graphs-transformations", title="Transforming a cubic", calc=False, parts=[
        P(r"Sketch the curve $y=(x-2)^2(x+1)$, showing the coordinates of the points where it meets the axes.", 3,
          [r"B1: Positive cubic shape", r"B1: Touches the $x$-axis at $(2,0)$ and crosses at $(-1,0)$", r"B1: $(0,4)$"], d=1, draw=8),
        P(r"The curve is translated to give $y=f(x+2)$. State the coordinates of the points where the new curve meets the $x$-axis.", 2,
          [r"B1: $(0,0)$ (touches)", r"B1: $(-3,0)$"], d=2),
        P(r"State the coordinates of the point where $y=2f(x)$ meets the $y$-axis.", 1, [r"B1: $(0,8)$"], d=1),
    ]),
    Q("PFR-31", "partial-fractions", title="Partial fractions and an exact integral", parts=[
        P(r"Express $\dfrac{5x+1}{(x-1)(x+2)}$ in partial fractions.", 3, [r"M1: $5x+1\equiv A(x+2)+B(x-1)$", r"A1: $A=2$", r"A1: $B=3$"], d=1),
        P(r"Hence find the exact value of $\displaystyle\int_2^4 \frac{5x+1}{(x-1)(x+2)}\,dx$, giving your answer in the form $\ln k$.", 4,
          [r"M1: $2\ln(x-1)+3\ln(x+2)$", r"M1: Substitutes limits correctly", r"M1: Uses log laws to combine", r"A1: $\ln\frac{243}{8}$"], d=3),
    ]),
    Q("CIR-31", "circles", title="Centre, radius and tangent", calc=False, parts=[
        P(r"The circle $C$ has equation $x^2+y^2-6x+4y-12=0$. Find the centre and radius of $C$.", 3,
          [r"M1: Completes the square: $(x-3)^2+(y+2)^2=25$", r"A1: Centre $(3,-2)$", r"A1: Radius 5"], d=1),
        P(r"Show that the point $P(6,2)$ lies on $C$.", 1, [r"B1*: $(6-3)^2+(2+2)^2=25$"], d=1),
        P(r"Find the equation of the tangent to $C$ at $P$, giving your answer in the form $ax+by+c=0$.", 3,
          [r"M1: Gradient of radius $\frac{4}{3}$", r"M1: Tangent gradient $-\frac{3}{4}$ and line through $P$", r"A1: $3x+4y-26=0$"], d=2),
    ]),
    Q("PAR-31", "parametric", title="A parabola in parametric form", calc=False, parts=[
        P(r"A curve has parametric equations $x=t^2$, $y=2t$. Find a Cartesian equation of the curve.", 2, [r"M1: $t=\frac{y}{2}$", r"A1: $y^2=4x$"], d=1),
        P(r"Find $\dfrac{dy}{dx}$ in terms of $t$.", 2, [r"M1: $\frac{dy}{dt}\div\frac{dx}{dt}=\frac{2}{2t}$", r"A1: $\frac{1}{t}$"], d=2),
        P(r"Find the equation of the normal to the curve at the point where $t=2$.", 3, [r"B1: Point $(4,4)$", r"M1: Normal gradient $-2$", r"A1: $y=-2x+12$"], d=2),
    ]),
    Q("BIN-31", "binomial", title="Expansion with a fractional power", parts=[
        P(r"Find the binomial expansion of $(1+3x)^{\frac{1}{2}}$ in ascending powers of $x$, up to and including the term in $x^3$.", 4,
          [r"M1: Correct binomial structure", r"A1: $1+\frac{3}{2}x$", r"A1: $-\frac{9}{8}x^2$", r"A1: $+\frac{27}{16}x^3$"], d=2),
        P(r"State the range of values of $x$ for which the expansion is valid.", 1, [r"B1: $|x|<\frac{1}{3}$"], d=2),
        P(r"Use your expansion with $x=0.01$ to find an approximation for $\sqrt{1.03}$, giving your answer to 7 decimal places.", 2,
          [r"M1: Substitutes $x=0.01$", r"A1: $1.0148892$"], d=3),
    ]),
    Q("EXM-31", "exp-modelling", title="Depreciation of a car", parts=[
        P(r"The value, £$V$, of a car $t$ years after purchase is modelled by $V=20\,000e^{-0.15t}$. Find the value after 3 years, to the nearest pound.", 2,
          [r"M1: $20\,000e^{-0.45}$", r"A1: £12 753"], d=1),
        P(r"Find $\dfrac{dV}{dt}$ when $t=3$ and interpret your answer.", 2, [r"M1: $-3000e^{-0.15t}$, giving $-1913$", r"A1: Value falling by about £1913 per year at that time"], d=2),
        P(r"Find the year in which the value first falls below £5000.", 3, [r"M1: $e^{-0.15t}<0.25$", r"M1: $t>\frac{\ln 4}{0.15}=9.24$", r"A1: In the 10th year"], d=3),
    ]),
    # ================================================================ Calculus
    Q("DIB-31", "diff-basics", title="Stationary points of a cubic", calc=False, parts=[
        P(r"The curve $C$ has equation $y=x^3-6x^2+9x+1$. Find the coordinates of the stationary points of $C$.", 4,
          [r"M1: $\frac{dy}{dx}=3x^2-12x+9$", r"M1: Sets $=0$: $3(x-1)(x-3)=0$", r"A1: $(1,5)$", r"A1: $(3,1)$"], d=1),
        P(r"Determine the nature of each stationary point.", 2, [r"M1: $\frac{d^2y}{dx^2}=6x-12$", r"A1: $x=1$ maximum, $x=3$ minimum"], d=2),
        P(r"State the set of values of $x$ for which $y$ is increasing.", 1, [r"B1: $x<1$ or $x>3$"], d=2),
    ]),
    Q("DIA-31", "diff-applications", title="Minimising surface area", parts=[
        P(r"An open-topped box has a square base of side $x$ cm and volume 500 cm$^3$. Show that its external surface area, $S$ cm$^2$, is given by $S=x^2+\dfrac{2000}{x}$", 3,
          [r"M1: $x^2h=500$", r"M1: $S=x^2+4xh$", r"A1*: Substitutes $h=\frac{500}{x^2}$"], d=2),
        P(r"Use calculus to find the minimum value of $S$, justifying that it is a minimum.", 5,
          [r"M1: $\frac{dS}{dx}=2x-\frac{2000}{x^2}$", r"M1: Sets $=0$: $x^3=1000$", r"A1: $x=10$", r"A1: $S=300$", r"B1: $\frac{d^2S}{dx^2}=2+\frac{4000}{x^3}=6>0$ so minimum"], d=3),
    ]),
    Q("INB-31", "int-basics", title="Integrating powers and an area", calc=False, parts=[
        P(r"Find $\displaystyle\int\left(2\sqrt{x}+\frac{3}{x^2}\right)dx$", 3, [r"M1: Raises a power by 1", r"A1: $\frac{4}{3}x^{\frac{3}{2}}$", r"A1: $-\frac{3}{x}+c$"], d=1),
        P(r"Find the area of the region bounded by the curve $y=x(4-x)$ and the $x$-axis.", 4,
          [r"B1: Limits 0 and 4", r"M1: Integrates $4x-x^2$", r"M1: Substitutes limits", r"A1: $\frac{32}{3}$"], d=2),
    ]),
    Q("INT-31", "int-techniques", title="Parts and substitution", calc=False, parts=[
        P(r"Find the exact value of $\displaystyle\int_0^1 xe^{2x}\,dx$", 4,
          [r"M1: Parts with $u=x$, $\frac{dv}{dx}=e^{2x}$", r"A1: $\frac{x}{2}e^{2x}-\frac{1}{4}e^{2x}$", r"M1: Substitutes limits", r"A1: $\frac{e^2+1}{4}$"], d=3),
        P(r"Use the substitution $u=x^2+1$ to find $\displaystyle\int 2x(x^2+1)^3\,dx$", 3, [r"M1: $\frac{du}{dx}=2x$", r"M1: $\int u^3\,du$", r"A1: $\frac{(x^2+1)^4}{4}+c$"], d=2),
    ]),
    # ================================================================ Mechanics (g = 9.8 m s^-2)
    Q("SUV-31", "suvat", title="Accelerating and braking", parts=[
        P(r"A car starts from rest and accelerates uniformly at 2.5 m s$^{-2}$ for 8 s. Find its speed and the distance travelled.", 3, [r"M1: $v=u+at$", r"A1: $20$ m s$^{-1}$", r"A1: $80$ m"], d=1),
        P(r"It then decelerates uniformly to rest in a further 100 m. Find the deceleration and the time taken.", 3, [r"M1: $0=20^2-2a(100)$", r"A1: $2$ m s$^{-2}$", r"A1: $10$ s"], d=2),
        P(r"Find the average speed for the whole journey.", 1, [r"B1: $\frac{180}{18}=10$ m s$^{-1}$"], d=2),
    ]),
    Q("VAR-31", "variable-acc", title="Velocity as a function of time", calc=False, parts=[
        P(r"A particle moves in a straight line with velocity $v=6t-t^2$ m s$^{-1}$ for $0\leq t\leq 6$. Find the maximum speed of the particle.", 3,
          [r"M1: $a=6-2t$", r"M1: Sets $a=0$: $t=3$", r"A1: $9$ m s$^{-1}$"], d=2),
        P(r"Find the distance travelled in the 6 seconds.", 3, [r"M1: Integrates: $3t^2-\frac{t^3}{3}$", r"M1: Substitutes limits 0 and 6", r"A1: $36$ m"], d=2),
    ]),
    Q("PRJ-31", "projectiles", title="A ball kicked from the ground", parts=[
        P(r"A ball is kicked from horizontal ground with speed 20 m s$^{-1}$ at 30° above the horizontal. Find the time of flight.", 3,
          [r"M1: Vertical component $10$ m s$^{-1}$", r"M1: $0=10t-4.9t^2$", r"A1: $2.04$ s"], d=2),
        P(r"Find the horizontal range.", 2, [r"M1: $20\cos 30°\times 2.04$", r"A1: $35.3$ m (35 m)"], d=2),
        P(r"Find the greatest height of the ball above the ground.", 2, [r"M1: $0=10^2-2(9.8)h$", r"A1: $5.1$ m"], d=2),
    ]),
    Q("FOR-31", "forces", title="Particles connected over a pulley", parts=[
        P(r"Particles of mass 5 kg and 3 kg are connected by a light inextensible string over a smooth fixed pulley and released from rest. Find the acceleration of the particles.", 3,
          [r"M1: Equation of motion for each particle", r"M1: Eliminates $T$: $5g-3g=8a$", r"A1: $2.45$ m s$^{-2}$"], d=2),
        P(r"Find the tension in the string.", 2, [r"M1: $T-3g=3a$", r"A1: $36.75$ N (36.8 N)"], d=2),
        P(r"Find the magnitude of the force exerted by the string on the pulley.", 1, [r"B1: $2T=73.5$ N"], d=2),
    ]),
    Q("FRI-31", "friction", title="Rough horizontal and inclined planes", parts=[
        P(r"A block of mass 4 kg on rough horizontal ground is pulled by a horizontal force of 20 N. The coefficient of friction is 0.3. Find the acceleration.", 3,
          [r"M1: $F_{\max}=0.3\times 4g=11.76$", r"M1: $20-11.76=4a$", r"A1: $2.06$ m s$^{-2}$"], d=1),
        P(r"The block is placed on a rough plane inclined at 30° to the horizontal, with the same coefficient of friction, and released. Find its acceleration down the plane.", 4,
          [r"M1: $R=4g\cos 30°$", r"M1: $4g\sin 30°-0.3R=4a$", r"A1: Correct equation", r"A1: $2.35$ m s$^{-2}$"], d=3),
    ]),
    Q("MOM-31", "moments", title="A rod on two supports", parts=[
        P(r"A uniform rod $AB$ of length 4 m and mass 12 kg rests horizontally on supports at $A$ and at $C$, where $AC=3$ m. A particle of mass 6 kg is placed at $B$. Find the reactions at $A$ and $C$.", 4,
          [r"M1: Moments about $A$: $3R_C=12g(2)+6g(4)$", r"A1: $R_C=16g=156.8$ N", r"M1: Resolves vertically", r"A1: $R_A=2g=19.6$ N"], d=2),
        P(r"Find the largest mass that can be placed at $B$ without the rod tilting.", 3, [r"M1: Sets $R_A=0$", r"M1: Moments about $C$: $12g(1)=mg(1)$", r"A1: $12$ kg"], d=3),
    ]),
]
