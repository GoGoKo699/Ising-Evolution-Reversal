# Learning route · Reversing an unknown Ising evolution with forward calls

## From the source to the problem

Michael A. Nielsen and Isaac L. Chuang, [*Quantum Computation and Quantum Information*](https://assets.cambridge.org/97811070/02173/toc/9781107002173_toc.pdf), 10th anniversary edition.

Sections 8.2.2–8.2.3 connect the channel to an isometry with an environment. Sections 9.2.1 and 9.3 motivate testing half of an entangled state. Use the overlap *probability* here, the square of a pure-state root fidelity. The new step is to integrate the test over independent phases. It bounds the number of input labels whose amplitudes can contribute to a single Fourier coefficient.

## Thirty milestones

The query interface and two-spin example give the frequency problem. The channel argument and rigidity of the Gram matrix do the remaining work. The first 9 build the background. The remaining 21 develop the argument. Read each step after the one above it. The links give the derivations and any additional dependencies.

### Background and preliminaries

**M01 · How is a spin labeled?** Adopt the two Z eigenvalue signs. [A channel problem with independent phase coordinates](../science/query.md)

**M02 · What is in a frequency vector?** Include fields and distinct pair products. [A channel problem with independent phase coordinates](../science/query.md)

**M03 · How do repeated calls add phases?** Sum labels along a computational path. [A channel problem with independent phase coordinates](../science/query.md)

**M04 · What can change between calls?** Allow ancillas and known adaptive control. [A channel problem with independent phase coordinates](../science/query.md)

**M05 · Which reversal is required?** Include unknown data entangled with a reference. [A channel problem with independent phase coordinates](../science/query.md)

**M06 · How is error charged?** Take half the diamond norm in the worst case. [A channel problem with independent phase coordinates](../science/query.md)

**M07 · When are labels compatible?** Add the data label to a witness tuple. [A channel problem with independent phase coordinates](../science/query.md)

**M08 · Why examine two spins?** Recover all four multiplicities by orthogonality. [A channel problem with independent phase coordinates](../science/query.md)

**M09 · Which count is decisive?** Compare the maximum support with the full data space. [A channel problem with independent phase coordinates](../science/query.md)

### Narrative and innovation

**M10 · How are branches combined?** Preserve all environment and measurement records. [Optimality of the frequency count](../science/proof.md)

**M11 · Why add a comparison gate?** Convert the target operation to identity. [Optimality of the frequency count](../science/proof.md)

**M12 · Which amplitudes contribute?** Isolate the diagonal vectors on Bell input. [Optimality of the frequency count](../science/proof.md)

**M13 · What does averaging remove?** Separate frequencies with the torus integral. [Optimality of the frequency count](../science/proof.md)

**M14 · Where is Cauchy tight?** Count contributing inputs within each frequency. [Optimality of the frequency count](../science/proof.md)

**M15 · How does overlap constrain distance?** Use projection onto the ideal output. [Optimality of the frequency count](../science/proof.md)

**M16 · Why translate the maximizing set?** Cover every label an equal number of times. [Optimality of the frequency count](../science/proof.md)

**M17 · How is the outcome obtained coherently?** Erase the uniform seed before the measurement. [Optimality of the frequency count](../science/proof.md)

**M18 · Which tuple serves a translated label?** Multiply all witness signs by the translate. [Optimality of the frequency count](../science/proof.md)

**M19 · What survives uncomputation?** Keep only the inverse and a branch phase. [Optimality of the frequency count](../science/proof.md)

**M20 · Why is residual noise classical?** Expand the translate overlap in sign characters. [Optimality of the frequency count](../science/proof.md)

**M21 · Which coefficient fixes the error?** Extract the identity weight of the phase-flip channel. [Optimality of the frequency count](../science/proof.md)

**M22 · Why augment each label?** Represent all frequency coordinates in one Gram matrix. [The equality case for at most n calls](../science/hadamard.md)

**M23 · Which range contains the compatible set?** Use positive semidefinite domination. [The equality case for at most n calls](../science/hadamard.md)

**M24 · How many sign vertices fit?** Project the affine flat onto independent coordinates. [The equality case for at most n calls](../science/hadamard.md)

**M25 · What does equality require?** Obtain every pattern in a q-coordinate projection. [The equality case for at most n calls](../science/hadamard.md)

**M26 · How are all tuples tested together?** Average the inverse quadratic forms. [The equality case for at most n calls](../science/hadamard.md)

**M27 · Why must the spectrum be flat?** Saturate the trace inequality on positive eigenvalues. [The equality case for at most n calls](../science/hadamard.md)

**M28 · Where does Hadamard structure enter?** Read a square orthogonal sign matrix from a tuple. [The equality case for at most n calls](../science/hadamard.md)

**M29 · How is saturation constructed?** Flip columns and append constant copies. [The equality case for at most n calls](../science/hadamard.md)

**M30 · What fixes the optimum?** Combine channel error with the equality criterion without assuming a Hadamard conjecture. [The equality case for at most n calls](../science/hadamard.md)

[Overview](../README.md) · [Research sources](../references/RELATED_WORK.md) · [Finite checks](../verification/check.py)
