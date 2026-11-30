"""Pearson Edexcel A level Mathematics (9MA0) topic tree, from the specification (Issue 4).
Spec sections are grouped into topic pages; codes follow the spec numbering (P = Pure, S = Statistics, M = Mechanics).

Papers: 9MA0/01 and 9MA0/02 (Pure Mathematics 1 and 2) may assess any Pure content (topics 1-10);
9MA0/03 Statistics and Mechanics: Section A Statistics (topics 1-5), Section B Mechanics (topics 6-9),
sat since 2019 as two 50-mark booklets, 9MA0/31 and 9MA0/32.  Pure content may be needed in Paper 3.

`kw` are (regex, weight) pairs used only to sort the real Edexcel questions into topics
(gen/pastidx.py); our own questions carry their topic explicitly.
"""

SECTIONS = [
    {"n": 1, "name": "Proof, algebra and functions", "short": "Algebra", "papers": (1, 2), "group": "Pure"},
    {"n": 2, "name": "Coordinate geometry in the (x, y) plane", "short": "Coordinates", "papers": (1, 2), "group": "Pure"},
    {"n": 3, "name": "Sequences and series", "short": "Sequences", "papers": (1, 2), "group": "Pure"},
    {"n": 4, "name": "Trigonometry", "short": "Trigonometry", "papers": (1, 2), "group": "Pure"},
    {"n": 5, "name": "Exponentials and logarithms", "short": "Exp and logs", "papers": (1, 2), "group": "Pure"},
    {"n": 6, "name": "Differentiation", "short": "Differentiation", "papers": (1, 2), "group": "Pure"},
    {"n": 7, "name": "Integration", "short": "Integration", "papers": (1, 2), "group": "Pure"},
    {"n": 8, "name": "Numerical methods and vectors", "short": "Numerical, vectors", "papers": (1, 2), "group": "Pure"},
    {"n": 9, "name": "Statistics", "short": "Statistics", "papers": (3,), "group": "Statistics"},
    {"n": 10, "name": "Mechanics", "short": "Mechanics", "papers": (3,), "group": "Mechanics"},
]
MODULES = SECTIONS

PAPERS = {
    1: {"code": "9MA0/01", "name": "Paper 1", "long": "Pure Mathematics 1", "marks": 100, "time": "2 hours", "minutes": 120,
        "sections": (1, 2, 3, 4, 5, 6, 7, 8), "layout": "Any Pure content (topics 1–10). About 15 questions rising in difficulty; calculator allowed."},
    2: {"code": "9MA0/02", "name": "Paper 2", "long": "Pure Mathematics 2", "marks": 100, "time": "2 hours", "minutes": 120,
        "sections": (1, 2, 3, 4, 5, 6, 7, 8), "layout": "Any Pure content (topics 1–10). About 15 questions rising in difficulty; calculator allowed."},
    3: {"code": "9MA0/03", "name": "Paper 3", "long": "Statistics and Mechanics", "marks": 100, "time": "2 hours", "minutes": 120,
        "sections": (9, 10), "layout": "Section A Statistics, 50 marks (9MA0/31); Section B Mechanics, 50 marks (9MA0/32). "
                                      "Statistics questions may use the large data set."},
}
for _p in PAPERS.values():
    _p["modules"] = _p["sections"]

