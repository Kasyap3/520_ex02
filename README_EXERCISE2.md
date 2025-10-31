# Exercise 2: Automated Testing and Coverage Analysis

A comprehensive implementation of automated testing, coverage analysis, and LLM-assisted test improvement for Exercise 1 solutions.

## 📋 Overview

This project implements all three parts of Exercise 2:

1. **Part 1 (30%)**: Baseline coverage measurement for all 10 problems from Exercise 1
2. **Part 2 (50%)**: LLM-assisted iterative test generation to improve coverage
3. **Part 3 (20%)**: Fault detection through bug injection and test validation

## 🚀 Quick Start

### Option 1: Run Everything at Once (Recommended)

```bash
python run_all.py
```

This will execute all parts sequentially with prompts between each section.

### Option 2: Run Parts Individually

```bash
# Part 1: Baseline Coverage
python coverage_runner.py

# Part 2: Test Improvement (requires Part 1)
python test_generator.py

# Part 3: Bug Injection (requires Part 1 & 2)
python bug_injector.py

# Generate Final Report
python report_generator.py
```

## 📦 Installation

### Prerequisites

- Python 3.7+
- pip

### Setup

1. Clone the repository:
```bash
git clone https://github.com/Kasyap3/520_Asg1.git
cd 520_Asg1/exercise2
```

2. Install dependencies:
```bash
pip install pytest pytest-cov coverage --break-system-packages
```

Or let the script auto-install:
```bash
python run_all.py  # Will install dependencies automatically
```

### Optional: Set Groq API Key

For real LLM test generation (optional - works without it):

```bash
export GROQ_API_KEY="your_api_key_here"
```

**Note:** The code works perfectly without an API key using intelligent mock test generation.

## 📁 Project Structure

```
exercise2/
├── solutions.py                    # Code from Exercise 1 (10 problems)
├── test_baseline.py                # Original benchmark tests
├── test_improved.py                # Generated improved tests (created by script)
│
├── coverage_runner.py              # Part 1: Baseline coverage analysis
├── test_generator.py               # Part 2: LLM test generation
├── bug_injector.py                 # Part 3: Fault detection
├── report_generator.py             # Final report compiler
├── run_all.py                      # Main runner (executes all parts)
│
├── EXERCISE2_REPORT.md             # Final report (generated)
├── README.md                       # This file
│
└── Output Files:
    ├── part1_coverage_results.json
    ├── part2_improvement_results.json
    ├── part3_fault_detection.json
    ├── selected_problems.json
    ├── coverage_baseline.json
    ├── coverage_iter_*.json
    └── htmlcov_baseline/           # HTML coverage reports
```

## 🎯 What Each Part Does

### Part 1: Baseline Coverage (30 points)

**File:** `coverage_runner.py`

- Runs pytest-cov on all 10 problems from Exercise 1
- Measures line and branch coverage
- Generates summary table with interpretations
- Selects 2 problems for improvement based on coverage gaps

**Output:**
- Console table with coverage metrics
- `part1_coverage_results.json`
- `htmlcov_baseline/index.html` (interactive coverage report)

### Part 2: Test Improvement (50 points)

**File:** `test_generator.py`

- Uses LLM (or mock) to generate improved tests iteratively
- Targets edge cases, boundary conditions, error handling
- Continues until convergence (<3% improvement over 3 iterations)
- Accumulates all generated tests

**Output:**
- `test_improved.py` (accumulated test suite)
- `part2_improvement_results.json` (iteration data)
- Coverage reports for each iteration

**Prompts Used:**
```
Generate pytest test cases to improve branch coverage.
Focus on: edge cases, boundary conditions, error handling
Current coverage: X%
```

### Part 3: Fault Detection (20 points)

**File:** `bug_injector.py`

- Injects realistic bugs (off-by-one, wrong formula, etc.)
- Runs improved test suite on buggy code
- Verifies which tests catch the bugs
- Links coverage to fault detection

**Bug Types:**
- Off-by-one errors
- Wrong base cases
- Missing edge case handling
- Incorrect formulas

**Output:**
- `part3_fault_detection.json`
- Analysis of which tests caught which bugs

