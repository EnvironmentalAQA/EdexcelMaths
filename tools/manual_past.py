"""Hand-entered question data for papers whose PDF has no text layer (scanned): June 2019 9MA0/31 and 9MA0/32.
Typed from the rendered pages.  regs = (page index, y top, y bottom) in PDF points: the question's own area,
stopping above the answer lines (the scan's lines cannot be blanked)."""


def Q(q, total, page, regs, stem, parts):
    return {"q": q, "sec": "A", "page": page, "y": regs[0][1], "total": total, "regs": regs, "stem": stem,
            "parts": [{"part": p, "marks": m, "text": t} for p, m, t in parts], "end": None}


S19 = [
    Q(1, 8, 1, [(1, 85, 340)], "Three bags, A, B and C, each contain 1 red marble and some green marbles. Bag A contains 1 red marble and 9 green marbles only. "
      "Bag B contains 1 red marble and 4 green marbles only. Bag C contains 1 red marble and 2 green marbles only. Sasha selects at random one marble from bag A. "
      "If he selects a red marble, he stops selecting. If the marble is green, he continues by selecting at random one marble from bag B, and so on to bag C.",
      [("a", 2, "Draw a tree diagram to represent this information."), ("b", 2, "Find the probability that Sasha selects 3 green marbles."),
       ("c", 2, "Find the probability that Sasha selects at least 1 marble of each colour."),
       ("d", 2, "Given that Sasha selects a red marble, find the probability that he selects it from bag B. conditional probability")]),
    Q(2, 11, 5, [(5, 45, 645)], "The partially completed box plot in Figure 1 shows the distribution of daily mean air temperatures using the data from the large data set for "
      "Beijing in 2015. An outlier is defined as a value more than 1.5 x IQR below Q1 or more than 1.5 x IQR above Q3. The three lowest air temperatures are 7.6, 8.1 and 9.1; "
      "the highest is 32.5.",
      [("a", 4, "Complete the box plot in Figure 1 showing clearly any outliers."),
       ("b", 1, "Using your knowledge of the large data set, suggest from which month the two outliers are likely to have come."),
       ("c", 1, "Simon produced summary statistics n = 184, sum x = 4153.6, Sxx = 4952.906. Show that, to 3 significant figures, the standard deviation is 5.19"),
       ("d", 3, "Simon models the air temperatures with T ~ N(22.6, 5.19^2). Using Simon's model, calculate the 10th to 90th interpercentile range. normal distribution"),
       ("e", 2, "State two variables from the large data set for Beijing that are not suitable to be modelled by a normal distribution. Give a reason for each answer.")]),
    Q(3, 9, 9, [(9, 45, 400)], "Barbara is investigating the relationship between average income (GDP per capita), x US dollars, and average annual carbon dioxide emissions, "
      "y tonnes, for different countries. She takes a random sample of 24 countries and finds the product moment correlation coefficient to be 0.446",
      [("a", 3, "Stating your hypotheses clearly, test, at the 5% level of significance, whether or not the product moment correlation coefficient for all countries is greater than zero."),
       ("b", 1, "She codes the data using m = log10 x and c = log10 y and obtains the model c = -1.82 + 0.89m. The product moment correlation coefficient between c and m is 0.882. "
                "Explain how this value supports Barbara's belief that a non-linear model would be a better fit."),
       ("c", 5, "Show that the relationship between y and x can be written in the form y = ax^n where a and n are constants to be found.")]),
    Q(4, 9, 13, [(13, 45, 648)], "Magali is studying the mean total cloud cover, in oktas, for Leuchars in 1987 using data from the large data set. The daily mean total cloud "
      "cover for all 184 days is summarised in a frequency table.",
      [("a", 1, "One of the 184 days is selected at random. Find the probability that it has a daily mean total cloud cover of 6 or greater."),
       ("b(i)", 2, "Magali believes X ~ B(8, 0.76). Using Magali's model, find P(X >= 6) binomial distribution"),
       ("b(ii)", 2, "find, to 1 decimal place, the expected number of days in a sample of 184 days with a daily mean total cloud cover of 7"),
       ("c", 1, "Explain whether or not your answers to part (b) support the use of Magali's model."),
       ("d", 1, "For the 28 days with cloud cover 8, the following day's cloud cover is tabulated. Find the proportion of these days when the daily mean total cloud cover was 6 or greater."),
       ("e", 2, "Comment on Magali's model in light of your answer to part (d). independence")]),
    Q(5, 13, 17, [(17, 45, 410)], "A machine puts liquid into bottles of perfume. The amount of liquid put into each bottle, D ml, follows a normal distribution with mean 25 ml. "
      "Given that 15% of bottles contain less than 24.63 ml",
      [("a", 5, "find, to 2 decimal places, the value of k such that P(24.63 < D < k) = 0.45 normal distribution standard deviation"),
       ("b", 3, "A random sample of 200 bottles is taken. Using a normal approximation, find the probability that fewer than half of these bottles contain between 24.63 ml and k ml binomial"),
       ("c", 5, "The standard deviation is now 0.16 ml. Hannah believes that the mean amount of liquid is less than 25 ml. A random sample of 20 bottles has mean 24.94 ml. "
                "Test Hannah's belief at the 5% level of significance. You should state your hypotheses clearly. hypothesis test for the mean of a normal distribution")]),
]

