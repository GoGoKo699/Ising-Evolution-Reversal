# A channel problem with independent phase coordinates

Label computational basis states by x in {−1,1}ⁿ and let λ(x) list x_i and x_i x_j for every i < j. The unknown forward gate has diagonal entry exp(i θ·λ(x)), with θ arbitrary on the full phase torus. All q calls have the same θ. A strategy is a deterministic quantum channel using q ordinary calls, interleaved with known operations. It may keep ancillas and adapt to recorded outcomes. If necessary pad with calls on a discarded basis state. The device must realize inverse evolution on the input spins, allowing arbitrary entanglement with a reference.

Let d=2ⁿ. Score a strategy by the supremum over θ of one half the diamond norm distance to the inverse channel. For an integer frequency c define

    S_c = {x : there exist y₁,…,y_q with λ(x) + Σ_j λ(y_j) = c},
    K = max_c |S_c|.

Repeated query labels are allowed, and for q=0 the sum is zero. Only sums of q+1 labels need be examined. The optimal error is **1 − K/d**. The [channel argument](proof.md) proves this for arbitrary q. The [geometry](hadamard.md) gives a tight criterion for K=2^q when q ≤ n.

## Two spins

The four augmented vectors (1,x₁,x₂,x₁x₂) are orthogonal, so the total frequency and the number of labels fix their multiplicities. With q=2 one can include at most three different labels, and every triple is feasible. Hence K=3 and the optimum error is 1/4. In particular the count q=n alone does not guarantee exact reversal. With q=1, K=2 and the error is 1/2.

---

[Overview](../README.md) · [Optimality of the frequency count](proof.md) · [References](../references/RELATED_WORK.md)
