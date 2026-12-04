# PR 18: Remove the Client Revenue Figure

Status: done

Branch: `fix/drop-client-revenue-figure`

## Goal

The resume page and the resume PDF do not show the "$1M+" order volume of ChemInventory. The figure discloses the revenue of a client.

## Context

`data/experiences.json` held "$1M+" in the ChemInventory bullet (`text` and `resume`). The resume page, the PDF and `docs/all-experiences.md` showed it.

## Implementation Checklist

### Tier 1 — Quick wins

- [x] Remove the figure from both strings of the bullet in `data/experiences.json`; run `make sync`
- [x] Remove the "$1M+" example from `docs/development.md` and from the fixtures in `tests/test_lib_resume.py`

### Tier 2 — Integration

- [x] `tests/test_record_privacy.py`: fails when any string in the record states a money amount

## Smoke Tests

- [x] `/resume.html` → the ChemInventory bullet has no money amount
- [x] `/resume.pdf` → the ChemInventory bullet has no money amount

## Product Decisions

- The record states no money amounts. A test enforces this.

## Scope

- The ChemInventory bullet, its docs example and test fixtures, a new check.

## Non-Goals

- Other wording changes.

## Related Docs

- [PR 16](./16-resume-styled.md)
