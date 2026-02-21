import scipy.stats  as stats

# calculator of probability
prob = 1 - stats.binom.cdf(6, 10, 0.5)

print("the probability of getting more than 6 heads in 10 coins flip is:", prob)