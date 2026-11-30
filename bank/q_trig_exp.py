"""Pure topics 5-6: trigonometry; exponentials and logarithms (spec 5.1-6.7)."""
from gen.model import Q, P

QUESTIONS = [
    # ------------------------------------------------------------------ trig basics
    Q("TRB-01", "trig-basics", title="Arc, sector and segment", parts=[
        P(r"The sector $OAB$ of a circle has centre $O$, radius 8 cm and angle $AOB=1.2$ radians. Find the length of the arc $AB$.", 1, [r"B1: $9.6$ cm"], d=1),
        P(r"Find the area of the sector $OAB$.", 2, [r"M1: $\frac{1}{2} \times 8^2 \times 1.2$", r"A1: $38.4$ cm$^2$"], d=1),
        P(r"Find the area of the segment bounded by the arc $AB$ and the chord $AB$, giving your answer to 3 significant figures.", 3,
          [r"M1: Area of triangle $\frac{1}{2} \times 8^2 \sin 1.2$", r"M1: Sector $-$ triangle", r"A1: $8.57$ cm$^2$"], d=2),
    ]),
    Q("TRB-02", "trig-basics", title="Cosine rule, sine rule and area", parts=[
        P(r"In triangle $ABC$, $AB=7$ cm, $AC=5$ cm and angle $BAC=50°$. Find the length of $BC$.", 2, [r"M1: $BC^2=7^2+5^2-2(7)(5)\cos 50°$", r"A1: $5.39$ cm"], d=1),
        P(r"Find the size of angle $ABC$.", 2, [r"M1: $\frac{\sin B}{5}=\frac{\sin 50°}{5.39}$", r"A1: $45.3°$"], d=2),
        P(r"Find the area of triangle $ABC$.", 2, [r"M1: $\frac{1}{2}(7)(5)\sin 50°$", r"A1: $13.4$ cm$^2$"], d=1),
    ]),
    Q("TRB-03", "trig-basics", title="Small-angle approximations", parts=[
        P(r"Given that $\theta$ is small and measured in radians, use the small-angle approximations to show that $\dfrac{1-\cos 2\theta}{\theta \tan \theta} \approx 2$", 3,
          [r"M1: Uses $\cos 2\theta \approx 1-\frac{(2\theta)^2}{2}$", r"M1: Uses $\tan \theta \approx \theta$", r"A1*: $\frac{2\theta^2}{\theta^2}=2$"], d=3),
        P(r"Find the percentage error when the approximation $\cos \theta \approx 1-\frac{\theta^2}{2}$ is used for $\theta=0.3$", 2,
          [r"M1: Compares $0.955$ with $\cos 0.3=0.955336\ldots$", r"A1: $0.0352\%$"], d=2),
    ]),
    Q("TRB-04", "trig-basics", title="A translated sine graph", calc=False, parts=[
        P(r"Sketch the graph of $y=\sin(x+60°)$ for $0 \leq x \leq 360°$, showing the coordinates of the points where the graph meets the coordinate axes.", 3,
          [r"B1: Sine shape translated to the left", r"B1: $\left(0, \frac{\sqrt{3}}{2}\right)$", r"B1: $(120°, 0)$ and $(300°, 0)$"], d=2, draw=8),
        P(r"Write down the coordinates of the maximum point in this interval.", 1, [r"B1: $(30°, 1)$"], d=1),
        P(r"State the number of solutions of $\sin(x+60°)=0.4$ in the interval $0 \leq x \leq 360°$", 1, [r"B1: 2"], d=2),
    ]),
    Q("TRB-05", "trig-basics", title="Maximising the area of a sector", also=["quadratics"], parts=[
        P(r"A sector of a circle has radius $r$ cm and angle $\theta$ radians. Its perimeter is 20 cm. Show that the area, $A$ cm$^2$, of the sector is given by $A=10r-r^2$", 3,
          [r"M1: $2r+r\theta=20$", r"M1: Substitutes $\theta=\frac{20-2r}{r}$ into $A=\frac{1}{2}r^2\theta$", r"A1*: $A=10r-r^2$"], d=3),
        P(r"Find the maximum area of the sector and the value of $\theta$ for which it occurs.", 3,
          [r"M1: Completes the square or differentiates: $r=5$", r"A1: $A=25$ cm$^2$", r"A1: $\theta=2$"], d=3),
    ]),
    Q("TRB-06", "trig-basics", title="The ambiguous case", parts=[
        P(r"In triangle $ABC$, $AB=10$ cm, $BC=7$ cm and angle $BAC=40°$. Find the two possible sizes of angle $ACB$, giving your answers to one decimal place.", 4,
          [r"M1: $\frac{\sin C}{10}=\frac{\sin 40°}{7}$", r"A1: $\sin C=0.918\ldots$", r"A1: $66.7°$", r"A1ft: $113.3°$"], d=3),
    ]),
    # ------------------------------------------------------------------ trig identities
    Q("TRI-01", "trig-identities", title="A double-angle identity", parts=[
        P(r"Prove that $\dfrac{1-\cos 2x}{\sin 2x} \equiv \tan x$, $x \neq \frac{n\pi}{2}$", 3,
          [r"M1: Uses $\cos 2x=1-2\sin^2 x$", r"M1: Uses $\sin 2x=2\sin x \cos x$", r"A1*: $\frac{2\sin^2 x}{2\sin x\cos x}=\tan x$"], d=2),
        P(r"Hence solve, for $0<x<360°$, the equation $\dfrac{1-\cos 2x}{\sin 2x}=3$", 2, [r"M1: $\tan x=3$, $x=71.6°$", r"A1: $71.6°$, $251.6°$"], d=2),
    ]),
    Q("TRI-02", "trig-identities", title="The R cos form", also=["trig-equations"], parts=[
        P(r"Express $3\cos\theta+4\sin\theta$ in the form $R\cos(\theta-\alpha)$, where $R>0$ and $0<\alpha<\frac{\pi}{2}$. Give the value of $\alpha$ to 4 decimal places.", 3,
          [r"B1: $R=5$", r"M1: $\tan\alpha=\frac{4}{3}$", r"A1: $\alpha=0.9273$"], d=2),
        P(r"Find the maximum value of $\dfrac{1}{10+3\cos\theta+4\sin\theta}$ and the smallest positive value of $\theta$ at which it occurs.", 3,
          [r"M1: Uses the minimum of the denominator, $10-5$", r"A1: Maximum $\frac{1}{5}$", r"A1: $\theta=\alpha+\pi=4.069$"], d=3),
        P(r"Solve, for $0 \leq \theta<2\pi$, the equation $3\cos\theta+4\sin\theta=2$", 4,
          [r"M1: $\cos(\theta-0.9273)=0.4$", r"A1: $\theta-0.9273=1.1593$", r"M1: Finds a second value: $2\pi-1.1593$", r"A1: $\theta=2.087$, $6.051$"], d=3),
    ]),
    Q("TRI-03", "trig-identities", title="Sec and cosec identity", parts=[
        P(r"Prove that $\sec^2\theta+\mathrm{cosec}^2\theta \equiv \sec^2\theta\,\mathrm{cosec}^2\theta$", 3,
          [r"M1: Writes in terms of $\sin$ and $\cos$: $\frac{1}{\cos^2\theta}+\frac{1}{\sin^2\theta}$", r"M1: Combines: $\frac{\sin^2\theta+\cos^2\theta}{\sin^2\theta\cos^2\theta}$",
           r"A1*: Uses $\sin^2\theta+\cos^2\theta=1$ to complete the proof"], d=3),
        P(r"Hence solve, for $0<\theta<\frac{\pi}{2}$, the equation $\sec^2\theta+\mathrm{cosec}^2\theta=\frac{16}{3}$", 4,
          [r"M1: $\sin^2\theta\cos^2\theta=\frac{3}{16}$", r"M1: Uses $\sin\theta\cos\theta=\frac{1}{2}\sin 2\theta$: $\sin^2 2\theta=\frac{3}{4}$", r"A1: $\sin 2\theta=\frac{\sqrt{3}}{2}$",
           r"A1: $\theta=\frac{\pi}{6}$, $\frac{\pi}{3}$"], d=4),
    ]),
    Q("TRI-04", "trig-identities", title="Compound angles with exact values", calc=False, parts=[
        P(r"Angles $A$ and $B$ are acute, with $\sin A=\frac{3}{5}$ and $\cos B=\frac{5}{13}$. Find the exact value of $\sin(A+B)$.", 3,
          [r"B1: $\cos A=\frac{4}{5}$ and $\sin B=\frac{12}{13}$", r"M1: $\sin A\cos B+\cos A\sin B$", r"A1: $\frac{63}{65}$"], d=2),
        P(r"Find the exact value of $\tan(A-B)$.", 3,
          [r"B1: $\tan A=\frac{3}{4}$, $\tan B=\frac{12}{5}$", r"M1: $\frac{\tan A-\tan B}{1+\tan A\tan B}$", r"A1: $-\frac{33}{56}$"], d=3),
    ]),
    Q("TRI-05", "trig-identities", title="Inverse trigonometric functions", calc=False, parts=[
        P(r"Sketch the graph of $y=\arccos x$, showing the coordinates of its end points.", 2, [r"B1: Correct shape, decreasing", r"B1: $(-1, \pi)$ and $(1, 0)$"], d=2, draw=7),
        P(r"Solve $\arcsin(2x-1)=\frac{\pi}{6}$", 2, [r"M1: $2x-1=\sin\frac{\pi}{6}=\frac{1}{2}$", r"A1: $x=\frac{3}{4}$"], d=2),
        P(r"Show that $\cos(\arcsin x)=\sqrt{1-x^2}$ for $-1 \leq x \leq 1$", 2,
          [r"M1: Lets $\theta=\arcsin x$ so $\sin\theta=x$ and uses $\cos^2\theta=1-\sin^2\theta$", r"A1*: Notes $\cos\theta \geq 0$ for $-\frac{\pi}{2} \leq \theta \leq \frac{\pi}{2}$, so the positive root"], d=4),
    ]),
    Q("TRI-06", "trig-identities", title="Triple-angle identity", also=["trig-equations"], parts=[
        P(r"Show that $\cos 3\theta \equiv 4\cos^3\theta-3\cos\theta$", 4,
          [r"M1: $\cos(2\theta+\theta)=\cos 2\theta\cos\theta-\sin 2\theta\sin\theta$", r"M1: Uses double-angle formulae for $\cos 2\theta$ and $\sin 2\theta$",
           r"M1: Uses $\sin^2\theta=1-\cos^2\theta$", r"A1*: $4\cos^3\theta-3\cos\theta$"], d=3),
        P(r"Hence solve, for $0 \leq \theta<360°$, the equation $8\cos^3\theta-6\cos\theta=1$", 4,
          [r"M1: $2\cos 3\theta=1 \Rightarrow \cos 3\theta=\frac{1}{2}$", r"M1: Finds values of $3\theta$ up to $1080°$", r"A1: Three correct values of $\theta$",
           r"A1: $20°, 100°, 140°, 220°, 260°, 340°$"], d=4),
    ]),
    # ------------------------------------------------------------------ trig equations
    Q("TRE-01", "trig-equations", title="A quadratic in sin x", calc=False, parts=[
        P(r"Solve, for $0 \leq x<360°$, the equation $2\cos^2 x+\sin x=1$", 5,
          [r"M1: Uses $\cos^2 x=1-\sin^2 x$", r"A1: $2\sin^2 x-\sin x-1=0$", r"M1: Solves: $(2\sin x+1)(\sin x-1)=0$", r"A1: $x=90°$", r"A1: $x=210°$, $330°$"], d=2),
    ]),
    Q("TRE-02", "trig-equations", title="A multiple angle", calc=False, parts=[
        P(r"Solve, for $0 \leq x<180°$, the equation $\tan(2x-30°)=\sqrt{3}$", 4,
          [r"M1: $2x-30°=60°$", r"M1: Adds $180°$ for a second value of $2x-30°$", r"A1: $x=45°$", r"A1: $x=135°$"], d=2),
    ]),
    Q("TRE-03", "trig-equations", title="Mixed sin and cos in radians", parts=[
        P(r"Solve, for $0 \leq \theta<2\pi$, the equation $3\sin^2\theta=2\cos\theta$, giving your answers to 3 decimal places.", 5,
          [r"M1: Uses $\sin^2\theta=1-\cos^2\theta$", r"A1: $3\cos^2\theta+2\cos\theta-3=0$", r"M1: Solves: $\cos\theta=\frac{-2 \pm \sqrt{40}}{6}$",
           r"A1: $\cos\theta=0.7208$ (rejecting $-1.387$)", r"A1: $\theta=0.765$, $5.518$"], d=3),
    ]),
    Q("TRE-04", "trig-equations", title="Modelling the tide", parts=[
        P(r"The depth of water, $h$ metres, in a harbour is modelled by $h=6+2.5\sin(30t)°$, where $t$ is the number of hours after midnight. Find the maximum depth and the first time after midnight it occurs.", 2,
          [r"B1: $8.5$ m", r"B1: $t=3$, i.e. 3 am"], d=1),
        P(r"Find the times in the first 12 hours after midnight when the depth is 7 m. Give your answers to the nearest minute.", 4,
          [r"M1: $\sin(30t)°=0.4$", r"A1: $30t=23.58°$", r"M1: Second solution $30t=180°-23.58°$", r"A1: 00:47 and 05:13"], d=3),
        P(r"Give one reason why the model may not be accurate.", 1, [r"B1: e.g. weather, the period of tides is not exactly 12 hours, tides vary with the moon / spring and neap tides"], d=1),
    ]),
    Q("TRE-05", "trig-equations", title="Double angle equation", calc=False, parts=[
        P(r"Solve, for $-\pi \leq \theta \leq \pi$, the equation $\sin 2\theta=\cos\theta$", 5,
          [r"M1: Uses $\sin 2\theta=2\sin\theta\cos\theta$", r"M1: Factorises: $\cos\theta(2\sin\theta-1)=0$ (not cancelling $\cos\theta$)", r"A1: $\theta=\pm\frac{\pi}{2}$",
           r"A1: $\theta=\frac{\pi}{6}$", r"A1: $\theta=\frac{5\pi}{6}$"], d=3),
    ]),
    Q("TRE-06", "trig-equations", title="Proof then equation", also=["trig-identities"], parts=[
        P(r"Prove that $\tan\theta+\cot\theta \equiv 2\mathrm{cosec}\,2\theta$", 3,
          [r"M1: $\frac{\sin\theta}{\cos\theta}+\frac{\cos\theta}{\sin\theta}=\frac{\sin^2\theta+\cos^2\theta}{\sin\theta\cos\theta}$", r"M1: $=\frac{1}{\sin\theta\cos\theta}=\frac{2}{\sin 2\theta}$",
           r"A1*: $=2\mathrm{cosec}\,2\theta$"], d=3),
        P(r"Hence solve, for $0<\theta<180°$, the equation $\tan\theta+\cot\theta=4$", 3,
          [r"M1: $\sin 2\theta=\frac{1}{2}$", r"A1: $2\theta=30°$, $150°$", r"A1: $\theta=15°$, $75°$"], d=3),
    ]),
    # ------------------------------------------------------------------ exponentials and logarithms
    Q("EXL-01", "exp-log", title="Log equations", calc=False, parts=[
        P(r"Solve $\log_3(2x+1)-\log_3(x-2)=2$", 4,
          [r"M1: Uses the subtraction law: $\log_3\frac{2x+1}{x-2}$", r"M1: Removes logs: $\frac{2x+1}{x-2}=9$", r"M1: Solves the linear equation", r"A1: $x=\frac{19}{7}$"], d=2),
        P(r"Solve $\log_2 x+\log_2(x+2)=3$", 4,
          [r"M1: $\log_2 x(x+2)=3$", r"M1: $x(x+2)=8$", r"M1: Solves $x^2+2x-8=0$", r"A1: $x=2$ only, rejecting $x=-4$"], d=2),
    ]),
    Q("EXL-02", "exp-log", title="Exponential equations", parts=[
        P(r"Solve $\mathrm{e}^{2x}-5\mathrm{e}^x+6=0$, giving exact answers.", 4,
          [r"M1: Recognises a quadratic in $\mathrm{e}^x$", r"M1: Solves: $\mathrm{e}^x=2$, $\mathrm{e}^x=3$", r"A1: $x=\ln 2$", r"A1: $x=\ln 3$"], d=2),
        P(r"Solve $3^x=5^{x-1}$, giving your answer to 3 significant figures.", 3,
          [r"M1: Takes logs: $x\ln 3=(x-1)\ln 5$", r"M1: Collects $x$ terms: $x(\ln 5-\ln 3)=\ln 5$", r"A1: $x=3.15$"], d=3),
    ]),
    Q("EXL-03", "exp-log", title="Laws of logarithms", calc=False, parts=[
        P(r"Given that $\log_a 2=p$ and $\log_a 3=q$, express $\log_a 18$ in terms of $p$ and $q$.", 2, [r"M1: $\log_a(2 \times 3^2)$", r"A1: $p+2q$"], d=1),
        P(r"Express $\log_a\left(\frac{16}{9}\right)$ in terms of $p$ and $q$.", 2, [r"M1: $\log_a 2^4-\log_a 3^2$", r"A1: $4p-2q$"], d=2),
        P(r"Express $\log_a\sqrt{6a}$ in terms of $p$ and $q$.", 2, [r"M1: $\frac{1}{2}(\log_a 6+\log_a a)$", r"A1: $\frac{1}{2}(p+q+1)$"], d=3),
    ]),
    Q("EXL-04", "exp-log", title="An exponential curve", also=["graphs-transformations"], parts=[
        P(r"The curve $C$ has equation $y=3-2\mathrm{e}^{-x}$. Write down the coordinates of the point where $C$ meets the $y$-axis and the equation of the asymptote of $C$.", 2,
          [r"B1: $(0, 1)$", r"B1: $y=3$"], d=1),
        P(r"Find the exact $x$-coordinate of the point where $C$ meets the $x$-axis.", 2, [r"M1: $\mathrm{e}^{-x}=\frac{3}{2}$", r"A1: $x=\ln\frac{2}{3}$"], d=2),
        P(r"Find the gradient of $C$ at the point where it meets the $y$-axis.", 2, [r"M1: $\frac{dy}{dx}=2\mathrm{e}^{-x}$", r"A1: $2$"], d=2),
    ]),
    Q("EXL-05", "exp-log", title="Natural log equations", calc=False, parts=[
        P(r"Solve $\ln(x+3)=2+\ln x$, giving your answer in terms of e.", 4,
          [r"M1: $\ln\frac{x+3}{x}=2$", r"M1: $\frac{x+3}{x}=\mathrm{e}^2$", r"M1: Rearranges to make $x$ the subject", r"A1: $x=\frac{3}{\mathrm{e}^2-1}$"], d=3),
        P(r"Solve $2\ln x=\ln(3x+10)$", 3, [r"M1: $\ln x^2=\ln(3x+10)$", r"M1: Solves $x^2-3x-10=0$", r"A1: $x=5$ only"], d=2),
    ]),
    # ------------------------------------------------------------------ exponential models
    Q("EXM-01", "exp-modelling", title="Depreciation of a car", also=["diff-techniques"], parts=[
        P(r"The value of a car, £$V$, $t$ years after it was bought, is modelled by $V=20000\mathrm{e}^{-0.15t}$. State the value of the car when it was bought.", 1, [r"B1: £20 000"], d=1),
        P(r"Find the value of the car after 4 years.", 1, [r"B1: £10 976"], d=1),
        P(r"Find the time it takes for the value to fall below £5000", 3,
          [r"M1: $20000\mathrm{e}^{-0.15t}=5000$", r"M1: $t=\frac{\ln 4}{0.15}$", r"A1: $9.24$ years"], d=2),
        P(r"Find the rate at which the value is decreasing when $t=4$", 2, [r"M1: $\frac{dV}{dt}=-3000\mathrm{e}^{-0.15t}$", r"A1: £1646 per year"], d=2),
    ]),
    Q("EXM-02", "exp-modelling", title="A log–log straight line", parts=[
        P(r"Two variables $x$ and $y$ satisfy $y=ax^n$. A graph of $\log_{10}y$ against $\log_{10}x$ is a straight line through $(0.5, 1.8)$ and $(2, 2.7)$. Find the values of $a$ and $n$.", 5,
          [r"M1: Takes logs: $\log_{10}y=\log_{10}a+n\log_{10}x$", r"M1: Gradient $\frac{2.7-1.8}{2-0.5}$", r"A1: $n=0.6$", r"M1: Intercept $\log_{10}a=1.8-0.6 \times 0.5=1.5$",
           r"A1: $a=31.6$"], d=3),
        P(r"Use the model to find $y$ when $x=50$", 1, [r"B1ft: $331$"], d=2),
    ]),
    Q("EXM-03", "exp-modelling", title="Population growth", parts=[
        P(r"The population of a town is modelled by $P=Ab^t$, where $t$ is the number of years after 2010. In 2010 the population was 500; in 2015 it was 1210. Find $A$ and $b$.", 3,
          [r"B1: $A=500$", r"M1: $b^5=\frac{1210}{500}=2.42$", r"A1: $b=1.19$"], d=2),
        P(r"Interpret the value of $b$ in context.", 1, [r"B1: The population grows by about 19% each year"], d=1),
        P(r"Find the year in which the model predicts the population first exceeds 5000", 2,
          [r"M1: $1.193^t=10$, $t=\frac{\ln 10}{\ln 1.193}=13.0$", r"A1: $t=13.0$, so during 2023"], d=3),
        P(r"Give one limitation of the model.", 1, [r"B1: e.g. it predicts unlimited growth; housing, resources or migration would limit the population"], d=1),
    ]),
    Q("EXM-04", "exp-modelling", title="Newton's law of cooling", parts=[
        P(r"The temperature, $T$ °C, of a cup of tea $t$ minutes after it is poured is modelled by $T=20+75\mathrm{e}^{-kt}$. State the initial temperature of the tea.", 1, [r"B1: 95 °C"], d=1),
        P(r"After 5 minutes the temperature is 60 °C. Find $k$ to 3 significant figures.", 3,
          [r"M1: $40=75\mathrm{e}^{-5k}$", r"M1: $k=\frac{1}{5}\ln\frac{15}{8}$", r"A1: $k=0.126$"], d=2),
        P(r"State the long-term temperature of the tea predicted by the model.", 1, [r"B1: 20 °C (room temperature)"], d=1),
        P(r"Find the time taken for the tea to cool to 30 °C.", 2, [r"M1: $10=75\mathrm{e}^{-kt}$, $t=\frac{\ln 7.5}{k}$", r"A1: $16.0$ minutes"], d=2),
    ]),
    Q("EXM-05", "exp-modelling", title="Estimating an exponential model from a line", parts=[
        P(r"Data are modelled by $y=kb^x$. A line of best fit for $\log_{10}y$ against $x$ has equation $\log_{10}y=0.477+0.301x$. Find $k$ and $b$, giving your answers to 2 significant figures.", 3,
          [r"M1: $\log_{10}y=\log_{10}k+x\log_{10}b$", r"A1: $k=10^{0.477}=3.0$", r"A1: $b=10^{0.301}=2.0$"], d=2),
        P(r"Use the model to estimate $y$ when $x=6$", 1, [r"B1ft: $192$"], d=1),
        P(r"The data were collected for $0 \leq x \leq 8$. Explain why the model may not be reliable for $x=20$", 1, [r"B1: Extrapolation – outside the range of the data"], d=1),
    ]),
]
