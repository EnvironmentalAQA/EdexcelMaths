"""A* deep dives for Edexcel A-level Maths (9MA0): calculus pictures, projectiles, hypothesis tests and proof."""
import math
from _svg import *


def poly(pts):
    return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)


# ---------------------------------------------------------------- first principles
def fx(x):
    return 80 + x * 180


def fy(y):
    return 360 - y * 25


CURVE = poly([(fx(x / 50), fy((x / 50) ** 2)) for x in range(0, 176)])


def _secant(h, only):
    m = 2 + h
    x0, x1 = 0.2, 3.4
    return g(line(fx(x0), fy(1 + m * (x0 - 1)), fx(x1), fy(1 + m * (x1 - 1)), "orange", 2.5, arrow=False),
             circle(fx(1 + h), fy((1 + h) ** 2), 7, "orange", fo=1),
             text(fx(1 + h) + 12, fy((1 + h) ** 2) + 2, f"Q(1 + {h}, {(1 + h) ** 2:g})", 13, "start", weight="700", fill=C["orange"]),
             text(330, 70, f"h = {h}:  gradient PQ = {m:g}", 17, weight="700", fill=C["orange"]), only=only)


FP = svg(820, 400,
    axes(80, 360, 720, 50, "x", "y", [(fx(k), str(k)) for k in range(4)], [(fy(k), str(k)) for k in (0, 4, 8, 12)]),
    path(CURVE, "blue", 3), text(fx(3.3), fy(11.5), "y = x²", 15, weight="700", fill=C["blue"]),
    _secant(2, "1"), _secant(1, "2"), _secant(0.5, "3"), _secant(0.1, "4"),
    g(line(fx(0.2), fy(1 + 2 * (0.2 - 1)), fx(3.4), fy(1 + 2 * 2.4), "green", 3, arrow=False), text(330, 70, "h → 0:  gradient of tangent = 2", 17, weight="700", fill=C["green"]), only="5"),
    circle(fx(1), fy(1), 7, "blue", fo=1), text(fx(1) - 12, fy(1) + 4, "P(1, 1)", 13, "end", weight="700", fill=C["blue"]),
)
FP_CAPS = [
    "Take P(1, 1) and a second point Q a horizontal distance h further along. With h = 2, the chord PQ has gradient \\(\\frac{9-1}{2} = 4\\).",
    "h = 1: gradient \\(\\frac{4-1}{1} = 3\\).",
    "h = 0.5: gradient 2.5. The chord is getting closer to the tangent at P.",
    "h = 0.1: gradient 2.1. In general, gradient PQ = \\(\\frac{(1+h)^2 - 1}{h} = \\frac{2h + h^2}{h} = 2 + h\\).",
    "As \\(h \\to 0\\), \\(2 + h \\to 2\\). The gradient of the tangent, the derivative at x = 1, is 2.",
]

# ---------------------------------------------------------------- area: rectangles to integral
def ax(x):
    return 80 + x * 280


def ay(y):
    return 360 - y * 65


def _rects(n, only):
    w = 2 / n
    s = sum((w * i) ** 2 * w for i in range(1, n + 1))
    rs = "".join(f'<rect x="{ax(w * (i - 1)):.1f}" y="{ay((w * i) ** 2):.1f}" width="{w * 280:.1f}" height="{(w * i) ** 2 * 65:.1f}" fill="#f08c00" fill-opacity=".28" stroke="#f08c00"/>'
                 for i in range(1, n + 1))
    return g(rs, text(330, 80, f"{n} rectangles: total area = {s:.4g}", 16, weight="700", fill=C["orange"]), only=only)


AREA = svg(820, 400,
    axes(80, 360, 720, 50, "x", "y", [(ax(k / 2), f"{k / 2:g}") for k in range(5)], [(ay(k), str(k)) for k in range(5)]),
    _rects(2, "1"), _rects(4, "2"), _rects(8, "3"), _rects(16, "4"),
    g(path(poly([(ax(0), ay(0))] + [(ax(x / 50), ay((x / 50) ** 2)) for x in range(0, 101)] + [(ax(2), ay(0))]) + " Z", "green", 0, fill="#22a06b", fill_opacity=".35"),
      text(330, 80, "exact area = 8/3 ≈ 2.667", 16, weight="700", fill=C["green"]), only="5"),
    path(poly([(ax(x / 50), ay((x / 50) ** 2)) for x in range(0, 106)]), "blue", 3),
    text(ax(2.05), ay(4.4), "y = x²", 15, "start", weight="700", fill=C["blue"]),
)
AREA_CAPS = [
    "Estimate the area under y = x² from 0 to 2 with 2 rectangles whose heights are taken at the right-hand end: an overestimate of 5.",
    "4 rectangles: 3.75. Thinner strips waste less area above the curve.",
    "8 rectangles: 3.19.",
    "16 rectangles: 2.92. As the width \\(\\delta x \\to 0\\), the sum \\(\\sum y\\,\\delta x\\) tends to a limit.",
    "That limit is the definite integral: \\(\\int_0^2 x^2\\,dx = \\left[\\frac{x^3}{3}\\right]_0^2 = \\frac{8}{3}\\). This is the Fundamental Theorem of Calculus that the 'integration as the limit of a sum' questions test.",
]

