"""Statistics (Paper 3 Section A): sampling; data presentation; correlation and regression; probability; binomial and
normal distributions; hypothesis testing (spec S1-S5).  Probabilities checked with scipy."""
from gen.model import Q, P, T

QUESTIONS = [
    # ------------------------------------------------------------------ sampling
    Q("SAM-01", "sampling", title="A stratified sample", parts=[
        P(r"A school has 1200 students: 300 in Year 7, 280 in Year 8, 260 in Year 9, 200 in Year 10 and 160 in Year 11. A stratified sample of 60 students is taken by year group. Find the number of Year 9 students in the sample.", 2,
          [r"M1: $\frac{260}{1200} \times 60$", r"A1: 13"], d=1),
        P(r"Explain how the Year 9 students for the sample could be chosen.", 2,
          [r"M1: Number the Year 9 students 1–260 (a sampling frame)", r"A1: Use random numbers to select 13 different students, ignoring repeats"], d=2),
        P(r"Give one advantage of stratified sampling over simple random sampling in this situation.", 1, [r"B1: Each year group is represented in proportion to its size"], d=1),
    ]),
    Q("SAM-02", "sampling", title="Census, frames and systematic sampling", parts=[
        P(r"Explain what is meant by a sampling frame.", 1, [r"B1: A list of all the sampling units in the population (e.g. a list of names)"], d=1),
        P(r"A factory tests the lifetime of its light bulbs. Explain why a census is not appropriate.", 1, [r"B1: Testing destroys the bulbs, so none would be left to sell"], d=1),
        P(r"Describe how to take a systematic sample of 40 bulbs from a numbered list of 800", 2,
          [r"M1: Takes every 20th bulb", r"A1: Starting from a randomly chosen number between 1 and 20"], d=2),
        P(r"Give one disadvantage of opportunity sampling.", 1, [r"B1: e.g. unlikely to be representative / biased"], d=1),
    ]),
    Q("SAM-03", "sampling", title="Quota and cluster sampling", parts=[
        P(r"A market researcher stands in a shopping centre and interviews the first 30 men and the first 30 women aged over 18 who agree to answer. Name this method of sampling.", 1, [r"B1: Quota sampling"], d=1),
        P(r"Give one advantage and one disadvantage of this method.", 2, [r"B1: e.g. quick and cheap / no sampling frame needed / can be representative of chosen groups",
                                                                            r"B1: e.g. not random, so possible bias / non-response not recorded"], d=1),
        P(r"Explain how cluster sampling could be used to survey households in a large city.", 2,
          [r"M1: Divide the city into clusters, e.g. postcode areas, and choose some clusters at random", r"A1: Survey (a random sample of) households within the chosen clusters"], d=2),
    ]),
    Q("SAM-04", "sampling", title="Sampling from the large data set", parts=[
        P(r"Ciaran uses the large data set to study the daily maximum gust at Leuchars in 2015. He uses the data for the first 10 days in May. State the sampling method he has used.", 1, [r"B1: Opportunity (convenience) sampling"], d=1),
        P(r"Explain why his sample may not be representative of the whole period May to October.", 1, [r"B1: Weather in early May may differ from later months (only one part of the season)"], d=1),
        P(r"Describe how he could take a systematic sample of 23 days from the 184 days in the data set.", 2,
          [r"M1: Every 8th day", r"A1: Starting from a randomly chosen day among the first 8"], d=2),
        P(r"Some daily rainfall values are recorded as ‘tr’. State what this means.", 1, [r"B1: Trace – less than 0.05 mm of rain"], d=1),
    ]),
    # ------------------------------------------------------------------ data presentation
    Q("DAT-01", "data", title="Outliers and box plots", parts=[
        P(r"The times, in minutes, taken by a group of students to complete a puzzle have lower quartile 12, median 18 and upper quartile 25. The fastest time is 5 minutes and the two slowest are 41 and 52 minutes. An outlier is a value greater than $Q_3+1.5 \times$ IQR or less than $Q_1-1.5 \times$ IQR. Show that 52 is an outlier and 41 is not.", 3,
          [r"B1: IQR $=13$", r"M1: Upper limit $25+1.5 \times 13=44.5$", r"A1: $52>44.5$ so outlier; $41<44.5$ so not"], d=2),
        P(r"Draw a box plot for these data.", 3,
          [r"B1: Box from 12 to 25 with median at 18", r"B1: Lower whisker to 5, upper whisker to 41", r"B1: 52 marked as an outlier (cross)"], d=2, draw=6),
        P(r"A second group has median 21 minutes and interquartile range 8 minutes. Compare the times of the two groups.", 2,
          [r"B1: The second group has a higher median, so on average they were slower", r"B1: The second group has a smaller IQR, so their times were more consistent"], d=2),
    ]),
    Q("DAT-02", "data", title="Mean and standard deviation with coding", parts=[
        P(r"For 20 values of $x$, $\sum x=364$ and $\sum x^2=7024$. Find the mean and the standard deviation of $x$.", 4,
          [r"B1: Mean $18.2$", r"M1: $\frac{7024}{20}-18.2^2$", r"A1: Variance $19.96$", r"A1: Standard deviation $4.47$"], d=2),
        P(r"The data are coded using $y=\dfrac{x-10}{2}$. Find the mean and standard deviation of $y$.", 2, [r"B1ft: Mean $4.1$", r"B1ft: Standard deviation $2.23$"], d=2),
        P(r"A 21st value of $x=18.2$ is added. State, with a reason, the effect on the mean and on the standard deviation.", 2,
          [r"B1: Mean unchanged since the new value equals the mean", r"B1: Standard deviation decreases since $\sum(x-\bar{x})^2$ is unchanged but $n$ increases"], d=3),
    ]),
    Q("DAT-03", "data", title="Histograms and interpolation", parts=[
        P(r"The table shows the times, $t$ minutes, that 100 customers waited. In a histogram, the bar for $15 \leq t<20$ is 2 cm wide and 10 cm tall. Find the width and height of the bar for $20 \leq t<30$", 3,
          [r"M1: Frequency densities $5$ and $3$ (or scale: 1 cm$^2$ represents 1.25 customers)", r"A1: Width 4 cm", r"A1: Height 6 cm"], d=3,
          figs=[T(["Time, $t$ (min)", r"$0 \leq t<10$", r"$10 \leq t<15$", r"$15 \leq t<20$", r"$20 \leq t<30$", r"$30 \leq t<50$"], [["Frequency", "12", "18", "25", "30", "15"]])]),
        P(r"Estimate the number of customers who waited between 12 and 25 minutes.", 3,
          [r"M1: $\frac{3}{5} \times 18$ or $\frac{5}{10} \times 30$", r"M1: $10.8+25+15$", r"A1: $50.8$, i.e. about 51"], d=3),
        P(r"Use linear interpolation to estimate the median waiting time.", 2, [r"M1: $15+\frac{50-30}{25} \times 5$", r"A1: $19$ minutes"], d=2),
    ]),
    Q("DAT-04", "data", title="Grouped data: estimates and skew", parts=[
        P(r"The table summarises the journey times of 60 commuters. Use the midpoints to estimate the mean and the standard deviation.", 4,
          [r"M1: $\sum fx=1415$ using midpoints", r"A1: Mean $23.6$ minutes", r"M1: $\sqrt{\frac{42075}{60}-23.58^2}$", r"A1: Standard deviation $12.0$"], d=2,
          figs=[T(["Time, $t$ (min)", r"$0 \leq t<10$", r"$10 \leq t<20$", r"$20 \leq t<30$", r"$30 \leq t<40$", r"$40 \leq t<60$"], [["Frequency", "8", "15", "22", "10", "5"]])]),
        P(r"Use linear interpolation to estimate the median journey time.", 2, [r"M1: $20+\frac{30-23}{22} \times 10$", r"A1: $23.2$ minutes"], d=2),
        P(r"Describe the skewness of the distribution, giving a reason.", 1, [r"B1ft: Mean > median so positive skew"], d=2),
    ]),
    Q("DAT-05", "data", title="Cleaning data from the large data set", parts=[
        P(r"Some entries in the large data set are ‘n/a’. Explain how these entries should be treated when calculating the mean daily mean temperature.", 1, [r"B1: Remove them (do not count them as zero); reduce $n$ accordingly"], d=1),
        P(r"A student records the daily maximum temperature at Hurn on a day in October 1987 as 45 °C. Comment on this value.", 1, [r"B1: Unrealistic for the UK in October – likely a recording or input error, so it should be checked or removed"], d=1),
        P(r"State the units in which daily total rainfall is recorded in the large data set.", 1, [r"B1: Millimetres (mm)"], d=1),
        P(r"Name the location in the large data set that is in the Southern Hemisphere, and explain how this affects comparisons of its May–October data with UK stations.", 2,
          [r"B1: Perth", r"B1: May–October is autumn and winter there, so temperatures are not comparable season-for-season with the UK"], d=2),
    ]),
    # ------------------------------------------------------------------ correlation and regression
    Q("COR-01", "correlation", title="Interpreting a regression line", parts=[
        P(r"For 12 students, the number of hours spent revising, $x$, and the test score, $y$, gave the regression line $y=2.5+0.8x$. The values of $x$ ranged from 2 to 15. Interpret the value 0.8 in context.", 1, [r"B1: Each extra hour of revision is associated with about 0.8 more marks"], d=1),
        P(r"Estimate the score of a student who revised for 10 hours.", 1, [r"B1: $10.5$"], d=1),
        P(r"Explain why it would be unwise to use the line to estimate the score of a student who revised for 40 hours.", 1, [r"B1: 40 is outside the range of the data (extrapolation)"], d=1),
        P(r"State which is the explanatory variable.", 1, [r"B1: Hours spent revising, $x$"], d=1),
        P(r"The product moment correlation coefficient is 0.91. Describe the correlation and comment on whether more revision causes higher scores.", 1, [r"B1: Strong positive correlation, but correlation does not imply causation"], d=2),
    ]),
    Q("COR-02", "correlation", title="Log coding to a power law", also=["exp-modelling"], parts=[
        P(r"For a set of data, the regression line of $\log_{10}y$ on $\log_{10}x$ is $\log_{10}y=0.2+0.5\log_{10}x$. Show that the relationship can be written in the form $y=ax^n$, giving the values of $a$ and $n$ to 3 significant figures.", 4,
          [r"M1: Takes 10 to the power of both sides", r"M1: Uses log laws: $y=10^{0.2} \times x^{0.5}$", r"A1: $a=1.58$", r"A1: $n=0.5$"], d=3),
        P(r"Describe how $y$ changes as $x$ increases.", 1, [r"B1: $y$ increases, at a decreasing rate ($y \propto \sqrt{x}$)"], d=2),
    ]),
    Q("COR-03", "correlation", title="Scatter diagrams and causation", parts=[
        P(r"Over 15 days the PMCC between daily mean temperature, $t$ °C, and the number of hot drinks sold, $h$, at a café was $-0.85$. Interpret this value in context.", 1,
          [r"B1: Strong negative correlation: on warmer days fewer hot drinks are sold"], d=1),
        P(r"The café owner says that cold weather causes people to buy hot drinks. Comment on this statement.", 1, [r"B1: Correlation alone does not show causation (although a causal link is plausible here)"], d=1),
        P(r"A scatter diagram shows the points lying on a clear curve. Explain why the PMCC may not be a suitable measure of the relationship.", 1, [r"B1: The PMCC measures linear correlation only"], d=2),
        P(r"Explain why the regression line of $h$ on $t$ should not be used to estimate the temperature on a day when 80 hot drinks are sold.", 1, [r"B1: It is designed to predict $h$ from $t$, not $t$ from $h$"], d=3),
    ]),
    Q("COR-04", "correlation", title="Exponential coding", also=["exp-modelling"], parts=[
        P(r"The number of bacteria, $y$, $x$ hours after a treatment is applied, is modelled by $y=kb^x$. The regression line of $\log_{10}y$ on $x$ is $\log_{10}y=1.2-0.05x$. Find $k$ and $b$, giving your answers to 3 significant figures.", 4,
          [r"M1: $\log_{10}y=\log_{10}k+x\log_{10}b$", r"M1: $k=10^{1.2}$ or $b=10^{-0.05}$", r"A1: $k=15.8$", r"A1: $b=0.891$"], d=3),
        P(r"Interpret the value of $b$ in context.", 1, [r"B1: The number of bacteria falls by about 11% each hour"], d=2),
    ]),
    # ------------------------------------------------------------------ probability
    Q("PRB-01", "probability", title="Venn diagrams and independence", calc=False, parts=[
        P(r"For events $A$ and $B$, $P(A)=0.4$, $P(B)=0.5$ and $P(A \cap B)=0.15$. Find $P(A \cup B)$", 1, [r"B1: $0.75$"], d=1),
        P(r"Find $P(A' \cap B)$", 1, [r"B1: $0.35$"], d=1),
        P(r"Find $P(A \mid B)$", 2, [r"M1: $\frac{P(A \cap B)}{P(B)}$", r"A1: $0.3$"], d=2),
        P(r"Determine whether $A$ and $B$ are independent, giving a reason.", 2, [r"M1: Compares $P(A)P(B)=0.2$ with $P(A \cap B)=0.15$ (or $P(A \mid B)$ with $P(A)$)", r"A1: Not independent"], d=2),
    ]),
    Q("PRB-02", "probability", title="Without replacement", calc=False, parts=[
        P(r"A bag contains 5 red and 3 blue counters. Two counters are taken at random without replacement. Find the probability that both are red.", 2, [r"M1: $\frac{5}{8} \times \frac{4}{7}$", r"A1: $\frac{5}{14}$"], d=1),
        P(r"Find the probability that the counters are different colours.", 2, [r"M1: $\frac{5}{8} \times \frac{3}{7}+\frac{3}{8} \times \frac{5}{7}$", r"A1: $\frac{15}{28}$"], d=2),
        P(r"Given that the second counter is red, find the probability that the first counter was red.", 3,
          [r"M1: $P(\text{2nd red})=\frac{5}{8} \times \frac{4}{7}+\frac{3}{8} \times \frac{5}{7}=\frac{5}{8}$", r"M1: $\frac{5/14}{5/8}$", r"A1: $\frac{4}{7}$"], d=3),
    ]),
    Q("PRB-03", "probability", title="Using independence to find a probability", calc=False, parts=[
        P(r"Events $A$ and $B$ are independent with $P(A)=0.3$ and $P(A \cup B)=0.65$. Find $P(B)$.", 4,
          [r"M1: $P(A \cup B)=P(A)+P(B)-P(A)P(B)$", r"A1: $0.65=0.3+p-0.3p$", r"M1: Solves for $p$", r"A1: $P(B)=0.5$"], d=3),
        P(r"Find $P(A' \cap B')$", 1, [r"B1: $0.35$"], d=2),
        P(r"Write down $P(B \mid A')$", 1, [r"B1: $0.5$ (independence)"], d=2),
    ]),
    Q("PRB-04", "probability", title="A two-way problem", calc=False, parts=[
        P(r"In a sixth form of 120 students, 50 study French, 40 study Spanish and 15 study both. A student is chosen at random. Find the probability that the student studies neither language.", 2,
          [r"M1: $120-(50+40-15)=45$", r"A1: $\frac{3}{8}$"], d=1),
        P(r"Given that the student studies Spanish, find the probability that they also study French.", 2, [r"M1: $\frac{15}{40}$", r"A1: $\frac{3}{8}$"], d=1),
        P(r"Determine whether studying French and studying Spanish are independent.", 2, [r"M1: Compares $P(F)=\frac{5}{12}$ with $P(F \mid S)=\frac{3}{8}$", r"A1: Not equal, so not independent"], d=2),
    ]),
    Q("PRB-05", "probability", title="A screening test", parts=[
        P(r"2% of a population have a disease. A test gives a positive result for 95% of people with the disease and for 4% of people without it. Find the probability that a randomly chosen person tests positive.", 3,
          [r"M1: Tree diagram or $0.02 \times 0.95$", r"M1: $+0.98 \times 0.04$", r"A1: $0.0582$"], d=2),
        P(r"Given that a person tests positive, find the probability that they have the disease.", 2, [r"M1: $\frac{0.019}{0.0582}$", r"A1: $0.326$"], d=3),
        P(r"Comment on the usefulness of the test.", 1, [r"B1: Most people who test positive do not have the disease, so a positive result needs a follow-up test"], d=3),
    ]),
    # ------------------------------------------------------------------ binomial and discrete distributions
    Q("BND-01", "binomial-dist", title="Binomial probabilities", parts=[
        P(r"The random variable $X \sim B(20, 0.3)$. Find $P(X=5)$", 1, [r"B1: $0.1789$"], d=1),
        P(r"Find $P(X \leq 4)$", 1, [r"B1: $0.2375$"], d=1),
        P(r"Find $P(3<X \leq 8)$", 2, [r"M1: $P(X \leq 8)-P(X \leq 3)$", r"A1: $0.7796$"], d=2),
        P(r"$X$ is the number of the 20 seeds in a tray that produce flowers. State two assumptions needed for the binomial model.", 2,
          [r"B1: Each seed flowers independently of the others", r"B1: The probability of flowering is the same (0.3) for every seed"], d=1),
    ]),
    Q("BND-02", "binomial-dist", title="A discrete distribution with an unknown constant", calc=False, parts=[
        P(r"The random variable $X$ has probability function $P(X=x)=kx$ for $x=1, 2, 3, 4$. Find the value of $k$.", 2, [r"M1: $k(1+2+3+4)=1$", r"A1: $k=\frac{1}{10}$"], d=1),
        P(r"Find $P(X \geq 3)$", 1, [r"B1: $0.7$"], d=1),
        P(r"Two independent observations of $X$ are taken. Find the probability that their sum is 5", 3,
          [r"M1: Identifies the pairs $(1,4)$, $(2,3)$, $(3,2)$, $(4,1)$", r"M1: $2(0.1 \times 0.4)+2(0.2 \times 0.3)$", r"A1: $0.2$"], d=3),
    ]),
    Q("BND-03", "binomial-dist", title="A fair eight-sided die", parts=[
        P(r"A fair eight-sided die has faces numbered 1 to 8. Write down the probability that a single roll gives a score of 6 or more.", 1, [r"B1: $\frac{3}{8}$"], d=1),
        P(r"The die is rolled 10 times. Find the probability that a score of 6 or more is obtained exactly 4 times.", 2, [r"M1: $B(10, 0.375)$ used", r"A1: $0.2475$"], d=2),
        P(r"Find the probability that a score of 6 or more is obtained at least 5 times.", 2, [r"M1: $1-P(Y \leq 4)$", r"A1: $0.3057$"], d=2),
    ]),
    Q("BND-04", "binomial-dist", title="Seeds in packets", parts=[
        P(r"The probability that a seed germinates is 0.85, independently of other seeds. Seeds are sold in packets of 12. Find the probability that all 12 seeds in a packet germinate.", 1, [r"B1: $0.1422$"], d=1),
        P(r"Find the probability that at least 10 seeds in a packet germinate.", 2, [r"M1: $1-P(X \leq 9)$ with $X \sim B(12, 0.85)$", r"A1: $0.7358$"], d=2),
        P(r"Five packets are chosen at random. Find the probability that exactly 2 of them have all 12 seeds germinating.", 3,
          [r"M1: Uses $B(5, p)$ with their $p$ from part (a)", r"M1: $\binom{5}{2}p^2(1-p)^3$", r"A1: $0.128$"], d=3),
    ]),
    Q("BND-05", "binomial-dist", title="How many rolls?", parts=[
        P(r"A fair six-sided die is rolled $n$ times. Find the least value of $n$ for which the probability of obtaining at least one six is greater than 0.9", 4,
          [r"M1: $1-\left(\frac{5}{6}\right)^n>0.9$", r"M1: $\left(\frac{5}{6}\right)^n<0.1$", r"M1: $n>\frac{\ln 0.1}{\ln(5/6)}=12.6\ldots$", r"A1: $n=13$"], d=3),
    ]),
    # ------------------------------------------------------------------ normal distribution
    Q("NRM-01", "normal-dist", title="Normal probabilities and an inverse", parts=[
        P(r"The random variable $X \sim N(50, 4^2)$. Find $P(X<56)$", 1, [r"B1: $0.9332$"], d=1),
        P(r"Find $P(46<X<55)$", 2, [r"M1: Standardises at least one value or uses a calculator distribution function", r"A1: $0.7357$"], d=1),
        P(r"Find the value of $a$ such that $P(X>a)=0.1$", 2, [r"M1: $\frac{a-50}{4}=1.2816$", r"A1: $a=55.1$"], d=2),
    ]),
    Q("NRM-02", "normal-dist", title="Finding the mean and standard deviation", parts=[
        P(r"The random variable $Y$ is normally distributed with $P(Y<20)=0.2$ and $P(Y>35)=0.1$. Find the mean and standard deviation of $Y$.", 6,
          [r"M1: Standardises one value: $\frac{20-\mu}{\sigma}$", r"B1: $-0.8416$", r"B1: $1.2816$", r"M1: Forms two equations and solves simultaneously",
           r"A1: $\sigma=7.06$", r"A1: $\mu=25.9$"], d=4),
    ]),
    Q("NRM-03", "normal-dist", title="Normal approximation to a binomial", also=["binomial-dist"], parts=[
        P(r"The random variable $X \sim B(200, 0.4)$. Give two reasons why a normal distribution can be used to approximate $X$.", 1, [r"B1: $n$ is large and $p$ is close to 0.5"], d=1),
        P(r"Use a normal approximation to find $P(X \geq 90)$", 4,
          [r"B1: $N(80, 48)$", r"M1: Continuity correction: $P(Y>89.5)$", r"M1: Standardises: $\frac{89.5-80}{\sqrt{48}}=1.371$", r"A1: $0.0852$"], d=3),
    ]),
    Q("NRM-04", "normal-dist", title="Points of inflection", parts=[
        P(r"The heights of adult men in a town are normally distributed. The probability density curve has points of inflection at 162 cm and 178 cm. Write down the mean and standard deviation of the heights.", 2,
          [r"B1: $\mu=170$", r"B1: $\sigma=8$"], d=2),
        P(r"Find the probability that a man chosen at random is taller than 180 cm.", 1, [r"B1ft: $0.1056$"], d=1),
        P(r"Three men are chosen at random. Find the probability that exactly one of them is taller than 180 cm.", 3,
          [r"M1: Uses $B(3, p)$ with their $p$", r"M1: $3p(1-p)^2$", r"A1: $0.254$"], d=3),
    ]),
    Q("NRM-05", "normal-dist", title="Grading apples", parts=[
        P(r"The masses of apples are normally distributed with mean 150 g and standard deviation 12 g. Find the probability that an apple has a mass less than 130 g.", 1, [r"B1: $0.0478$"], d=1),
        P(r"Find the mass exceeded by 95% of apples.", 2, [r"M1: $150-1.6449 \times 12$", r"A1: $130.3$ g"], d=2),
        P(r"An apple is chosen at random and found to have a mass greater than 150 g. Find the probability that its mass is greater than 160 g.", 3,
          [r"M1: $\frac{P(X>160)}{P(X>150)}$", r"A1: $\frac{0.2023}{0.5}$", r"A1: $0.405$"], d=3),
        P(r"The lightest apple in a large batch has a mass of 95 g. Comment on the suitability of the model.", 1, [r"B1: $95$ g is over 4.5 standard deviations below the mean, very unlikely under the model, so the model may not be suitable"], d=3),
    ]),
    # ------------------------------------------------------------------ hypothesis testing: binomial
    Q("HYB-01", "hyp-binomial", title="Is the coin biased?", parts=[
        P(r"Jo suspects a coin is biased towards heads. She flips it 20 times and obtains 15 heads. Test, at the 5% level of significance, whether there is evidence to support Jo's suspicion. State your hypotheses clearly.", 5,
          [r"B1: $H_0: p=0.5$, $H_1: p>0.5$", r"M1: Uses $X \sim B(20, 0.5)$", r"A1: $P(X \geq 15)=0.0207$", r"M1: Compares with 0.05 (or finds the critical region $X \geq 15$)",
           r"A1: Reject $H_0$: there is evidence that the coin is biased towards heads"], d=2),
    ]),
    Q("HYB-02", "hyp-binomial", title="A two-tailed critical region", parts=[
        P(r"$X \sim B(25, 0.2)$. A two-tailed test of $H_0: p=0.2$ is carried out at the 5% level, with the probability in each tail as close as possible to, but not exceeding, 2.5%. Find the critical region.", 4,
          [r"M1: Uses $P(X \leq c)$ or $P(X \geq d)$ for $B(25, 0.2)$", r"A1: Lower tail $X=0$ ($P=0.0038$)", r"M1: Upper tail: $P(X \geq 10)=0.0173$, $P(X \geq 9)=0.0468$",
           r"A1: $X=0$ or $X \geq 10$"], d=3),
        P(r"Find the actual significance level of the test.", 2, [r"M1: $0.0038+0.0173$", r"A1: $0.0211$"], d=2),
    ]),
    Q("HYB-03", "hyp-binomial", title="A one-tailed test after a change", parts=[
        P(r"In the past, 30% of customers returned goods. After a change of policy, a sample of 30 customers is taken to test whether the proportion has decreased. Find the critical region at the 5% level of significance.", 3,
          [r"B1: $H_0: p=0.3$, $H_1: p<0.3$", r"M1: $P(X \leq 4)=0.0302$ and $P(X \leq 5)=0.0766$", r"A1: $X \leq 4$"], d=3),
        P(r"In the sample, 5 customers returned goods. State, with a reason, the conclusion of the test.", 2,
          [r"M1: 5 is not in the critical region", r"A1: Do not reject $H_0$: insufficient evidence that the proportion of returns has decreased"], d=2),
    ]),
    Q("HYB-04", "hyp-binomial", title="A p-value test", parts=[
        P(r"A website claims that 15% of visitors buy something. A sample of 40 visitors after a redesign includes 11 who buy something. Test, at the 5% level of significance, whether the proportion has increased.", 5,
          [r"B1: $H_0: p=0.15$, $H_1: p>0.15$", r"M1: $X \sim B(40, 0.15)$", r"A1: $P(X \geq 11)=0.0299$", r"M1: Compares with 0.05",
           r"A1: Reject $H_0$: evidence that the proportion of visitors who buy has increased"], d=3),
    ]),
    Q("HYB-05", "hyp-binomial", title="The language of hypothesis testing", parts=[
        P(r"Explain what is meant by the critical region of a hypothesis test.", 1, [r"B1: The set of values of the test statistic for which the null hypothesis is rejected"], d=1),
        P(r"Explain what is meant by the actual significance level of a test.", 1, [r"B1: The probability of rejecting $H_0$ when it is true (the probability of the test statistic falling in the critical region)"], d=2),
        P(r"A dice manufacturer wants to test whether a die shows a six more often than it should. Write down suitable hypotheses.", 2, [r"B1: $H_0: p=\frac{1}{6}$", r"B1: $H_1: p>\frac{1}{6}$"], d=1),
    ]),
    # ------------------------------------------------------------------ hypothesis testing: correlation and normal mean
    Q("HYN-01", "hyp-normal-corr", title="Testing for positive correlation", parts=[
        P(r"For a random sample of 12 days, the PMCC between daily hours of sunshine and daily maximum temperature is $r=0.62$. Test, at the 5% level of significance, whether there is evidence of positive correlation in the population. The critical value is 0.4973", 4,
          [r"B1: $H_0: \rho=0$, $H_1: \rho>0$", r"M1: Compares 0.62 with 0.4973", r"A1: Reject $H_0$", r"A1: There is evidence of positive correlation between hours of sunshine and maximum temperature"], d=2),
        P(r"Explain why the test refers to $\rho$ rather than $r$.", 1, [r"B1: $\rho$ is the population correlation coefficient; $r$ is from the sample"], d=2),
    ]),
    Q("HYN-02", "hyp-normal-corr", title="Testing a normal mean (one-tailed)", parts=[
        P(r"The lengths of bolts are normally distributed with standard deviation 3 mm. The mean length is claimed to be 25 mm. A random sample of 16 bolts has mean 26.4 mm. Test, at the 5% level of significance, whether the mean length is greater than 25 mm.", 5,
          [r"B1: $H_0: \mu=25$, $H_1: \mu>25$", r"M1: $\bar{X} \sim N\left(25, \frac{3^2}{16}\right)$", r"A1: $z=1.87$ or $P(\bar{X} \geq 26.4)=0.0310$",
           r"M1: Compares with 1.6449 or 0.05", r"A1: Reject $H_0$: evidence that the mean length is greater than 25 mm"], d=3),
    ]),
    Q("HYN-03", "hyp-normal-corr", title="A two-tailed test for a mean", parts=[
        P(r"The masses of bags of sugar are normally distributed with standard deviation 0.4 kg. A sample of 25 bags has mean mass 9.82 kg. Test, at the 5% level of significance, whether the mean mass differs from 10 kg.", 5,
          [r"B1: $H_0: \mu=10$, $H_1: \mu \neq 10$", r"M1: Standard error $\frac{0.4}{5}=0.08$", r"A1: $z=-2.25$", r"M1: Compares with $-1.96$ (or $p=0.0122<0.025$)",
           r"A1: Reject $H_0$: evidence that the mean mass is not 10 kg"], d=3),
        P(r"Find the critical region for $\bar{X}$ for this test.", 3, [r"M1: $10 \pm 1.96 \times 0.08$", r"A1: $\bar{X}<9.84$", r"A1: $\bar{X}>10.16$"], d=3),
    ]),
    Q("HYN-04", "hyp-normal-corr", title="A two-tailed correlation test", parts=[
        P(r"Using the large data set, a student finds that the PMCC between daily mean windspeed and daily mean temperature for 30 days at Camborne is $r=-0.38$. Test, at the 5% level of significance, whether there is evidence of correlation. The critical value for a two-tailed test is 0.3610", 4,
          [r"B1: $H_0: \rho=0$, $H_1: \rho \neq 0$", r"M1: Compares $|r|=0.38$ with 0.3610", r"A1: Reject $H_0$", r"A1: Evidence of (negative) correlation between windspeed and temperature"], d=3),
        P(r"State one reason why the conclusion might not apply to Perth.", 1, [r"B1: Perth has a different climate (Southern Hemisphere, different seasons)"], d=2),
    ]),
]
