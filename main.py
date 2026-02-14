import math

def poisson_probability(k, lam):
    return (math.exp(-lam) * lam**k) / math.factorial(k)

lam = 6

prob_12_or_more = 0
for k in range(12, 50):
    prob_12_or_more += poisson_probability(k, lam)

prob_1_to_6 = 0
for k in range(1, 6):
    prob_1_to_6 += poisson_probability(k, lam)

print(f"{prob_1_or_more:.3f}")
print(f"{prob_1_to_6:.3f}")