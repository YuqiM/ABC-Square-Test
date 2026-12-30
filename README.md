# The square test

**Yuqi Meng · v1.0.0 · [MathDB #316096](https://mathdb.com/p/e0b2f3ac060f/abc-conjecture) · JSP-000010 · Exposition**

Can we keep just the sums where the first summand and the total are odd squares? Yes, provided we allow the margin to change. Arrange four rectangles around a square. Then check the surprisingly close miss at 1 + 80 = 81.

[Read the illustrated essay](Essay.pdf) · [Watch the film](https://raw.githubusercontent.com/YuqiM/ABC-Square-Test/v1.0.0/Film.mp4) · [Download the offline lab](https://raw.githubusercontent.com/YuqiM/ABC-Square-Test/v1.0.0/Lab.html)

Choose the odd summand a in a coprime positive sum a + b = c. Put x = b + c and R = rad(abc). The transformation gives a² + 4bc = x² and R′ = R rad(x) ≤ Rx. An exception at ε > 0 becomes a square exception at δ = ε/(2+ε). A bound for the transformed totals bounds every original coordinate. The reverse implication is restriction to a subset.

[ABCSquares.lean](ABCSquares.lean) and [Bridge.lean](Bridge.lean) check the reduction, the worked comparison and the equivalence with the constant formulation. **They establish no unconditional bound for abc.** The essay separates the exercise from a guided reading of the [external classical proof](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/ABC). The transformation appears in [J. P. van der Horst (2010)](https://www.universiteitleiden.nl/binaries/content/assets/science/mi/scripties/vanderhorstmaster.pdf#page=19). The final page lists sources. No priority is claimed. Bridge.lean identifies adapted Apache-licensed material.

## Check the release

Save Lab.html locally and open it in a browser. The lab needs no server. Captions are embedded visually and also available in [WebVTT](Film.en.vtt) and [plain text](narration.txt).

With Git, elan, Bash, Python 3, Node.js 20+ and GNU coreutils, run the following in the release directory. Lean 4.34.1 and the Mathlib revision are pinned. First use needs network access and disk space for Mathlib.

```bash
sha256sum -c SHA256SUMS
lake exe cache get $(awk '/^import Mathlib[.]/{print $2}' *.lean | sort -u)
bash verify.sh
```

The script builds the Lean files, rejects warnings in the local proofs, compares every theorem’s printed axiom dependencies with [axioms.txt](axioms.txt), checks the allowed set and runs the lab tests. No external proof repository is needed.

## Sources and disclosure

Yuqi Meng initiated the project and directed publication. ChatGPT generated the exposition, mathematical exercises, code, illustrations, tests and synthetic narration. The checks are internal. No independent review, committee selection or award is claimed.

The code is distributed under [Apache 2.0](LICENSE). Original explanatory text, illustrations and film are offered under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) to the extent rights apply. Third-party works retain their own terms.

For optional media rebuilds, work in a copy. Use Python 3 with ReportLab for make_essay.py and Pillow plus FFmpeg for make_film.py. See the scripts for Fraunces, Inter, DM Sans and DejaVu Sans paths. Running the film script replaces Film.mp4 with a silent captioned edition unless passed a file listing three 56-second narration WAVs, one per line. Stems are excluded. Checksums identify the released media.
