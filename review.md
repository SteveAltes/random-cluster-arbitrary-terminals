# Skeptical self-review: arbitrary terminal pairs

16 December 2026 · Research direction: Steve Altes and Remy Altes. Mathematical development, exact computations, code, writing and this initial self-review: Perplexity Computer. **This is not an independent referee report.**

## Assessment

I found no remaining fatal gap in the stated restricted theorem after the checks below. This is not a verdict on the general [Çiçeksiz–Ravichandran conjecture](https://arxiv.org/html/2610.00549v1#S6). The step most in need of independent human inspection is the passage from a marked two-terminal law to the local transfer calculation, followed by the choice of a single common edge.

## Objections tested

### The old proof covers the new result by relabeling

No. In the [earlier note](https://github.com/SteveAltes/random-cluster-chains/blob/v1.0/paper.md) each tested pair is confined to one node pair. In the new proof tests may run along the entire chain, cross one another, overlap, or use the same vertex repeatedly. The new theorem does not claim nonnegativity of each activity coefficient jointly for arbitrary placements. It does not supersede the old theorem in that respect.

### A single effective edge cannot remember an interior mark

Correct. The scalar effective edge alone is insufficient. Formula (3) in the paper keeps three further quantities, with a separate correction for the two port components reaching the target in distinct clusters. For a direct check take the two-edge path $u$ to $m$ to $v$, both activities one and $q=1/2$. The four unnormalized weights are $1/8,1/4,1/4,1/2$. With port $uv$ and target consisting of both port vertices, we obtain

$$
a=b=2/5,\quad E=\rho=4/5,\quad t=2/35.
$$

The actual hit probability is $8/9$. Omitting the correction loses $t/(1+\rho)=2/63$, giving $6/7$. In a deliberate mutation of the calculation, omitting the two-hit correction still gave nonnegative coefficient tables for the altered inequalities. A successful sign test alone would therefore be misleading. The second implementation starts with the five actual boundary-state formulas rather than the replacement score. It matches the original unmutated calculation. See [audit.py](audit.py).

### The extreme rays need not correspond to physical probability distributions

True, and harmless here. At fixed effective edge weight the three output differences are a common linear function of the formal input triple, divided by a denominator independent of that triple. We establish a cone-preserving property on an enlarged domain. The determinant need not be linear: convexity is applied to the matrix before its determinant is tested, not to the determinant as a scalar function.

### Finite checks cannot prove the continuum of weights

Numerical sampling cannot. The integer checker instead exhausts the 32 free configurations and 32 wired configurations of the five local edges. It collects formal monomials, including the ray variable, and checks the transformed polynomials exactly. The substitution covers the entire open interval $0\lt q\lt1$. All eight coefficient fingerprints agreed with a separate SymPy construction. The two implementations share the problem specification, the algebraic test and the binomial transformation, so this is not an independent formal proof.

### Is arbitrary wiring on every edge really monotone?

The proof does not require or establish that assertion. Arbitrary output wiring is proved only at a legal port. The argument then chooses a common favorable edge in a leaf. When there is a private-private edge, it is selected before either private vertex is suppressed. Without it, a nonisolated private vertex has degree at most two in the simple graph. The test reaching that vertex and the test avoiding it are treated differently. Treating a second marked private vertex as an unmarked effective edge would be invalid, which is why the proof keeps it in a separate parallel branch.

### Do contractions preserve the graph family?

Yes under the stated tree-of-bags definition. Contracted vertices have intersecting occurrence subtrees. A separator cannot acquire a new member except as the image of a member it already has. If a bag still has four vertices after contraction, the map is injective on it. If it has three or fewer, the restriction on pairs at a four-vertex bag no longer applies. Describing the class solely as disjoint pairs without this repair would leave the induction unjustified.

### Do the examples check anything outside the local lemma?

[examples.py](examples.py) uses a separate component-label recursion to compute actual connectivity tables on a chain, a chain with a long shortcut, a fork and a mixed triangle/four-vertex tree. Three choices of $q$ with unequal activities yield 1,474,560 enumerated edge subsets, 6,048 two-test comparisons, 300 simultaneous leaf-edge comparisons and 90 shortcut quadratic checks. All pass. The comparisons include shared endpoints. They test implementation and interpretation and do not establish the induction, general theorem or its originality.

### Does the shortcut proof assume the conjecture on the contracted graph?

No. The contracted queries share a terminal. For any number of such queries, induction at the common terminal only needs the incident-edge monotonicity assertion of [Lemma 3.4 of the September 23 preprint on finite wiring comparisons](https://mathcommunity.github.io/oai-math-revised/papers/Self-dual-random-cluster-interfaces-below-one-September-23-2026/paper.pdf). That assertion also orders the marginal means when introducing the shortcut. The argument has not independently reproduced that external lemma. A shortcut must touch every tested pair of distinct vertices, not just some of them. Adding four cross edges in the two-test case does not establish joint coefficientwise positivity in four variables. The search reduction concerns a counterexample minimal in edge count, not the absence of counterexamples in larger graphs with shortcuts.

### What was already known?

The three-terminal invariant, parallel and series ideas, and supermodular induction have a direct precursor in [Magicalliuning's public K4-minor-free note](https://gist.github.com/Magicalliuning/2412fa142b27e27f355875c6e261ff3c/6a8fd53e4983d06d2f5e01a5768e553ed10a00b7). The original conjecture paper also studies chains of four-cliques in a different calculation. The claim to investigate is specifically the transport certificate across the two disjoint ports of a four-vertex bag together with the all-query leaf induction. The literature and public discussion search was not exhaustive.

## What the proof still does not cover

A four-vertex bag with attachment pairs $01$ and $02$ and a private vertex $3$ exposes the next difficulty. If a mark is buried in the $02$ branch and the second is $3$, wiring $01$ is not a query touching the root and does not keep both marks inside one child. The adjacent-port certificate concerns one moving mark and a root query, not that configuration. No conclusion about its sign follows from the present proof.

The most useful next independent review would try to break the replacement score, the incidence-tree argument, or the re-rooting of a leaf after removing its chosen edge. No claim of formal acceptance or priority is made.
