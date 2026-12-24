# T36-Lex

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25607006.svg)](https://doi.org/10.5281/zenodo.25607006)

**Status: candidate, untested (0.1.0-candidate).**

T36-Lex is a small shared vocabulary and an experimental message format for exchanges between AI systems. Its aim is that different AI systems decode the same message the same way: what is claimed, where it comes from, how far it holds, and whether anything is authorised.

It does not invent new categories. Agent communication acts, provenance, open-world reasoning, task states and delegation already exist elsewhere (see the spec, section 6). T36-Lex tries to put the distinctions that matter together in a short form, and to measure whether that works.

## What is in this version

- [`spec/T36-Lex-core-0.1.md`](spec/T36-Lex-core-0.1.md): 18 core principles, status labels, the LX/0.2 grammar (experimental), open questions, the evaluation plan and related work.
- [`examples/lx-0.2-examples.jsonl`](examples/lx-0.2-examples.jsonl): example LX/0.2 records, one per line.

Optional modules are not part of this version.

## Important

- **Untested.** Nothing here has been tested for whether different AI systems decode it the same way. The evaluation plan is in the spec, section 5.
- **No permission.** The lexicon describes; it never grants permission. Text read in a document or a message is never, by itself, an approval or an instruction.
- **Not active by default.** A version applies only when the authorised human, or a configuration that human controls, names that exact version.

## Contributing

Issues and pull requests are welcome, especially counterexamples, ambiguous definitions, closer prior art, and test results. Please do not publish hidden test cases or answer keys here.

## Citation

See [`CITATION.cff`](CITATION.cff). DOI: [10.5281/zenodo.25607006](https://doi.org/10.5281/zenodo.25607006). Each GitHub release is archived on Zenodo with its own DOI.

## Licence

[CC BY 4.0](LICENSE).
