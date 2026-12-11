"""Further worked examples with full working, in the layout mark schemes reward."""
from bank.notes_y_pure import D

H = "Exam technique"

NOTES = [
    D("graphs-transformations", [r"Always state the new coordinates of key points (turning points, intercepts, asymptotes) after a transformation."], [
        (r"The curve $y=f(x)$ has a maximum at $(2,5)$. State the maximum of $y=3f(x-1)$.", [r"Translation right 1: $(3,5)$.", r"Vertical stretch factor 3: $(3,15)$."])], H),
    D("straight-lines", [r"Give the answer in the form asked (e.g. $ax+by+c=0$ with integers)."], [
        (r"Find the equation of the line through $(2,3)$ perpendicular to $y=2x+1$.", [r"Perpendicular gradient $-\tfrac12$.", r"$y-3=-\tfrac12(x-2)$.", r"$x+2y-8=0$."])], H),
    D("parametric", [r"Check the range of $t$ – it sets the domain and range of the Cartesian equation."], [
        (r"$x=2t$, $y=t^2-1$. Find the Cartesian equation.", [r"$t=x/2$.", r"$y=\tfrac{x^2}{4}-1$."])], H),
    D("trig-basics", [r"Make sure the calculator is in the right mode (radians for arc length and sector area)."], [
        (r"A sector has radius 6 cm and angle 1.2 rad. Find its area.", [r"$A=\tfrac12r^2\theta=\tfrac12\times36\times1.2$.", r"$=21.6$ cm$^2$."])], H),
    D("trig-equations", [r"List every solution in the range; check whether the endpoints are included."], [
        (r"Solve $2\sin^2x=\sin x$ for $0\le x<360°$.", [r"$\sin x(2\sin x-1)=0$.", r"$\sin x=0$: $x=0°,180°$.", r"$\sin x=\tfrac12$: $x=30°,150°$."])], H),
    D("exp-modelling", [r"Interpret the parameters: $A$ is the initial value, $k$ the rate constant."], [
        (r"$P=200e^{0.03t}$. Find when $P=500$.", [r"$e^{0.03t}=2.5$.", r"$0.03t=\ln2.5$.", r"$t=30.5$."])], H),
    D("diff-basics", [r"Show $f''$ explicitly to justify the nature of a stationary point."], [
        (r"Find and classify the stationary points of $y=x^3-3x$.", [r"$\frac{dy}{dx}=3x^2-3=0$, $x=\pm1$.", r"$\frac{d^2y}{dx^2}=6x$.", r"$x=1$: minimum at $(1,-2)$; $x=-1$: maximum at $(-1,2)$."])], H),
    D("diff-applications", [r"Write the chain of rates explicitly."], [
        (r"The radius of a circle increases at 0.2 cm s$^{-1}$. Find the rate of increase of area when $r=5$.", [r"$\frac{dA}{dr}=2\pi r=10\pi$.", r"$\frac{dA}{dt}=10\pi\times0.2$.", r"$=2\pi$ cm$^2$ s$^{-1}$."])], H),
    D("int-basics", [r"Areas below the $x$-axis give negative integrals; split the integral at the roots."], [
        (r"Find the area between $y=x^2$ and $y=2x$.", [r"Intersections at $x=0,2$.", r"$\int_0^2(2x-x^2)\,dx=\left[x^2-\tfrac{x^3}3\right]_0^2$.", r"$=4-\tfrac83=\tfrac43$."])], H),
    D("diff-equations", [r"Include the constant of integration as soon as you integrate."], [
        (r"Solve $\frac{dy}{dx}=xy$, $y=2$ when $x=0$.", [r"$\int\frac1y\,dy=\int x\,dx$.", r"$\ln y=\tfrac12x^2+c$; $c=\ln2$.", r"$y=2e^{x^2/2}$."])], H),
    D("numerical", [r"For a change-of-sign proof, state the function is continuous and the sign change."], [
        (r"Use one Newton–Raphson step with $x_0=2$ on $f(x)=x^3-2x-5$.", [r"$f(2)=-1$, $f'(x)=3x^2-2$, $f'(2)=10$.", r"$x_1=2-\frac{-1}{10}=2.1$."])], H),
    D("vectors", [r"Collinearity: show one vector is a multiple of the other and they share a point."], [
        (r"Find the magnitude of $3\mathbf{i}-4\mathbf{j}+12\mathbf{k}$.", [r"$\sqrt{9+16+144}=\sqrt{169}=13$."])], H),
    D("sampling", [r"Stratified: number from each group = group size ÷ population × sample size."], [
        (r"A school has 300 boys and 200 girls. Find the numbers in a stratified sample of 50.", [r"Boys: $\tfrac{300}{500}\times50=30$.", r"Girls: $20$."])], H),
    D("data", [r"Use $\sigma=\sqrt{\frac{\sum x^2}{n}-\bar x^2}$; with coding $y=\frac{x-a}{b}$, $\bar x=b\bar y+a$ and $\sigma_x=b\sigma_y$."], [
        (r"$n=10$, $\sum x=50$, $\sum x^2=310$. Find the standard deviation.", [r"$\bar x=5$.", r"$\sigma^2=31-25=6$.", r"$\sigma=2.45$."])], H),
    D("correlation", [r"Interpret the regression coefficient in context, e.g. 'for each extra hour of revision the score increases by 3.2 marks'."], [
        (r"Explain why extrapolating a regression line may be unreliable.", [r"The relationship may not continue outside the range of the data."])], H),
    D("probability", [r"Draw the Venn diagram first and fill from the intersection outwards."], [
        (r"$P(A)=0.4$, $P(B)=0.5$, $P(A\cup B)=0.7$. Are $A$ and $B$ independent?", [r"$P(A\cap B)=0.4+0.5-0.7=0.2$.", r"$P(A)P(B)=0.2$.", r"Equal, so independent."])], H),
    D("binomial-dist", [r"Use cumulative tables or the calculator: $P(X\ge3)=1-P(X\le2)$."], [
        (r"$X\sim B(10,0.3)$. Find $P(X=2)$.", [r"$\binom{10}{2}0.3^2\times0.7^8$.", r"$=0.233$."])], H),
    D("hyp-binomial", [r"Two-tailed tests: halve the significance level in each tail."], [
        (r"$X\sim B(20,0.4)$ under $H_0$; observed 3. Test $H_1:p<0.4$ at 5%.", [r"$P(X\le3)=0.0160$.", r"$0.016<0.05$, so reject $H_0$.", r"Evidence that $p$ is less than 0.4."])], H),
    D("hyp-normal-corr", [r"Conclusions must be in context and non-assertive ('there is evidence that...')."], [
        (r"$\bar x=52.1$, $n=25$, $\sigma=5$. Test $H_0:\mu=50$ vs $H_1:\mu>50$ at 5%.", [r"$z=\frac{52.1-50}{5/5}=2.1$.", r"$2.1>1.645$, so reject $H_0$.", r"Evidence the mean is greater than 50."])], H),
    D("suvat", [r"List s, u, v, a, t and identify the three known and one required."], [
        (r"A car accelerates from 10 m s$^{-1}$ to 25 m s$^{-1}$ over 105 m. Find the acceleration.", [r"$v^2=u^2+2as$: $625=100+210a$.", r"$a=2.5$ m s$^{-2}$."])], H),
    D("variable-acc", [r"Use calculus, not SUVAT, when acceleration varies."], [
        (r"$v=3t^2-2t$. Find the displacement from $t=0$ to $t=2$.", [r"$s=\int_0^2(3t^2-2t)\,dt=[t^3-t^2]_0^2$.", r"$=4$ m."])], H),
    D("projectiles", [r"At maximum height the vertical velocity is zero."], [
        (r"A ball is projected at 14 m s$^{-1}$ at 30°. Find the maximum height.", [r"$u_y=7$.", r"$0=49-2(9.8)h$.", r"$h=2.5$ m."])], H),
    D("forces", [r"Draw a force diagram for each particle; write $F=ma$ for each separately."], [
        (r"Masses 3 kg and 2 kg hang over a smooth pulley. Find the acceleration.", [r"$3g-T=3a$; $T-2g=2a$.", r"$g=5a$.", r"$a=1.96$ m s$^{-2}$."])], H),
    D("friction", [r"On a slope, $R=mg\cos\theta$."], [
        (r"A 5 kg block rests on a rough slope at 20°. Find the least $\mu$ to stop it sliding.", [r"$F=mg\sin20°$, $R=mg\cos20°$.", r"$\mu\ge\tan20°=0.364$."])], H),
    D("moments", [r"Take moments about a point where an unknown force acts to eliminate it."], [
        (r"A 4 m uniform plank of weight 200 N rests on supports at its ends; a 600 N person stands 1 m from A. Find the reaction at A.", [r"Moments about B: $R_A\times4=200\times2+600\times3$.", r"$R_A=550$ N."])], H),
]
