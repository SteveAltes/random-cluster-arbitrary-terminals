# Arbitrary terminal pairs in random-cluster trees of four-vertex blocks

Working paper · v1.0 · 16 December 2026

[Paper](paper.md) · [Skeptical self-review](review.md) · [Earlier pair-chain note](https://github.com/SteveAltes/random-cluster-chains/blob/v1.0/paper.md)

**Research direction:** Steve Altes and Remy Altes. **Mathematics, computations, code, writing and initial self-review:** Perplexity Computer.

The earlier pair-chain result required each tested pair to occupy one designated node. Here the terminals can be anywhere on the underlying tree of pairs. More generally, for a restricted class of trees of triangular and four-vertex blocks and cluster parameter strictly between zero and one, the paper gives a computer-assisted proof of a supermodular comparison for any finite list of pair-connectivity tests.

The result does not settle the conjecture on general graphs. It is not a Lean submission or an independently refereed paper. No priority claim is made. See the paper for the exact hypotheses, links to prior work, and a shortcut extension conditional on the incident-edge assertion of [Lemma 3.4 of an OpenAI preprint](https://mathcommunity.github.io/oai-math-revised/papers/Self-dual-random-cluster-interfaces-below-one-September-23-2026/paper.pdf).

## Reproduction

Clone the repository or extract the release archive and run the following commands from its top-level directory. Python 3.10 or newer is recommended. The first two tests use only the standard library.

```sh
python3 -IS verify.py
python3 -IS examples.py
```

Compare with [verify.log](verify.log) and [examples.log](examples.log). The verifier uses arbitrary-precision integer polynomial arithmetic. The example checker enumerates edge sets directly and never uses the transport lemma. It tests four specific graph families with fixed unequal weights and three cluster parameters. Its output is a regression check only.

For a separate algebraic implementation in a clean Python environment:

```sh
python3 -m pip install sympy==1.14.0
python3 audit.py
```

Compare with [audit.log](audit.log). This audit uses the archived verify.log to check eight fingerprints, not as input to its algebra. To check the log against a fresh computation on a POSIX system:

```sh
python3 -IS verify.py | diff -u verify.log -
python3 -IS examples.py | diff -u examples.log -
python3 audit.py | diff -u audit.log -
```

## What the counts mean

The eight transformed polynomials contain 133,427 nonzero collected coefficients, counted across polynomials. These are not 133,427 independent experiments. The count depends on multiplying by the fourteenth power of one plus the substitution variable. The separate opposite-port calculation removes an explicit square and verifies the residual in the original variables.

The fingerprint for each transformed polynomial is SHA-256 over the ASCII Python representation of a sorted list of pairs (exponent tuple, signed nonzero integer coefficient). The exponent order is a, b, c, d, e, x, r, as defined in the paper. The bit-set implementation and the symbolic audit generate their respective arrays separately.

For context see [Conjectures 6.2 and 6.3](https://arxiv.org/html/2610.00549v1#S6), the [Left to Solve problem](https://lefttosolve.com/physics/p/random-cluster-connectivity-positive-correlation), and the [earlier three-terminal argument for graphs without a four-clique minor](https://gist.github.com/Magicalliuning/2412fa142b27e27f355875c6e261ff3c/6a8fd53e4983d06d2f5e01a5768e553ed10a00b7).
