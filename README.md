# Python Algorithms & Problem Solving

A structured collection of Python reference implementations covering fundamental problem solving, lists, strings, sorting, searching, matrices, recursion, file handling and graph traversal.

## Getting started

Requires Python 3.10+.

```bash
python -m venv .venv
# Activate the virtual environment before installing dependencies.
# No third-party dependencies required.
python -m unittest discover -s tests -v
```

## Verification

Run the test suite from the repository root:

```bash
python -m unittest discover -s tests -v
```

## Scope

Reference exercises are designed for practice and explanation, not optimized production libraries.

## Activating the virtual environment

After creating `.venv`, run `source .venv/bin/activate` on macOS or Linux.

On Windows PowerShell, run `.venv\Scripts\Activate.ps1`.

Run `deactivate` when finished.

## Upstream

Forked from [raldi-look/Python-Algorithms](https://github.com/raldi-look/Python-Algorithms).


## First occurrence search

`first_occurrence(values, target)` returns the first matching index in a sorted sequence, or -1 if absent. For example, `first_occurrence([1, 2, 2, 3], 2)` returns `1`.