# ---------------------------------------------------------------- projectile
U, TH, G = 25, math.radians(30), 9.8
UX, UY = U * math.cos(TH), U * math.sin(TH)
TF = 2 * UY / G


def px(x):
    return 60 + x * 12.5


def py(y):
    return 330 - y * 24


TRAJ = poly([(px(UX * t), py(UY * t - 0.5 * G * t * t)) for t in [TF * i / 80 for i in range(81)]])
TOP = (px(UX * TF / 2), py(UY ** 2 / (2 * G)))


def _vec(x, y, vx, vy, col, only):
    k = 3
    return g(line(x, y, x + vx * k, y - vy * k, col, 3), only=only)


PROJ = svg(820, 380,
    line(40, 330, 790, 330, "ink", 2, arrow=False),
    path(TRAJ, "grey", 2, dash="5 5"),
    mover(TRAJ, "orange", 9, 3.5),
    _vec(px(0), py(0), UX, 0, "blue", "1 2"), _vec(px(0), py(0), 0, UY, "red", "1 2"), _vec(px(0), py(0), UX, UY, "ink", "1"),
    g(text(px(0) + 70, py(0) - 8, "horizontal: 25cos30° = 21.7", 13, "start", weight="700", fill=C["blue"]),
      text(px(0) + 4, py(0) - 52, "vertical: 25sin30° = 12.5", 13, "start", weight="700", fill=C["red"]), only="1 2"),
    _vec(*TOP, UX, 0, "blue", "3"), g(text(TOP[0], TOP[1] - 20, "vertical velocity = 0 at the top; height = 7.97 m", 13, weight="700"), only="3"),
    g(line(px(0), 350, px(UX * TF), 350, "green", 2, both=True), text((px(0) + px(UX * TF)) / 2, 368, "range = 21.7 × 2.55 = 55.2 m", 13, weight="700", fill=C["green"]), only="4"),
    _vec(px(UX * TF), py(0), UX, -UY, "ink", "4"),
)
PROJ_CAPS = [
    "Resolve the initial velocity: horizontal \\(u_x = 25\\cos 30^\\circ = 21.7\\) m s⁻¹, vertical \\(u_y = 25\\sin 30^\\circ = 12.5\\) m s⁻¹.",
    "Treat the motions <b>separately</b>. Horizontally there is no acceleration (constant velocity); vertically \\(a = -9.8\\) m s⁻², so use suvat.",
    "At the highest point the <b>vertical</b> velocity is zero: \\(v^2 = u^2 + 2as\\) gives \\(0 = 12.5^2 - 2(9.8)s\\), so \\(s = 7.97\\) m. The horizontal velocity is unchanged.",
    "Time of flight: \\(s = 0\\) in \\(s = ut + \\tfrac12at^2\\) gives \\(t = \\frac{2 \\times 12.5}{9.8} = 2.55\\) s. Range = \\(21.7 \\times 2.55 = 55.2\\) m. It lands with the same speed, at 30° below the horizontal.",
]

# ---------------------------------------------------------------- binomial critical region
def _pmf(n, p, k):
    return math.comb(n, k) * p ** k * (1 - p) ** (n - k)


BARS = []
for k in range(0, 13):
    pr = _pmf(20, 0.3, k)
    x = 90 + k * 52
    col = "#e03131" if k <= 2 else "#3b82f6"
    BARS.append(f'<rect x="{x}" y="{340 - pr * 1300:.1f}" width="40" height="{pr * 1300:.1f}" fill="{col}" fill-opacity=".55" stroke="{col}"/>')
    BARS.append(text(x + 20, 356, str(k), 12))
BIN = svg(820, 400,
    line(80, 340, 770, 340, "ink", 1.5), text(430, 385, "x (number of successes)  ·  X ~ B(20, 0.3) under H₀", 13, cls="mu"),
    *BARS,
    text(170, 120, "critical region X ≤ 2", 14, weight="700", fill=C["red"]),
    text(170, 142, "P(X ≤ 2) = 0.0355 ≤ 0.05", 13, fill=C["red"]),
    text(170, 162, "P(X ≤ 3) = 0.1071 > 0.05", 13, cls="mu"),
)

