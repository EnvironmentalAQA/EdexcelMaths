"""More Pure practice questions (added 2026-12-09), topics 5-10 of the specification: trigonometry, exponentials and
logarithms, differentiation, integration, numerical methods and vectors. Every answer was checked with sympy."""
from gen.model import Q, P

QUESTIONS = [
    # ------------------------------------------------------------------ trigonometry basics
    Q("TRB-21", "trig-basics", title="Sine and cosine rules", parts=[
        P(r"In triangle $ABC$, $AC=7$ cm, $BC=8$ cm and angle $ACB=60°$. Find the exact length of $AB$.", 2, [r"M1: $AB^2=7^2+8^2-2(7)(8)\cos 60°$", r"A1: $AB=\sqrt{57}$ cm"], d=1),
        P(r"Find the area of the triangle.", 2, [r"M1: $\frac{1}{2}(7)(8)\sin 60°$", r"A1: $14\sqrt{3}=24.2$ cm$^2$"], d=1),
        P(r"Find the size of angle $ABC$, giving your answer to one decimal place.", 2, [r"M1: $\frac{\sin B}{7}=\frac{\sin 60°}{\sqrt{57}}$", r"A1: $53.4°$"], d=2),
    ]),
    Q("TRB-22", "trig-basics", title="Arcs, sectors and segments", parts=[
        P(r"A sector of a circle has radius 6 cm and angle 1.2 radians. Find the arc length and the area of the sector.", 2, [r"B1: Arc $7.2$ cm", r"B1: Area $21.6$ cm$^2$"], d=1),
        P(r"Find the area of the segment cut off by the chord joining the ends of the arc.", 3, [r"M1: Triangle area $\frac{1}{2}(6^2)\sin 1.2$", r"M1: Sector minus triangle", r"A1: $4.82$ cm$^2$"], d=2),
        P(r"Use the small-angle approximations to find an approximate expression for $\dfrac{1-\cos 4\theta}{\theta\sin 2\theta}$ when $\theta$ is small.", 3,
          [r"M1: $\cos 4\theta \approx 1-8\theta^2$ or $\sin 2\theta \approx 2\theta$", r"M1: Substitutes both: $\frac{8\theta^2}{2\theta^2}$", r"A1: $4$"], d=3),
    ]),
    Q("TRB-23", "trig-basics", title="Exact values and graphs", calc=False, parts=[
        P(r"Sketch the graph of $y=\cos(x+60°)$ for $0 \leq x \leq 360°$, giving the coordinates of the points where it meets the axes.", 3,
          [r"B1: Cosine shape translated left by 60°", r"B1: Meets the $y$-axis at $(0, \frac{1}{2})$", r"B1: Meets the $x$-axis at $(30°, 0)$ and $(210°, 0)$"], d=2),
        P(r"Without a calculator, find the exact value of $\sin 120°+\cos 315°$", 2, [r"M1: One correct exact value: $\frac{\sqrt{3}}{2}$ or $\frac{\sqrt{2}}{2}$", r"A1: $\frac{\sqrt{3}+\sqrt{2}}{2}$"], d=2),
    ]),
    # ------------------------------------------------------------------ trigonometric identities
    Q("TRI-21", "trig-identities", title="Harmonic form", parts=[
        P(r"Express $3\cos x+4\sin x$ in the form $R\cos(x-\alpha)$, where $R>0$ and $0<\alpha<90°$. Give $\alpha$ to 2 decimal places.", 3, [r"B1: $R=5$", r"M1: $\tan\alpha=\frac{4}{3}$", r"A1: $\alpha=53.13°$"], d=2),
        P(r"Hence solve $3\cos x+4\sin x=2.5$ for $0 \leq x<360°$", 3, [r"M1: $\cos(x-53.13°)=0.5$", r"A1: $x=113.13°$", r"A1: $x=353.13°$"], d=2),
        P(r"State the maximum value of $\dfrac{10}{3\cos x+4\sin x+7}$ and the smallest positive value of $x$ at which it occurs.", 3,
          [r"M1: Maximum when $\cos(x-\alpha)=-1$", r"A1: Maximum value $5$", r"A1: $x=233.13°$"], d=3),
    ]),
    Q("TRI-22", "trig-identities", title="Proving identities", calc=False, parts=[
        P(r"Prove that $\dfrac{1-\cos 2x}{\sin 2x} \equiv \tan x$", 3, [r"M1: Uses $\cos 2x=1-2\sin^2x$ and $\sin 2x=2\sin x\cos x$", r"M1: $\frac{2\sin^2x}{2\sin x\cos x}$", r"A1*: $=\frac{\sin x}{\cos x}=\tan x$"], d=2),
        P(r"Prove that $\sec^2 x+\mathrm{cosec}^2 x \equiv \sec^2 x\,\mathrm{cosec}^2 x$", 3, [r"M1: Writes in terms of $\sin x$ and $\cos x$", r"M1: $\frac{\sin^2 x+\cos^2 x}{\sin^2 x\cos^2 x}$", r"A1*: $=\frac{1}{\sin^2x\cos^2x}=\sec^2x\,\mathrm{cosec}^2x$"], d=3),
        P(r"Show that $\cos 3x \equiv 4\cos^3x-3\cos x$", 4,
          [r"M1: $\cos(2x+x)=\cos 2x\cos x-\sin 2x\sin x$", r"M1: Uses double-angle formulae", r"M1: Replaces $\sin^2 x$ with $1-\cos^2x$", r"A1*: $4\cos^3x-3\cos x$"], d=4),
    ]),
    Q("TRI-23", "trig-identities", title="Reciprocal functions and inverse trig", parts=[
        P(r"Solve $\tan^2 x+3\sec x=9$ for $0 \leq x<360°$", 5,
          [r"M1: Uses $\tan^2 x=\sec^2 x-1$", r"A1: $\sec^2 x+3\sec x-10=0$", r"M1: Solves: $\sec x=2$ or $\sec x=-5$", r"A1: $x=60°, 300°$", r"A1: $x=101.5°, 258.5°$"], d=3),
        P(r"Sketch $y=\arcsin x$, stating its domain and range.", 3, [r"B1: Correct shape through the origin", r"B1: Domain $-1 \leq x \leq 1$", r"B1: Range $-\frac{\pi}{2} \leq y \leq \frac{\pi}{2}$"], d=2),
    ]),
    # ------------------------------------------------------------------ trigonometric equations
    Q("TRE-21", "trig-equations", title="Double-angle equations", calc=False, parts=[
        P(r"Solve $\sin 2x=\cos x$ for $0 \leq x<2\pi$", 4, [r"M1: $2\sin x\cos x=\cos x$", r"M1: $\cos x(2\sin x-1)=0$", r"A1: $x=\frac{\pi}{2}, \frac{3\pi}{2}$", r"A1: $x=\frac{\pi}{6}, \frac{5\pi}{6}$"], d=2),
        P(r"Solve $\tan(2x-30°)=\sqrt{3}$ for $0 \leq x<360°$", 3, [r"M1: $2x-30°=60°$", r"M1: Adds multiples of $180°$ in the range $-30°$ to $690°$", r"A1: $x=45°, 135°, 225°, 315°$"], d=2),
    ]),
    Q("TRE-22", "trig-equations", title="Quadratic in sine", parts=[
        P(r"Show that $2\cos^2 x+3\sin x=3$ can be written as $2\sin^2 x-3\sin x+1=0$", 2, [r"M1: Uses $\cos^2 x=1-\sin^2 x$", r"A1*: Correct rearrangement"], d=1),
        P(r"Hence solve $2\cos^2 x+3\sin x=3$ for $0 \leq x<360°$", 3, [r"M1: $(2\sin x-1)(\sin x-1)=0$", r"A1: $x=30°, 150°$", r"A1: $x=90°$"], d=2),
        P(r"Hence find the smallest positive solution of $2\cos^2 2\theta+3\sin 2\theta=3$", 1, [r"B1ft: $\theta=15°$"], d=3),
    ]),
    # ------------------------------------------------------------------ exponentials and logarithms
    Q("EXL-21", "exp-log", title="Log laws and exponential equations", calc=False, parts=[
        P(r"Solve $\log_2(x+3)+\log_2(x-1)=5$", 4, [r"M1: Combines: $\log_2[(x+3)(x-1)]=5$", r"M1: $(x+3)(x-1)=32$", r"A1: $x^2+2x-35=0$", r"A1: $x=5$ only"], d=2),
        P(r"Solve $\mathrm{e}^{2x}-5\mathrm{e}^x+6=0$, giving exact answers.", 3, [r"M1: Treats as a quadratic in $\mathrm{e}^x$", r"A1: $\mathrm{e}^x=2$ or $3$", r"A1: $x=\ln 2$, $x=\ln 3$"], d=2),
        P(r"Solve $3^{2x-1}=7$, giving your answer to 3 significant figures.", 2, [r"M1: $(2x-1)\ln 3=\ln 7$", r"A1: $x=1.39$"], d=1),
    ]),
    Q("EXL-22", "exp-log", title="Graphs of exponentials and logs", calc=False, parts=[
        P(r"Sketch on the same axes $y=\mathrm{e}^{x}$ and $y=\ln x$, showing the points where each meets the axes and any asymptotes.", 4,
          [r"B1: $y=\mathrm{e}^x$ through $(0, 1)$, asymptote $y=0$", r"B1: $y=\ln x$ through $(1, 0)$, asymptote $x=0$", r"B1: Curves are reflections in $y=x$", r"B1: Correct shapes and behaviour"], d=1),
        P(r"Show that the equation $\ln x=4-x$ has a root between $x=2$ and $x=3$.", 2, [r"M1: Evaluates $\ln x+x-4$ at 2 and 3: $-1.31$ and $0.10$", r"A1: Change of sign and continuous function, so a root lies in $(2, 3)$"], d=2),
    ]),
    Q("EXL-23", "exp-log", title="Reducing to linear form", parts=[
        P(r"The variables $V$ and $t$ are believed to satisfy $V=ab^t$. Show that this leads to a straight line when $\log_{10} V$ is plotted against $t$, and state the gradient and intercept.", 3,
          [r"M1: $\log_{10}V=\log_{10}a+t\log_{10}b$", r"A1: Gradient $\log_{10}b$", r"A1: Intercept $\log_{10}a$"], d=2),
        P(r"The line has gradient $-0.0969$ and intercept $3.477$. Find $a$ and $b$ to 3 significant figures and interpret $b$ in context, where $V$ is the value of a car in pounds and $t$ its age in years.", 4,
          [r"M1: $a=10^{3.477}$", r"A1: $a=3000$", r"A1: $b=10^{-0.0969}=0.800$", r"B1: The car loses 20% of its value each year"], d=3),
    ]),
    # ------------------------------------------------------------------ exponential modelling
    Q("EXM-21", "exp-modelling", title="Newton's law of cooling", parts=[
        P(r"The temperature, $T$ °C, of a cup of tea $t$ minutes after it is made is modelled by $T=20+60\mathrm{e}^{-0.05t}$. State the initial temperature and the room temperature.", 2, [r"B1: $80$ °C", r"B1: $20$ °C"], d=1),
        P(r"Find the time taken for the tea to cool to 50 °C.", 3, [r"M1: $60\mathrm{e}^{-0.05t}=30$", r"M1: $-0.05t=\ln 0.5$", r"A1: $t=13.9$ minutes"], d=2),
        P(r"Find the rate at which the temperature is falling when $t=10$", 2, [r"M1: $\frac{dT}{dt}=-3\mathrm{e}^{-0.05t}$", r"A1: Falling at $1.82$ °C per minute"], d=2),
    ]),
    Q("EXM-22", "exp-modelling", title="Population growth", parts=[
        P(r"A bacterial population is modelled by $P=P_0\mathrm{e}^{kt}$, where $t$ is in hours. It doubles every 3 hours. Find the exact value of $k$.", 2, [r"M1: $2=\mathrm{e}^{3k}$", r"A1: $k=\frac{1}{3}\ln 2$"], d=2),
        P(r"Initially there are 500 bacteria. Find the time at which the population first exceeds 100 000.", 3, [r"M1: $500\mathrm{e}^{kt}=100000$", r"M1: $t=\frac{\ln 200}{k}$", r"A1: $t=22.9$ hours"], d=2),
        P(r"Give a reason why the model may not be suitable for large values of $t$.", 1, [r"B1: e.g. limited food/space means growth cannot continue indefinitely"], d=1),
    ]),
    # ------------------------------------------------------------------ differentiation
    Q("DIB-21", "diff-basics", title="Gradient and tangents", calc=False, parts=[
        P(r"Find the coordinates of the point on $y=3x^2-5x+2$ where the gradient is 7.", 3, [r"M1: $\frac{dy}{dx}=6x-5$", r"M1: $6x-5=7$", r"A1: $(2, 4)$"], d=1),
        P(r"Find the equation of the tangent to $y=\dfrac{8}{x^2}$ at the point where $x=2$", 4, [r"M1: $\frac{dy}{dx}=-16x^{-3}$", r"A1: Gradient $-2$", r"B1: Point $(2, 2)$", r"A1: $y=-2x+6$"], d=2),
    ]),
    Q("DIB-22", "diff-basics", title="Second derivative and points of inflection", calc=False, parts=[
        P(r"The curve $y=x^4-4x^3$ has stationary points. Find their coordinates.", 4, [r"M1: $\frac{dy}{dx}=4x^3-12x^2$", r"M1: $4x^2(x-3)=0$", r"A1: $(0, 0)$", r"A1: $(3, -27)$"], d=2),
        P(r"Determine the nature of each stationary point.", 3, [r"M1: $\frac{d^2y}{dx^2}=12x^2-24x$", r"A1: At $x=3$: $36>0$, minimum", r"A1: At $x=0$: second derivative 0 and $\frac{dy}{dx}<0$ on both sides, so a stationary point of inflection"], d=3),
        P(r"Find the $x$-coordinates of the points where the curve is concave.", 2, [r"M1: $12x^2-24x<0$", r"A1: $0<x<2$"], d=3),
    ]),
    Q("DIT-21", "diff-techniques", title="Chain, product and quotient", calc=False, parts=[
        P(r"Differentiate $y=\dfrac{x}{\sqrt{1+x^2}}$, simplifying your answer.", 3, [r"M1: Quotient (or product) rule", r"M1: Chain rule on $(1+x^2)^{\frac{1}{2}}$", r"A1: $\frac{1}{(1+x^2)^{\frac{3}{2}}}$"], d=3),
        P(r"Find the gradient of $y=\tan 3x$ at $x=\frac{\pi}{12}$", 2, [r"M1: $3\sec^2 3x$", r"A1: $6$"], d=2),
        P(r"Differentiate $y=\sin^3 2x$", 2, [r"M1: $3\sin^2 2x \times \ldots$", r"A1: $6\sin^2 2x\cos 2x$"], d=2),
    ]),
    Q("DIT-22", "diff-techniques", title="Implicit differentiation", calc=False, parts=[
        P(r"The curve $C$ has equation $x^2+xy+y^2=7$. Find $\dfrac{dy}{dx}$ in terms of $x$ and $y$.", 4,
          [r"M1: Differentiates implicitly: $2x+\left(y+x\frac{dy}{dx}\right)+2y\frac{dy}{dx}=0$", r"B1: Correct product rule on $xy$", r"M1: Collects terms in $\frac{dy}{dx}$", r"A1: $\frac{dy}{dx}=-\frac{2x+y}{x+2y}$"], d=3),
        P(r"Find the gradient of $C$ at $(1, 2)$.", 1, [r"B1: $-\frac{4}{5}$"], d=2),
        P(r"Differentiate $y=3^x$", 2, [r"M1: $y=\mathrm{e}^{x\ln 3}$ or quotes $a^x\ln a$", r"A1: $3^x\ln 3$"], d=2),
    ]),
    Q("DIA-21", "diff-applications", title="Optimisation", parts=[
        P(r"An open box has a square base of side $x$ cm and a volume of 500 cm$^3$. Show that its surface area is $S=x^2+\dfrac{2000}{x}$", 3, [r"M1: Height $h=\frac{500}{x^2}$", r"M1: $S=x^2+4xh$", r"A1*: $x^2+\frac{2000}{x}$"], d=2),
        P(r"Use calculus to find the minimum surface area, justifying that it is a minimum.", 5,
          [r"M1: $\frac{dS}{dx}=2x-\frac{2000}{x^2}$", r"M1: Sets to zero: $x^3=1000$", r"A1: $x=10$", r"A1: $S=300$ cm$^2$", r"B1: $\frac{d^2S}{dx^2}=2+\frac{4000}{x^3}=6>0$, so minimum"], d=3),
    ]),
    Q("DIA-22", "diff-applications", title="Connected rates of change", calc=False, parts=[
        P(r"A spherical balloon is inflated at a rate of 50 cm$^3$ s$^{-1}$. Find the rate at which the radius is increasing when the radius is 5 cm.", 4,
          [r"B1: $\frac{dV}{dr}=4\pi r^2$", r"M1: $\frac{dr}{dt}=\frac{dV}{dt} \div \frac{dV}{dr}$", r"A1: $\frac{50}{100\pi}$", r"A1: $\frac{1}{2\pi}=0.159$ cm s$^{-1}$"], d=3),
        P(r"Find the rate at which the surface area is increasing at that instant.", 2, [r"M1: $\frac{dA}{dt}=8\pi r\frac{dr}{dt}$", r"A1: $20$ cm$^2$ s$^{-1}$"], d=3),
    ]),
    # ------------------------------------------------------------------ integration
    Q("INB-21", "int-basics", title="Area under a curve", calc=False, parts=[
        P(r"Find $\displaystyle\int (2x+1)^4\,dx$", 2, [r"M1: $k(2x+1)^5$", r"A1: $\frac{1}{10}(2x+1)^5+c$"], d=2),
        P(r"Find the area enclosed by the curve $y=4x-x^2$ and the curve $y=x^2$", 4, [r"M1: Intersections at $x=0$ and $x=2$", r"M1: $\int_0^2 (4x-2x^2)\,dx$", r"A1: $\left[2x^2-\frac{2}{3}x^3\right]_0^2$", r"A1: $\frac{8}{3}$"], d=3),
        P(r"Evaluate $\displaystyle\int_1^3 (x^2-4x+3)\,dx$ and explain why the answer is negative.", 3, [r"M1: Integrates correctly", r"A1: $-\frac{4}{3}$", r"B1: The curve lies below the $x$-axis between $x=1$ and $x=3$"], d=2),
    ]),
    Q("INB-22", "int-basics", title="Integration with indices", calc=False, parts=[
        P(r"Find $\displaystyle\int \left(6x^2-\frac{4}{x^3}+3\sqrt{x}\right)dx$", 4, [r"M1: Raises a power by one", r"A1: $2x^3$", r"A1: $+2x^{-2}$", r"A1: $+2x^{\frac{3}{2}}+c$"], d=1),
        P(r"A curve passes through $(1, 5)$ and has gradient function $\dfrac{dy}{dx}=3x^2-2x+4$. Find its equation.", 3, [r"M1: $y=x^3-x^2+4x+c$", r"M1: Uses $(1, 5)$", r"A1: $y=x^3-x^2+4x+1$"], d=1),
    ]),
    Q("INT-21", "int-techniques", title="By parts and by substitution", calc=False, parts=[
        P(r"Find the exact value of $\displaystyle\int_0^1 x\mathrm{e}^{2x}\,dx$", 4, [r"M1: Parts with $u=x$: $\frac{1}{2}x\mathrm{e}^{2x}-\int\frac{1}{2}\mathrm{e}^{2x}\,dx$", r"A1: $\frac{1}{2}x\mathrm{e}^{2x}-\frac{1}{4}\mathrm{e}^{2x}$", r"M1: Applies limits", r"A1: $\frac{1}{4}(\mathrm{e}^2+1)$"], d=3),
        P(r"Use the substitution $u=x^2+5$ to find the exact value of $\displaystyle\int_0^2 x\sqrt{x^2+5}\,dx$", 4,
          [r"M1: $\frac{du}{dx}=2x$; integral becomes $\int \frac{1}{2}u^{\frac{1}{2}}\,du$", r"A1: $\frac{1}{3}u^{\frac{3}{2}}$", r"M1: Limits 5 and 9", r"A1: $9-\frac{5\sqrt{5}}{3}$"], d=3),
    ]),
    Q("INT-22", "int-techniques", title="Trigonometric integrals", calc=False, parts=[
        P(r"Find the exact value of $\displaystyle\int_0^{\frac{\pi}{2}} \sin^2 x\,dx$", 3, [r"M1: Uses $\sin^2 x=\frac{1}{2}(1-\cos 2x)$", r"A1: $\frac{1}{2}x-\frac{1}{4}\sin 2x$", r"A1: $\frac{\pi}{4}$"], d=2),
        P(r"Find $\displaystyle\int \tan^2 x\,dx$", 2, [r"M1: $\tan^2 x=\sec^2 x-1$", r"A1: $\tan x-x+c$"], d=2),
        P(r"Find the exact value of $\displaystyle\int_0^{\frac{\pi}{4}} x\cos 2x\,dx$", 4, [r"M1: Parts: $\frac{1}{2}x\sin 2x-\int\frac{1}{2}\sin 2x\,dx$", r"A1: $\frac{1}{2}x\sin 2x+\frac{1}{4}\cos 2x$", r"M1: Applies limits", r"A1: $\frac{\pi}{8}-\frac{1}{4}$"], d=3),
    ]),
    # ------------------------------------------------------------------ differential equations
    Q("DEQ-21", "diff-equations", title="Separating variables", calc=False, parts=[
        P(r"Solve $\dfrac{dy}{dx}=xy^2$, given that $y=1$ when $x=1$, giving $y$ in terms of $x$.", 5,
          [r"M1: Separates: $\int y^{-2}\,dy=\int x\,dx$", r"A1: $-\frac{1}{y}=\frac{1}{2}x^2+c$", r"M1: Uses $x=1$, $y=1$", r"A1: $c=-\frac{3}{2}$", r"A1: $y=\frac{2}{3-x^2}$"], d=3),
        P(r"Solve $\dfrac{dy}{dx}=2xy$ with $y=3$ when $x=0$", 3, [r"M1: $\int\frac{1}{y}\,dy=\int 2x\,dx$", r"A1: $\ln y=x^2+c$", r"A1: $y=3\mathrm{e}^{x^2}$"], d=2),
    ]),
    Q("DEQ-22", "diff-equations", title="Logistic model", parts=[
        P(r"A population of fish, $P$ thousand, is modelled by $\dfrac{dP}{dt}=0.2P\left(1-\dfrac{P}{10}\right)$. Explain why the population will never exceed 10 thousand if it starts below 10 thousand.", 2,
          [r"M1: $\frac{dP}{dt} \to 0$ as $P \to 10$", r"A1: So $P$ approaches but does not exceed 10 (limiting value)"], d=3),
        P(r"Given that $P=1$ when $t=0$, show that $P=\dfrac{10}{1+9\mathrm{e}^{-0.2t}}$", 6,
          [r"M1: Separates: $\int\frac{10}{P(10-P)}\,dP=\int 0.2\,dt$", r"M1: Partial fractions: $\frac{1}{P}+\frac{1}{10-P}$", r"A1: $\ln P-\ln(10-P)=0.2t+c$", r"M1: Uses $P=1$, $t=0$: $c=-\ln 9$",
           r"M1: Rearranges $\frac{P}{10-P}=\frac{1}{9}\mathrm{e}^{0.2t}$", r"A1*: $P=\frac{10}{1+9\mathrm{e}^{-0.2t}}$"], d=4),
    ]),
    # ------------------------------------------------------------------ numerical methods
    Q("NUM-21", "numerical", title="Newton-Raphson and iteration", parts=[
        P(r"Show that $f(x)=x^3-2x-5$ has a root $\alpha$ in the interval $[2, 2.1]$", 2, [r"M1: $f(2)=-1$, $f(2.1)=0.061$", r"A1: Sign change and $f$ continuous, so root in interval"], d=1),
        P(r"Taking $x_0=2$, apply the Newton–Raphson method twice to find $x_2$, giving your answer to 5 decimal places.", 4, [r"B1: $f'(x)=3x^2-2$", r"M1: $x_1=2-\frac{-1}{10}=2.1$", r"M1: $x_2=2.1-\frac{0.061}{11.23}$", r"A1: $2.09457$"], d=2),
        P(r"Use the iteration $x_{n+1}=\sqrt[3]{2x_n+5}$ with $x_0=2$ to find $x_2$, to 4 decimal places.", 2, [r"M1: $x_1=2.0801$", r"A1: $x_2=2.0924$"], d=1),
    ]),
    Q("NUM-22", "numerical", title="Trapezium rule", parts=[
        P(r"Use the trapezium rule with four strips to estimate $\displaystyle\int_0^2 \sqrt{1+x^3}\,dx$, giving your answer to 3 decimal places.", 4,
          [r"B1: $y$ values $1$, $1.0607$, $1.4142$, $2.0917$, $3$", r"M1: $\frac{0.5}{2}\{1+3+2(1.0607+1.4142+2.0917)\}$", r"A1ft: Correct structure", r"A1: $3.283$"], d=2),
        P(r"State, with a reason, whether your answer is an overestimate or an underestimate.", 1, [r"B1: Overestimate, as the curve is convex (concave up) on most of the interval, so trapezia lie above the curve"], d=3),
        P(r"Show that $\mathrm{e}^x=3x$ has a root between 1.5 and 1.6.", 2, [r"M1: $\mathrm{e}^x-3x$ at 1.5 and 1.6: $-0.0183$ and $0.153$", r"A1: Sign change, continuous, so root"], d=1),
    ]),
    Q("NUM-23", "numerical", title="Failure of numerical methods", calc=False, parts=[
        P(r"Explain why the Newton–Raphson method fails for $f(x)=x^3-3x+1$ with $x_0=1$", 2, [r"M1: $f'(1)=0$", r"A1: Division by zero: the tangent is horizontal and does not meet the $x$-axis"], d=3),
        P(r"Sketch a cobweb or staircase diagram to explain what is meant by a convergent iteration.", 2, [r"B1: Correct staircase or cobweb drawn between $y=x$ and $y=g(x)$", r"B1: Successive values approach the root"], d=2),
    ]),
    # ------------------------------------------------------------------ vectors
    Q("VEC-21", "vectors", title="Magnitude and direction", calc=False, parts=[
        P(r"$\mathbf{a}=3\mathbf{i}-2\mathbf{j}+\mathbf{k}$ and $\mathbf{b}=\mathbf{i}+4\mathbf{j}-2\mathbf{k}$. Find $|\mathbf{a}-\mathbf{b}|$", 2, [r"M1: $\mathbf{a}-\mathbf{b}=2\mathbf{i}-6\mathbf{j}+3\mathbf{k}$", r"A1: $7$"], d=1),
        P(r"Find a unit vector in the direction of $\mathbf{a}-\mathbf{b}$", 1, [r"B1: $\frac{1}{7}(2\mathbf{i}-6\mathbf{j}+3\mathbf{k})$"], d=1),
        P(r"Find the angle that $2\mathbf{i}-5\mathbf{j}$ makes with the positive $x$-axis.", 2, [r"M1: $\tan\theta=\frac{5}{2}$", r"A1: $68.2°$ below the axis (or $291.8°$)"], d=2),
    ]),
    Q("VEC-22", "vectors", title="Geometry with vectors", calc=False, parts=[
        P(r"$OABC$ is a parallelogram with $\overrightarrow{OA}=\mathbf{a}$ and $\overrightarrow{OC}=\mathbf{c}$. $M$ is the midpoint of $AB$. Find $\overrightarrow{OM}$ in terms of $\mathbf{a}$ and $\mathbf{c}$.", 2, [r"M1: $\overrightarrow{OM}=\mathbf{a}+\frac{1}{2}\mathbf{c}$ attempted", r"A1: $\mathbf{a}+\frac{1}{2}\mathbf{c}$"], d=2),
        P(r"The line $OM$ meets the diagonal $AC$ at $X$. Given that $\overrightarrow{OX}=\lambda\overrightarrow{OM}$ and $\overrightarrow{AX}=\mu\overrightarrow{AC}$, find $\lambda$ and $\mu$.", 5,
          [r"M1: $\overrightarrow{OX}=\lambda\mathbf{a}+\frac{\lambda}{2}\mathbf{c}$", r"M1: $\overrightarrow{OX}=\mathbf{a}+\mu(\mathbf{c}-\mathbf{a})$", r"M1: Equates coefficients: $\lambda=1-\mu$ and $\frac{\lambda}{2}=\mu$", r"A1: $\lambda=\frac{2}{3}$", r"A1: $\mu=\frac{1}{3}$"], d=4),
    ]),
    Q("VEC-23", "vectors", title="3D distances", calc=False, parts=[
        P(r"The points $A$ and $B$ have coordinates $(2, 1, -3)$ and $(5, -1, 3)$. Find $\overrightarrow{AB}$ and the distance $AB$.", 2, [r"B1: $3\mathbf{i}-2\mathbf{j}+6\mathbf{k}$", r"B1: $7$"], d=1),
        P(r"The point $C$ is such that $ABCD$ is a parallelogram, where $D$ is $(0, 4, 1)$. Find the coordinates of $C$.", 2, [r"M1: $\overrightarrow{OC}=\overrightarrow{OD}+\overrightarrow{AB}$", r"A1: $(3, 2, 7)$"], d=2),
    ]),
]