# (code, slug, name, section, summary, keywords)
_T = [
    # ------------------------------------------------------------------ 1 proof, algebra, functions
    ("P1", "proof", "Proof", 1,
     "Structure of mathematical proof: proof by deduction, proof by exhaustion, disproof by counter-example, proof by contradiction "
     "(including the irrationality of √2 and the infinity of primes). Spec 1.1.",
     [(r"\bprove\b|\bproof\b", 3), (r"contradiction", 6), (r"counter[- ]?example", 6), (r"exhaustion", 6), (r"irrational", 4), (r"\bprime", 2),
      (r"for all (positive )?(integers|n|real)", 2), (r"\bdisprove", 5), (r"odd|even", 0.8)]),
    ("P2.1", "indices-surds", "Indices and surds", 1,
     "Laws of indices for all rational exponents; use and manipulation of surds, including rationalising the denominator. Spec 2.1–2.2.",
     [(r"surd", 5), (r"rationalis", 6), (r"simplest form", 1.5), (r"√\s*\d", 1.5), (r"\bindices\b|\bindex\b", 2), (r"in the form .*\d+\s*√", 3)]),
    ("P2.3", "quadratics", "Quadratic functions", 1,
     "Quadratic functions and their graphs; the discriminant and the nature of roots; completing the square; solving quadratic equations, "
     "including quadratics in a function of the unknown. Spec 2.3.",
     [(r"discriminant", 6), (r"completing the square|complete the square", 6), (r"quadratic", 3), (r"real roots|equal roots|distinct roots|no real", 4),
      (r"turning point of the curve", 1), (r"in the form a\s*\(x", 2)]),
    ("P2.4", "equations-inequalities", "Equations and inequalities", 1,
     "Simultaneous equations in two variables by elimination and substitution, one linear and one quadratic; linear and quadratic inequalities, "
     "set notation, and regions on graphs. Spec 2.4–2.5.",
     [(r"simultaneous", 4), (r"inequalit", 4), (r"set notation", 5), (r"\bregion\b", 3), (r"range of (possible )?values of", 3), (r"intersect", 1),
      (r"satisf(y|ies) .*<", 1.5)]),
    ("P2.6", "polynomials", "Polynomials and the factor theorem", 1,
     "Manipulate polynomials: expanding brackets, collecting like terms, factorising, simple algebraic division; the factor theorem. Spec 2.6.",
     [(r"factor theorem", 7), (r"is a factor of", 5), (r"\bfactoris", 2), (r"remainder", 3), (r"algebraic division|long division", 5), (r"cubic", 2),
      (r"f\(x\)\s*=\s*\d*x\s*3|x\s*3\s*[+−-]", 1.5)]),
    ("P2.7", "graphs-transformations", "Graphs and transformations", 1,
     "Graphs of cubic, quartic and reciprocal functions; direct and inverse proportion; graphs of modulus functions; effect of simple "
     "transformations y = af(x), f(x) + a, f(x + a), f(ax) and combinations. Spec 2.7, 2.9.",
     [(r"sketch", 1.5), (r"transformation", 4), (r"y\s*=\s*f\s*\(x\s*[+−-]", 4), (r"y\s*=\s*\d?\s*f\s*\(\d?x\)", 3), (r"asymptote", 3),
      (r"stretch|translation|reflection", 3), (r"proportional", 3), (r"y\s*=\s*\|", 2), (r"meets the coordinate axes|crosses the axes|intercept", 1.2)]),
    ("P2.8", "functions", "Functions, modulus and modelling", 1,
     "Definition of a function; domain and range; composite functions; inverse functions and their graphs; the modulus function; "
     "using functions in modelling, including consideration of limitations and refinements. Spec 2.8, 2.11.",
     [(r"\brange of\b", 2), (r"\bdomain", 4), (r"inverse function|f\s*[−-]\s*1|f\s*-1", 5), (r"\bgf\(|\bfg\(|composite", 5), (r"modulus|\|\s*[23]?x", 4),
      (r"the function f is defined|functions f and g", 4), (r"many[- ]to[- ]one|one[- ]to[- ]one", 5), (r"\bmodel(led)?\b", 0.5)]),
    ("P2.10", "partial-fractions", "Partial fractions", 1,
     "Decompose rational functions into partial fractions, with denominators not more complicated than squared linear terms and with no more "
     "than three terms. Spec 2.10.",
     [(r"partial fraction", 8), (r"in the form a\s*/|\bA\s*\+\s*B\b|express .* in the form .* \(\s*\d?x", 1.5)]),
    # ------------------------------------------------------------------ 2 coordinate geometry
    ("P3.1", "straight-lines", "Straight lines", 2,
     "Equation of a straight line in the forms y − y₁ = m(x − x₁) and ax + by + c = 0; gradient conditions for parallel and perpendicular lines; "
     "straight-line models. Spec 3.1.",
     [(r"straight line", 3), (r"gradient", 1.2), (r"perpendicular", 2), (r"parallel to", 1.5), (r"ax\s*\+\s*by\s*\+\s*c\s*=\s*0", 5), (r"mid[- ]?point", 2),
      (r"line l\s*\d?", 1.5), (r"passes through the points", 2)]),
    ("P3.2", "circles", "Circles", 2,
     "Coordinate geometry of the circle: (x − a)² + (y − b)² = r², completing the square to find centre and radius; the angle in a semicircle, "
     "the perpendicular from the centre to a chord, the tangent perpendicular to the radius. Spec 3.2.",
     [(r"circle", 4), (r"centre", 3), (r"radius", 2), (r"tangent to (the )?circle|tangent to c", 3), (r"chord", 2), (r"semicircle", 1)]),
    ("P3.3", "parametric", "Parametric equations", 2,
     "Parametric equations of curves, conversion between Cartesian and parametric forms, and parametric equations in modelling. Spec 3.3–3.4.",
     [(r"parametric", 6), (r"\bparameter", 5), (r"x\s*=\s*.*t.*,\s*y\s*=\s*.*t", 3), (r"cartesian equation", 5), (r"x\s*=\s*\d*\s*(cos|sin)\s*t", 3)]),
    # ------------------------------------------------------------------ 3 sequences and series
    ("P4.1", "binomial", "Binomial expansion", 3,
     "Binomial expansion of (a + bx)ⁿ for positive integer n, including nCr notation; extension to any rational n for |bx/a| < 1, "
     "and approximations. Spec 4.1.",
     [(r"binomial expansion", 7), (r"ascending powers", 6), (r"expansion of", 3), (r"coefficient of x", 4), (r"valid", 2), (r"\(\s*\d*\s*[+−-]\s*\d*x\s*\)\s*\d", 1)]),
    ("P4.2", "sequences-series", "Sequences and series", 3,
     "Sequences defined by a formula for the nth term or a recurrence relation; increasing, decreasing and periodic sequences; sigma notation; "
     "arithmetic sequences and series; geometric sequences and series, the sum to infinity and the condition for convergence; modelling. Spec 4.2–4.8.",
     [(r"arithmetic (sequence|series|progression)", 6), (r"geometric (sequence|series|progression)", 6), (r"sum to infinity|S\s*∞", 6), (r"common (ratio|difference)", 5),
      (r"\bterm\b", 1), (r"\bn\s*th term|nth term", 3), (r"sequence", 3), (r"series", 2), (r"recurrence|u\s*n\s*\+\s*1", 4), (r"∑|sigma", 3),
      (r"periodic", 3), (r"increasing sequence|decreasing sequence", 4)]),
    # ------------------------------------------------------------------ 4 trigonometry
    ("P5.1", "trig-basics", "Trigonometry: ratios, radians and graphs", 4,
     "Sine, cosine and tangent for all arguments; the sine and cosine rules; area ½ab sin C; radian measure, arc length and sector area; "
     "small-angle approximations; graphs, symmetries and periodicity of sin, cos and tan; exact values. Spec 5.1–5.3.",
     [(r"radians?", 2), (r"sector", 5), (r"arc", 2.5), (r"small angle", 7), (r"sine rule|cosine rule", 6), (r"triangle", 1.2), (r"angle", 0.6),
      (r"segment", 3), (r"\barea of (the )?(triangle|shaded)", 2)]),
    ("P5.5", "trig-identities", "Trigonometric functions and identities", 4,
     "sec, cosec and cot and their graphs; arcsin, arccos and arctan; sin²θ + cos²θ = 1 and the sec/cosec forms; compound- and double-angle "
     "formulae; R cos(θ ± α) and R sin(θ ± α). Spec 5.4–5.7.",
     [(r"\bsec\b|cosec|\bcot\b", 4), (r"arcsin|arccos|arctan", 5), (r"r\s*(sin|cos)\s*\(\s*(x|θ)\s*[+−-]", 6), (r"in the form r", 4), (r"double angle|compound angle", 5),
      (r"identity", 3), (r"sin\s*2|cos\s*2", 1.2), (r"tan\s*\(\s*a\s*[+−-]\s*b|\(a\s*\+\s*b\)", 2)]),
    ("P5.8", "trig-equations", "Trigonometric equations and modelling", 4,
     "Solve trigonometric equations in a given interval, including quadratics in a trig function and equations involving multiples of the angle; "
     "construct proofs with trig functions; use trig functions to model periodic situations. Spec 5.8–5.9.",
     [(r"solve, for|solve for|in the interval|0\s*[<≤]\s*(x|θ)", 4), (r"giving your answers? to .* decimal places", 1), (r"(sin|cos|tan)\s*(x|θ)\s*=", 2),
      (r"periodic|height of the tide|ferris|wheel", 2.5), (r"−?\s*180\s*°?\s*[<≤]", 3), (r"360", 1.2)]),
    # ------------------------------------------------------------------ 5 exponentials and logarithms
    ("P6.1", "exp-log", "Exponentials and logarithms", 5,
     "y = aˣ and its graph; y = eˣ and its gradient property; y = ln x as the inverse of eˣ; laws of logarithms; solving equations of the form aˣ = b. Spec 6.1–6.5.",
     [(r"\blog", 3), (r"\bln\b", 2), (r"\be\s*\d?x|\be\s*\^", 1.2), (r"exponential", 2), (r"laws of logarithms", 6), (r"exact value of x", 1.5)]),
    ("P6.6", "exp-modelling", "Exponential models and log graphs", 5,
     "Use logarithmic graphs to estimate parameters in y = axⁿ and y = kbˣ; exponential growth and decay models and their limitations. Spec 6.6–6.7.",
     [(r"exponential (growth|decay|model)", 5), (r"log\s*10", 3), (r"straight line .* log|log .* straight line|log\s*y", 4), (r"in the form y\s*=\s*a\s*x\s*n|y\s*=\s*k\s*b", 5),
      (r"model", 1.2), (r"population|value of the car|temperature of", 1.5), (r"half[- ]life|initial", 1.2)]),
    # ------------------------------------------------------------------ 6 differentiation
    ("P7.1", "diff-basics", "Differentiation: gradients, tangents, stationary points", 6,
     "The derivative as gradient and rate of change; differentiation from first principles (for small powers, sin x, cos x); differentiating xⁿ; "
     "tangents and normals; increasing and decreasing functions; stationary points and their nature. Spec 7.1, 7.3.",
     [(r"first principles", 8), (r"\btangent\b", 2), (r"\bnormal\b", 3), (r"stationary point", 4), (r"turning point", 3), (r"increasing function|decreasing function", 4),
      (r"d\s*y\s*/?\s*d\s*x|dy", 1.2), (r"gradient of the curve", 3), (r"maximum|minimum", 1)]),
    ("P7.2", "diff-techniques", "Differentiation techniques", 6,
     "Differentiate eᵏˣ, aᵏˣ, sin kx, cos kx, tan kx and related sums; ln x; the chain, product and quotient rules; implicit differentiation; "
     "differentiating parametric equations; inverse functions (dx/dy). Spec 7.2, 7.4.",
     [(r"implicit", 7), (r"product rule|quotient rule|chain rule", 6), (r"d\s*x\s*/?\s*d\s*y", 3), (r"x\s*2\s*\+\s*.*xy|\bxy\b", 2.5), (r"show that d\s*y", 2),
      (r"differentiate", 1.5), (r"parametric", 1.2)]),
    ("P7.3", "diff-applications", "Applications of differentiation", 6,
     "Second derivatives; convex and concave curves and points of inflection; connected rates of change; constructing simple differential equations; "
     "optimisation problems in context. Spec 7.3, 7.5, 7.6.",
     [(r"point of inflection|inflection", 7), (r"concave|convex", 7), (r"rate of (change|increase|decrease)", 4), (r"d\s*v\s*/?\s*d\s*t|d\s*r\s*/?\s*d\s*t|dh\s*/?\s*dt", 3),
      (r"maximum (value|volume|area|profit)|minimum (value|cost|surface)", 3), (r"second derivative|d\s*2\s*y", 3), (r"optimi", 4)]),
    # ------------------------------------------------------------------ 7 integration
    ("P8.1", "int-basics", "Integration and areas", 7,
     "The Fundamental Theorem of Calculus; integrating xⁿ, eᵏˣ, 1/x, sin kx, cos kx and sums; definite integrals and area under a curve; "
     "area between two curves; integration as the limit of a sum. Spec 8.1–8.4.",
     [(r"\barea\b", 1.5), (r"\bregion r\b|shaded region|finite region", 5), (r"definite integral|exact value of\s*∫|∫", 2.5), (r"integrate|integral", 2),
      (r"limit of a sum|lim\s*δx|δ\s*x\s*→", 6), (r"bounded by", 3)]),
    ("P8.5", "int-techniques", "Integration techniques", 7,
     "Integration by substitution; integration by parts; integration using partial fractions; using trig identities and reverse-chain-rule "
     "recognition to integrate. Spec 8.5–8.6.",
     [(r"by substitution|use the substitution|using the substitution", 7), (r"by parts|integration by parts", 7), (r"\bu\s*=", 2), (r"partial fractions", 1.5),
      (r"show that\s*∫", 2.5), (r"exact value", 1)]),
    ("P8.7", "diff-equations", "Differential equations", 7,
     "Analytical solution of simple first-order differential equations with separable variables, including finding particular solutions; "
     "interpreting the solution of a differential equation in context. Spec 8.7–8.8.",
     [(r"differential equation", 7), (r"separat", 4), (r"general solution|particular solution", 5), (r"proportional to", 2.5), (r"d\s*[hvNPxθ]\s*/?\s*d\s*t", 3),
      (r"rate .* proportional", 3)]),
    # ------------------------------------------------------------------ 8 numerical methods, vectors
    ("P9", "numerical", "Numerical methods", 8,
     "Locating roots by a change of sign and when it fails; iteration xₙ₊₁ = g(xₙ), cobweb and staircase diagrams; the Newton–Raphson method; "
     "the trapezium rule and whether it over- or underestimates; numerical methods in context. Spec 9.1–9.4.",
     [(r"newton[- ]raphson", 8), (r"iteration|iterative", 6), (r"x\s*n\s*\+\s*1", 4), (r"trapezium rule", 8), (r"change of sign|sign change", 6),
      (r"\broot\b.*\binterval\b|lies in the interval|between x\s*=", 3), (r"over[- ]?estimate|under[- ]?estimate", 3), (r"strips?", 2), (r"cobweb|staircase", 6)]),
    ("P10", "vectors", "Vectors", 8,
     "Vectors in two and three dimensions; magnitude and direction; addition and scalar multiplication; position vectors and the distance between "
     "two points; vectors to solve problems in pure mathematics and context. Spec 10.1–10.5.",
     [(r"\bvectors?\b", 3), (r"position vector", 4), (r"\bi\s*[+−-]\s*\d*\s*j|\d\s*i\s*[+−-]|\bj\s*[+−-]\s*\d*\s*k", 2.5), (r"collinear", 5), (r"parallelogram", 3),
      (r"magnitude", 1.2), (r"→|overrightarrow|\bOA\b|\bAB\b", 0.6), (r"unit vector", 4)]),
    # ------------------------------------------------------------------ 9 statistics
    ("S1", "sampling", "Statistical sampling", 9,
     "Populations and samples; sampling units and frames; simple random, systematic, stratified, quota, opportunity and cluster sampling, "
     "their advantages and disadvantages. Spec S1.1.",
     [(r"sampling", 3), (r"sample frame|sampling frame", 6), (r"stratified|systematic|quota|opportunity|cluster", 4), (r"census", 5), (r"simple random sample", 4),
      (r"\bpopulation\b", 1)]),
    ("S2.1", "data", "Data presentation and interpretation", 9,
     "Histograms, frequency polygons, box plots and cumulative frequency; measures of location and spread (mean, median, mode, quartiles, "
     "percentiles, variance, standard deviation, with coding); outliers; cleaning data; the large data set. Spec S2.1, S2.3, S2.4.",
     [(r"histogram", 6), (r"box plot", 6), (r"outlier", 5), (r"interquartile|quartile|percentile", 4), (r"standard deviation", 2), (r"\bmean\b", 1.2),
      (r"\bmedian\b", 2), (r"large data set", 2), (r"cumulative frequency", 5), (r"interpolation", 5), (r"S\s*xx|∑\s*x", 2), (r"skew", 3), (r"frequency density", 6),
      (r"clean", 3)]),
    ("S2.2", "correlation", "Correlation and regression", 9,
     "Scatter diagrams and regression lines for bivariate data, including recognising non-linear relationships; correlation and causation; "
     "interpreting the coefficients of a regression line; log coding (y = axⁿ, y = kbˣ) in context. Spec S2.2.",
     [(r"regression", 6), (r"scatter", 5), (r"explanatory|response variable", 6), (r"correlation", 3), (r"bivariate", 5), (r"extrapolat", 4), (r"interpolat", 1.5)]),
    ("S3", "probability", "Probability", 9,
     "Mutually exclusive and independent events; Venn diagrams and tree diagrams; set notation; conditional probability; modelling with "
     "probability and critiquing assumptions. Spec S3.1–S3.2.",
     [(r"venn", 6), (r"tree diagram", 6), (r"independent", 3), (r"mutually exclusive", 5), (r"given that", 2), (r"\bP\s*\(\s*[A-Z]\s*(∩|∪|\|)", 4), (r"conditional", 4),
      (r"probability", 1.2)]),
    ("S4.1", "binomial-dist", "Discrete distributions and the binomial", 9,
     "Discrete random variables and their probability distributions, including the discrete uniform; the binomial distribution as a model; "
     "calculating binomial probabilities. Spec S4.1.",
     [(r"\bB\s*\(\s*\d+\s*,", 6), (r"binomial", 4), (r"discrete (uniform|random)", 5), (r"probability distribution", 4), (r"P\s*\(\s*X\s*[=≤≥<>]", 1.5),
      (r"independent trials|fixed number of trials", 4)]),
    ("S4.2", "normal-dist", "The normal distribution", 9,
     "The normal distribution, its shape and properties, points of inflection at μ ± σ; finding probabilities and inverse problems, "
     "finding μ and σ; the normal approximation to the binomial with a continuity correction; choosing an appropriate distribution. Spec S4.2–S4.3.",
     [(r"\bN\s*\(\s*\d+", 6), (r"normal distribution|normally distributed", 6), (r"normal approximation", 6), (r"continuity correction", 6), (r"standard normal|\bZ\b", 2),
      (r"points? of inflection", 2)]),
    ("S5.1", "hyp-binomial", "Hypothesis testing: binomial", 9,
     "The language of hypothesis testing: null and alternative hypotheses, significance level, test statistic, one- and two-tailed tests, critical "
     "value and region, acceptance region, p-value, actual significance level; testing a binomial proportion. Spec S5.1–S5.2.",
     [(r"critical region", 7), (r"hypothes", 3), (r"significance level", 3), (r"actual significance", 7), (r"\bH\s*[01]\s*:\s*p", 6), (r"one[- ]tail|two[- ]tail", 4),
      (r"p\s*[-‐]?\s*value", 3), (r"proportion", 1)]),
    ("S5.3", "hyp-normal-corr", "Hypothesis testing: correlation and the normal mean", 9,
     "Testing the product moment correlation coefficient ρ = 0 using a given critical value or a p-value; testing the mean of a normal distribution "
     "with known, given or assumed variance. Spec S5.3.",
     [(r"product moment correlation", 6), (r"\bρ\b|\bH\s*[01]\s*:\s*ρ", 7), (r"\bH\s*[01]\s*:\s*μ", 7), (r"sample mean|\bX\s*̄|x̄", 3), (r"hypothes", 1.5),
      (r"correlation coefficient", 3), (r"significance", 1)]),
    # ------------------------------------------------------------------ 10 mechanics
    ("M7.1", "suvat", "Kinematics: constant acceleration", 10,
     "Quantities, units and the language of kinematics (position, displacement, distance, velocity, speed, acceleration); displacement–time and "
     "velocity–time graphs, the area under a v–t graph; the suvat formulae for constant acceleration in 1D and 2D, including vertical motion "
     "under gravity. Spec M6, M7.1–M7.3.",
     [(r"constant acceleration", 3), (r"speed[- ]time|velocity[- ]time", 7), (r"decelerat", 3), (r"\bm\s*s\s*[−-]\s*1", 1), (r"\bm\s*s\s*[−-]\s*2", 1.2),
      (r"thrown vertically|projected vertically|vertically upwards", 4), (r"train|car|cyclist|runner", 1.5), (r"at rest", 0.5)]),
    ("M7.4", "variable-acc", "Kinematics: variable acceleration and vectors", 10,
     "Calculus in kinematics: v = dr/dt, a = dv/dt, r = ∫v dt, v = ∫a dt; motion in two dimensions with position, velocity and acceleration "
     "vectors; vector suvat. Spec M7.4–M7.5.",
     [(r"at time t seconds", 3), (r"\bv\s*=\s*.*t\s*2|t\s*3", 2), (r"\bi\s*[+−-]\s*.*j", 2.5), (r"position vector", 3), (r"varies|varying", 1),
      (r"d\s*v\s*/?\s*d\s*t|differentiat|integrat", 2), (r"due north|bearing|direction of", 1.5), (r"parallel to the vector", 3)]),
    ("M7.6", "projectiles", "Projectiles", 10,
     "Motion of a projectile under gravity: horizontal and vertical components, time of flight, range, maximum height, and the trajectory "
     "equation; modelling assumptions. Spec M7.6.",
     [(r"project(ed|ile)", 4), (r"above the horizontal|angle of projection", 6), (r"moving freely under gravity", 3), (r"maximum height", 3), (r"\bball\b", 1.5),
      (r"trajectory", 4), (r"horizontal distance", 2)]),
    ("M8.1", "forces", "Forces and Newton's laws", 10,
     "Forces as vectors; Newton's three laws; weight and gravity; motion in a straight line under forces; connected particles and smooth pulleys; "
     "resolving forces in two dimensions; equilibrium. Spec M8.1–M8.4.",
     [(r"newton'?s", 3), (r"pulley", 6), (r"tension", 3), (r"light inextensible string|inextensible", 4), (r"tow|car .* trailer|lift|truck", 2.5),
      (r"resultant force", 3), (r"equilibrium", 1), (r"connected", 2), (r"thrust", 3), (r"resistance", 1.2), (r"magnitude of the force", 1.5)]),
    ("M8.5", "friction", "Friction and inclined planes", 10,
     "The F ≤ μR model of friction, limiting friction and statics; motion on rough surfaces and inclined planes, including resolving parallel "
     "and perpendicular to a slope. Spec M8.5–M8.6.",
     [(r"coefficient of friction", 6), (r"friction", 3), (r"\brough\b", 3), (r"inclined plane|inclined at", 4), (r"line of greatest slope", 5), (r"limiting", 4),
      (r"on the point of (sliding|slipping|moving)", 5), (r"\bμ\b", 3)]),
    ("M9", "moments", "Moments", 10,
     "Moments of forces; equilibrium of rigid bodies (rods, ladders, beams) including problems with parallel and non-parallel coplanar forces, "
     "friction at a contact and centres of mass of non-uniform rods. Spec M9.1.",
     [(r"\bmoments?\b", 5), (r"\brod\b|\bbeam\b|\bplank\b|\bladder\b|\bramp\b", 4), (r"centre of mass", 4), (r"uniform", 1.5), (r"on the point of (tipping|tilting|turning)", 6),
      (r"\bpivot|\bsupport|\bhinge", 2), (r"non-uniform", 4)]),
]

TOPICS = []
for i, (code, slug, name, sec, summary, kw) in enumerate(_T):
    papers = tuple(p for p in (1, 2, 3) if sec in PAPERS[p]["sections"])
    s = next(x for x in SECTIONS if x["n"] == sec)
    TOPICS.append({"code": code, "slug": slug, "name": name, "module": sec, "section": s["name"], "group": s["group"],
                   "summary": summary, "kw": kw, "papers": papers, "order": i, "rps": []})
BY_SLUG = {t["slug"]: t for t in TOPICS}
assert len(BY_SLUG) == len(TOPICS)
PURE = [t["slug"] for t in TOPICS if t["group"] == "Pure"]
STATS = [t["slug"] for t in TOPICS if t["group"] == "Statistics"]
MECH = [t["slug"] for t in TOPICS if t["group"] == "Mechanics"]
REQUIRED_PRACTICALS = []
