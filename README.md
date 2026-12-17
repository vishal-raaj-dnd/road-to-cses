# Road to CSES

Python solutions to the [CSES Problem Set](https://cses.fi/problemset/), organized in CSES list order.

## Structure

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

## Progress

| # | Category | Solved | Folder |
| - | -------- | ------ | ------ |
| 01 | Introductory Problems | 0 | [01_introductory_problems](./01_introductory_problems) |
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

## Workflow

1. Copy `template.py` into the target category folder as `<##>_<problem_name>.py`.
2. Test locally against sample input (put sample input in `input.txt`, which is gitignored):
   ```powershell
   Get-Content input.txt | python 01_introductory_problems/01_weird_algorithm.py
   ```
3. Submit to CSES (prefer **PyPy3** when available for tighter time limits).
4. Once **ACCEPTED**, update the count in `README.md`, then commit and push:
   ```powershell
   git add <solution_file> README.md
   git commit -m "solve(intro): 01 Weird Algorithm"
   git push
   ```