DEEP = [
    dict(topic="diff-basics", title="Differentiation from first principles, visualised",
         intro="Proof questions on first principles are marked on <b>notation</b>: a correct limit statement, the expansion, simplification and the final <b>h → 0</b> step.",
         blocks=[
             ("anim", "Chords approaching the tangent to y = x² at x = 1", FP, FP_CAPS),
             ("model", "Prove from first principles that the derivative of \\(x^3\\) is \\(3x^2\\).", 5, [
                 "\\(f'(x) = \\lim_{h \\to 0} \\frac{(x+h)^3 - x^3}{h}\\)",
                 "\\(= \\lim_{h \\to 0} \\frac{x^3 + 3x^2h + 3xh^2 + h^3 - x^3}{h}\\)",
                 "\\(= \\lim_{h \\to 0} \\frac{3x^2h + 3xh^2 + h^3}{h} = \\lim_{h \\to 0} (3x^2 + 3xh + h^2)\\)",
                 "As \\(h \\to 0\\), \\(3xh + h^2 \\to 0\\),",
                 "so \\(f'(x) = 3x^2\\).",
             ], "Every line is an equation that follows from the previous one, the limit notation is kept until the last step, and the final line states the conclusion. Dropping 'lim' midway or writing h = 0 before cancelling loses marks."),
             ("pitfalls", ["Substituting h = 0 before dividing by h (that gives 0/0).", "Losing the limit notation between lines.", "Not stating what happens to the remaining h terms."]),
             ("check", [("Use first principles to find the derivative of \\(2x^2 - 5x\\).", "\\(\\frac{2(x+h)^2 - 5(x+h) - 2x^2 + 5x}{h} = \\frac{4xh + 2h^2 - 5h}{h} = 4x + 2h - 5 \\to 4x - 5\\).")]),
         ]),
    dict(topic="int-basics", title="Integration as the limit of a sum",
         intro="Seeing why the definite integral is an area makes harder questions (areas between curves, regions below the axis, trapezium rule errors) much easier.",
         blocks=[
             ("anim", "Rectangles under y = x² from 0 to 2", AREA, AREA_CAPS),
             ("steps", [
                 ("Area below the x-axis", "The integral is <b>negative</b> there. For total area, integrate each part separately and add the magnitudes."),
                 ("Between two curves", "Area = \\(\\int_a^b (\\text{top} - \\text{bottom})\\,dx\\), with a and b the x-coordinates of the intersections."),
                 ("Trapezium rule", "Over-estimates when the curve is <b>convex</b> (f''(x) > 0, bends upward) and under-estimates when it is concave; more strips give a better estimate."),
             ]),
             ("model", "Find the area enclosed by \\(y = x^2\\) and \\(y = 2x\\).", 4, [
                 "Intersections: \\(x^2 = 2x \\Rightarrow x = 0, 2\\).",
                 "Area = \\(\\int_0^2 (2x - x^2)\\,dx\\)",
                 "\\(= \\left[x^2 - \\frac{x^3}{3}\\right]_0^2 = 4 - \\frac{8}{3}\\)",
                 "\\(= \\frac{4}{3}\\).",
             ]),
             ("pitfalls", ["Integrating across a root and getting a cancelled-out answer.", "Forgetting to subtract the bottom curve.", "Leaving a decimal when an exact answer is asked for."]),
             ("check", [("Find \\(\\int_{-1}^{2} (x^2 - 1)\\,dx\\) and explain why it is not the total area.", "\\(= [x^3/3 - x]_{-1}^2 = (8/3 - 2) - (-1/3 + 1) = 0\\). Part of the region (−1 < x < 1) is below the axis, so the signed areas cancel.")]),
         ]),
    dict(topic="projectiles", title="Projectiles: split the motion, then suvat",
         intro="The A* method: <b>resolve, then treat horizontal and vertical motion separately</b>, linked only by time.",
         blocks=[
             ("anim", "A ball projected at 25 m s⁻¹, 30° above horizontal", PROJ, PROJ_CAPS),
             ("model", "A particle is projected from O with speed U at angle α. Show that the range on horizontal ground is \\(\\frac{U^2\\sin 2\\alpha}{g}\\).", 4, [
                 "Vertical: \\(0 = (U\\sin\\alpha)t - \\tfrac12 g t^2\\), so \\(t = \\frac{2U\\sin\\alpha}{g}\\) (t ≠ 0).",
                 "Horizontal: \\(R = (U\\cos\\alpha)t\\)",
                 "\\(= \\frac{2U^2\\sin\\alpha\\cos\\alpha}{g}\\)",
                 "\\(= \\frac{U^2\\sin 2\\alpha}{g}\\) using \\(\\sin 2\\alpha = 2\\sin\\alpha\\cos\\alpha\\).",
             ], "Hence the maximum range is at α = 45°, a common follow-up."),
             ("pitfalls", ["Using 9.81 when the question says 9.8 (or not giving answers to 2 or 3 s.f. when g = 9.8 is used).", "Applying acceleration to the horizontal motion.", "Forgetting a launch height when the ball starts above the ground."]),
             ("check", [("A stone is thrown horizontally at 12 m s⁻¹ from a 20 m cliff. How far from the base does it land?", "Vertical: 20 = ½(9.8)t², t = 2.02 s. Horizontal: 12 × 2.02 = 24 m (2 s.f.).")]),
         ]),
    dict(topic="hyp-binomial", title="Binomial hypothesis tests: critical regions",
         intro="Most marks come from the <b>structure</b>: hypotheses in terms of p, the distribution under H₀, the probability or critical region, and a conclusion <b>in context</b>.",
         blocks=[
             ("fig", BIN, "Under H₀: p = 0.3 with n = 20, the lower-tail critical region at 5% is X ≤ 2 (red). Its actual significance level is 3.55%."),
             ("model", "A website says 30% of visitors buy something. After a redesign, 2 of 20 visitors buy. Test at 5% whether the proportion has decreased.", 5, [
                 "H₀: p = 0.3, H₁: p < 0.3, where p is the proportion of visitors who buy.",
                 "Under H₀, X ~ B(20, 0.3).",
                 "P(X ≤ 2) = 0.0355.",
                 "0.0355 < 0.05, so the result is significant: reject H₀.",
                 "There is evidence (at the 5% level) that the proportion of visitors who buy has decreased.",
             ], "Conclusions must be <b>non-assertive</b> (“there is evidence that”) and in the context of the question."),
             ("steps", [
                 ("Finding a critical region", "Find the largest c with P(X ≤ c) ≤ 0.05 by checking cumulative probabilities: P(X ≤ 2) = 0.0355 ✓, P(X ≤ 3) = 0.1071 ✗."),
                 ("Two-tailed tests", "Put 2.5% in <b>each</b> tail, e.g. H₁: p ≠ 0.3."),
                 ("Actual significance level", "The probability of the observed critical region: 3.55% here. It is the probability of rejecting H₀ when it is true."),
             ]),
             ("pitfalls", ["Writing hypotheses with X or the sample proportion instead of the parameter p.", "Comparing P(X = 2) rather than P(X ≤ 2).", "Concluding “H₀ is true” or “the proportion has decreased”."]),
             ("check", [("For an upper-tail test with X ~ B(20, 0.3), why do we use P(X ≥ c) = 1 − P(X ≤ c − 1)?", "Tables and calculators give cumulative probabilities P(X ≤ x), so the upper tail is found by the complement.")]),
         ]),
    dict(topic="proof", title="Proof: the structure examiners mark",
         intro="Proof questions award marks for <b>logical structure</b> as much as algebra. Learn the frames.",
         blocks=[
             ("model", "Prove by contradiction that \\(\\sqrt{2}\\) is irrational.", 5, [
                 "Assume \\(\\sqrt2\\) is rational, so \\(\\sqrt2 = \\frac{a}{b}\\) with a, b integers with no common factors (b ≠ 0).",
                 "Then \\(2 = \\frac{a^2}{b^2}\\), so \\(a^2 = 2b^2\\): \\(a^2\\) is even, so a is even.",
                 "Let a = 2k. Then \\(4k^2 = 2b^2\\), so \\(b^2 = 2k^2\\): \\(b^2\\) is even, so b is even.",
                 "So a and b have a common factor of 2: this contradicts the assumption.",
                 "Therefore \\(\\sqrt2\\) is irrational.",
             ]),
             ("model", "Prove by contradiction that there are infinitely many primes.", 4, [
                 "Assume there are finitely many primes \\(p_1, p_2, \\dots, p_n\\).",
                 "Let \\(N = p_1 p_2 \\cdots p_n + 1\\).",
                 "N leaves remainder 1 when divided by every \\(p_i\\), so none of them divides N. So N is either prime or has a prime factor not in the list.",
                 "Either way there is a prime not in the list: a contradiction, so there are infinitely many primes.",
             ]),
             ("table", ["Method", "When to use", "Must include"], [
                 ["Deduction", "General algebraic statements (e.g. sum of consecutive odd numbers)", "General terms like 2n + 1; a clear final statement"],
                 ["Exhaustion", "A small finite number of cases", "Every case checked and a conclusion"],
                 ["Counter-example", "Disproving a statement", "One specific example shown to fail"],
                 ["Contradiction", "Irrationality, infinitely many…", "“Assume…”, the contradiction stated, the conclusion"],
             ]),
             ("pitfalls", ["Proving with numerical examples (that is not a proof).", "Omitting “with no common factors”, which is what creates the contradiction.", "Not writing a concluding sentence."]),
         ]),
]
