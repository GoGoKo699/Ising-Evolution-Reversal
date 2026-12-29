# Reversing an unknown Ising evolution with forward calls

An n-spin device applies unknown independent phases to every single Z term and every pair ZZ term. Call this same device q times in the forward direction. How closely can the resulting channel reproduce its inverse on arbitrary data?

For 0 ≤ q ≤ n, the optimal worst-case half-diamond error is at least **1 − 2^(q−n)**. Equality holds exactly when a real Hadamard matrix of order q+1 exists. A finite counting formula determines the optimum even when that matrix does not exist.

| Spins n | Calls q | Optimal error |
|---|---|---|
| 2 | 1 | 1/2 |
| 2 | 2 | 1/4 |
| 3 | 3 | 0 |

A maximizing set of computational labels determines a diagonal measurement. For the outcome obtained, reversibly compute a list of q query strings, apply the forward device to those strings and uncompute them. A common phase cancels, leaving only a known dephasing penalty. This procedure always outputs a channel. It allows arbitrary known control, ancillas and measurements but no controlled bypass of an unknown call. Searching the finite set can take exponential time.

## Read the argument

1. [A channel problem with independent phase coordinates](science/query.md)
2. [Optimality of the frequency count](science/proof.md)
3. [The equality case for at most n calls](science/hadamard.md)

[Learning route and 30 milestones](learning/README.md) · [Sources and scope](references/RELATED_WORK.md) · [Reading guide](llms.txt)

## Reproduce the checks

Run [the test program](verification/check.py) from the repository root with Python 3.10 or later and the standard library.

~~~sh
python3 -B verification/check.py
~~~

The program enumerates common sums through four spins and checks the translated-set identity probability, the order-three obstruction and the order-four equality. It does not classify Hadamard orders.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
