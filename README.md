# Road to CSES

![Language](https://img.shields.io/badge/Language-Python%203-3776AB?style=flat-square&logo=python&logoColor=white)
![Problem Set](https://img.shields.io/badge/Problem%20Set-CSES-1f6feb?style=flat-square)
![Solved](https://img.shields.io/badge/Solved-11-2ea44f?style=flat-square)

Personal Python solutions to the [CSES Problem Set](https://cses.fi/problemset/), organized in CSES list order.

---

## Progress Overview

| # | Category | Solved | Folder |
| - | -------- | :----: | ------ |
| 01 | Introductory Problems | 11 | [01_introductory_problems](./01_introductory_problems) |
| 02 | Sorting and Searching | 0 | [02_sorting_and_searching](./02_sorting_and_searching) |
| 03 | Dynamic Programming | 0 | [03_dynamic_programming](./03_dynamic_programming) |
| 04 | Graph Algorithms | 0 | [04_graph_algorithms](./04_graph_algorithms) |
| 05 | Range Queries | 0 | [05_range_queries](./05_range_queries) |
| 06 | Tree Algorithms | 0 | [06_tree_algorithms](./06_tree_algorithms) |
| 07 | Mathematics | 0 | [07_mathematics](./07_mathematics) |
| 08 | String Algorithms | 0 | [08_string_algorithms](./08_string_algorithms) |
| 09 | Geometry | 0 | [09_geometry](./09_geometry) |
| 10 | Advanced Techniques | 0 | [10_advanced_techniques](./10_advanced_techniques) |
| 11 | Additional Problems | 0 | [11_additional_problems](./11_additional_problems) |
| | **Total** | **11** | |

---

## Solved Problems

<details open>
<summary><strong>01. Introductory Problems (11)</strong></summary>

| # | Problem | Solution |
| - | ------- | -------- |
| 01 | Weird Algorithm | [01_weird_algorithm.py](./01_introductory_problems/01_weird_algorithm.py) |
| 02 | Missing Number | [02_missing_number.py](./01_introductory_problems/02_missing_number.py) |
| 03 | Repetitions | [03_repetitions.py](./01_introductory_problems/03_repetitions.py) |
| 04 | Increasing Array | [04_increasing_array.py](./01_introductory_problems/04_increasing_array.py) |
| 05 | Permutations | [05_repetitions.py](./01_introductory_problems/05_repetitions.py) |
| 06 | Number Spiral | [06_number_spiral.py](./01_introductory_problems/06_number_spiral.py) |
| 07 | Two Knights | [07_two_knights.py](./01_introductory_problems/07_two_knights.py) |
| 08 | Two Sets | [08_two_sets.py](./01_introductory_problems/08_two_sets.py) |
| 09 | Bit Strings | [09_bit strings.py](./01_introductory_problems/09_bit%20strings.py) |
| 10 | Trailing Zeroes | [10_trailing_zeroes.py](./01_introductory_problems/10_trailing_zeroes.py) |
| 11 | Coin Piles | [11_coin_piles.py](./01_introductory_problems/11_coin_piles.py) |

</details>

---

## Repository Structure

Each category folder is numbered in CSES list order, and solutions inside each folder are prefixed by their 2-digit position in that category's list (e.g., `01_weird_algorithm.py`, `02_missing_number.py`).

```text
road-to-cses/
├── .gitignore
├── README.md
├── template.py
├── 01_introductory_problems/
├── 02_sorting_and_searching/
├── 03_dynamic_programming/
├── 04_graph_algorithms/
├── 05_range_queries/
├── 06_tree_algorithms/
├── 07_mathematics/
├── 08_string_algorithms/
├── 09_geometry/
├── 10_advanced_techniques/
└── 11_additional_problems/
```

---

## Local Workflow

1. Copy `template.py` into the target category folder as `<##>_<problem_name>.py`.
2. Test locally against sample input (`input.txt` is gitignored):
   ```powershell
   Get-Content input.txt | python 01_introductory_problems/01_weird_algorithm.py
   ```
3. Submit to CSES (prefer **PyPy3** when available for tighter time limits).
4. Once **ACCEPTED**, update `README.md`, then commit and push:
   ```powershell
   git add <solution_file> README.md
   git commit -m "solve(intro): 01 Weird Algorithm"
   git push
   ```
