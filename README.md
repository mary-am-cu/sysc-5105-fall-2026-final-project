## Programs under test

| Program | What it does | Original source | Project files |
|---|---|---|---|
| Quadratic Equation Solver | Calculates real, repeated, and complex roots and rejects a zero leading coefficient. | [Original GitHub repository](https://github.com/kik369/quadratic-equation-solver/blob/main/quadratic.py) | [quadratic-equation-solver](quadratic-equation-solver/) |
| Date Converter | Parses and formats dates and times using different representations. | [Original GitHub repository](https://github.com/stestagg/dateformat) | [convert-dates](convert-dates/) |

Both programs were evaluated using combinatorial, category-partition,
and metamorphic testing and are located under each program's `tests/` folder.

## Results

The [`results/`](results/) directory contains the recorded outputs
used in the report. Files are organized by program, stage, and technique.

- **Baseline** contains outputs from before the test improvements.
- **Improved** contains outputs from after the test improvements.
- **Combined** contains outputs from running all three techniques together.

The [README.md](results/README.md) file under this directory identifies the commit and GitHub
Actions run associated with each recorded output.

Mutation outputs include the number of mutants killed, survived, and
reported as `No tests`, along with the available mutant IDs and statuses.
