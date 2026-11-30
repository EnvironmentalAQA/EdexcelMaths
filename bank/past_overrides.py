"""Hand corrections to the automatic topic sorting of real Edexcel questions (gen/pastidx.py), checked against the papers.
Maths text extracted from PDFs loses symbols, so keyword scoring misses some questions.  The first topic is the main one;
parts whose automatic topic is not in the list are reassigned to it."""

OVERRIDES = {
    # Paper 1
    "1-JUN18-04": ["numerical", "exp-log"], "1-JUN18-07": ["int-basics"], "1-JUN18-08": ["trig-equations"],
    "1-JUN18-10": ["trig-identities", "trig-equations"], "1-JUN18-13": ["int-techniques"],
    "1-JUN19-03": ["diff-techniques"], "1-JUN19-05": ["quadratics", "graphs-transformations"], "1-JUN19-11": ["sequences-series"],
    "1-JUN19-12": ["diff-techniques"], "1-JUN19-13": ["partial-fractions", "int-techniques"], "1-JUN19-14": ["diff-techniques", "trig-identities"],
    "1-OCT20-10": ["int-techniques"], "1-OCT20-11": ["circles"], "1-OCT20-14": ["diff-applications", "diff-equations"], "1-OCT20-15": ["diff-techniques"],
    "1-OCT21-03": ["sequences-series"], "1-OCT21-07": ["circles", "equations-inequalities"], "1-OCT21-09": ["partial-fractions", "binomial"],
    "1-OCT21-12": ["quadratics"],
    "1-JUN22-04": ["int-basics"], "1-JUN22-05": ["exp-modelling"], "1-JUN22-08": ["int-basics"], "1-JUN22-10": ["exp-modelling"],
    "1-JUN22-15": ["diff-applications", "trig-basics"], "1-JUN22-16": ["parametric", "int-basics"],
    "1-JUN23-01": ["int-basics"], "1-JUN23-11": ["exp-modelling"], "1-JUN23-13": ["trig-identities"],
    "1-JUN24-03": ["numerical"], "1-JUN24-05": ["diff-techniques"], "1-JUN24-06": ["graphs-transformations", "functions"],
    "1-JUN25-01": ["graphs-transformations"], "1-JUN25-04": ["polynomials"], "1-JUN25-09": ["int-basics"],
    # Paper 2
    "2-JUN18-03": ["proof"], "2-JUN18-06": ["polynomials"], "2-JUN18-10": ["diff-equations"], "2-JUN18-11": ["partial-fractions"],
    "2-JUN19-01": ["indices-surds", "exp-log"], "2-JUN19-10": ["vectors"], "2-JUN19-11": ["diff-techniques", "numerical"], "2-JUN19-13": ["diff-applications"],
    "2-OCT20-06": ["partial-fractions"], "2-OCT20-07": ["diff-techniques"], "2-OCT20-08": ["int-basics", "polynomials"],
    "2-OCT20-11": ["graphs-transformations", "functions"], "2-OCT20-12": ["parametric", "int-basics"], "2-OCT20-14": ["circles"],
    "2-OCT21-06": ["trig-basics"], "2-OCT21-08": ["diff-techniques"], "2-OCT21-10": ["exp-modelling"], "2-OCT21-13": ["parametric", "diff-techniques"],
    "2-OCT21-14": ["diff-applications", "diff-equations"], "2-OCT21-15": ["trig-identities", "trig-equations"],
    "2-JUN22-05": ["numerical"], "2-JUN22-12": ["diff-techniques"],
    "2-JUN23-08": ["sequences-series", "trig-identities"], "2-JUN23-09": ["parametric"], "2-JUN23-12": ["exp-modelling"],
    "2-JUN24-03": ["graphs-transformations"], "2-JUN24-09": ["quadratics"], "2-JUN24-15": ["diff-techniques"],
    "2-JUN25-02": ["int-basics"], "2-JUN25-04": ["trig-basics"], "2-JUN25-07": ["partial-fractions"], "2-JUN25-11": ["quadratics", "functions"],
    # Paper 3 Statistics
    "S-JUN18-05": ["normal-dist", "hyp-normal-corr"], "S-JUN19-04": ["binomial-dist", "data"], "S-OCT21-01": ["binomial-dist", "hyp-binomial"],
    "S-JUN22-01": ["binomial-dist"], "S-JUN23-04": ["normal-dist"], "S-JUN24-01": ["binomial-dist", "normal-dist"],
    # Paper 3 Mechanics: rods, beams and ladders are moments questions first
    "M-OCT20-04": ["moments", "friction"], "M-OCT21-03": ["moments", "friction"], "M-JUN22-04": ["moments", "friction"],
    "M-JUN24-06": ["moments", "friction"], "M-JUN25-06": ["moments", "friction"], "M-JUN18-09": ["moments", "friction"],
}
