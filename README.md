# T36-Lex

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25609689.svg)](https://doi.org/10.5281/zenodo.25609689)

**Status: candidate, untested (0.1.1-candidate).**

T36-Lex is a small shared vocabulary and an experimental message format for exchanges between AI systems. Its aim is that different AI systems decode the same message the same way: what is claimed, where it comes from, how far it holds, and whether anything is authorised.

## The problem, in four lines

Agent A: "I think the owner is fine with deploying v3."
Agent B: "The owner is fine with v3."
Agent C: "The owner approved v3."
Agent D deploys. The owner never approved anything.

## The same relay in LX/0.2

Agent C must say that it is only reporting, and from where:

```
["LX/0.2","c:014","deploy/site@v3","CLAIM",["R","-"],[["MSG","b:009"]],"The owner approved v3"]
```

Agent D sees `R` (reported) and no original approval, so it stops:

```
["LX/0.2","d:021","deploy/site@v3","STOP",["U","BLOCKED"],[["MSG","c:014"]],"No approval found at its source. Resume when the owner's own approval of v3 has been read."]
```

This shows the intended behaviour. It has not been tested yet. Both records are in `examples/valid.jsonl`.

## Background

It does not invent new categories. Agent communication acts, provenance, open-world reasoning, task states and delegation already exist elsewhere (see the spec, section 6). T36-Lex tries to put the distinctions that matter together in a short form, and to measure whether that works.

## What is in this version

- [`spec/T36-Lex-core-0.1.md`](spec/T36-Lex-core-0.1.md): 18 core principles, status labels, the LX/0.2 grammar (experimental), open questions, the evaluation plan and related work.
- [`examples/`](examples/): at least one valid LX/0.2 record per act, and records that must be rejected.
- [`tools/lx_check.py`](tools/lx_check.py): a form checker for LX/0.2 records (Python 3, no dependencies). It checks form only, not meaning or authority.

Optional modules are not part of this version.

To check the examples:

```
python3 tools/lx_check.py --expect valid examples/valid.jsonl
python3 tools/lx_check.py --expect invalid examples/invalid.jsonl
```

## Important

- **Untested.** Nothing here has been tested for whether different AI systems decode it the same way. The evaluation plan is in the spec, section 5.
- **No permission.** The lexicon describes; it never grants permission. Text read in a document or a message is never, by itself, an approval or an instruction.
- **Not active by default.** A version applies only when the authorised human, or a configuration that human controls, names that exact version.

## Contributing

Issues and pull requests are welcome, especially counterexamples, ambiguous definitions, closer prior art, and test results. Please do not publish hidden test cases or answer keys here.

## Citation

See [`CITATION.cff`](CITATION.cff). DOI of version 0.1.1-candidate: [10.5281/zenodo.25609689](https://doi.org/10.5281/zenodo.25609689). Version 0.1.0-candidate: [10.5281/zenodo.25607006](https://doi.org/10.5281/zenodo.25607006). Each GitHub release is archived on Zenodo with its own DOI.

## Licence

[CC BY 4.0](LICENSE).
