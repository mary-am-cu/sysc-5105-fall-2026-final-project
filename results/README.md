# Results

Raw outputs for the [quadratic solver](../quadratic-equation-solver/)
and [date converter](../convert-dates/). See the
[GitHub Actions workflow](../.github/workflows/tests.yml) for measurement commands.

| Program | Stage | Technique | Output | Actions run |
|---|---|---|---|---|
| Quadratic solver | Baseline | Pairwise | [mutmut log](quadratic-equation-solver/baseline/combinatorial/mutation-results.txt) | [Mutation job](https://github.com/mary-am-cu/sysc-5105-fall-2026-final-project/actions/runs/45715312972) |
| Quadratic solver | Baseline | Category Partition | [mutmut log](quadratic-equation-solver/baseline/category-partition/mutation-results.txt) | [Mutation job](https://github.com/mary-am-cu/sysc-5105-fall-2026-final-project/actions/runs/45715312972) |
| Quadratic solver | Baseline | Metamorphic | [mutmut log](quadratic-equation-solver/baseline/metamorphic/mutation-results.txt) | [Mutation job](https://github.com/mary-am-cu/sysc-5105-fall-2026-final-project/actions/runs/45715312972) | 
| Quadratic solver | Improved | Pairwise | [mutmut log](quadratic-equation-solver/improved/combinatorial/mutation-results.txt) | [Mutation job](https://github.com/mary-am-cu/sysc-5105-fall-2026-final-project/actions/runs/45903499117) |
| Quadratic solver | Improved | Category Partition | [mutmut log](quadratic-equation-solver/improved/category-partition/mutation-results.txt) | [Mutation job](https://github.com/mary-am-cu/sysc-5105-fall-2026-final-project/actions/runs/45903499117) |
| Quadratic solver | Improved | Metamorphic | [mutmut log](quadratic-equation-solver/improved/metamorphic/mutation-results.txt) | [Mutation job](https://github.com/mary-am-cu/sysc-5105-fall-2026-final-project/actions/runs/45903499117) |
| Quadratic solver | Improved | Combined | [mutmut log](quadratic-equation-solver/improved/combined/mutation-results.txt) | [Mutation job](https://github.com/mary-am-cu/sysc-5105-fall-2026-final-project/actions/runs/48460315194) |
| Date Converter | Baseline | Pairwise | [mutmut log](convert-dates/baseline/combinatorial/mutation-results.txt) | [Mutation job](https://github.com/mary-am-cu/sysc-5105-fall-2026-final-project/actions/runs/45903704945) |
| Date Converter | Baseline | Category Partition | [mutmut log](convert-dates/baseline/category-partition/mutation-results.txt) | [Mutation job](https://github.com/mary-am-cu/sysc-5105-fall-2026-final-project/actions/runs/45903704945) |
| Date Converter | Baseline | Metamorphic | [mutmut log](convert-dates/baseline/metamorphic/mutation-results.txt) | [Mutation job](https://github.com/mary-am-cu/sysc-5105-fall-2026-final-project/actions/runs/45903704945) | 
| Date Converter | Improved | Pairwise | [mutmut log](convert-dates/improved/combinatorial/mutation-results.txt) | [Mutation job](https://github.com/mary-am-cu/sysc-5105-fall-2026-final-project/actions/runs/46316111852) |
| Date Converter | Improved | Category Partition | [mutmut log](convert-dates/improved/category-partition/mutation-results.txt) | [Mutation job](https://github.com/mary-am-cu/sysc-5105-fall-2026-final-project/actions/runs/46316111852) |
| Date Converter | Improved | Metamorphic | [mutmut log](convert-dates/improved/metamorphic/mutation-results.txt) | [Mutation job](https://github.com/mary-am-cu/sysc-5105-fall-2026-final-project/actions/runs/46316111852) |
| Date Converter | Improved | Combined | [mutmut log](convert-dates/improved/combined/mutation-results.txt) | [Mutation job](https://github.com/mary-am-cu/sysc-5105-fall-2026-final-project/actions/runs/48460315194) 
| Quadratic solver | Baseline | Pairwise | [coverage log](quadratic-equation-solver/baseline/combinatorial/coverage-results/) | [Coverage job](https://github.com/mary-am-cu/sysc-5105-fall-2026-final-project/actions/runs/46324397285) |
| Quadratic solver | Baseline | Category Partition | [coverage log](quadratic-equation-solver/baseline/category-partition/coverage-results/) | [Coverage job](https://github.com/mary-am-cu/sysc-5105-fall-2026-final-project/actions/runs/46324397285) |
| Quadratic solver | Baseline | Metamorphic | [coverage log](quadratic-equation-solver/baseline/metamorphic/coverage-results/) | [Coverage job](https://github.com/mary-am-cu/sysc-5105-fall-2026-final-project/actions/runs/46324397285) |
| Quadratic solver | Improved | Combined | [coverage log](quadratic-equation-solver/improved/combined/coverage-results/) | [Coverage job](https://github.com/mary-am-cu/sysc-5105-fall-2026-final-project/actions/runs/48460315194) |
| Date Converter | Baseline | Pairwise | [coverage log](convert-dates/baseline/combinatorial/coverage-results) | [Coverage job](https://github.com/mary-am-cu/sysc-5105-fall-2026-final-project/actions/runs/46996596856) |
| Date Converter | Baseline | Category Partition | [coverage log](convert-dates/baseline/category-partition/coverage-results) | [Coverage job](https://github.com/mary-am-cu/sysc-5105-fall-2026-final-project/actions/runs/46996596856) |
| Date Converter | Baseline | Metamorphic | [coverage log](convert-dates/baseline/metamorphic/coverage-results) | [Coverage job](https://github.com/mary-am-cu/sysc-5105-fall-2026-final-project/actions/runs/46996596856) |
| Date Converter | Improved | Pairwise | [coverage log](convert-dates/improved/combinatorial/coverage-results) | [Coverage job](https://github.com/mary-am-cu/sysc-5105-fall-2026-final-project/actions/runs/47666158450) |
| Date Converter | Improved | Category Partition | [coverage log](convert-dates/improved/category-partition/coverage-results) | [Coverage job](https://github.com/mary-am-cu/sysc-5105-fall-2026-final-project/actions/runs/47666158450) |
| Date Converter | Improved | Metamorphic | [coverage log](convert-dates/improved/metamorphic/coverage-results) | [Coverage job](https://github.com/mary-am-cu/sysc-5105-fall-2026-final-project/actions/runs/47666158450) |
| Date Converter | Improved | Combined | [coverage log](convert-dates/improved/combined/coverage-results) | [Coverage job](https://github.com/mary-am-cu/sysc-5105-fall-2026-final-project/actions/runs/48460315194) |


## Pytest counts and timings

Each CSV row records one measured pytest run. `elapsed_seconds`
is the duration printed in the pytest summary.

| Program | Stage | Technique | Pytest counts and timings |
|---|---|---|---|
| Quadratic solver | Baseline | Pairwise | [CSV](quadratic-equation-solver/baseline/combinatorial/pytest.csv) |
| Quadratic solver | Baseline | Category Partition | [CSV](quadratic-equation-solver/baseline/category-partition/pytest.csv) |
| Quadratic solver | Baseline | Metamorphic | [CSV](quadratic-equation-solver/baseline/metamorphic/pytest.csv) |
| Quadratic solver | Improved | Pairwise | [CSV](quadratic-equation-solver/improved/combinatorial/pytest.csv) |
| Quadratic solver | Improved | Category Partition | [CSV](quadratic-equation-solver/improved/category-partition/pytest.csv) |
| Quadratic solver | Improved | Metamorphic | [CSV](quadratic-equation-solver/improved/metamorphic/pytest.csv) |
| Date Converter | Baseline | Pairwise | [CSV](convert-dates/baseline/combinatorial/pytest.csv) |
| Date Converter | Baseline | Category Partition | [CSV](convert-dates/baseline/category-partition/pytest.csv) |
| Date Converter | Baseline | Metamorphic | [CSV](convert-dates/baseline/metamorphic/pytest.csv) |
| Date Converter | Improved | Pairwise | [CSV](convert-dates/improved/combinatorial/pytest.csv) |
| Date Converter | Improved | Category Partition | [CSV](convert-dates/improved/category-partition/pytest.csv) |
| Date Converter | Improved | Metamorphic | [CSV](convert-dates/improved/metamorphic/pytest.csv) |
| Quadratic solver | Improved | Combined | [CSV](quadratic-equation-solver/improved/combined/pytest.csv) |
| Date Converter | Improved | Combined | [CSV](convert-dates/improved/combined/pytest.csv) |