M19 = [
    Q(1, 6, 1, [(1, 85, 300)], "In this question position vectors are given relative to a fixed origin O. At time t seconds, where t >= 0, a particle P moves so that its "
      "velocity v m s^-1 is given by v = 6t i - 5t^(3/2) j. When t = 0, the position vector of P is (-20i + 20j) m.",
      [("a", 3, "Find the acceleration of P when t = 4 differentiate velocity"), ("b", 3, "Find the position vector of P when t = 4 integrate velocity")]),
    Q(2, 8, 3, [(3, 45, 265)], "A particle P moves with constant acceleration (2i - 3j) m s^-2. At time t = 0, the particle is at the point A and is moving with velocity "
      "(-i + 4j) m s^-1. At time t = T seconds, P is moving in the direction of vector (3i - 4j).",
      [("a", 4, "Find the value of T. constant acceleration vectors suvat"), ("b", 4, "At time t = 4 seconds, P is at the point B. Find the distance AB.")]),
    Q(3, 12, 5, [(5, 45, 620)], "Two blocks, A and B, of masses 2m and 3m respectively, are attached to the ends of a light string. Initially A is held at rest on a fixed rough "
      "plane inclined at angle alpha to the horizontal, where tan alpha = 5/12. The string passes over a small smooth pulley P fixed at the top of the plane; B hangs freely. "
      "The coefficient of friction between A and the plane is 2/3. The blocks are released from rest with the string taut and A moves up the plane.",
      [("a", 8, "Show that the tension T = 12mg/5 friction inclined plane pulley connected particles"),
       ("b", 2, "After B reaches the ground, A continues to move up the plane until it comes to rest before reaching P. Determine whether A will remain at rest, carefully justifying your answer. limiting friction"),
       ("c", 2, "Suggest two refinements to the model that would make it more realistic.")]),
    Q(4, 11, 9, [(9, 45, 585)], "A ramp AB, of length 8 m and mass 20 kg, rests in equilibrium with the end A on rough horizontal ground. The ramp rests on a smooth solid "
      "cylindrical drum which is partly under the ground, at C where AC = 5 m. The ramp is at an angle theta to the horizontal, where tan theta = 7/24. "
      "The ramp is modelled as a uniform rod.",
      [("a", 1, "Explain why the reaction from the drum on the ramp at point C acts in a direction which is perpendicular to the ramp."),
       ("b", 9, "Find the magnitude of the resultant force acting on the ramp at A. moments friction normal reaction"),
       ("c", 1, "The ramp is not now modelled as uniform; the centre of mass is closer to A than to B. State how this would affect the magnitude of the normal reaction "
                "between the ramp and the drum at C.")]),
    Q(5, 13, 13, [(13, 45, 470)], "The points A and B lie 50 m apart on horizontal ground. At time t = 0 two small balls, P and Q, are projected in the vertical plane containing AB. "
      "Ball P is projected from A with speed 20 m s^-1 at 30 degrees to AB. Ball Q is projected from B with speed u m s^-1 at angle theta to BA. At time t = 2 seconds, "
      "P and Q collide. Until they collide, the balls are modelled as particles moving freely under gravity. projectile",
      [("a", 6, "Find the velocity of P at the instant before it collides with Q."), ("b", 6, "Find (i) the size of angle theta, (ii) the value of u."),
       ("c", 1, "State one limitation of the model, other than air resistance, that could affect the accuracy of your answers.")]),
]

MANUAL = {("31", "JUN19"): {"questions": S19}, ("32", "JUN19"): {"questions": M19}}
