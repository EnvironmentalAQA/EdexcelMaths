"""More Statistics and Mechanics practice questions (added 2026-12-09), with the thinnest topics (sampling, correlation and
hypothesis tests) given the most. Every number was checked with scipy; g = 9.8 m s^-2 throughout."""
from gen.model import Q, P, T

QUESTIONS = [
    # ------------------------------------------------------------------ sampling
    Q("SAM-21", "sampling", title="Systematic sampling from the large data set", parts=[
        P(r"Fran uses the large data set to take a systematic sample of 23 days from the 184 days of daily mean temperature recorded at Heathrow between May and October 2015. Explain how she should take the sample.", 3,
          [r"M1: $184 \div 23=8$, so takes every 8th day", r"A1: Starting point chosen at random from the first 8 days", r"A1: Then every 8th day after that (e.g. day 3, 11, 19, …)"], d=2),
        P(r"Give one reason why Fran's sample may not be representative of the daily mean temperature in Heathrow over the whole of 2015.", 1, [r"B1: The data cover only May to October (summer months), so the colder months are missing"], d=2),
        P(r"State the sampling units in this situation.", 1, [r"B1: The individual days"], d=1),
    ]),
    Q("SAM-22", "sampling", title="Stratified and simple random samples", parts=[
        P(r"A gym has 420 members: 180 under 30, 150 aged 30–50 and 90 over 50. A stratified sample of 35 members is to be taken. Find how many members from each age group should be in the sample.", 2,
          [r"M1: Uses $\frac{35}{420}=\frac{1}{12}$ of each group", r"A1: 15, 12.5 and 7.5 rounded to 15, 13 and 7 (or 15, 12 and 8), totalling 35"], d=2),
        P(r"Describe how a simple random sample of 35 members could be taken, using a list of all the members.", 3,
          [r"B1: Number the members 1 to 420", r"M1: Use a random number generator (or table) to select numbers", r"A1: Choose 35 different numbers, ignoring repeats and numbers above 420"], d=1),
        P(r"Explain why a stratified sample might be better than a simple random sample here.", 1, [r"B1: Members' gym use may differ by age, and stratified sampling makes sure each age group is represented in proportion"], d=2),
    ]),
    Q("SAM-23", "sampling", title="Census or sample?", parts=[
        P(r"A council wants to know how many of the 12 000 households in a town recycle glass. Give one advantage and one disadvantage of carrying out a census.", 2,
          [r"B1: Advantage: completely accurate result / every household included", r"B1: Disadvantage: time-consuming / expensive / hard to process so much data"], d=1),
        P(r"The council decides to take a sample. Explain what is meant by a sampling frame and suggest a suitable one.", 2,
          [r"B1: A list of all the sampling units in the population", r"B1: e.g. the electoral register / list of council-tax addresses"], d=1),
        P(r"Explain why a sample of 500 households might give a more reliable estimate than a sample of 50.", 1, [r"B1: Larger samples give less variability in estimates / are more likely to be representative"], d=1),
    ]),
    Q("SAM-24", "sampling", title="Bias in sampling methods", parts=[
        P(r"A researcher asks the first 40 people leaving a train station at 8 am how they travel to work. Name this sampling method and explain why it is likely to be biased.", 2,
          [r"B1: Opportunity (convenience) sampling", r"B1: Everyone sampled is using the train at rush hour, so train users are over-represented"], d=1),
        P(r"Suggest one way the researcher could reduce the bias.", 1, [r"B1: e.g. sample at different places/times, or use a random sample from a list of workers"], d=2),
        P(r"Explain the difference between quota sampling and stratified sampling.", 2,
          [r"B1: Both divide the population into groups and sample a set number from each", r"B1: Stratified uses random selection within groups; quota does not (the interviewer chooses)"], d=2),
    ]),
    # ------------------------------------------------------------------ data presentation and interpretation
    Q("DAT-21", "data", title="Grouped data: mean, standard deviation and median", parts=[
        P(r"The table shows the times taken by 50 people to complete a puzzle. Estimate the mean and the standard deviation of the times.", 4,
          [r"M1: Uses midpoints 5, 15, 25, 35, 50", r"A1: Mean $=\frac{1255}{50}=25.1$ minutes", r"M1: $\sigma^2=\frac{38825}{50}-25.1^2$", r"A1: $\sigma=12.1$ minutes"], d=2,
          figs=[T(["Time, $t$ (min)", r"$0 \leq t<10$", r"$10 \leq t<20$", r"$20 \leq t<30$", r"$30 \leq t<40$", r"$40 \leq t<60$"], [["Frequency", "5", "12", "18", "10", "5"]])]),
        P(r"Use linear interpolation to estimate the median time.", 2, [r"M1: 25th value lies in $20 \leq t<30$: $20+\frac{25-17}{18} \times 10$", r"A1: $24.4$ minutes"], d=2),
        P(r"On a histogram of these data, the bar for $10 \leq t<20$ is 3 cm tall. Find the height of the bar for $40 \leq t<60$.", 2,
          [r"M1: Frequency densities 1.2 and 0.25", r"A1: $0.625$ cm"], d=3),
    ]),
    Q("DAT-22", "data", title="Coding and outliers", parts=[
        P(r"Values of $x$ are coded using $y=\dfrac{x-50}{10}$. For 20 values, $\sum y=12$ and $\sum y^2=58$. Find the mean and the standard deviation of $x$.", 4,
          [r"M1: $\bar{y}=0.6$", r"A1: $\bar{x}=56$", r"M1: $\sigma_y=\sqrt{\frac{58}{20}-0.6^2}=1.594$", r"A1: $\sigma_x=15.9$"], d=2),
        P(r"For another data set, $Q_1=32$ and $Q_3=48$. An outlier is a value more than $1.5 \times$ the interquartile range beyond a quartile. Show that 5 and 80 are both outliers.", 2,
          [r"M1: IQR $=16$; limits $32-24=8$ and $48+24=72$", r"A1: $5<8$ and $80>72$, so both are outliers"], d=2),
        P(r"Give one reason why an outlier should not always be removed from a data set.", 1, [r"B1: It may be a genuine value that is part of the data, not an error"], d=1),
    ]),
    Q("DAT-23", "data", title="Comparing distributions with box plots", parts=[
        P(r"The daily maximum temperatures (°C) at two weather stations in July were summarised as follows. Station A: minimum 14, $Q_1=18$, median 21, $Q_3=23$, maximum 28. Station B: minimum 12, $Q_1=16$, median 18, $Q_3=22$, maximum 25. Compare the two distributions.", 3,
          [r"B1: Station A has a higher median (21 vs 18), so temperatures were generally higher", r"B1: Station A has a smaller IQR (5 vs 6), so temperatures were less spread out", r"B1: Comments made in context"], d=2),
        P(r"Find the skewness of the distribution at Station B, giving a reason.", 1, [r"B1: Positive skew, as $Q_3-Q_2=4>Q_2-Q_1=2$"], d=2),
        P(r"State one advantage of using the median and interquartile range rather than the mean and standard deviation.", 1, [r"B1: They are not affected by extreme values"], d=1),
    ]),
    # ------------------------------------------------------------------ correlation and regression
    Q("COR-21", "correlation", title="Regression line in context", parts=[
        P(r"For 15 used cars of the same model, the regression line of price, £$p$, on age, $a$ years, is $p=14200-1150a$. The ages ranged from 1 to 8 years. Interpret the gradient of the line.", 1,
          [r"B1: The price falls by about £1150 for each extra year of age"], d=1),
        P(r"Estimate the price of a 5-year-old car.", 1, [r"B1: £8450"], d=1),
        P(r"Comment on the reliability of using the line to estimate the price of a 12-year-old car.", 2, [r"M1: 12 is outside the range of ages", r"A1: Extrapolation, so unreliable (the line would give £400)"], d=2),
        P(r"Explain why it would not be appropriate to use the line to estimate the age of a car costing £6000", 1, [r"B1: The line is of $p$ on $a$; it should only be used to predict $p$ from $a$"], d=3),
    ]),
    Q("COR-22", "correlation", title="Exponential models from log data", also=["exp-log"], parts=[
        P(r"A scientist believes that $y=kb^x$. The regression line of $\log_{10}y$ on $x$ is $\log_{10}y=0.3+0.12x$. Find $k$ and $b$, giving your answers to 3 significant figures.", 4,
          [r"M1: $\log_{10}y=\log_{10}k+x\log_{10}b$", r"M1: $k=10^{0.3}$ or $b=10^{0.12}$", r"A1: $k=2.00$", r"A1: $b=1.32$"], d=3),
        P(r"Interpret the value of $b$ in context, where $y$ is the number of plants and $x$ the number of weeks.", 1, [r"B1: The number of plants increases by about 32% each week"], d=2),
    ]),
    Q("COR-23", "correlation", title="Scatter diagrams and the large data set", parts=[
        P(r"Using data for Leuchars from the large data set, a student plots daily mean temperature against daily mean pressure. The points form two separate clusters. Suggest a reason for the clusters.", 1,
          [r"B1: The data come from two different groups, e.g. the 1987 and 2015 data, or different months"], d=3),
        P(r"The student finds the product moment correlation coefficient is $-0.08$. Describe the correlation and interpret it.", 2,
          [r"B1: Very weak negative (essentially no) correlation", r"B1: There is little linear relationship between pressure and temperature"], d=1),
        P(r"Explain why a strong correlation between two variables does not show that one causes the other.", 1, [r"B1: Both may depend on a third variable / the link may be coincidental"], d=1),
    ]),
    Q("COR-24", "correlation", title="Effect of an outlier on correlation", parts=[
        P(r"A data set of 10 points has PMCC 0.85. One point lies far from the others and below the trend. Explain the effect of removing this point on the PMCC.", 2,
          [r"M1: The remaining points fit the line more closely", r"A1: The PMCC would increase (closer to 1)"], d=2),
        P(r"State the range of possible values of the product moment correlation coefficient and what a value of $-1$ means.", 2,
          [r"B1: $-1 \leq r \leq 1$", r"B1: Perfect negative linear correlation: all points lie on a straight line with negative gradient"], d=1),
    ]),
    # ------------------------------------------------------------------ probability
    Q("PRB-21", "probability", title="Venn diagrams and independence", calc=False, parts=[
        P(r"For events $A$ and $B$, $P(A)=0.4$, $P(B)=0.35$ and $P(A \cap B)=0.1$. Draw a Venn diagram and find $P(A \cup B)$.", 3,
          [r"M1: Venn diagram with 0.1 in the intersection", r"A1: 0.3, 0.1, 0.25 and 0.35 outside", r"A1: $P(A \cup B)=0.65$"], d=1, draw=8),
        P(r"Find $P(A|B)$", 2, [r"M1: $\frac{0.1}{0.35}$", r"A1: $\frac{2}{7}$"], d=2),
        P(r"Determine whether $A$ and $B$ are independent.", 2, [r"M1: $P(A) \times P(B)=0.14$", r"A1: $0.14 \neq 0.1$, so not independent"], d=2),
    ]),
    Q("PRB-22", "probability", title="Tree diagrams and conditional probability", calc=False, parts=[
        P(r"The probability that it rains on a given day is 0.3. If it rains, the probability that Jo is late for work is 0.4; otherwise it is 0.1. Find the probability that Jo is late.", 3,
          [r"M1: Tree diagram or $0.3 \times 0.4+0.7 \times 0.1$", r"A1: Correct products 0.12 and 0.07", r"A1: $0.19$"], d=2),
        P(r"Given that Jo is late, find the probability that it rained.", 2, [r"M1: $\frac{0.12}{0.19}$", r"A1: $\frac{12}{19}$"], d=3),
    ]),
    Q("PRB-23", "probability", title="Independent events and unknown probabilities", calc=False, parts=[
        P(r"Events $A$ and $B$ are independent with $P(A)=0.3$ and $P(A \cup B)=0.58$. Find $P(B)$.", 3,
          [r"M1: $0.58=0.3+p-0.3p$", r"M1: $0.7p=0.28$", r"A1: $P(B)=0.4$"], d=3),
        P(r"Event $C$ is mutually exclusive with $A$ and $P(C)=0.25$. Find $P(A \cup C)$ and $P(A' \cap C')$.", 2,
          [r"B1: $P(A \cup C)=0.55$", r"B1: $P(A' \cap C')=0.45$"], d=2),
    ]),
    # ------------------------------------------------------------------ discrete and binomial distributions
    Q("BND-21", "binomial-dist", title="Binomial probabilities", parts=[
        P(r"$X \sim B(20, 0.3)$. Find $P(X=5)$", 2, [r"M1: $\binom{20}{5}(0.3)^5(0.7)^{15}$", r"A1: $0.179$"], d=1),
        P(r"Find $P(X \leq 4)$", 1, [r"B1: $0.2375$"], d=1),
        P(r"Find $P(X>8)$", 2, [r"M1: $1-P(X \leq 8)$", r"A1: $0.1133$"], d=2),
    ]),
    Q("BND-22", "binomial-dist", title="Discrete probability distributions", calc=False, parts=[
        P(r"The random variable $X$ has probability distribution $P(X=x)=kx$ for $x=1, 2, 3, 4$. Find the value of $k$.", 2, [r"M1: $k+2k+3k+4k=1$", r"A1: $k=\frac{1}{10}$"], d=1),
        P(r"Find $P(X \geq 3)$", 1, [r"B1: $\frac{7}{10}$"], d=1),
        P(r"Two independent observations of $X$ are taken. Find the probability that their sum is 5.", 3,
          [r"M1: Pairs (1, 4), (2, 3), (3, 2), (4, 1)", r"M1: $2(0.1 \times 0.4)+2(0.2 \times 0.3)$", r"A1: $0.2$"], d=3),
    ]),
    Q("BND-23", "binomial-dist", title="Modelling with the binomial distribution", parts=[
        P(r"10% of the seeds in a packet fail to germinate. State two assumptions needed to model the number of seeds that fail, in a sample of $n$, by a binomial distribution.", 2,
          [r"B1: Seeds fail independently of each other", r"B1: The probability of failure is the same (0.1) for each seed"], d=1),
        P(r"Find the smallest value of $n$ for which the probability that at least one seed fails is greater than 0.95", 3,
          [r"M1: $1-0.9^n>0.95$", r"M1: $0.9^n<0.05$; tries $n=28$ ($0.0523$) and $n=29$ ($0.0471$)", r"A1: $n=29$"], d=3),
    ]),
    # ------------------------------------------------------------------ normal distribution
    Q("NRM-21", "normal-dist", title="Normal probabilities and inverse normal", parts=[
        P(r"$X \sim N(50, 8^2)$. Find $P(X<60)$", 1, [r"B1: $0.8944$"], d=1),
        P(r"Find $P(40<X<55)$", 2, [r"M1: Standardises or uses calculator with correct limits", r"A1: $0.6284$"], d=1),
        P(r"Find the value of $a$ such that $P(X>a)=0.1$", 2, [r"M1: $\frac{a-50}{8}=1.2816$", r"A1: $a=60.25$"], d=2),
        P(r"Find $P(X>55 \mid X>50)$", 2, [r"M1: $\frac{P(X>55)}{P(X>50)}=\frac{0.2660}{0.5}$", r"A1: $0.532$"], d=3),
    ]),
    Q("NRM-22", "normal-dist", title="Finding the mean and standard deviation", parts=[
        P(r"The times taken to complete a task are normally distributed. 10% of people take less than 20 minutes and 20% take more than 35 minutes. Find the mean and standard deviation of the times.", 6,
          [r"M1: Uses $z$-values $-1.2816$ and $0.8416$", r"A1: $\frac{20-\mu}{\sigma}=-1.2816$", r"A1: $\frac{35-\mu}{\sigma}=0.8416$", r"M1: Solves simultaneously", r"A1: $\sigma=7.06$", r"A1: $\mu=29.1$"], d=4),
    ]),
    Q("NRM-23", "normal-dist", title="Normal approximation to the binomial", parts=[
        P(r"$X \sim B(100, 0.4)$. Explain why a normal distribution is a suitable approximation for $X$ and state its parameters.", 3,
          [r"B1: $n$ is large and $p$ is close to 0.5", r"B1: Mean $np=40$", r"B1: Variance $np(1-p)=24$"], d=2),
        P(r"Use the approximation to estimate $P(X \leq 35)$", 3, [r"M1: Continuity correction: $P(Y<35.5)$", r"M1: $z=\frac{35.5-40}{\sqrt{24}}=-0.9186$", r"A1: $0.179$"], d=3),
    ]),
    # ------------------------------------------------------------------ hypothesis testing (binomial)
    Q("HYB-21", "hyp-binomial", title="A one-tailed test", parts=[
        P(r"A spinner is claimed to land on red with probability 0.25. Sam thinks it lands on red more often. In 20 spins it lands on red 9 times. Test Sam's belief at the 5% level of significance.", 5,
          [r"B1: $H_0: p=0.25$, $H_1: p>0.25$", r"M1: $X \sim B(20, 0.25)$", r"A1: $P(X \geq 9)=0.0409$", r"M1: Compares with 0.05", r"A1: Reject $H_0$: evidence that the spinner lands on red more often than claimed"], d=2),
        P(r"State the probability of incorrectly rejecting $H_0$ if the critical region is $X \geq 9$.", 1, [r"B1: $0.0409$"], d=3),
    ]),
    Q("HYB-22", "hyp-binomial", title="A two-tailed critical region", parts=[
        P(r"$X \sim B(30, 0.4)$. Find the critical region for a two-tailed test of $H_0: p=0.4$ at the 5% level, with each tail as close as possible to 2.5%.", 4,
          [r"M1: Lower tail: $P(X \leq 6)=0.0172$, $P(X \leq 7)=0.0435$", r"A1: $X \leq 6$", r"M1: Upper tail: $P(X \geq 18)=0.0212$, $P(X \geq 17)=0.0481$", r"A1: $X \geq 18$"], d=3),
        P(r"State the actual significance level of the test.", 1, [r"B1: $0.0384$"], d=2),
        P(r"An observed value of 17 is obtained. State the conclusion of the test.", 1, [r"B1: 17 is not in the critical region, so there is insufficient evidence to reject $H_0$"], d=1),
    ]),
    Q("HYB-23", "hyp-binomial", title="A lower-tail test", parts=[
        P(r"30% of customers usually buy a dessert. After a menu change, 3 of 25 customers buy a dessert. Test, at the 5% level, whether the proportion has decreased.", 5,
          [r"B1: $H_0: p=0.3$, $H_1: p<0.3$", r"M1: $X \sim B(25, 0.3)$", r"A1: $P(X \leq 3)=0.0332$", r"M1: Compares with 0.05", r"A1: Reject $H_0$: evidence that the proportion buying a dessert has decreased"], d=2),
        P(r"Find the critical region for this test at the 1% level.", 2, [r"M1: $P(X \leq 2)=0.0090$ and $P(X \leq 3)=0.0332$", r"A1: $X \leq 2$"], d=3),
    ]),
    # ------------------------------------------------------------------ hypothesis testing (normal and correlation)
    Q("HYN-21", "hyp-normal-corr", title="A two-tailed correlation test", parts=[
        P(r"For a random sample of 20 students, the PMCC between hours of sleep and reaction time is $-0.45$. Test, at the 5% level, whether there is correlation between the two variables. The critical value for a two-tailed test is 0.4438", 4,
          [r"B1: $H_0: \rho=0$, $H_1: \rho \neq 0$", r"M1: Compares $|-0.45|$ with 0.4438", r"A1: Reject $H_0$", r"A1: There is evidence of correlation between hours of sleep and reaction time"], d=2),
        P(r"State an assumption needed for this test.", 1, [r"B1: The data come from a bivariate normal distribution / the sample is random"], d=3),
    ]),
    Q("HYN-22", "hyp-normal-corr", title="A lower-tail test for a mean", parts=[
        P(r"The scores on a test are normally distributed with mean 80 and standard deviation 5. After a new teaching method, a random sample of 25 students has mean 78.1. Test, at the 5% level, whether the mean score has decreased.", 5,
          [r"B1: $H_0: \mu=80$, $H_1: \mu<80$", r"M1: $\bar{X} \sim N\left(80, \frac{5^2}{25}\right)$", r"A1: $P(\bar{X} \leq 78.1)=0.0287$ (or $z=-1.9$)", r"M1: Compares with 0.05 (or $-1.6449$)", r"A1: Reject $H_0$: evidence that the mean score has decreased"], d=3),
        P(r"State, with a reason, whether the conclusion would be the same at the 1% level.", 1, [r"B1: No: $0.0287>0.01$, so $H_0$ would not be rejected"], d=2),
    ]),
    Q("HYN-23", "hyp-normal-corr", title="Critical region for a sample mean", parts=[
        P(r"The masses of packets are normally distributed with standard deviation 12 g. A test of $H_0: \mu=200$ against $H_1: \mu<200$ uses the mean of 36 packets at the 1% level. Find the critical region for $\bar{X}$.", 4,
          [r"M1: Standard error $\frac{12}{6}=2$", r"B1: $z=-2.3263$", r"M1: $200-2.3263 \times 2$", r"A1: $\bar{X}<195.35$"], d=3),
        P(r"The sample mean is 196.0 g. State the conclusion in context.", 1, [r"B1: Not in the critical region: insufficient evidence that the mean mass is below 200 g"], d=1),
    ]),
    Q("HYN-24", "hyp-normal-corr", title="Choosing the significance level", parts=[
        P(r"For 10 pairs of data, $r=0.58$. Test $H_0: \rho=0$ against $H_1: \rho>0$ at (i) the 5% level, where the critical value is 0.5494, and (ii) the 1% level, where the critical value is 0.7155", 4,
          [r"B1: Correct hypotheses in terms of $\rho$", r"M1: Compares 0.58 with both critical values", r"A1: (i) $0.58>0.5494$: reject $H_0$, evidence of positive correlation", r"A1: (ii) $0.58<0.7155$: do not reject $H_0$"], d=3),
        P(r"Explain what is meant by the significance level of a test.", 1, [r"B1: The probability of rejecting $H_0$ when it is in fact true"], d=2),
    ]),
    # ------------------------------------------------------------------ mechanics
    Q("SUV-21", "suvat", title="A car journey in two stages", parts=[
        P(r"A car accelerates uniformly from 5 m s$^{-1}$ to 25 m s$^{-1}$ in 8 s. Find its acceleration and the distance it travels.", 3, [r"B1: $a=2.5$ m s$^{-2}$", r"M1: $s=\frac{1}{2}(5+25)(8)$", r"A1: $120$ m"], d=1),
        P(r"It then decelerates uniformly at 2 m s$^{-2}$ until it stops. Find the time taken and the total distance travelled.", 4,
          [r"M1: $0=25-2t$", r"A1: $t=12.5$ s", r"M1: $s=\frac{25^2}{2 \times 2}=156.25$ m", r"A1: Total $276$ m"], d=2),
        P(r"Sketch a velocity–time graph for the motion.", 2, [r"B1: Straight line from (0, 5) to (8, 25)", r"B1: Straight line from (8, 25) to (20.5, 0)"], d=1, draw=8),
    ]),
    Q("SUV-22", "suvat", title="Vertical motion under gravity", parts=[
        P(r"A ball is thrown vertically upwards at 14.7 m s$^{-1}$ from a point 2 m above the ground. Find the greatest height of the ball above the ground.", 3, [r"M1: $0=14.7^2-2(9.8)s$", r"A1: $s=11.025$", r"A1: $13.0$ m"], d=2),
        P(r"Find the time taken for the ball to reach the ground.", 4, [r"M1: $-2=14.7t-4.9t^2$", r"M1: Solves $4.9t^2-14.7t-2=0$", r"A1: Correct method for the positive root", r"A1: $t=3.13$ s"], d=3),
        P(r"State one modelling assumption you have made.", 1, [r"B1: e.g. the ball is a particle / no air resistance"], d=1),
    ]),
    Q("VAR-21", "variable-acc", title="Velocity as a function of time", calc=False, parts=[
        P(r"A particle moves in a straight line with velocity $v=6t-t^2$ m s$^{-1}$ at time $t$ s. Find its maximum velocity.", 3, [r"M1: $\frac{dv}{dt}=6-2t=0$", r"A1: $t=3$", r"A1: $v=9$ m s$^{-1}$"], d=2),
        P(r"Find the acceleration when $t=1$", 1, [r"B1: $4$ m s$^{-2}$"], d=1),
        P(r"Find the distance travelled between $t=0$ and $t=6$", 3, [r"M1: $\int_0^6 (6t-t^2)\,dt$", r"A1: $\left[3t^2-\frac{1}{3}t^3\right]_0^6$", r"A1: $36$ m"], d=2),
    ]),
    Q("VAR-22", "variable-acc", title="Acceleration as a function of time", parts=[
        P(r"A particle has acceleration $a=4-2t$ m s$^{-2}$ and velocity 3 m s$^{-1}$ when $t=0$. Find an expression for its velocity.", 2, [r"M1: $v=4t-t^2+c$", r"A1: $v=3+4t-t^2$"], d=2),
        P(r"Find the time at which the particle comes to rest.", 3, [r"M1: $t^2-4t-3=0$", r"M1: $t=\frac{4+\sqrt{28}}{2}$", r"A1: $t=2+\sqrt{7}=4.65$ s"], d=3),
        P(r"Find the displacement from the start at this time, to 3 significant figures.", 2, [r"M1: $s=3t+2t^2-\frac{1}{3}t^3$", r"A1: $23.7$ m"], d=3),
    ]),
    Q("PRJ-21", "projectiles", title="A ball kicked from the ground", parts=[
        P(r"A ball is kicked from horizontal ground with speed 20 m s$^{-1}$ at $30°$ above the horizontal. Find the time of flight.", 3, [r"M1: Vertical: $0=20\sin 30° \, t-4.9t^2$", r"A1: Correct equation", r"A1: $t=2.04$ s"], d=2),
        P(r"Find the horizontal range and the greatest height.", 4, [r"M1: $20\cos 30° \times 2.041$", r"A1: $35.3$ m", r"M1: $0=10^2-2(9.8)h$", r"A1: $5.10$ m"], d=2),
    ]),
    Q("PRJ-22", "projectiles", title="Projected horizontally from a cliff", parts=[
        P(r"A stone is thrown horizontally at 12 m s$^{-1}$ from the top of a cliff 45 m above the sea. Find the time it takes to reach the sea and how far from the foot of the cliff it lands.", 4,
          [r"M1: $45=4.9t^2$", r"A1: $t=3.03$ s", r"M1: $12 \times 3.03$", r"A1: $36.4$ m"], d=2),
        P(r"Find the speed and direction of the stone as it hits the sea.", 4,
          [r"M1: Vertical velocity $9.8 \times 3.03=29.7$", r"M1: Speed $\sqrt{12^2+29.7^2}$", r"A1: $32.0$ m s$^{-1}$", r"A1: $68.0°$ below the horizontal"], d=3),
    ]),
    Q("FOR-21", "forces", title="Particles connected over a pulley", parts=[
        P(r"Particles of mass 5 kg and 3 kg are connected by a light inextensible string over a smooth fixed pulley and released from rest. Find the acceleration and the tension in the string.", 5,
          [r"M1: Equation of motion for one particle", r"A1: $5g-T=5a$", r"A1: $T-3g=3a$", r"A1: $a=2.45$ m s$^{-2}$", r"A1: $T=36.75$ N"], d=2),
        P(r"The 5 kg particle starts 1.5 m above the floor. Find the further distance the 3 kg particle rises after the 5 kg particle hits the floor (it does not reach the pulley).", 3,
          [r"M1: $v^2=2(2.45)(1.5)$", r"M1: $0=v^2-2gs$", r"A1: $0.375$ m"], d=3),
    ]),
    Q("FOR-22", "forces", title="A car towing a caravan", parts=[
        P(r"A car of mass 1200 kg tows a caravan of mass 800 kg along a straight horizontal road. The driving force is 3000 N and the resistances to motion are 400 N on the car and 300 N on the caravan. Find the acceleration.", 2,
          [r"M1: $3000-700=2000a$", r"A1: $a=1.15$ m s$^{-2}$"], d=1),
        P(r"Find the tension in the tow bar.", 2, [r"M1: Caravan: $T-300=800a$", r"A1: $T=1220$ N"], d=2),
        P(r"State how you have used the modelling assumption that the tow bar is light.", 1, [r"B1: The tension is the same at both ends of the tow bar"], d=2),
    ]),
    Q("FRI-21", "friction", title="Sliding down a rough slope", parts=[
        P(r"A box of mass 4 kg is released from rest on a rough plane inclined at $30°$ to the horizontal. The coefficient of friction is 0.2. Find the acceleration of the box.", 5,
          [r"M1: $R=4g\cos 30°$", r"M1: $F=0.2R$", r"M1: $4g\sin 30°-F=4a$", r"A1: Correct equation", r"A1: $a=3.20$ m s$^{-2}$"], d=3),
        P(r"Find the least value of the coefficient of friction for which the box would stay at rest.", 2, [r"M1: $\mu=\tan 30°$", r"A1: $0.577$"], d=3),
    ]),
    Q("FRI-22", "friction", title="Pulling at an angle", parts=[
        P(r"A sledge of mass 3 kg is pulled along rough horizontal ground by a rope inclined at $30°$ above the horizontal with tension 20 N. The coefficient of friction is 0.25. Find the normal reaction.", 2, [r"M1: $R+20\sin 30°=3g$", r"A1: $R=19.4$ N"], d=2),
        P(r"Find the acceleration of the sledge.", 3, [r"M1: $20\cos 30°-0.25R=3a$", r"A1: Correct equation", r"A1: $a=4.16$ m s$^{-2}$"], d=3),
    ]),
    Q("MOM-21", "moments", title="A rod about to tilt", parts=[
        P(r"A uniform rod $AB$ of length 4 m and mass 12 kg rests horizontally on supports at $A$ and $C$, where $AC=3$ m. A particle of mass 5 kg is placed at $B$. Find the reactions at $A$ and $C$.", 4,
          [r"M1: Moments about $A$: $3R_C=12g(2)+5g(4)$", r"A1: $R_C=144$ N", r"M1: Resolves vertically", r"A1: $R_A=22.9$ N"], d=2),
        P(r"Find the largest mass that can be placed at $B$ without the rod tilting.", 3, [r"M1: $R_A=0$", r"M1: Moments about $C$: $12g(1)=mg(1)$", r"A1: $12$ kg"], d=3),
    ]),
    Q("MOM-22", "moments", title="A ladder with a climber", also=["friction"], parts=[
        P(r"A uniform ladder of length 6 m and mass 15 kg rests against a smooth vertical wall with its foot on rough horizontal ground, making an angle of $60°$ with the ground. The coefficient of friction at the ground is 0.4. A man of mass 75 kg climbs the ladder. Find how far up the ladder he can climb before it slips.", 7,
          [r"M1: Resolves vertically: $R=90g$", r"M1: Limiting friction $F=0.4 \times 90g=36g$", r"B1: Horizontally: $S=F$", r"M1: Moments about the foot", r"A1: $S \times 6\sin 60°=15g \times 3\cos 60°+75g \, x\cos 60°$", r"M1: Solves for $x$", r"A1: $x=4.39$ m"], d=4),
        P(r"State how you have used the assumption that the man is a particle.", 1, [r"B1: His weight acts at a single point on the ladder"], d=2),
    ]),
]
