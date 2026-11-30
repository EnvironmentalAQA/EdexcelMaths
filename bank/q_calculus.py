"""Pure topics 7-8: differentiation; integration; differential equations (spec 7.1-8.8)."""
from gen.model import Q, P

QUESTIONS = [
    # ------------------------------------------------------------------ differentiation basics
    Q("DIB-01", "diff-basics", title="Stationary points of a cubic", calc=False, parts=[
        P(r"The curve $C$ has equation $y=2x^3-9x^2+12x-4$. Find $\dfrac{dy}{dx}$", 2, [r"M1: Reduces at least one power by one correctly", r"A1: $6x^2-18x+12$"], d=1),
        P(r"Find the coordinates of the stationary points of $C$.", 4,
          [r"M1: Sets their $\frac{dy}{dx}=0$", r"M1: Solves: $6(x-1)(x-2)=0$", r"A1: $x=1$, $x=2$", r"A1: $(1, 1)$ and $(2, 0)$"], d=2),
        P(r"Determine the nature of each stationary point.", 2,
          [r"M1: $\frac{d^2y}{dx^2}=12x-18$ evaluated at both points (or a sign test)", r"A1: $(1, 1)$ maximum, $(2, 0)$ minimum"], d=2),
    ]),
    Q("DIB-02", "diff-basics", title="Tangent and normal", parts=[
        P(r"The curve $C$ has equation $y=x^2-4\sqrt{x}+3$, $x>0$. Find $\dfrac{dy}{dx}$", 3,
          [r"M1: Writes $\sqrt{x}=x^{\frac{1}{2}}$ and differentiates a power", r"A1: $2x$", r"A1: $-2x^{-\frac{1}{2}}$"], d=1),
        P(r"Find an equation of the tangent to $C$ at the point where $x=4$, giving your answer in the form $y=mx+c$", 3,
          [r"B1: $y=11$ at $x=4$", r"M1: Gradient $8-1=7$ used with their point", r"A1: $y=7x-17$"], d=2),
        P(r"Find an equation of the normal to $C$ at this point, in the form $ax+by+c=0$ where $a$, $b$ and $c$ are integers.", 2,
          [r"M1: Gradient $-\frac{1}{7}$ with their point", r"A1: $x+7y-81=0$"], d=2),
    ]),
    Q("DIB-03", "diff-basics", title="First principles: a cubic", calc=False, parts=[
        P(r"Prove, from first principles, that the derivative of $x^3$ is $3x^2$", 4,
          [r"B1: Uses $\frac{(x+h)^3-x^3}{h}$ or equivalent", r"M1: Expands $(x+h)^3=x^3+3x^2h+3xh^2+h^3$", r"M1: Simplifies to $3x^2+3xh+h^2$",
           r"A1*: Takes the limit as $h \to 0$ to get $3x^2$, with correct notation"], d=3),
    ]),
    Q("DIB-04", "diff-basics", title="First principles: sin x", also=["trig-basics"], parts=[
        P(r"Given that $\dfrac{\sin h}{h} \to 1$ and $\dfrac{\cos h-1}{h} \to 0$ as $h \to 0$, prove from first principles that the derivative of $\sin x$ is $\cos x$", 5,
          [r"B1: $\frac{\sin(x+h)-\sin x}{h}$", r"M1: Uses $\sin(x+h)=\sin x\cos h+\cos x\sin h$", r"M1: Groups: $\sin x\left(\frac{\cos h-1}{h}\right)+\cos x\left(\frac{\sin h}{h}\right)$",
           r"M1: Applies the given limits", r"A1*: $\to \cos x$ as $h \to 0$, with correct conclusion"], d=4),
    ]),
    Q("DIB-05", "diff-basics", title="Increasing and decreasing functions", calc=False, parts=[
        P(r"Show that $f(x)=x^3+3x^2+6x-2$ is an increasing function.", 4,
          [r"M1: $f'(x)=3x^2+6x+6$", r"M1: Completes the square: $3(x+1)^2+3$", r"A1: States $(x+1)^2 \geq 0$", r"A1: So $f'(x) \geq 3>0$: increasing for all $x$"], d=3),
        P(r"Find the set of values of $x$ for which $g(x)=x^3-6x^2$ is decreasing.", 3,
          [r"M1: $g'(x)=3x^2-12x$", r"M1: Solves $3x(x-4)<0$", r"A1: $0<x<4$ (accept $0 \leq x \leq 4$)"], d=2),
    ]),
    # ------------------------------------------------------------------ differentiation techniques
    Q("DIT-01", "diff-techniques", title="Product, quotient and chain rules", calc=False, parts=[
        P(r"Differentiate $y=x^2\mathrm{e}^{3x}$", 2, [r"M1: Product rule form $Ax\mathrm{e}^{3x}+Bx^2\mathrm{e}^{3x}$", r"A1: $2x\mathrm{e}^{3x}+3x^2\mathrm{e}^{3x}$"], d=2),
        P(r"Differentiate $y=\dfrac{\ln x}{x^2}$, simplifying your answer.", 3,
          [r"M1: Quotient rule form", r"A1: $\frac{x^2 \cdot \frac{1}{x}-2x\ln x}{x^4}$", r"A1: $\frac{1-2\ln x}{x^3}$"], d=3),
        P(r"Differentiate $y=\sin^3 2x$", 2, [r"M1: $k\sin^2 2x\cos 2x$", r"A1: $6\sin^2 2x\cos 2x$"], d=3),
    ]),
    Q("DIT-02", "diff-techniques", title="Implicit differentiation", parts=[
        P(r"The curve $C$ has equation $x^2+3xy+y^2=11$. Find $\dfrac{dy}{dx}$ in terms of $x$ and $y$.", 4,
          [r"M1: Differentiates $y^2$ to $2y\frac{dy}{dx}$", r"M1: Product rule on $3xy$: $3y+3x\frac{dy}{dx}$", r"A1: $2x+3y+3x\frac{dy}{dx}+2y\frac{dy}{dx}=0$",
           r"A1: $\frac{dy}{dx}=-\frac{2x+3y}{3x+2y}$"], d=3),
        P(r"Find an equation of the tangent to $C$ at the point $(1, 2)$, giving your answer in the form $ax+by+c=0$", 3,
          [r"M1: Substitutes to get gradient $-\frac{8}{7}$", r"M1: Uses $y-2=m(x-1)$", r"A1: $8x+7y-22=0$"], d=3),
    ]),
    Q("DIT-03", "diff-techniques", title="Parametric differentiation", also=["parametric"], calc=False, parts=[
        P(r"A curve has parametric equations $x=t^3-3t$, $y=t^2+1$. Find $\dfrac{dy}{dx}$ in terms of $t$.", 2, [r"M1: $\frac{dy/dt}{dx/dt}$", r"A1: $\frac{2t}{3t^2-3}$"], d=2),
        P(r"Find the coordinates of the points on the curve where the tangent is parallel to the $y$-axis.", 3,
          [r"M1: Sets $3t^2-3=0$", r"A1: $t=\pm 1$", r"A1: $(-2, 2)$ and $(2, 2)$"], d=3),
        P(r"Find an equation of the tangent at the point where $t=2$", 3,
          [r"B1: Point $(2, 5)$", r"M1: Gradient $\frac{4}{9}$ with their point", r"A1: $4x-9y+37=0$"], d=2),
    ]),
    Q("DIT-04", "diff-techniques", title="Using dx/dy", parts=[
        P(r"A curve has equation $x=y^2\mathrm{e}^y$. Find the exact value of $\dfrac{dy}{dx}$ at the point where $y=1$", 3,
          [r"M1: $\frac{dx}{dy}=2y\mathrm{e}^y+y^2\mathrm{e}^y$", r"M1: $\frac{dy}{dx}=\frac{1}{dx/dy}$ at $y=1$", r"A1: $\frac{1}{3\mathrm{e}}$"], d=3),
        P(r"Given that $x=\tan y$, show that $\dfrac{dy}{dx}=\dfrac{1}{1+x^2}$", 3,
          [r"M1: $\frac{dx}{dy}=\sec^2 y$", r"M1: Uses $\sec^2 y=1+\tan^2 y$", r"A1*: $\frac{dy}{dx}=\frac{1}{1+x^2}$"], d=3),
    ]),
    Q("DIT-05", "diff-techniques", title="A product with an exponential", calc=False, parts=[
        P(r"Given $y=(2x-1)\mathrm{e}^{-x}$, show that $\dfrac{dy}{dx}=(3-2x)\mathrm{e}^{-x}$", 3,
          [r"M1: Product rule", r"A1: $2\mathrm{e}^{-x}-(2x-1)\mathrm{e}^{-x}$", r"A1*: Factorised to $(3-2x)\mathrm{e}^{-x}$"], d=2),
        P(r"Find the exact coordinates of the stationary point of the curve.", 2, [r"M1: $x=\frac{3}{2}$", r"A1: $\left(\frac{3}{2}, 2\mathrm{e}^{-\frac{3}{2}}\right)$"], d=2),
    ]),
    Q("DIT-06", "diff-techniques", title="Turning points of an oscillating curve", parts=[
        P(r"The curve $y=\mathrm{e}^{2x}\cos x$, $0 \leq x \leq \pi$, has a stationary point at $P$. Show that the $x$-coordinate of $P$ satisfies $\tan x=2$ and find it to 3 decimal places.", 5,
          [r"M1: Product rule", r"A1: $2\mathrm{e}^{2x}\cos x-\mathrm{e}^{2x}\sin x$", r"M1: Sets $=0$ and divides by $\mathrm{e}^{2x}\cos x$", r"A1*: $\tan x=2$",
           r"A1: $x=1.107$"], d=3),
    ]),
    # ------------------------------------------------------------------ applications of differentiation
    Q("DIA-01", "diff-applications", title="Concavity and points of inflection", parts=[
        P(r"$f(x)=x^4-4x^3+10$. Find $f''(x)$", 2, [r"M1: Differentiates twice", r"A1: $12x^2-24x$"], d=1),
        P(r"Find the set of values of $x$ for which the curve $y=f(x)$ is concave.", 2, [r"M1: $12x(x-2)<0$", r"A1: $0<x<2$"], d=2),
        P(r"Show that the curve has a point of inflection at $(2, -6)$", 2,
          [r"M1: $f(2)=-6$ and $f''(2)=0$", r"A1*: Shows $f''$ changes sign either side of $x=2$, e.g. $f''(1.9)<0$, $f''(2.1)>0$"], d=3),
    ]),
    Q("DIA-02", "diff-applications", title="Connected rates: an expanding sphere", parts=[
        P(r"The volume of a spherical balloon increases at a constant rate of 20 cm$^3$ s$^{-1}$. Find the rate at which the radius is increasing when the radius is 5 cm.", 4,
          [r"B1: $\frac{dV}{dr}=4\pi r^2$", r"M1: $\frac{dr}{dt}=\frac{dV}{dt} \div \frac{dV}{dr}$", r"A1: $\frac{20}{100\pi}$", r"A1: $0.0637$ cm s$^{-1}$"], d=3),
        P(r"Find the rate at which the surface area is increasing at this instant.", 3,
          [r"B1: $\frac{dS}{dr}=8\pi r$", r"M1: $\frac{dS}{dt}=8\pi r \times \frac{dr}{dt}$", r"A1: $8$ cm$^2$ s$^{-1}$"], d=3),
    ]),
    Q("DIA-03", "diff-applications", title="Optimising an open box", parts=[
        P(r"An open box has a square base of side $x$ cm and height $h$ cm. Its volume is 500 cm$^3$. Show that the external surface area, $A$ cm$^2$, is $A=x^2+\dfrac{2000}{x}$", 3,
          [r"B1: $x^2h=500$", r"M1: $A=x^2+4xh$ with $h=\frac{500}{x^2}$ substituted", r"A1*: $A=x^2+\frac{2000}{x}$"], d=2),
        P(r"Use calculus to find the minimum value of $A$.", 4,
          [r"M1: $\frac{dA}{dx}=2x-2000x^{-2}$", r"M1: Sets $=0$ and solves: $x^3=1000$", r"A1: $x=10$", r"A1: $A=300$"], d=3),
        P(r"Justify that this value is a minimum.", 2, [r"M1: $\frac{d^2A}{dx^2}=2+\frac{4000}{x^3}$", r"A1: $=6>0$ at $x=10$ so minimum"], d=2),
    ]),
    Q("DIA-04", "diff-applications", title="Stationary points, inflection and a horizontal line", calc=False, parts=[
        P(r"The curve $C$ has equation $y=x^3-3x^2-9x+5$. Find the coordinates of the stationary points of $C$ and determine their nature.", 5,
          [r"M1: $\frac{dy}{dx}=3x^2-6x-9$", r"M1: Solves $3(x-3)(x+1)=0$", r"A1: $(-1, 10)$ and $(3, -22)$", r"M1: Uses $\frac{d^2y}{dx^2}=6x-6$ or a sign test",
           r"A1: $(-1, 10)$ maximum, $(3, -22)$ minimum"], d=2),
        P(r"Find the coordinates of the point of inflection of $C$.", 2, [r"M1: $6x-6=0$", r"A1: $(1, -6)$"], d=2),
        P(r"Find the set of values of $k$ for which the line $y=k$ meets $C$ at three distinct points.", 2, [r"M1: Uses the $y$-values of the turning points", r"A1: $-22<k<10$"], d=3),
    ]),
    Q("DIA-05", "diff-applications", title="Filling a cone", parts=[
        P(r"Water is poured into an inverted cone at a rate of 6 cm$^3$ s$^{-1}$. When the depth of water is $h$ cm, the volume is $V=\frac{1}{12}\pi h^3$ cm$^3$. Find the rate at which the depth is increasing when $h=4$", 4,
          [r"B1: $\frac{dV}{dh}=\frac{1}{4}\pi h^2$", r"M1: $\frac{dh}{dt}=\frac{6}{\frac{1}{4}\pi h^2}$", r"A1: $\frac{6}{4\pi}$", r"A1: $0.477$ cm s$^{-1}$"], d=3),
        P(r"Explain why the depth increases more slowly as the cone fills.", 1, [r"B1: The cross-sectional area of the water surface increases with $h$, so the same volume raises the level less"], d=2),
    ]),
    # ------------------------------------------------------------------ integration and areas
    Q("INB-01", "int-basics", title="Integrating powers", calc=False, parts=[
        P(r"Find $\displaystyle\int\left(3x^2-\frac{4}{x^3}+2\sqrt{x}\right)\mathrm{d}x$, giving each term in its simplest form.", 4,
          [r"M1: Raises a power by one", r"A1: $x^3$", r"A1: $+2x^{-2}$", r"A1: $+\frac{4}{3}x^{\frac{3}{2}}+c$"], d=1),
    ]),
    Q("INB-02", "int-basics", title="Area between a curve and a line", calc=False, parts=[
        P(r"The curve $C$ has equation $y=x(4-x)$. Find the area of the finite region bounded by $C$ and the $x$-axis.", 4,
          [r"M1: $\int (4x-x^2)\,\mathrm{d}x=2x^2-\frac{x^3}{3}$", r"M1: Uses limits 0 and 4", r"A1: $32-\frac{64}{3}$", r"A1: $\frac{32}{3}$"], d=2),
        P(r"The line $y=x$ meets $C$ at $O$ and at $A$. Find the area of the finite region bounded by $C$ and the line.", 4,
          [r"B1: $A=(3, 3)$", r"M1: $\int_0^3 (4x-x^2-x)\,\mathrm{d}x$ or curve area minus triangle", r"M1: Integrates and substitutes limits", r"A1: $\frac{9}{2}$"], d=3),
    ]),
    Q("INB-03", "int-basics", title="Definite integrals with trig and exponentials", calc=False, parts=[
        P(r"Find the exact value of $\displaystyle\int_0^{\frac{\pi}{6}}(\cos 3x+2)\,\mathrm{d}x$", 3, [r"M1: $\frac{1}{3}\sin 3x+2x$", r"M1: Substitutes limits", r"A1: $\frac{1+\pi}{3}$"], d=2),
        P(r"Find the exact value of $\displaystyle\int_1^2\left(\mathrm{e}^{2x}+\frac{1}{x}\right)\mathrm{d}x$", 3,
          [r"M1: $\frac{1}{2}\mathrm{e}^{2x}+\ln x$", r"M1: Substitutes limits", r"A1: $\frac{1}{2}(\mathrm{e}^4-\mathrm{e}^2)+\ln 2$"], d=2),
    ]),
    Q("INB-04", "int-basics", title="A curve from its gradient; a limit of a sum", parts=[
        P(r"A curve has gradient function $\dfrac{dy}{dx}=6x^2-2x+1$ and passes through $(1, 5)$. Find the equation of the curve.", 4,
          [r"M1: Integrates", r"A1: $2x^3-x^2+x+c$", r"M1: Substitutes $(1, 5)$", r"A1: $y=2x^3-x^2+x+3$"], d=1),
        P(r"Show that $\displaystyle\lim_{\delta x \to 0}\sum_{x=0.5}^{2}\frac{1}{x}\,\delta x=\ln k$, where $k$ is an integer to be found.", 3,
          [r"M1: Writes as $\int_{0.5}^{2}\frac{1}{x}\,\mathrm{d}x$", r"M1: $\ln 2-\ln 0.5$", r"A1: $\ln 4$, $k=4$"], d=3),
    ]),
    Q("INB-05", "int-basics", title="A region below the axis", calc=False, parts=[
        P(r"Find the total area enclosed between the curve $y=x^2-2x-3$, the $x$-axis and the lines $x=0$ and $x=4$", 5,
          [r"B1: Roots $x=-1$ and $x=3$", r"M1: $\int (x^2-2x-3)\,\mathrm{d}x=\frac{x^3}{3}-x^2-3x$", r"M1: Splits the integral at $x=3$", r"A1: $-9$ and $\frac{7}{3}$",
           r"A1: Total area $\frac{34}{3}$"], d=3),
    ]),
    # ------------------------------------------------------------------ integration techniques
    Q("INT-01", "int-techniques", title="Integration by parts", parts=[
        P(r"Find $\displaystyle\int x\mathrm{e}^{2x}\,\mathrm{d}x$", 4,
          [r"M1: Parts with $u=x$: $\frac{1}{2}x\mathrm{e}^{2x}-\int\frac{1}{2}\mathrm{e}^{2x}\,\mathrm{d}x$", r"A1: $\frac{1}{2}x\mathrm{e}^{2x}-\ldots$", r"M1: Integrates the second term",
           r"A1: $\frac{1}{2}x\mathrm{e}^{2x}-\frac{1}{4}\mathrm{e}^{2x}+c$"], d=2),
        P(r"Find the exact value of $\displaystyle\int_1^{\mathrm{e}} x^2\ln x\,\mathrm{d}x$", 5,
          [r"M1: Parts with $u=\ln x$, $\frac{dv}{dx}=x^2$", r"A1: $\frac{x^3}{3}\ln x-\int\frac{x^2}{3}\,\mathrm{d}x$", r"A1: $\frac{x^3}{3}\ln x-\frac{x^3}{9}$",
           r"M1: Applies limits $\mathrm{e}$ and 1", r"A1: $\frac{2\mathrm{e}^3+1}{9}$"], d=3),
    ]),
    Q("INT-02", "int-techniques", title="Integration by substitution", calc=False, parts=[
        P(r"Use the substitution $u=x+1$ to find the exact value of $\displaystyle\int_0^3 x\sqrt{x+1}\,\mathrm{d}x$", 6,
          [r"B1: Limits $u=1$ and $u=4$", r"M1: Writes integrand as $(u-1)u^{\frac{1}{2}}$ with $\mathrm{d}x=\mathrm{d}u$", r"M1: Integrates $u^{\frac{3}{2}}-u^{\frac{1}{2}}$",
           r"A1: $\frac{2}{5}u^{\frac{5}{2}}-\frac{2}{3}u^{\frac{3}{2}}$", r"dM1: Applies their limits", r"A1: $\frac{116}{15}$"], d=4),
    ]),
    Q("INT-03", "int-techniques", title="Using trigonometric identities", calc=False, also=["trig-identities"], parts=[
        P(r"Find $\displaystyle\int\sin^2 x\,\mathrm{d}x$", 3, [r"M1: $\sin^2 x=\frac{1}{2}(1-\cos 2x)$", r"M1: Integrates $\cos 2x$ to $\frac{1}{2}\sin 2x$", r"A1: $\frac{x}{2}-\frac{\sin 2x}{4}+c$"],
          d=3),
        P(r"Find the exact value of $\displaystyle\int_0^{\frac{\pi}{4}}\tan^2 x\,\mathrm{d}x$", 3, [r"M1: $\tan^2 x=\sec^2 x-1$", r"M1: $\tan x-x$", r"A1: $1-\frac{\pi}{4}$"], d=3),
    ]),
    Q("INT-04", "int-techniques", title="Recognising reverse chain rule", calc=False, parts=[
        P(r"Find $\displaystyle\int\frac{x}{x^2+4}\,\mathrm{d}x$", 2, [r"M1: $k\ln(x^2+4)$", r"A1: $\frac{1}{2}\ln(x^2+4)+c$"], d=2),
        P(r"Find $\displaystyle\int\cos x\,\mathrm{e}^{\sin x}\,\mathrm{d}x$", 2, [r"M1: $k\mathrm{e}^{\sin x}$", r"A1: $\mathrm{e}^{\sin x}+c$"], d=2),
        P(r"Find the exact value of $\displaystyle\int_0^1 6x(x^2+1)^3\,\mathrm{d}x$", 3, [r"M1: $k(x^2+1)^4$", r"A1: $\frac{3}{4}(x^2+1)^4$", r"A1: $\frac{45}{4}$"], d=3),
    ]),
    Q("INT-05", "int-techniques", title="An exponential substitution", parts=[
        P(r"Use the substitution $u=\mathrm{e}^x$ to find $\displaystyle\int\frac{\mathrm{e}^{2x}}{\mathrm{e}^x+1}\,\mathrm{d}x$", 5,
          [r"B1: $\mathrm{d}u=\mathrm{e}^x\,\mathrm{d}x$", r"M1: Integral becomes $\int\frac{u}{u+1}\,\mathrm{d}u$", r"M1: Writes $\frac{u}{u+1}=1-\frac{1}{u+1}$",
           r"A1: $u-\ln(u+1)$", r"A1: $\mathrm{e}^x-\ln(\mathrm{e}^x+1)+c$"], d=4),
    ]),
    # ------------------------------------------------------------------ differential equations
    Q("DEQ-01", "diff-equations", title="Separating variables", calc=False, parts=[
        P(r"Solve the differential equation $\dfrac{dy}{dx}=2xy^2$, given that $y=1$ when $x=0$. Give your answer in the form $y=f(x)$.", 5,
          [r"M1: Separates: $\int y^{-2}\,\mathrm{d}y=\int 2x\,\mathrm{d}x$", r"A1: $-\frac{1}{y}=x^2+c$", r"M1: Uses $x=0$, $y=1$", r"A1: $c=-1$",
           r"A1: $y=\frac{1}{1-x^2}$"], d=3),
    ]),
    Q("DEQ-02", "diff-equations", title="Exponential growth", also=["exp-modelling"], parts=[
        P(r"The number of bacteria $N$ in a culture satisfies $\dfrac{dN}{dt}=kN$. When $t=0$, $N=200$. Solve the differential equation to show that $N=200\mathrm{e}^{kt}$", 3,
          [r"M1: $\int\frac{1}{N}\,\mathrm{d}N=\int k\,\mathrm{d}t$", r"A1: $\ln N=kt+c$", r"A1*: Uses the initial condition to reach $N=200\mathrm{e}^{kt}$"], d=2),
        P(r"When $t=2$, $N=300$. Find the value of $k$.", 2, [r"M1: $1.5=\mathrm{e}^{2k}$", r"A1: $k=\frac{1}{2}\ln 1.5=0.203$"], d=2),
        P(r"Find the time at which the number of bacteria reaches 1000", 2, [r"M1: $t=\frac{\ln 5}{k}$", r"A1: $7.94$"], d=2),
    ]),
    Q("DEQ-03", "diff-equations", title="Newton's law of cooling", parts=[
        P(r"The temperature $\theta$ °C of an object $t$ minutes after it is placed in a room satisfies $\dfrac{d\theta}{dt}=-k(\theta-20)$, where $k$ is a positive constant. When $t=0$, $\theta=90$. Show that $\theta=20+70\mathrm{e}^{-kt}$", 5,
          [r"M1: Separates: $\int\frac{1}{\theta-20}\,\mathrm{d}\theta=\int -k\,\mathrm{d}t$", r"A1: $\ln(\theta-20)=-kt+c$", r"M1: Uses $t=0$, $\theta=90$: $c=\ln 70$",
           r"M1: Removes logs correctly", r"A1*: $\theta=20+70\mathrm{e}^{-kt}$"], d=3),
        P(r"When $t=10$, $\theta=60$. Find $k$ to 3 significant figures.", 2, [r"M1: $\mathrm{e}^{-10k}=\frac{4}{7}$", r"A1: $k=0.0560$"], d=2),
    ]),
    Q("DEQ-04", "diff-equations", title="A trigonometric separable equation", calc=False, parts=[
        P(r"Solve $\dfrac{dy}{dx}=(y+1)\cos x$, given that $y=1$ when $x=0$. Give $y$ in terms of $x$.", 5,
          [r"M1: Separates: $\int\frac{1}{y+1}\,\mathrm{d}y=\int\cos x\,\mathrm{d}x$", r"A1: $\ln(y+1)=\sin x+c$", r"M1: Uses $x=0$, $y=1$", r"A1: $c=\ln 2$",
           r"A1: $y=2\mathrm{e}^{\sin x}-1$"], d=3),
    ]),
    Q("DEQ-05", "diff-equations", title="A leaking tank", parts=[
        P(r"Water leaks from a tank so that $\dfrac{dV}{dt}=-k\sqrt{V}$, where $V$ litres is the volume after $t$ minutes. Initially $V=400$, and when $t=5$, $V=225$. Solve the differential equation to show that $\sqrt{V}=20-t$", 6,
          [r"M1: Separates: $\int V^{-\frac{1}{2}}\,\mathrm{d}V=-\int k\,\mathrm{d}t$", r"A1: $2\sqrt{V}=-kt+c$", r"M1: Uses $t=0$, $V=400$: $c=40$",
           r"M1: Uses $t=5$, $V=225$: $30=-5k+40$", r"A1: $k=2$", r"A1*: $\sqrt{V}=20-t$"], d=4),
        P(r"Find the time at which the tank is empty, according to the model.", 1, [r"B1: $t=20$ minutes"], d=2),
    ]),
    Q("DEQ-06", "diff-equations", title="Forming and solving a growth model", parts=[
        P(r"The rate of increase of the height, $h$ m, of a tree is proportional to $(20-h)$. Write down a differential equation for $h$ in terms of $t$ (years) and a constant $k$.", 1,
          [r"B1: $\frac{dh}{dt}=k(20-h)$"], d=2),
        P(r"When $t=0$, $h=2$. Show that $h=20-18\mathrm{e}^{-kt}$", 4,
          [r"M1: Separates and integrates: $-\ln(20-h)=kt+c$", r"A1: Correct integration", r"M1: Uses $t=0$, $h=2$", r"A1*: $h=20-18\mathrm{e}^{-kt}$"], d=3),
        P(r"When $t=5$, $h=8$. Find $k$.", 2, [r"M1: $\mathrm{e}^{-5k}=\frac{2}{3}$", r"A1: $k=0.0811$"], d=2),
        P(r"State the height the tree approaches according to the model.", 1, [r"B1: 20 m"], d=1),
    ]),
]