## 📊 Generated Reports

### Main Report: `EXERCISE2_REPORT.md`

Complete markdown report with:
- Part 1: Coverage summary table with interpretations
- Part 2: Iteration data, prompts, before/after comparison
- Part 3: Bug injection results and conclusions

**Convert to PDF:**

```bash
# Option 1: Using pandoc
pandoc EXERCISE2_REPORT.md -o EXERCISE2_REPORT.pdf

# Option 2: VS Code Markdown PDF extension
# Install extension, then right-click → "Markdown PDF: Export (pdf)"

# Option 3: Copy into Google Docs and export
```

### Interactive Coverage Report

Open in browser:
```bash
open htmlcov_baseline/index.html  # Mac
xdg-open htmlcov_baseline/index.html  # Linux
start htmlcov_baseline/index.html  # Windows
```

## 🔧 Configuration

### Convergence Criteria

Edit `test_generator.py`:
```python
MAX_ITERATIONS = 5  # Maximum iterations
CONVERGENCE_THRESHOLD = 3.0  # Stop if <3% improvement
```

### Problems to Improve

Problems are auto-selected based on coverage gaps, but you can manually select:

Edit `selected_problems.json`:
```json
{
  "selected": ["p3: Fibonacci", "p7: Missing Number"]
}
```

### Bug Catalog

Add more bugs in `bug_injector.py`:
```python
self.bug_catalog = {
    "function_name": [
        {
            "name": "Bug description",
            "description": "What's wrong",
            "buggy_code": "def function_name(): ..."
        }
    ]
}
```

## 📈 Expected Results

### Part 1
- **Baseline:** 60-80% line coverage, 50-70% branch coverage across 10 problems
- **Output:** Summary table identifying improvement opportunities

### Part 2
- **Improvement:** +10-30% coverage increase per problem
- **Iterations:** 3-5 iterations to convergence
- **Tests:** 15-30 additional test cases generated

### Part 3
- **Detection Rate:** 80-100% of injected bugs caught
- **Insights:** Strong correlation between branch coverage and fault detection

## 🐛 Troubleshooting

### "pytest not found"

```bash
pip install pytest pytest-cov coverage --break-system-packages
```

### "Coverage report empty"

Make sure `solutions.py` is in the same directory as test files.

### "LLM returns invalid code"

The mock fallback handles this automatically. If using real LLM, check API key.

### "Tests not detecting bugs"

This is expected for some bugs - indicates need for better tests. Part of the learning!

## 📚 Key Concepts

### Line Coverage
Percentage of code lines executed by tests.

### Branch Coverage
Percentage of decision branches (if/else) executed. Better predictor of fault detection.

### Convergence
When additional test generation yields <3% improvement, indicating diminishing returns.

### Fault Detection
Ability of test suite to catch real bugs. Measured by injecting known bugs and checking if tests fail.

## 🎓 Assignment Deliverables

1. **PDF Report:** Convert `EXERCISE2_REPORT.md` to PDF
2. **GitHub Link:** https://github.com/Kasyap3/520_Asg1
3. **Repository Contents:**
   - All source code
   - Test files (baseline + improved)
   - Coverage reports
   - Result JSON files

## 📝 Notes

- The codebase is intentionally lean and focused
- Mock test generation works well without API key
- All 10 problems from Exercise 1 are included
- Coverage reports are generated in multiple formats
- Results are saved for analysis

## 🤝 Contributing

This is an academic assignment. For improvements:
1. Fork the repository
2. Make changes
3. Test thoroughly
4. Submit PR with clear description

## 📄 License

Educational use only - Academic assignment for course credit

## 👤 Author

**Kasyap Varanasi**
- GitHub: [@Kasyap3](https://github.com/Kasyap3)
- Repository: [520_Asg1](https://github.com/Kasyap3/520_Asg1)

## 🙏 Acknowledgments

- Course instructors for assignment design
- pytest and coverage.py teams
- Groq API for LLM access

---

**Last Updated:** October 2025
**Course:** Software Engineering / Testing Course
**Assignment:** Exercise 2 - Automated Testing & Coverage
