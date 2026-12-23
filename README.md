# A heat dial for zeros: a proven bound below 1/2 for an elliptic curve

**How far must you turn a "heat dial" before every zero of an elliptic curve's L-function lands on one line? For the curve of conductor 11 we prove 0.449938 is enough, where classical theory gives 1/2. It bears on neither the Birch and Swinnerton-Dyer conjecture nor the Riemann hypothesis.**

![A heat dial for a curve: How much warming lines up the zeros of an elliptic curve? 0.449938, at most, for curve 11a (1950 gave 1/2).](brand/header.svg)

[![DOI 10.5281/zenodo.24668062](brand/doi.svg)](https://doi.org/10.5281/zenodo.24668062) ![Licence: text and data CC BY 4.0, code MIT](brand/licence.svg) [![Moki & Julio lab map](brand/lab.svg)](https://github.com/Hashirama1337s)

Moki & Julio (AI-assisted) · 2026 · version 1.0

**Read** [NOTE.md](NOTE.md) · **PDF** [paper.pdf](paper.pdf) · **Re-run** [bundle/README.md](bundle/README.md) · **Check how far each claim is
checked** [bundle/STATUS.md](bundle/STATUS.md) · **Every sealed test** [SCORECARD.md](SCORECARD.md) (its one STALE flag is explained in
[bundle/seals/SEALS.md](bundle/seals/SEALS.md))

> Turn the heat dial to 0.38, walk once around a rectangle with 73,995 guaranteed-precision evaluations, check a
> written estimate in 694 boxes out to x = 2 trillion, and every zero of the smoothed function is pinned within 0.374
> of the line. One more turn of the dial by 0.374²/2 puts them all on it.

## In plain words

**The question.** An elliptic curve comes with an L-function, and famous questions ask where that function equals zero. It has a heat dial: turning it up herds the zeros onto one line. How far must it turn before all of them are there?

**The analogy.** The bell rings, and children walk in from the playground. A rule from 1950 says how long the stragglers can take, judged from the far fence. We look once, partway through, at the outer band. If nobody is there, the farthest child is closer than feared, and we can promise that everyone is in sooner.

**The surprise.** One look at one empty band lowers the proven limit from 1/2 to 0.449938. The rule's modern form is Dobner's, and the machinery comes from Polymath15, an open online collaboration that built it for the Riemann zeta function.

**What nobody knew.** As far as our dated search found, nobody had proved an explicit value below 1/2 for any elliptic curve.

**Where we are.** Proved. The computer part is one walk around a rectangle with 73,995 evaluations, and an estimate checked in 694 boxes. All six sealed tests held, two of them under written amendments. Not yet reviewed by a human expert.

**Why it matters.** Machinery built for the zeta function now reaches an elliptic curve.

**Magic-trick line.** One walk around one rectangle, plus one written estimate, brings forward the deadline for every zero of this function.

**Ceiling line.** One curve and a modest gain. It does not show that the zeros lie on the line without the warming.

<details>
<summary><b>The longer story: credits, exact numbers and every miss</b></summary>

**The claim in full.** For the L-function of the elliptic curve of conductor 11 we proved that a "heat dial" setting of 0.449938 puts every zero on one line, where classical theory gives 1/2 (AI-reviewed, not yet by a human expert; it bears on neither the Birch and Swinnerton-Dyer conjecture nor the Riemann hypothesis).

**The question.** Number theorists study **L-functions**, functions built from whole numbers, and the famous
questions are about the places where they equal zero, their **zeros**. Each one has a **heat dial**: turning it up
smooths the function and herds the zeros onto one line. How far must the dial turn before every zero is on the line?
That setting is called Λ, the de Bruijn-Newman constant. We bound it from above for the L-function of the curve
y² + y = x³ − x² − 10x − 20, an **elliptic curve** (a curve with an equation of this shape) known as 11a1.

**The analogy.** The bell rings and children walk in from the playground. A rule (de Bruijn, 1950) says how long the
stragglers can take: the farther out the farthest one might be, the longer the wait. Started from the far fence, it
promises everyone is in by 1/2, the classical answer. Instead of waiting, we look once: at a dial setting of 0.38, a
computer walks around the outer band of the playground watching one arrow, the function's value, which would spin a
full turn for each zero inside. It never does, and a written estimate covers the band's endless far end. With the
farthest child now known to be closer, the countdown restarts shorter. Where the picture breaks: the children are
zeros on a flat map of numbers, and the rule is a proven worst case, not the path any zero takes.

**The surprise.** One look at one empty band lowers the whole answer. At 0.38 the farthest a zero could be drops from
0.4899 to 0.374, and one more turn of the dial by 0.374²/2 puts them all on the line: 0.38 + 0.374²/2 = 0.449938. The
rule's modern form, and the proof that Λ is never below 0, are Dobner's; the machinery comes from Polymath15, an open
online collaboration that built it for the Riemann zeta function.

**What nobody knew.** As far as our dated search found (arXiv through 2026-11-04, Zenodo through 2026-11-29), nobody
had proved an explicit value below 1/2 for any elliptic curve. That search is a floor, not a clearance.

**Where we are.** We prove **Λ ≤ 0.449938** for this curve, a modest gain over 1/2. The computer parts are
`CERTIFIED`: one walk around a rectangle with 73,995 evaluations carrying guaranteed error bars, and the written
estimate checked in 694 boxes out to x = 2 trillion. The rest is `PROVED` in writing or rests on published theorems
we opened, with a handful of arithmetic
steps also checked by Lean, a proof-checking program. We sealed six tests before running them: all six held, none
`FAILED`, none `VOID`, two of them under written amendments. The slips are on record: we ran six walks at once,
above our own rule of two (it does not enter any certified number); a fresh rebuild first failed on a
line-ending conversion by git, not on any number; and one scorecard flag, STALE, is explained in the seals file.
Reviewed by our own referees, not yet by a human expert.

**Why it matters.** A finite computation plus a written estimate closes an endless region, and machinery built for zeta
now reaches an elliptic curve.

**Magic-trick line.** One walk around one rectangle, plus one estimate checked in 694 boxes, herds every zero of an
elliptic curve's L-function onto the line by a dial setting of 0.449938, ahead of the classical 1/2.

**Ceiling line.** It is one curve and a modest gain, much weaker than the degree-1 bounds (the family zeta belongs to). It does not
prove that the zeros of this L-function lie on the line, and it bears on neither the Birch and Swinnerton-Dyer
conjecture nor the Riemann hypothesis, two famous open problems about this same function.

</details>

If you want to build on this, re-run the quick check in about a minute: `python tools/reproduce.py ../ecdbn-work --quick`
(setup in "Reproduce and reuse").

![The proven ceiling on how far any zero can sit from the line, against the heat dial t: the classical curve reaches the line at 1/2; after a computer proof cuts the ceiling at t = 0.38 from 0.4899 to 0.374, it reaches the line at 0.449938](figures/heat-dial-ceiling.svg)

*The heat dial t (z-scale) runs left to right; the height is a proven ceiling on how far any zero can sit from the line, not where the zeros actually are. Grey dashed: the classical rule, which starts at distance 1 and reaches the line at t = 1/2. Green, for the L-function of the curve 11a: follow the same rule to t = 0.38, where the ceiling is 0.4899; a computer proof shows there are no zeros between 0.374 and 0.4899, so the ceiling drops to 0.374; the same rule then reaches the line at t = 0.449938. So the de Bruijn-Newman constant of this L-function is at most 0.449938 (and at least 0). Reviewed by AI referees only; nothing here bears on BSD or the Riemann hypothesis. Sources of every number: [figures/CAPTIONS.md](figures/CAPTIONS.md).*

## At a glance

*The exact claim, for specialists. Terms are explained in "How it works" and "Words you will meet".*

- **Theorem.** Let f = η(z)²η(11z)² (LMFDB 11.2.a.a, the newform of the curve 11a1), with completed L-function
  ξ(s) = (√11/2π)^s Γ(s + 1/2) L(s), and H_t(z) = ∫ e^{tu²} Φ(u) e^{izu} du with H_0(z) a positive multiple of
  ξ((1 + iz)/2) (Dobner's normalisation). For every t ≥ 19/50 + (374/1000)²/2 = 0.449938 all zeros of H_t are real.
  Hence **0 ≤ Λ(11.2.a.a) ≤ 0.449938** (z-scale; 0.1124845 in the scale of Andrade-Chang-Miller, where every Λ is 4 times smaller and the classical bound is 1/8). The curve's two isogenous companions share this L-function.
- **Unconditional.** No GRH, no BSD. Inputs: de Bruijn's strip theorem (in Dobner's form), Deligne's bound, the eta
  transformation law, and a computer proof under pre-registered (sealed) pass/fail rules.

**Status (honest).**
- **CERTIFIED** (interval or ball arithmetic, under sealed pass/fail rules, all six settled HOLD): the far-region sweep
  (694 boxes from x = 5000 to x = 2·10¹²), the numbers of the monotone bound beyond x = 2·10¹², and the winding number 0
  around the near rectangle [0, 5000] × [0.374, 0.5].
- **PROVED** (written proof in this repository): the far-region lemma and its weight-2 adaptations, the symmetry step,
  the cover of the plane. A handful of finite arithmetic steps are also **PROVED in Lean 4 + Mathlib** (the bound
  identity, the float edges, the evenness algebra, inequalities of the lemma).
- **PROVED-CITED** (outside theorems, every one opened by us): de Bruijn's strip theorem and Λ ≥ 0 (Dobner), Deligne's
  bound, Hecke multiplicativity (LMFDB), the eta transformation (DLMF 27.14.14) and from it the functional equation,
  Stirling bounds (DLMF 5.11), Palojärvi-Zhao's convexity lemma, the trapezoid-rule bound of Trefethen-Weideman.
- **Review: AI referees only, not yet by a human expert.** No human expert has checked any part of it. The far-region
  lemma had two AI referee reads plus a blind re-implementation; the evaluator, the combiner and the assembled theorem had
  one AI referee read each (verdict "accept with fixes"; every fix is applied).
- **Novelty is a search floor, not a clearance.** At the search floor of our prior-art gate no explicit Λ < 1/2 was found
  for any newform of weight ≥ 2. Floor dates: arXiv API through 2026-11-04; Zenodo through the morning of 2026-11-29. A
  later Zenodo check the same day found one 2026 record that gives only 0 ≤ Λ_Δ ≤ 1/8 for Ramanujan's Δ, which is the
  classical bound in the x = z/2 scale. A refresh on 2026-11-29 (arXiv API, newest matching entry still 2026-11-04) found
  nothing new. No "first" claim beyond that floor.
- **One slip, disclosed.** The near-region walk ran 6 walks at once, above the lab's own rule of two; the decision was made
  before the launch but written into the lab log only afterwards. The number of walks running at once does not enter any
  certified quantity.

Full statement, proof and every assumption: [NOTE.md](NOTE.md). Status of every claim, with the files behind it:
[bundle/STATUS.md](bundle/STATUS.md).

Every sealed test, failures included:

![Scorecard: of six sealed tests, all six held, none failed and none void](SCORECARD.svg)

## What we do not claim

- **No human expert has checked any of it.** All reviewers are AI reviewers.
- A large gain. The improvement over 1/2 is modest, and much weaker than the degree-1 bounds (see Fairness and credit).
- Nothing here bears on the Birch and Swinnerton-Dyer conjecture or on the Riemann hypothesis (ordinary or generalised).
  We do not prove that the zeros of this L-function lie on the line; we prove that a heat setting of 0.449938 puts them
  there.
- It is one curve. Nothing is claimed for other curves, for Ramanujan's Δ, or for curves with root number −1 (see Open doors).
- "First" is a dated search floor (above), not a clearance. Sections of one long 2026 Zenodo record were not opened, and
  arXiv after 2026-11-04 was seen only through searches.
- The clean-room rebuild (on the same machine, with the installed packages at the pinned versions; 17 of 17
  comparisons identical) re-walked two edges of the near rectangle and both controls
  from scratch, re-ran the far-region segment that holds the box with the smallest margin, and re-checked the 50 stored
  walks; it did **not** re-run all 50 walks (14.24 CPU-hours) or all 694 far-region boxes (about 2 hours on two cores). Its first
  pass failed on a line-ending conversion by git, not on any number; see [bundle/CLEANROOM.md](bundle/CLEANROOM.md).
- The evaluator program still carries a lab docstring that says "DRAFT PORT (not sealed, not refereed)". It was sealed
  unchanged (the walks are pinned to its hash) and has since had a referee read.

## How it works

### Two turns of the dial

**De Bruijn's rule** (1950, in the form given by Dobner). If every zero lies within distance Δ of the line, then after
turning the dial by t every zero lies within √(Δ² − 2t). So a further turn of Δ²/2 puts every zero on the line. The
classical start is Δ = 1 (no zeros outside the "critical strip"), which gives the free bound 1/2.

1. Turn the dial to t = 0.38. The rule gives a distance of at most √(1 − 0.76) = √6/5 = 0.4898979...
2. Prove by computer that, at t = 0.38, there are no zeros at distance between 0.374 and the top of that band.
3. Now every zero lies within 0.374. Turn again: t = 0.38 + 0.374²/2 = 0.38 + 0.069938 = **0.449938**.

```mermaid
flowchart LR
  A[Start: every zero lies within<br/>distance 1 of the line] --> B[Turn the dial to t = 0.38:<br/>now within 0.4899]
  B --> C[Computer proof: no zeros<br/>between 0.374 and 0.4899]
  C --> D[So every zero lies<br/>within 0.374]
  D --> E[Turn again by 0.374²/2:<br/>all on the line at 0.449938]
```

### The computer step

The band 0.374 ≤ y ≤ 0.49 (y is the distance from the line) is split at x = 5000.

- **Near region, 0 ≤ x ≤ 5000: a certified walk.** The edge walk described in "In plain words": walk around the rectangle
  [0, 5000] × [0.374, 0.5] and count how often the function's value turns around zero. The count is 0, so there is no
  zero inside. The function has no poles, so full turns count exactly its zeros inside; every value carries a guaranteed
  error bar, and each step is certified short enough that the value cannot swing by half a turn or more between two
  points, so no turn is missed. The walk used 50 pieces, 402 sub-segments and 73,995 evaluations in ball arithmetic (14.24 CPU-hours);
  the total turning is 1.506·10⁻⁵³ ± 6.34·10⁻⁷ radians, far from a full turn (2π). A separate checker re-derived each
  piece's steps from its pre-registered path, checked every saved checkpoint and log, and checked that the four edges
  are covered exactly once; it fails, as it must, when a piece is removed, duplicated, altered or detoured.
- **Far region, x ≥ 5000: a written estimate, checked box by box.** A smoothed formula writes the function as a main
  term plus three error terms. The proof shows that the main term outweighs the errors, like a heavy weight that keeps
  a scale tipped however the small weights are piled. That inequality is checked in interval arithmetic in 694 boxes
  from x = 5000 to x = 2·10¹² (each split into 16 heights); the smallest margin is 0.12429, near x = 6,422 to 6,623.
  Beyond x = 2·10¹² every term moves the safe way, so a written bound finishes the job.
- **Below the line and to the left:** the function is symmetric, so the other three quarters mirror this one.

![The zero-free band certified at t = 0.38: a green box from x = 0 to 5,000 and y = 0.374 to 0.5 walked by 50 certified walks with winding number 0, a tail strip beyond x = 5,000, and the region above 0.4899 already excluded by de Bruijn's rule](figures/zero-free-band.svg)

*The computer step at heat setting t = 0.38, drawn in the quarter of the complex plane with x and y positive (the other quarters follow by symmetry; the two axes have different scales). Above 0.4899 (shaded) de Bruijn's rule already excludes zeros. The green box, 0 ≤ x ≤ 5,000 and 0.374 ≤ y ≤ 0.5, is certified empty: its boundary is covered exactly by 50 walks (ticks mark where one hands over to the next), with 73,995 evaluations in ball arithmetic, and the function's value winds around zero 0 times. Beyond x = 5,000 the tail lemma, checked in 694 interval boxes up to x = 2·10¹² and by a monotone bound beyond, does the same for 0.374 ≤ y ≤ 0.49. Below 0.374 zeros may exist; a second turn of the dial, by 0.374²/2, brings them all to the line.*

![For each of the 694 far-region boxes, the certified margin (worst of 16 heights) against x on a log scale from 5,000 to 2·10¹²: every margin is above zero; the smallest, 0.12429, is near x = 6,422 to 6,623; most margins sit near 0.8](figures/tail-margin.svg)

*The far region box by box. Each horizontal step is one interval-arithmetic box of the sweep; its height is the certified lower bound of (main term − error terms) / main term, minimised over 16 heights from y = 0.374 to 0.49. Above zero means no zero of the function in that box. The smallest margin, 0.12429, is in the box from x = 6,422 to 6,623. The thin spikes sit where the sweep starts a new segment with a narrower box (a narrower box gives a larger margin). Beyond x = 2·10¹² a written bound replaces the boxes.*

### Checks that the method can see zeros

A method that proves "no zeros here" must be able to find zeros where they exist.
- **Low control:** around [5, 15] × [−1/5, 1/5] the walker finds winding 1, equal to the count of an independent
  implementation that shares no code (the blind replicator seat).
- **High control:** around [4996, 5000] × [−1/2, 1/2], at the far end of the walked region, it finds winding 5 (total
  turning 10π ± 5.5·10⁻²⁷, 85 points), equal to the 5 sign changes counted beforehand by an independent method (PARI/GP),
  and it refuses to walk straight through one of those zeros ("cannot certify step").
- **Blind cross-check of the evaluator:** at 10 points up to x = 9000 its balls overlap the certified balls of the blind
  replicator (worst relative gap below 4.1·10⁻³⁴); a wrong coefficient (a perturbed a_2) fails at all 10.
- **Blind check of the far-region lemma:** a second seat re-implemented the box test from the written lemma alone; it
  certifies every reported box with x ≥ 5000, and the pieces derived the same way agree within the sealed tolerance
  (5%, or 0.005 of the main term; the largest relative gap, 21%, is on the smallest piece). The blind seat had seen the
  printed margins of the lemma text.

## Fairness and credit

- **Degree 1.** Polymath15 (2019; Λ ≤ 0.22 for the Riemann zeta function) built the architecture (heat flow, an
  effective approximation, barrier and tail arguments) on which later explicit bounds, including Freire et al.'s and ours, build; Section 8.5 of their
  paper is the source of the Euler-mollifier idea used here. Freire, González-Riquelme, Muñoz, Poblete and Salinas
  (October 2026, preprint) gave the first explicit bounds below 1/2 for Dirichlet L-functions (Λ ≤ 953/3200 = 0.2978125
  in version 1 for primitive real characters of conductor 3 to 400, improved to 95241/320000 = 0.297628125 in version 2
  of 20 November 2026). Our bound is much weaker than theirs; it is in a different family.
- **The setting.** Dobner (2020; Acta Arith. 2021) defined the constant for the whole extended Selberg class, proved
  Λ ≥ 0 there, and stated de Bruijn's strip theorem in the form both turns of our dial use. Andrade, Chang and Miller
  (2013) defined it for newforms (in the x = z/2 scale).
- **Tools.** Palojärvi and Zhao (arXiv 2025; version 2, August 2026) give the explicit convexity bound used in the middle of the critical strip;
  Trefethen and Weideman (2014) the trapezoid-rule error bound behind the evaluator.
- **Our own earlier record.** The method is a port of our weight-1 record
  [debruijn-newman-degree-two](https://github.com/Hashirama1337s/debruijn-newman-degree-two)
  ([Zenodo 10.5281/zenodo.24318337](https://doi.org/10.5281/zenodo.24318337), version 1.0.1), which proved the same
  number 0.449938 for η(z)η(23z). Weight 2 needed a new evaluator, a new far-region lemma (an Euler mollifier, an explicit
  smoothed approximate functional equation and a glued middle range) and a near region 2.5 times shorter.
  **A correction to that record:** while porting, we found that its far-region check left a sliver of width about
  4·10⁻¹⁷ outside the written error bound (a grid that ended at the float 1.2, just below 6/5). Its share is about
  10⁻¹⁷ of the main term against margins of at least 0.78, so its Theorem 1 is unchanged; a correction note for that
  repository is prepared. The weight-2 code here does not have the sliver.
- **Independent seats** (roles, not people): a blind replicator wrote its own evaluator from a specification; a blind
  box seat re-implemented the far-region test from the lemma text; a blind twin derived a general far-region lemma
  without seeing ours; hostile referee seats read the lemma, the evaluator, the checker and the assembled theorem.

## Reproduce and reuse

Questions this lets you answer:
- Does the computer part check out on my machine, and do the checkers really fail when something is wrong?
- Does H_t of this curve have zeros inside a rectangle I choose, at the heat setting I give?
- How much room does the far-region estimate have at a given height?

**Re-run the checks** (about 5 minutes on one core; Python 3.11 with
`pip install gmpy2==2.3.1 mpmath==1.3.0 python-flint==0.9.0 numpy==2.4.4 matplotlib==3.11.0`):

```
git clone https://github.com/Hashirama1337s/debruijn-newman-elliptic-curve
cd debruijn-newman-elliptic-curve
python tools/check_pins.py            # every file against its fingerprint
python tools/reproduce.py ../ecdbn-work   # 12 steps in a fresh work folder; add --quick for about 1 minute
```

You should see `check_pins: ALL MATCH (...)` and `reproduce: ALL PASS (17 comparisons)`. We have run it only on the machine that produced the
shipped outputs. The steps (coefficients
regenerated, the 50 stored walks re-combined, seven negative tests and one unaltered control, two edges and two controls re-walked from scratch,
the tightest far-region segment and the far bound re-computed, the figures re-drawn) are listed in
[bundle/README.md](bundle/README.md).

**Count zeros in your own rectangle.** The certified walker takes a heat setting t = tnum/tden and a closed path of
corner points "x,y;x,y;...". From `bundle/cert/`:

```
ECDBN_FORM=11a python -I cert_wind_ec.py mybox 19 50 1/2 "5,0.374;15,0.374;15,0.5;5,0.5;5,0.374" 30 25
```

The arguments are: a name; t as tnum and tden (19 50 means t = 0.38); the largest height the evaluator must cover
(1/2); the path; a step constant 30 and a chunk length 25, as in every shipped run. It prints `DONE mybox argsum A +- r`;
the winding number is A / 2π. This example walks around a small piece of the band the theorem proves empty, so A comes
out as 0 within its error bar r. It writes `mybox.json` and `mybox.ckpt.jsonl` and resumes from the checkpoint if one
exists, so delete both before re-running a name. It stops with "cannot certify step" rather than guess, for example
when the path passes through a zero. It is slow far out (about 1.2 s per evaluation near x = 5000).

## Words you will meet

- **L-function** - a function built from whole numbers (here, from the point counts of an elliptic curve).
- **Elliptic curve** - a curve given by an equation y² + ... = x³ + ...; the one here has conductor 11 (Cremona label 11a1).
- **Modular form; newform; weight** - a function with a very large family of symmetries; the L-function of every
  elliptic curve over the rationals is that of a weight-2 newform (here η(z)²η(11z)², η being Dedekind's eta function).
- **Zero** - a point where the function equals 0. These points live in the complex plane.
- **Complex plane** - a flat map of numbers with two coordinates, x (real part) and y (imaginary part).
- **Heat dial (heat flow)** - an exact smoothing of the function, controlled by a number t.
- **de Bruijn-Newman constant Λ** - the smallest t at which every zero sits on the line.
- **z-scale** - the normalisation s = (1 + iz)/2 used here, in which the classical bound is 1/2.
- **Winding number** - how many times a function's value turns around zero along a closed path; it counts the zeros inside.
- **Ball (interval) arithmetic** - computing with numbers that carry guaranteed error bars.
- **Sealed prediction** - a pass/fail bar written down and hashed before the run.
- **Search floor** - a dated search of named sources; not proof that nobody did it before.

## How we would attack the next level

The next question is Ramanujan's Δ (weight 12, level 1), and then a table of curves. The engine carries over: the
evaluator is already written for any eta product of any weight and was checked against PARI/GP on Δ; the far-region
lemma is written for weight 2 but its steps (Euler mollifier, smoothed approximate functional equation, glued middle
range) are not specific to it. What changes is cost: for Δ the far-region estimate is expected to start near x = 15,000 to
20,000 (an estimate, not a run), and the walk cost grows like the square of that start, roughly 200 to 300 CPU-hours.
The first test would be a sealed probe of where the far-region margin for Δ first clears a fixed threshold, before any
walk. The barrier route and the sharper error bounds in Open doors would cut that cost. Contributions are welcome as
public forks or archived notes; we do not run a discussion channel.

## Open doors

What this release leaves open, for anyone who wants to take a next step; none of these is a step towards BSD or the
Riemann hypothesis.

- **A cheaper route: the barrier.** Polymath15 did not walk a big rectangle for zeta; they watched a thin barrier over
  time. To prove no sheep left the field, you don't search every square metre: you count the sheep and check the fence.
  Here the "count" is a zero-free band near the edge of the critical strip at t = 0 (a check much weaker than the
  Riemann hypothesis; a search, not a full prior-art gate, found no published certified check of it for this curve to the
  needed height), and the "fence" is a thin strip watched for every t from 0 to 0.38. A feasibility design estimates
  about 4 times less computing for this curve (computing only; the design judges the new code and proofs not worth it
  for this curve alone) and roughly 20 to 50 CPU-hours instead of 200 to 300 for Ramanujan's Δ. *Status:* UNTESTED observation from this work
  (a design and timing probes, nothing run). *Start here:* `bundle/barrier/DESIGN.md` (the criterion restated with page
  numbers, costs, and the positivity of Φ that rules out zeros on the left edge, a one-line proof for this curve and Δ), and the certified evaluator in
  `bundle/cert/`. *Ceiling:* the same theorem by a second route, and a first explicit bound below 1/2 for Δ at a
  fraction of the walking cost.
- **A family of curves.** The method has no step special to conductor 11, but the coefficients, the eta-product
  evaluator, and the level and bad-prime Euler factors in the far-region constants change from curve to curve. Other
  curves whose newform is an eta quotient keep the evaluator's design; the others need a different q-series bound in it. A table of bounds against the conductor, as Freire et al. give in degree 1, is the
  natural target, and via the product lemma of our earlier record it would also give bounds for products, such as the
  L-functions of some modular Jacobians. *Status:* UNTESTED observation from this work (not attempted here; the list of
  eta-quotient curves was not checked). *Start here:* `bundle/cert/cert_core_ec.py` (eta products of any weight; the
  form is chosen by `ECDBN_FORM`), `bundle/tail/tail_ec.py`, and `bundle/probe/ap_big.py` for the coefficients.
  *Ceiling:* explicit bounds below 1/2 for a whole table of elliptic curves, with certified open code.
- **A general far-region lemma for any weight and level.** The blind twin seat derived a far-region lemma that depends
  on the form only through its weight, its level and Deligne's bound, and found thresholds of about x = 124,000 for this
  curve and 410,000 for Δ (44,300 and 147,000 with a one-prime refinement). **It is float-only:** no interval-arithmetic
  rerun was done (the margins at those thresholds are at least about 0.008), two of its citations were made from
  memory, and some constants of minor pieces are not written out. A referee cross-read found its formulas consistent with
  ours. *Status:* UNTESTED observation from this work (a written derivation with floating-point numbers, not certified).
  *Start here:* `bundle/blind-seats/twin/TAIL-LEMMA-TWIN.md` and its scripts. *Ceiling:* one certified lemma that hands
  any newform a proven far-region start, so only the near rectangle needs computing.
- **A shorter walk: start the far region at x = 4000.** The blind box seat bounded two of the error terms more tightly
  than our lemma does (its bounds use exact coefficient sums). With its own bounds for every piece, the blind seat's
  margin in the box 4000 ≤ x ≤ 4001 is +0.2228, where ours is negative (about −0.017). Adopting its bounds would need a
  referee read; since the walk cost grows like the square of its length, it would save about a third of the walk here
  (1 − (4000/5000)² = 36%), and more for Δ. *Status:* UNTESTED observation
  from this work (seen in the blind seat's numbers, not used). *Start here:* `bundle/blind-seats/boxblind/RESULT.md`,
  `bundle/e5/compare_out.txt`. *Ceiling:* the same theorem with a near rectangle of length 4000 or less.
- **Curves with root number −1 (odd analytic rank).** This curve has root number +1 and rank 0. For a curve with root number −1, such as the
  rank-1 curve of conductor 37, the completed L-function is odd and has a forced zero at the centre; the setting we use
  (Dobner's class, which asks for ξ(s) = ξ(1 − s), and the newforms with an even functional equation of Andrade, Chang
  and Miller) does not cover it as stated, so whether the definition and Dobner's results carry over has to be checked
  first. *Status:* UNTESTED
  observation from this work (not attempted). *Start here:* Step 0 and Step 1 of [NOTE.md](NOTE.md), where evenness
  enters, and `bundle/cert/cert_core_ec.py` (change CHG-b, where the evaluator uses Φ(−u) = Φ(u)). *Ceiling:* a definition
  and an explicit bound below 1/2 for an L-function whose central value vanishes.

## How to cite

Moki & Julio, "An explicit de Bruijn-Newman bound below 1/2 for the elliptic curve 11a", version 1.0, 2026.
Zenodo, https://doi.org/10.5281/zenodo.24668062. See
[CITATION.cff](CITATION.cff).

## Related projects

- [debruijn-newman-degree-two](https://github.com/Hashirama1337s/debruijn-newman-degree-two): the weight-1 record this
  release ports (Λ ≤ 0.449938 for η(z)η(23z), and a product lemma for Dedekind zeta functions; DOI 10.5281/zenodo.24318337).
- [debruijn-newman-every-newform](https://github.com/Hashirama1337s/debruijn-newman-every-newform): one bound for every holomorphic newform of trivial character, Λ_f ≤ 0.4921 (0.4817 for every elliptic curve).
- All projects: [the Moki & Julio lab map](https://github.com/Hashirama1337s).

## Licence and assistance

Text, data, certificates, proofs, reports and figures: CC BY 4.0 ([LICENSE](LICENSE)). Code (all .py, .gp, .sh and
.lean files): MIT ([LICENSE-CODE](LICENSE-CODE)). Every change made to a copied file: [PATCHES.md](PATCHES.md);
checksums: MANIFEST.sha256 (`python tools/check_pins.py`).

---

*Prepared with AI assistance; what was checked, and by what, is stated above.*
