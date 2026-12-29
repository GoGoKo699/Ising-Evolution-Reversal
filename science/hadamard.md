# The equality case for at most n calls

For any common frequency c consider a realizing tuple x₀,…,x_q of q+1 sign strings and set b(x)=(1,x) as a column. The matrix

    M = Σ_{j=0}^q b(x_j)b(x_j)ᵀ

depends only on c. Each diagonal entry is q+1, and the leading row and other off-diagonal entries record the field and pair sums. This is where independent fields as well as pair couplings enter. Each x in S_c appears in some realizing tuple, so M dominates b(x)b(x)ᵀ in positive semidefinite order. All b(x) lie in its range of dimension at most q+1.

Intersect this range with first coordinate one. The remaining coordinates lie in an affine flat of dimension at most q. A flat of dimension r has a projection onto r coordinates injective on the flat, by choosing independent rows of a basis for its direction space. It has at most 2^r sign vertices. Thus K ≤ 2^q.

## Necessity

If 2^q labels occur, some q coordinates realize every sign pattern. Retain them and the leading coordinate in the principal submatrix G of M. For each v=(1,±1,…,±1), G dominates vvᵀ. These vectors span the full space, so G is invertible. Conjugating the inequality by its inverse square root gives vᵀG⁻¹v ≤ 1. Since the uniform average of vvᵀ is the identity, tr G⁻¹ ≤ 1.

The trace of G is (q+1)². Cauchy on its eigenvalues forces tr G⁻¹ ≥ 1 with equality only at G=(q+1)I. In any realizing tuple the q+1 restricted augmented sign vectors therefore form a square sign matrix with orthogonal columns, a real Hadamard matrix.

## Sufficiency

Start with such a matrix and normalize its first column to ones by row signs. Flip signs of its remaining q columns to realize any specified first-row pattern on those columns. Append n−q copies of the constant column. In every case the augmented Gram sum is identical. Taking the first row as the requested sign label and the remaining q as query witnesses yields 2^q compatible labels. The [channel construction](proof.md) then reaches the bound.

This includes q=0 via the order-one matrix. At q=n equality is exact inversion. No classification of which orders admit Hadamard matrices is assumed. For q below n the optimum can be nonzero even with a Hadamard matrix because dephasing unused labels is costly on superposed data.

---

[Optimality of the frequency count](proof.md) · [Learning route](../learning/README.md) · [References](../references/RELATED_WORK.md)
