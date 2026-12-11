"""In-depth notes for Statistics and Mechanics."""
from bank.notes_y_pure import D

NOTES = [
    D("sampling", [
        r"Population, sample, census; sampling frame. Random methods: simple random, systematic, stratified. Non-random: quota, opportunity. Know one advantage and disadvantage of each in context.",
        r"Large data set: know the variables (e.g. daily mean temperature, rainfall, wind speed), units, and quirks (tr for trace).",
    ], []),
    D("data", [
        r"Mean, median, mode, quartiles, standard deviation; linear interpolation for grouped data; coding; outliers ($Q_1-1.5\times IQR$, $Q_3+1.5\times IQR$).",
        r"Histograms: frequency density = frequency ÷ class width; box plots; cumulative frequency.",
    ], []),
    D("correlation", [
        r"Scatter diagrams; correlation vs causation; regression line interpretation; interpolation vs extrapolation.",
    ], []),
    D("probability", [
        r"Venn diagrams, tree diagrams, independence $P(A\cap B)=P(A)P(B)$, mutually exclusive, conditional probability $P(A|B)=\frac{P(A\cap B)}{P(B)}$.",
    ], []),
    D("binomial-dist", [
        r"$X\sim B(n,p)$ when fixed number of independent trials, two outcomes, constant probability. $P(X=r)=\binom nr p^r(1-p)^{n-r}$.",
    ], []),
    D("normal-dist", [
        r"$X\sim N(\mu,\sigma^2)$; standardise with $Z=\frac{X-\mu}\sigma$; find unknown $\mu$ or $\sigma$ using inverse normal.",
    ], [(r"$X\sim N(50,\sigma^2)$ and $P(X>56)=0.1$. Find $\sigma$.", [
        r"$P(Z>z)=0.1$ gives $z=1.2816$.",
        r"$\frac{56-50}{\sigma}=1.2816$.",
        r"$\sigma=4.68$.",
    ])]),
    D("hyp-binomial", [
        r"State hypotheses in terms of $p$; find critical region; actual significance level; conclusions in context.",
    ], []),
    D("hyp-normal-corr", [
        r"Test for the mean of a normal distribution with known variance: $\bar X\sim N(\mu,\sigma^2/n)$. Test for zero correlation using PMCC tables.",
    ], []),
    D("suvat", [
        r"Constant acceleration equations; displacement–time and velocity–time graphs.",
    ], []),
    D("variable-acc", [
        r"$v=\frac{ds}{dt}$, $a=\frac{dv}{dt}$; integrate to go back; vectors in 2D.",
    ], []),
    D("projectiles", [
        r"Resolve initial velocity; horizontal constant; vertical $a=-g$; time of flight, range, maximum height; trajectory equation.",
    ], []),
    D("forces", [
        r"Newton's laws; connected particles; pulleys; resolving forces on slopes.",
    ], []),
    D("friction", [
        r"$F\le\mu R$; limiting equilibrium $F=\mu R$; friction on inclined planes.",
    ], []),
    D("moments", [
        r"Moment = force × perpendicular distance; equilibrium of rigid bodies; tilting conditions; non-uniform rods.",
    ], []),
]
