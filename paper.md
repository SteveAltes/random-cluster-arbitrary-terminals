# Arbitrary terminal pairs in random-cluster trees of four-vertex blocks

Working paper · v1.0 · 16 December 2026 · Research draft for independent review

**Research direction:** Steve Altes and Remy Altes. **Mathematical development, computation, code, manuscript and initial self-review:** Perplexity Computer.

## Abstract

For $0\lt q\lt 1$ we give a computer-assisted proof of positive correlation for arbitrary pair-connectivity tests on a class of graphs built from triangles and four-vertex blocks. In particular, on every tree of disjoint vertex pairs in our earlier note, the four terminals may now be placed anywhere. We prove the stronger comparison with independent Bernoulli variables for every supermodular function of any finite list of connectivity tests. The key is not monotonicity in every edge. We find **one edge that works for all tests at once**, and can do so again after either deletion or contraction. A three-terminal matrix inequality passes through a four-vertex block by an exact polynomial certificate. Separately, an external incident-edge monotonicity lemma allows us to add any collection of edges each of which touches every test.

This does not resolve [Çiçeksiz and Ravichandran, Conjecture 6.3](https://arxiv.org/html/2610.00549v1#S6) on general graphs. This is not a Lean proof, independent peer review, or a claim of priority.

## Statement

For a finite graph with edge activities $z_e>0$ put

$$
w(A)=q^{k(A)}\prod_{e\in A}z_e,\qquad Z=\sum_{A\subseteq E} w(A).
$$

The count $k$ includes isolated vertices. Write $I_{ab}$ for the indicator that $a,b$ belong to one open component. Tests may coincide, share vertices or be constant. Edges may be omitted, equivalently assigned weight zero. Loops can be ignored and parallel edges combined by replacing their weights by $\prod_e(1+z_e)-1$.

Call a graph **admissible** if it has a finite tree of vertex bags with the following properties.

1. Every vertex occurs, each graph edge is covered by a bag, and the bags containing any fixed vertex form a connected subtree.
2. Each bag has at most four vertices. Neighboring bags intersect in at most two vertices.
3. At a four-vertex bag, the distinct two-vertex intersections with neighbors are pairwise disjoint. Repetitions of the same pair are allowed. At a triangle there is no such restriction.

No requirement is made that any particular edge in a bag be present. For example, if each node of a tree is replaced by two vertices, use a bag for each node pair and a bag on the four vertices of each tree edge, subdividing the original tree. All edges inside a pair and between adjacent pairs are permitted. Such graphs can contain arbitrarily many copies of the complete graph on four vertices.

**Theorem 1.** On every admissible graph, for all positive edge activities and $0\lt q\lt 1$, let $X_i=I_{a_i b_i}$ be any finite list of tests. Let $B_i$ be independent Bernoulli variables with the same individual means as $X_i$. Then

$$
\mathbb E f(X_1,\ldots,X_s)\ \ge\ \mathbb E f(B_1,\ldots,B_s)
$$

for every supermodular function on the Boolean cube, meaning every mixed second difference in distinct coordinates is nonnegative. In particular,

$$
Z Z_{FH}-Z_F Z_H\ge 0
$$

for **any** tests $F,H$, where $Z_F=\sum_A w(A)F(A)$. The probability of simultaneous success of all tests is at least the product of their probabilities, and similarly for simultaneous failure.

**Theorem 2 (terminal shortcuts, conditional on the cited incident-edge lemma).** Fix a list of tests on any graph for which the supermodular comparison in Theorem 1 holds for that list at the given weights. Add any number of edges with arbitrary positive activities, provided that each new edge has at least one endpoint in common with each tested pair of distinct vertices, even if initially disconnected. The comparison still holds for the original list.

In particular, fix distinct terminals $a,b,c,d$ on an admissible graph, with tests $ab$ and $cd$. Add any subset of $ac,ad,bc,bd$ with arbitrary positive activities. For any one of those added edges, the three coefficients of the covariance numerator as a quadratic in its activity are nonnegative when all other activities are fixed. This is not a joint coefficientwise assertion in all activities.

Theorem 1 also passes to the weighted forest model by taking $z_e=q w_e$ and letting $q$ decrease to zero. Indeed $k(A)+|A|-|V|$ is the number of independent cycles of $A$, so precisely forests survive after division by $q^{|V|}$. The same limit applies to Theorem 2 given its hypotheses.

### Relation to earlier results

Our [pair-chain v1.0 paper](https://github.com/SteveAltes/random-cluster-chains/blob/v1.0/paper.md) requires the two tests to be designated pairs. It gives a stronger coefficientwise conclusion in that setting. The present result trades that coefficientwise conclusion for arbitrary terminals and more than two queries. The earlier allowance for unrestricted two-terminal attachments is not an allowance to put arbitrary new marks inside arbitrary attachments here.

The three-terminal inequality, the parallel and series comparisons, and the supermodular induction below build directly on [Magicalliuning's 12 December note, especially Sections 2–5 of 01-k4-free.md](https://gist.github.com/Magicalliuning/2412fa142b27e27f355875c6e261ff3c/6a8fd53e4983d06d2f5e01a5768e553ed10a00b7). That work treats graphs without a four-clique minor. We reproduce the needed arguments. The proposed extension here is an exact transport calculation across a four-vertex block, combined with a leaf-edge choice that avoids requiring a monotonicity theorem for arbitrary internal edges. We have not established novelty.

## A marked two-terminal network

A **port** is a pair of distinct vertices $u,v$. Wiring it means identifying the two vertices, keeping every edge, including any loops. A network attached to the rest only at this port is equivalent for exterior events to one edge. To see this, divide its free weights by the weight of the configurations with $u,v$ separate. Denote the resulting mass of the linked states by $\rho$. Gluing two networks at two vertices reduces the component count by two unless both sides link the port, in which case it reduces it by one. Thus, apart from a common factor, the product of the two free laws is tilted by a factor $q$ if both link the port and by one otherwise. This proves the replacement rule with activity $q\rho$.

Fix a marked vertex $m$ in this network, possibly $u$ or $v$. In the same normalization write $a,b$ for the masses where the port is separate and $m$ reaches just $u$, just $v$, respectively. Write $E$ for the mass where all three are connected. Put

$$
\kappa=1-q,\quad H=a+b,\quad
t=\frac{\kappa(E-\rho H)}{1+q\rho},\quad A=a-t,\quad B=b-t.
$$

Our invariant is

$$
A,B,t\ge0,\qquad \kappa AB\ge t^2. \qquad (1)
$$


Let $\Delta$ denote wired probability minus free probability and let $U$ be the event that $m$ reaches at least one port vertex. The free probabilities of $I_{mu},I_{mv},U$ are $(a+E)/(1+\rho),(b+E)/(1+\rho),(H+E)/(1+\rho)$ respectively. After wiring all three become $(H+qE)/(1+q\rho)$. Subtraction gives

$$
(1+\rho)\big(\Delta I_{mu},\Delta I_{mv},-\Delta U\big)=(B,A,t). \qquad (2)
$$

For a port vertex as mark the triple $(A,B,t)$ is $(1,0,0)$ or $(0,1,0)$. Attaching an unmarked parallel network at the port does not change the triple: if its relative linked mass is $r$, then $a,b$ are unchanged, $\rho'=\rho+r+q\rho r$ and $E'=(1+qr)E+rH$. Substitution proves the assertion.

### A replacement rule that remembers the mark

In the graph with the network replaced by its effective edge, fix an exterior target set $T$, possibly containing port vertices. Let $L,R$ mean that $u,v$, respectively, reach $T$. Write $J$ for both hitting $T$ in **distinct** components. Then the probability of the original mark hitting $T$ equals the expectation in the replacement graph of the score

$$
A\thinspace 1_L+B\thinspace 1_R+\frac{1+\kappa}{\kappa}t\thinspace 1_{L\cup R}+t\thinspace 1_J. \qquad (3)
$$

For a singleton target $J$ is impossible. The last term is essential for two targets.

For verification, condition on the exterior edges before adding the replacement edge. If the port is already linked, the total normalized weight is $1+q\rho$ and the favorable weight on a hit is $H+qE$. If separate, the total is $1+\rho$ and the favorable weights for neither, left only, right only, both hitting are $0,a+E,b+E,H+E$. For example, for both hitting the score sum is

$$
(1+\rho)(H+qt/\kappa)+t=H+E.
$$

For left only it is $(1+\rho)a+\rho b+(1+q\rho)t/\kappa=a+E$, and the other side is symmetric. This proves (3) including under any prior exterior identifications.

The cone (1) is convex: it means the symmetric matrix with diagonal $A,B$ and off-diagonal $t/\sqrt{\kappa}$ is positive semidefinite and $t\ge0$. It is generated by the rays

$$
(A,B,t)=(x^2,\kappa,\kappa x),\qquad x\ge0,
$$

and $(1,0,0)$. In fact if $B>0$, use $B/\kappa$ times the ray with $x=t/B$, and put the remainder on the first axis. That axis is also obtained by dividing by $x^2$ and taking a limit.

## Finite transport certificate

Take a core with vertices $0,1,2,3$, output port $01$, and five possible edges

$$
02,\ 03,\ 12,\ 13,\ 23 \quad\text{of weights}\quad a,b,c,d,e.
$$

These letters now denote local activity variables. A direct output edge is unnecessary by parallel invariance. Let $S=(i,j)$ be an input port, either $(2,3)$ or $(0,2)$ up to relabeling. Its effective edge is included among the five edges. Other parallel edges may be combined first. The mark comes from the input, whose triple satisfies (1). A bare core mark can be placed on a dummy input as a port endpoint.

**Lemma 1.** The output triple satisfies (1). Also, wiring $01$ cannot lower the connection probability of the opposite pair $23$ in the bare core.

**Proof.** For an input ray and target $T$ the score in (3) is

$$
s_T=x^2\thinspace 1_L+(1-q)\thinspace 1_R+(2-q)x\thinspace 1_{L\cup R}+(1-q)x\thinspace 1_J.
$$

For each subset of the five edges form its free and wired partitions. In each partition use weight $q^{k-1}$ times the selected activities, removing a common $q$ separately from each partition sum. Write $Z_f,Z_w$ for these sums and $N_f(T),N_w(T)$ for the sums with the score inserted. Define

$$
D_T=Z_f N_w(T)-Z_w N_f(T),\quad
F=D_{\lbrace 0\rbrace},\quad G=D_{\lbrace 1\rbrace},\quad U=D_{\lbrace 0,1\rbrace}.
$$

Here $U$ denotes a signed polynomial, not an event. All three differences have the same positive denominator $Z_fZ_w$. By (2) the required tests are precisely

$$
F\ge0,\qquad G\ge0,\qquad -U\ge0,\qquad (1-q)FG-U^2\ge0. \qquad (4)
$$

For fixed effective weights the three differences are linear in the input triple. Thus convexity and the ray limit suffice even if a formal ray is not itself the law of a network at those weights.

Here is the finite part of the proof. For each polynomial $P$ in (4), substitute $q=r/(1+r)$ and multiply by $(1+r)^{14}$. This is a polynomial: a free state has $k-1\le3$, a wired state $k-1\le2$, and each score has degree at most one in $q$. Thus each difference has degree at most six and the determinant degree at most thirteen. The following are counts of nonzero monomials in $a,b,c,d,e,x,r$ after collecting identical terms. **Every nonzero coefficient is positive.**

| Input | First | Second | Negative union difference | Determinant |
|---|---:|---:|---:|---:|
| 23 | 3,955 | 3,955 | 1,785 | 74,032 |
| 02 | 1,286 | 5,527 | 1,713 | 41,174 |

The table is obtained by [verify.py](verify.py), with no libraries beyond Python's standard library. For reproducibility the entire arithmetic prescription is:

1. Loop over each free subset and each wired subset, 32 by 32. Add their edge exponent vectors and their two values of $k-1$. Accumulate the wired score minus the free score times this monomial.
2. Use ordinary signed integer convolution to form $(1-q)FG-U^2$.
3. Replace each power $q^h$ by $r^h(1+r)^{14-h}$, expanding by binomial coefficients. Reject a negative total in any exponent slot.

The logged arrays are fingerprinted in [verify.log](verify.log). A separate [SymPy audit](audit.py) derives the same eight coefficient tables directly from the five marked boundary masses, without using the score (3). The coefficient test is over a continuum of parameters, not a grid.

Finally replace the score by $I_{23}$. Subtracting $q(1+e)(ad-bc)^2$ from the corresponding cross difference leaves 60 positive monomials and no negative ones in the original variables including $q$, also checked by the script. This proves the second assertion. An adjacent pair instead follows from the first assertion with a bare mark, using (2). Smaller cores can be padded with isolated vertices, whose factors cancel. This concludes the computer-assisted lemma.

## Wiring at a port

We will prove two statements for a rooted network: (i) each mark gives (1) at the root, and (ii) wiring the root never decreases the probability of **any single pair connection**, including pairs wholly in the interior.

### Parallel branches

For networks in parallel at a port, (i) follows by retaining only the marked branch and using parallel invariance. If both marks are in one branch, the others are effective edges. An effective edge makes the exterior law a mixture of free and wired laws, so (ii) for that branch still applies when wiring the port. A query touching the port is covered by (2).

For interior marks in different branches, combine all unmarked branches into the first branch. Replace the second marked branch by its effective edge and apply (3) with the first mark as singleton target. The first mark retains its triple after this edge addition. By (2) the wired minus free difference for the two-mark query, times the positive $1+\rho$ of the augmented first branch, is

$$
A_2 B_1+B_2 A_1-\frac{1+\kappa}{\kappa}t_1t_2.
$$

The first two terms sum to at least $2t_1t_2/\kappa$ by (1) and the arithmetic-geometric mean inequality. Hence the difference is nonnegative.

### A four-vertex bag

At an output pair $01$ the only possible other two-vertex interface of a four-vertex bag is $23$. Gather its branches in parallel, or use the two bare vertices if none are present. The core connects the ports by any subset of the four cross edges. Put each within-port edge on its own port. Statement (i) is Lemma 1 for any mark on the far side, and immediate for a root mark.

For (ii) a query touching the root follows from (2). Otherwise both endpoints of this single query are on the far side, possibly at its port. Replace the core as seen from that side by an effective edge on $23$. Wiring $01$ cannot lower this edge's activity: the free connection probability of $23$ in the core cannot fall by Lemma 1, and its corresponding activity is $q p/(1-p)$ for connection probability $p$. An edge of increasing activity puts increasing mixture weight on the wired law of the far side. Thus its statement (ii) implies the claim. A forced identification can also be read as the infinite-activity limit.

### A triangular bag

At root $01$ with third vertex $2$, gather branches and edges separately at $02$ and $12$, leaving their union in series through $2$. For (i) use Lemma 1 with adjacent input for the branch holding the mark, replacing the other by an effective edge. A mark at $2$ can be treated as an input endpoint. For (ii) a query touching the root follows from (2). A query contained in one branch sees only a one-vertex attachment before wiring and an extra effective edge across its port after wiring. Hence (ii) for that branch suffices.

For clarity, take the remaining case of a mark strictly inside each branch. Before wiring, the two branch laws are independent because gluing at one vertex removes exactly one component. In branch $i$ let $W_i$ denote that its two poles link, $Y_i$ that its mark reaches $2$, and write

$$
p_i=\Pr(W_i),\quad h_i=\Pr(Y_i),\quad l_i=\Pr(W_iY_i),\quad
b_i=\Pr(\text{mark reaches the outer pole but not }2).
$$

Then $0\le\kappa(l_i-p_ih_i)\le b_i$. For the lower bound, in the earlier normalization $E-\rho a\ge E-\rho H\ge0$ where $a$ is the separated mass reaching $2$. For the upper bound, wiring tilts the free weights by $1-\kappa W_i$ up to normalization and adds precisely the event of probability $b_i$ to $Y_i$. Thus (2) gives the stated upper bound.

Now $W=W_1W_2$ is the outer link and $Y=Y_1Y_2$ the mutual connection before wiring. Consequently

$$
\kappa\thinspace \mathrm{Cov}(W,Y)
=\kappa(l_1-p_1h_1)l_2+\kappa p_1h_1(l_2-p_2h_2)
\le b_1l_2+l_1 b_2.
$$

The two terms on the right count disjoint events in which wiring makes a new connection. Since the wired law tilts by $1-\kappa W$ and a new connection requires $W=0$, the gain offsets the covariance term. This proves (ii).

### Why these pieces suffice

First set aside any cut of the bag tree with intersection of size zero or one. The two edge systems across such a cut are independent. We address them in the leaf argument below. In the remaining case, all intersections are pairs. Consecutive equal pair interfaces form one connected group for each particular pair, by the connected-subtree property. Insert a port node for each group, joining it to all incident bags in place of the corresponding tree edges. This is still a tree: each group of $j$ edges on $j+1$ bags is replaced by a star. Put edges supported on an interface at the corresponding port and all other edges in their unique bag. A bag of size two at a port can be dropped after moving its edges.

Root this incidence tree at any port. Each port sees parallel branches. Each child bag is one of the two types just proved, with empty incoming networks permitted. For a port having no incoming branches, only its own edge or two isolated poles remain, for which (i) and (ii) are immediate. Branch interiors do not intersect except at the stated interfaces, by connectedness of vertex occurrences. Induction therefore proves (i) and (ii) at every such root, including after detaching any one branch. This argument does not assert that arbitrary pairs not occurring as ports can be wired monotonically.

## A common edge and the proof of Theorem 1

**Lemma 2.** In an admissible graph with at least one nonloop edge, there exists an edge whose open conditional law has at least the closed conditional mean for every connectivity test simultaneously.

For a bag-tree cut of intersection at most one, choose a side containing an edge and apply induction on the number of bags to that side. A connection across a one-vertex cut is the product of the two connections to the cut vertex, on independent edge sets. A disjoint cut gives constant false for cross queries. This lifts the chosen edge's property. The assertion also passes from a bundle of parallel edges to a representative by mixing the deleted and contracted branches. Equivalently one may simplify the graph before choosing an edge.

In the all-pair case use the incidence tree just described. Repeatedly absorb any degree-one port and its edges into its sole adjacent bag, removing that port node. If only a port remains the assertion is immediate. If only a single bag remains, every edge works by Lemma 1 applied after deleting that edge: the query is opposite, incident, constant or the port itself. Otherwise every leaf is a bag. Take an end bag attached at a single port $uv$, with one or two private vertices. The incidence tree is unrooted for this choice. We may root the remaining side at $uv$ when applying (i) and (ii).

If the two private vertices $i,j$ have an edge between them, choose that edge. In its deletion graph take $ij$ as the output and $uv$ as the input in the four-vertex argument. Statement (ii) says precisely that contracting the edge cannot decrease any test probability.

Otherwise each private vertex has neighbors only in $u,v$. If neither has an incident edge, discard the isolated private vertices and continue. Choose a nonisolated private vertex $i$ and an edge $iu$, interchanging the port labels if necessary.

- For a query containing $i$, keep the other private vertex, if present, in a triangular parallel branch at $uv$. In the deletion graph for $iu$, take $iu$ as output of the triangle $iuv$ and $uv$ as its input. Equation (2) and (i) imply the required comparison. This also handles a query from $i$ to the other private vertex.
- For a query not containing $i$, leave the other private vertex on the $uv$ side as above. With $iu$ deleted, $i$ is isolated or pendant, hence irrelevant. With $iu$ contracted, the only possible change to that side is an extra $uv$ edge from $iv$. Statement (ii) on that side proves the comparison.

The edge choice does not depend on the list of queries. This proves Lemma 2.

**Stability under the operations used.** Deleting edges needs no bag change. To contract an edge, identify its ends in every bag. Their occurrence subtrees meet at a bag containing the edge, so their union is connected. Every adjacent intersection becomes the image of the old intersection: if the two subtrees meet opposite sides of a given tree cut, their overlap forces at least one of the two vertices into the separator whenever the new vertex occurs on both sides. Thus separator size cannot increase. A bag still having four distinct vertices had no internal collapse, so its distinct pair interfaces remain disjoint. A smaller bag has no disjointness restriction. Loops, parallel edges and isolated vertices cause no problem.

**Induction.** Remove loops and combine parallel edges. With no edges all tests are deterministic. Otherwise condition on an edge from Lemma 2. The conditional graphs are the deletion and the contraction, with query endpoints mapped to their images. These have fewer edges. Let $s,t$ be the two conditional mean vectors, $s\le t$, and $\lambda$ the open probability.

Write $M_f(p)$ for the independent Bernoulli expectation at means $p$. This multilinear polynomial has zero pure second derivatives, and its mixed derivatives are averages of the nonnegative mixed differences of $f$. It is therefore convex on the segment from $s$ to $t$, since the direction is coordinatewise nonnegative. By induction,

$$
\mathbb E f(X)\ge(1-\lambda)M_f(s)+\lambda M_f(t)
\ge M_f((1-\lambda)s+\lambda t).
$$

This proves Theorem 1. Products of successes and products of failures are supermodular, giving the stated consequences. This order comparison alone is not a claim of full positive association.

## The extra edge: proof of Theorem 2

This section uses the incident-edge assertion in [OpenAI, Self-dual random-cluster interfaces below one, Lemma 3.4](https://mathcommunity.github.io/oai-math-revised/papers/Self-dual-random-cluster-interfaces-below-one-September-23-2026/paper.pdf), in the finite-graph setting. Strengthening an edge incident to one endpoint of a tested pair cannot lower its connection probability. Taking the edge activity from zero to infinity compares deletion with contraction. Theorem 1 above does not depend on this external lemma.

First consider a list of queries all sharing a vertex $o$, on an arbitrary finite graph. The comparison follows by induction on edge count. If $o$ has no incident nonloop edge the tests are deterministic. Otherwise condition on any nonloop edge incident to $o$. In both minors all tests still share the image of $o$, and their means are ordered by the cited lemma. The multilinear convexity argument of Theorem 1 completes the induction. This is the supermodular version of the argument for equation (3.12) in that preprint. Identical-endpoint tests may always be frozen at one, since restriction preserves supermodularity.

Now add one allowed edge. In the closed case the comparison holds by the hypothesis on the base graph. In the open case contraction makes the image of the edge a common endpoint of all retained queries, so the preceding argument applies. The cited lemma again orders every conditional mean. Apply the same convexity argument and repeat for the remaining edges.

For just two tests, add a cross edge, say $ac$, of activity $s$. Write $Z_i,C_i,p_i,h_i$ for partition sums (excluding the factor $s$), covariances and the two means, for $i=0,1$ corresponding to deletion and contraction. Direct expansion gives

$$
D(s)=Z_0^2 C_0+s Z_0 Z_1
\big[C_0+C_1+(p_1-p_0)(h_1-h_0)\big]+s^2Z_1^2 C_1.
$$

If the old graph satisfies the two-test inequality all three coefficients are nonnegative. Iterate in any order, taking the distinguished edge last. This closes, for example, a chain by any or all of the four edges between the two designated end pairs. It does not license a chord between arbitrary unmarked vertices.

**Search consequence.** Under the same external lemma, a counterexample to the two-test conjecture minimal in edge count cannot contain any of the four cross edges. In fact deleting such an edge from a counterexample must leave another counterexample with unchanged remaining weights, by contraposition of the quadratic argument. No admissibility hypothesis is needed for this reduction.

## Scope, reproducibility and open directions

The exact arithmetic addresses local algebra, not all logical steps. See [the reproduction instructions](README.md) and [the skeptical self-review](review.md). In particular, neither a finite enumeration of test graphs nor an AI self-review constitutes independent verification.

The main structural restriction is at a four-vertex bag with intersecting two-vertex attachment pairs. For example, a root $01$ with an interior branch at $02$ can leave a private vertex $3$. A query joining that vertex to an interior mark of $02$ is neither a root hit nor entirely in the child. The present transport test does not settle its sign. A cycle of pairs with arbitrary terminals, and arbitrary graphs, require further arguments.
