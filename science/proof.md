# Optimality of the frequency count

## A converse for arbitrary channels

Purify the controls and retain all classical records coherently. The circuit is an isometry from data to output and an environment. Each forward call introduces one factor exp(i θ·λ(y)) on a computational query path. Therefore every matrix element has Fourier support within sums of q labels. This remains true with coherent routing into the query register because the unknown gate always acts once per slot.

For comparison compose the output with one additional forward gate to undo the *target* inverse. This gate is a mathematical test only. Denote the resulting isometry by V(θ). The environment vector v_x(θ)=⟨x|V(θ)|x⟩ has frequency c only for x in S_c. Write its coefficients as v_{x,c}. Pointwise ‖v_x(θ)‖ ≤ 1.

On half of a normalized maximally entangled input the overlap probability with the ideal pure output is the squared norm of Σ_x v_x(θ)/d. Integrate over uniform θ. Parseval and Cauchy give

    average overlap = d^(−2) Σ_c ‖Σ_{x in S_c} v_{x,c}‖²
                    ≤ K d^(−2) Σ_{x,c} ‖v_{x,c}‖² ≤ K/d.

Projection onto the ideal output witnesses trace distance at least one minus overlap. Thus worst-case half-diamond error is at least 1−K/d. The same conclusion holds for mixed strategies by retaining a purification.

## An attaining measurement

Take S=S_c maximizing size. For every sign string a let aS be its coordinatewise product with S and Π_a the diagonal projector onto aS. Include repeated translates as separately labeled outcomes. Each x occurs exactly K times, so the operators Π_a/√K form a complete measurement. One implementation prepares a uniform superposition over s in S, computes a=x s coherently and erases s by the same relation before reading a. No information about x beyond a need leak.

Multiplying a sign string by a multiplies each coordinate of λ by the corresponding coordinate of λ(a). Thus the translated set has its own common frequency c_a. For each x in aS choose an ordered witness list of length q for c_a−λ(x). A reversible table lookup into q clean n-spin registers computes the list while preserving x. Apply q ordinary forward calls, one per register. Uncompute the classical list coherently. The phase gained is

    exp(i θ·c_a) exp(−i θ·λ(x)).

The first factor is a common phase for that measurement outcome. Thus the implemented channel is the inverse preceded by the residual measurement channel Σ_a Π_a (·) Π_a / K. The tables can be built by enumerating d^(q+1) tuples and retaining a witness per feasible initial label. Only the maximizing set and its witnesses need be used online. Known reversible gates and preparation of a uniform set state are unrestricted. There is no efficient lookup assumption in the query count.

## Diamond error of the residual channel

For matrix unit x,y the multiplier is the overlap of translates

    h(xy) = (1/K) Σ_z 1_S(z) 1_S(z xy).

For every sign-group character χ, the Fourier coefficient of h equals |Σ_{z in S} χ(z)|²/(dK). These coefficients are nonnegative and sum to h(1)=1. The corresponding diagonal character gates are products of Z operators. Thus the residual channel mixes phase flips with identity probability K/d. Its half-diamond distance to identity is at most 1−K/d by convexity. Orthogonality of the character states on a maximally entangled input gives equality. The result is independent of θ.

---

[A channel problem with independent phase coordinates](query.md) · [The equality case for at most n calls](hadamard.md) · [References](../references/RELATED_WORK.md)
