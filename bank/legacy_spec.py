"""Old-specification papers that still test the current 9MA0 content.

The legacy Edexcel GCE Mathematics (examined to 2018) had modular papers.  The ones taken here are the core papers
C1-C4 and the applied papers S1, S2, M1 and M2.  Each question is matched to the current 9MA0 topics and kept only if
most of its marks fit them and it does not test content that 9MA0 dropped (OFFSPEC): volumes of revolution and
vector equations of lines from C4; E(X)/Var(X), coding, regression by formula, Poisson and continuous random
variables from S1/S2; momentum, work-energy-power, centres of mass of laminas and collisions from M1/M2.
"""
BOARD = "Edexcel"
SPEC = "9MA0"
OLD_SPEC = "Edexcel GCE Mathematics (modular, to 2018)"
LAYOUT = "edexcel"
MS_TABLE = True         # mark schemes are "Question number | Scheme | Marks" tables after pages of general guidance
SOURCES = [("pmtdir", f"a-level-maths-papers/{u.lower()}-edexcel", [(rf"/A-level/{u}/Papers-Edexcel/", u)])
           for u in ("C1", "C2", "C3", "C4", "S1", "S2", "M1", "M2")]
UNITS = {
    "C1": "Core Mathematics C1", "C2": "Core Mathematics C2", "C3": "Core Mathematics C3", "C4": "Core Mathematics C4",
    "S1": "Statistics S1", "S2": "Statistics S2", "M1": "Mechanics M1", "M2": "Mechanics M2",
}
OFFSPEC = [
    r"volume of (the )?solid|solid of revolution|rotated through (2|360)|revolution about",
    r"vector equation|\br\s*=.{0,80}?[λμ]|lines l ?1 and l ?2 are given|\bskew\b|position vector of the point of intersection",
    r"\bE\s*\(\s*[XY]\s*2?\s*\)|\bVar\s*\(|expected value|expectation|discrete random variable",
    r"\bS ?xy\b|\bS ?xx\b|\bS ?yy\b|regression line|least squares|coded|coding",
    r"poisson|\bPo\s*\(|continuous random variable|probability density|cumulative distribution function|\buniform distribution|rectangular distribution|sampling distribution|critical region for .* mean",
    r"momentum|impulse|collid|collision|coalesce|restitution",
    r"work done|kinetic energy|potential energy|rate of working|\bpower\b|\bwatts?\b|work-energy",
    r"centre of mass of (the |a )?(lamina|framework|composite|template|solid|letter|frustum|uniform)|\blamina\b|\bframework\b",
]
EXPECT_TOTAL = 75
