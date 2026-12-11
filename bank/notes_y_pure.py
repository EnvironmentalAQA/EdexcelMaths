"""In-depth notes for Pure: method step by step and a further full-working example for every topic."""
from gen.model import Note


def D(topic, depth, ex=(), heading="Method in depth"):
    return Note(topic, [(heading, depth)], examples=list(ex))


NOTES = [
    D("proof", [
        r"Proof by deduction: start from known facts and argue logically to the result, e.g. write an even number as $2n$ and an odd as $2n+1$.",
        r"Proof by exhaustion: split into all possible cases (e.g. $n$ even/odd, or remainders mod 3) and prove each.",
        r"Disproof by counter-example: one example is enough – state clearly that it does not satisfy the statement.",
        r"Proof by contradiction: assume the opposite, reach a contradiction. Classic results: $\sqrt2$ is irrational; there are infinitely many primes.",
    ], [(r"Prove that $n^2+n$ is even for all integers $n$.", [
        r"$n^2+n=n(n+1)$.",
        r"$n$ and $n+1$ are consecutive integers, so one of them is even.",
        r"So the product is even, as required.",
    ])]),
    D("indices-surds", [
        r"Laws: $a^m\times a^n=a^{m+n}$, $(a^m)^n=a^{mn}$, $a^{-n}=1/a^n$, $a^{m/n}=(\sqrt[n]a)^m$.",
        r"Rationalising: multiply by the conjugate, e.g. $\frac{1}{3-\sqrt2}=\frac{3+\sqrt2}{7}$.",
    ], [(r"Simplify $\frac{5}{\sqrt5+1}$ in the form $a+b\sqrt5$.", [
        r"$\frac{5(\sqrt5-1)}{(\sqrt5+1)(\sqrt5-1)}=\frac{5\sqrt5-5}{4}$.",
        r"$=-\tfrac54+\tfrac54\sqrt5$.",
    ])]),
    D("quadratics", [
        r"Completing the square: $ax^2+bx+c=a(x+\tfrac{b}{2a})^2+c-\tfrac{b^2}{4a}$ gives the turning point.",
        r"Discriminant $b^2-4ac$: $>0$ two real roots, $=0$ one repeated root, $<0$ no real roots. Many 'find the range of $k$' questions use this.",
        r"Hidden quadratics: $x^4-5x^2+4=0$ (let $u=x^2$), $2^{2x}-3\cdot2^x+2=0$.",
    ], [(r"Find the values of $k$ for which $x^2+kx+9=0$ has no real roots.", [
        r"$b^2-4ac<0$: $k^2-36<0$.",
        r"$-6<k<6$.",
    ])]),
    D("equations-inequalities", [
        r"Simultaneous equations: substitute the linear into the quadratic; the number of solutions links to the discriminant (line tangent, intersecting or missing a curve).",
        r"Quadratic inequalities: find critical values, sketch, and choose the region. Set notation: $\{x:x<1\}\cup\{x:x>4\}$.",
        r"Regions: dashed lines for strict inequalities, solid for ≤ or ≥.",
    ], [(r"Solve $x^2-5x+4>0$.", [
        r"$(x-1)(x-4)>0$; critical values 1 and 4.",
        r"The parabola is positive outside the roots: $x<1$ or $x>4$.",
    ])]),
    D("polynomials", [
        r"Factor theorem: $f(a)=0\iff(x-a)$ is a factor. Algebraic division or comparing coefficients to find the quadratic factor.",
        r"Sketch cubics and quartics: roots, $y$-intercept, behaviour as $x\to\pm\infty$, repeated root touches the axis.",
    ], [(r"Show $(x-2)$ is a factor of $x^3-x^2-4x+4$ and factorise fully.", [
        r"$f(2)=8-4-8+4=0$, so $(x-2)$ is a factor.",
        r"$x^3-x^2-4x+4=(x-2)(x^2+x-2)$.",
        r"$=(x-2)(x+2)(x-1)$.",
    ])]),
    D("graphs-transformations", [
        r"$y=f(x)+a$: up $a$. $y=f(x+a)$: left $a$. $y=af(x)$: vertical stretch factor $a$. $y=f(ax)$: horizontal stretch factor $1/a$. $y=-f(x)$: reflect in the $x$-axis; $y=f(-x)$: in the $y$-axis.",
        r"Proportion: $y\propto x$ straight line through origin; $y\propto1/x$ hyperbola.",
    ], []),
    D("functions", [
        r"Composite $fg(x)=f(g(x))$; inverse $f^{-1}$ exists only for one-to-one functions; domain of $f^{-1}$ = range of $f$; graph reflects in $y=x$.",
        r"Modulus: $y=|f(x)|$ reflects the negative part up; $y=f(|x|)$ reflects the right half onto the left. Solve $|f(x)|=g(x)$ by considering both cases and checking.",
    ], [(r"Solve $|2x-1|=x+2$.", [
        r"$2x-1=x+2$ gives $x=3$.",
        r"$-(2x-1)=x+2$ gives $x=-\tfrac13$.",
        r"Both satisfy $x+2\ge0$, so $x=3$ or $x=-\tfrac13$.",
    ])]),
    D("partial-fractions", [
        r"Forms: $\frac{A}{ax+b}+\frac{B}{cx+d}$; repeated factor $\frac{A}{x}+\frac{B}{x^2}$; improper fractions – divide first.",
        r"Find constants by substituting roots or comparing coefficients; check with a value of $x$.",
    ], [(r"Express $\frac{5x+1}{(x-1)(x+2)}$ in partial fractions.", [
        r"$5x+1=A(x+2)+B(x-1)$.",
        r"$x=1$: $6=3A$, $A=2$. $x=-2$: $-9=-3B$, $B=3$.",
        r"$\frac{2}{x-1}+\frac{3}{x+2}$.",
    ])]),
    D("straight-lines", [
        r"$y-y_1=m(x-x_1)$; parallel lines equal gradients; perpendicular $m_1m_2=-1$. Midpoint and distance formula.",
    ], []),
    D("circles", [
        r"$(x-a)^2+(y-b)^2=r^2$; complete the square to find centre and radius.",
        r"Circle facts: angle in a semicircle is a right angle; the perpendicular from the centre to a chord bisects it; tangent ⟂ radius.",
        r"Line–circle intersection: substitute and use the discriminant.",
    ], [(r"Find the centre and radius of $x^2+y^2-6x+4y-12=0$.", [
        r"$(x-3)^2-9+(y+2)^2-4-12=0$.",
        r"$(x-3)^2+(y+2)^2=25$.",
        r"Centre $(3,-2)$, radius 5.",
    ])]),
    D("parametric", [
        r"Convert to Cartesian by eliminating the parameter (often with $\sin^2t+\cos^2t=1$). $\frac{dy}{dx}=\frac{dy/dt}{dx/dt}$. Area $=\int y\frac{dx}{dt}\,dt$.",
    ], []),
    D("binomial", [
        r"$(a+b)^n$ for positive integer $n$ uses $\binom nr$. For any rational $n$: $(1+x)^n=1+nx+\frac{n(n-1)}{2!}x^2+\ldots$, valid for $|x|<1$. For $(a+bx)^n$ take out $a^n$ first; valid for $|bx/a|<1$.",
    ], [(r"Expand $(4+x)^{1/2}$ up to $x^2$.", [
        r"$2(1+\tfrac x4)^{1/2}$.",
        r"$=2\left(1+\tfrac x8-\tfrac{x^2}{128}+\ldots\right)$.",
        r"$=2+\tfrac x4-\tfrac{x^2}{64}$, valid for $|x|<4$.",
    ])]),
    D("sequences-series", [
        r"Arithmetic: $u_n=a+(n-1)d$, $S_n=\tfrac n2(2a+(n-1)d)$. Geometric: $u_n=ar^{n-1}$, $S_n=\frac{a(1-r^n)}{1-r}$, $S_\infty=\frac{a}{1-r}$ for $|r|<1$.",
        r"Sigma notation; increasing, decreasing and periodic sequences; recurrence relations.",
    ], [(r"A geometric series has $a=8$, $S_\infty=12$. Find $r$.", [
        r"$12=\frac{8}{1-r}$.",
        r"$1-r=\tfrac23$, $r=\tfrac13$.",
    ])]),
    D("trig-basics", [
        r"Sine rule, cosine rule, area $\tfrac12ab\sin C$; ambiguous case of the sine rule. Radians: arc length $r\theta$, sector area $\tfrac12r^2\theta$. Small-angle approximations: $\sin\theta\approx\theta$, $\tan\theta\approx\theta$, $\cos\theta\approx1-\tfrac{\theta^2}2$.",
    ], []),
    D("trig-identities", [
        r"$\sin^2\theta+\cos^2\theta=1$; $1+\tan^2\theta=\sec^2\theta$; $1+\cot^2\theta=\text{cosec}^2\theta$. Addition and double-angle formulae. $R\cos(\theta-\alpha)$ form: $R=\sqrt{a^2+b^2}$, $\tan\alpha=b/a$.",
    ], [(r"Write $3\cos\theta+4\sin\theta$ as $R\cos(\theta-\alpha)$.", [
        r"$R\cos\alpha=3$, $R\sin\alpha=4$.",
        r"$R=5$, $\tan\alpha=\tfrac43$, $\alpha=0.927$ rad.",
        r"$5\cos(\theta-0.927)$.",
    ])]),
    D("trig-equations", [
        r"Find principal value, use the symmetry of the graph for other solutions in the range; adjust the interval for $\sin2x$ etc.",
        r"Never divide by a trig function that could be zero – factorise instead.",
    ], []),
    D("exp-log", [
        r"$\log_a x=n\iff a^n=x$. Laws: $\log ab=\log a+\log b$, $\log\frac ab=\log a-\log b$, $\log a^n=n\log a$. Solve $a^x=b$ by taking logs.",
        r"$e^x$ and $\ln x$ are inverses.",
    ], [(r"Solve $3^{2x-1}=20$.", [
        r"$(2x-1)\ln3=\ln20$.",
        r"$2x-1=2.727$.",
        r"$x=1.86$ (3 s.f.).",
    ])]),
    D("exp-modelling", [
        r"Exponential models $y=Ae^{kt}$: growth $k>0$, decay $k<0$. Log graphs: $y=ax^n$ gives $\log y=\log a+n\log x$ (straight line); $y=ab^x$ gives $\log y=\log a+x\log b$.",
        r"Evaluate models: limitations such as unlimited growth.",
    ], []),
    D("diff-basics", [
        r"First principles: $f'(x)=\lim_{h\to0}\frac{f(x+h)-f(x)}{h}$. Power rule; tangents and normals; stationary points and their nature via the second derivative.",
    ], []),
    D("diff-techniques", [
        r"Chain, product and quotient rules. Derivatives of $e^{kx}$, $\ln x$, $\sin kx$, $\cos kx$, $\tan kx$. Implicit differentiation; parametric differentiation.",
    ], [(r"Differentiate $y=x^2\sin3x$.", [
        r"Product rule: $u=x^2$, $v=\sin3x$.",
        r"$\frac{dy}{dx}=2x\sin3x+3x^2\cos3x$.",
    ])]),
    D("diff-applications", [
        r"Connected rates of change: $\frac{dA}{dt}=\frac{dA}{dr}\times\frac{dr}{dt}$. Points of inflection: $f''$ changes sign. Concave $f''<0$, convex $f''>0$.",
    ], []),
    D("int-basics", [
        r"Reverse power rule; definite integrals and area under curves; area between curves.",
    ], []),
    D("int-techniques", [
        r"Integration by substitution, by parts ($\int u\,dv=uv-\int v\,du$), partial fractions, standard trig integrals, and using trig identities.",
    ], [(r"Find $\int x e^{2x}\,dx$.", [
        r"$u=x$, $dv=e^{2x}dx$, $v=\tfrac12e^{2x}$.",
        r"$=\tfrac12xe^{2x}-\int\tfrac12e^{2x}\,dx$.",
        r"$=\tfrac12xe^{2x}-\tfrac14e^{2x}+c$.",
    ])]),
    D("diff-equations", [
        r"Separate variables: $\int\frac1{g(y)}\,dy=\int f(x)\,dx$; use initial conditions; interpret in context.",
    ], []),
    D("numerical", [
        r"Change of sign; iteration $x_{n+1}=g(x_n)$ (staircase and cobweb diagrams); Newton–Raphson $x_{n+1}=x_n-\frac{f(x_n)}{f'(x_n)}$ (fails if $f'(x_n)$ near 0); trapezium rule.",
    ], []),
    D("vectors", [
        r"Magnitude, direction, unit vectors; position vectors; 3D vectors; geometric proofs using vectors.",
    ], []),
]
