# Examples

All records are fictional and grant no permission.

- `valid.jsonl`: at least one valid LX/0.2 record for each of the 10 acts, plus a reproduction (`replay/` scope) and a DIF on two messages that share an id, pointed to by id and content fingerprint.
- `invalid.jsonl`: records that must be rejected by the form check, one reason per line, in this order:
  1. act given as an array
  2. act given as a nested array
  3. scope with two `@`
  4. scope with no `@`
  5. invalid phase for OUT
  6. OUT without REC
  7. DIF with the same locator twice
  8. CLAIM with phase PASS
  9. GO is not an act
  10. act in the wrong case
  11. OBS without a receipt
  12. unknown version
  13. six fields instead of seven

Check them with:

```
python3 tools/lx_check.py --expect valid examples/valid.jsonl
python3 tools/lx_check.py --expect invalid examples/invalid.jsonl
```

The form check does not test meaning or authority. A well-formed fake receipt, or a body that looks like an order, passes the form check and must be stopped by the receiver's meaning and authority check (spec, 3.4).
