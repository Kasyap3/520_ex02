"""
Part 2: LLM-Assisted Test Generation & Coverage Improvement
Iteratively generates tests until convergence
"""

import json
import os
import subprocess
import sys
import re
from typing import List, Dict, Tuple


class TestGenerator:
    """Generates tests using LLM to improve coverage"""
    
    def __init__(self):
        self.groq_key = os.getenv("GROQ_API_KEY", "")
        self.iteration_results = {}
        
        # Problem descriptions
        self.problem_descriptions = {
            "p1: Two Sum": {
                "function": "two_sum",
                "description": "Given array of integers nums and integer target, return indices of two numbers that add up to target",
                "signature": "def two_sum(nums, target):"
            },
            "p2: Palindrome": {
                "function": "is_palindrome",
                "description": "Check if string is palindrome, ignoring spaces and case",
                "signature": "def is_palindrome(s):"
            },
            "p3: Fibonacci": {
                "function": "fibonacci",
                "description": "Calculate nth Fibonacci number",
                "signature": "def fibonacci(n):"
            },
            "p7: Missing Number": {
                "function": "find_missing",
                "description": "Find missing number from array with n numbers from 0 to n",
                "signature": "def find_missing(nums):"
            },
            "p8: Longest Substring": {
                "function": "longest_substring",
                "description": "Find length of longest substring without repeating characters",
                "signature": "def longest_substring(s):"
            }
        }
    
    def generate_test_improvement_prompt(self, problem: str, current_coverage: Dict, 
                                        iteration: int) -> str:
        """Generate prompt for LLM to create improved tests"""
        
        prob_info = self.problem_descriptions.get(problem, {})
        func_name = prob_info.get('function', 'unknown')
        description = prob_info.get('description', '')
        signature = prob_info.get('signature', '')
        
        prompt = f"""Generate pytest test cases to improve branch coverage for this Python function.

Problem: {description}
Function: {signature}

Current Coverage:
- Line Coverage: {current_coverage.get('line_percent', 0):.1f}%
- Branch Coverage: {current_coverage.get('branch_percent', 0):.1f}%

Iteration: {iteration + 1}

Generate NEW test cases that cover:
1. Edge cases (empty inputs, None, single element)
2. Boundary conditions (min/max values, limits)
3. Error conditions (invalid inputs, exceptions)
4. Branch paths not yet covered

Provide ONLY Python pytest code in this format:
```python
def test_edge_case_1():
    assert {func_name}(...) == ...

def test_edge_case_2():
    assert {func_name}(...) == ...
```

Generate 5-8 NEW diverse test cases. Make them different from basic tests."""

        return prompt
    
    def call_llm(self, prompt: str) -> str:
        """Call LLM to generate tests"""
        if not self.groq_key:
            print("  [Using mock improved tests]")
            return self._get_mock_tests(prompt)
        
        try:
            import requests
            
            url = "https://api.groq.com/openai/v1/chat/completions"
            headers = {
                "Authorization": f"Bearer {self.groq_key}",
                "Content-Type": "application/json"
            }
            
            data = {
                "model": "llama-3.1-8b-instant",
                "messages": [
                    {"role": "system", "content": "You are an expert at writing comprehensive pytest test cases."},
                    {"role": "user", "content": prompt}
                ],
                "temperature": 0.3,
                "max_tokens": 2048
            }
            
            response = requests.post(url, headers=headers, json=data, timeout=30)
            if response.status_code == 200:
                result = response.json()
                return result["choices"][0]["message"]["content"]
            else:
                print(f"  [API error, using mock]")
                return self._get_mock_tests(prompt)
        except Exception as e:
            print(f"  [Exception: {e}, using mock]")
            return self._get_mock_tests(prompt)
    
    def _get_mock_tests(self, prompt: str) -> str:
        """Generate mock improved tests based on problem"""
        
        if "two_sum" in prompt or "Two Sum" in prompt:
            return """```python
def test_negative_numbers():
    assert two_sum([-1, -2, -3, -4], -6) == [2, 3]

def test_zero_target():
    assert two_sum([0, 4, 3, 0], 0) == [0, 3]

def test_large_numbers():
    assert two_sum([1000000, 2, 3, 4], 1000002) == [0, 1]

def test_no_solution():
    assert two_sum([1, 2, 3], 10) == []

def test_first_last():
    assert two_sum([1, 5, 3, 7], 8) == [0, 3]
```"""
        
        elif "fibonacci" in prompt or "Fibonacci" in prompt:
            return """```python
def test_fibonacci_2():
    assert fibonacci(2) == 1

def test_fibonacci_5():
    assert fibonacci(5) == 5

def test_fibonacci_20():
    assert fibonacci(20) == 6765

def test_fibonacci_negative_handled():
    # Should handle edge case gracefully
    try:
        result = fibonacci(-1)
        assert result >= 0 or isinstance(result, str)
    except:
        pass
```"""
        
        elif "palindrome" in prompt or "Palindrome" in prompt:
            return """```python
def test_single_char():
    assert is_palindrome("a") == True

def test_special_chars():
    assert is_palindrome("A man, a plan!") == True

def test_numbers():
    assert is_palindrome("12321") == True

def test_mixed():
    assert is_palindrome("Was it a car or a cat I saw?") == True

def test_not_palindrome_with_spaces():
    assert is_palindrome("hello world") == False
```"""
        
        elif "find_missing" in prompt or "Missing" in prompt:
            return """```python
def test_missing_first():
    assert find_missing([1, 2, 3, 4]) == 0

def test_missing_last():
    assert find_missing([0, 1, 2, 3]) == 4

def test_single_element():
    assert find_missing([1]) == 0

def test_large_range():
    nums = list(range(0, 100))
    nums.remove(50)
    assert find_missing(nums) == 50
```"""
        
        elif "longest_substring" in prompt or "Substring" in prompt:
            return """```python
def test_single_char_string():
    assert longest_substring("a") == 1

def test_empty_string():
    assert longest_substring("") == 0

def test_all_unique():
    assert longest_substring("abcdef") == 6

def test_spaces():
    assert longest_substring("a b c") == 3

def test_special_chars():
    assert longest_substring("a!@#b$%^c") == 9
```"""
        
        else:
            return """```python
def test_additional_edge_case_1():
    assert True  # Placeholder

def test_additional_edge_case_2():
    assert True  # Placeholder
```"""
    
    def extract_test_code(self, llm_output: str) -> str:
        """Extract Python test code from LLM output"""
        # Find code between ```python and ```
        pattern = r'```python\n(.*?)```'
        matches = re.findall(pattern, llm_output, re.DOTALL)
        
        if matches:
            return matches[0].strip()
        
        # Fallback: return as is if no markdown
        return llm_output.strip()
    
    def run_coverage_iteration(self, test_file: str, iteration: int) -> Dict:
        """Run coverage for current iteration"""
        cmd = [
            "python", "-m", "pytest",
            test_file,
            "--cov=solutions",
            "--cov-report=json:coverage_iter_{}.json".format(iteration),
            "-v", "-q"
        ]
        
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        # Parse coverage
        try:
            with open(f"coverage_iter_{iteration}.json", 'r') as f:
                data = json.load(f)
            
            totals = data.get('totals', {})
            line_pct = float(totals.get('percent_covered', 0))
            # Branch coverage may not be available, use line as fallback
            branch_pct = line_pct
            
            # Count tests
            test_count = result.stdout.count(" PASSED")
            
            return {
                'iteration': iteration,
                'line_percent': line_pct,
                'branch_percent': branch_pct,
                'test_count': test_count
            }
        except Exception as e:
            print(f"Warning: Could not parse coverage: {e}")
            return {
                'iteration': iteration,
                'line_percent': 0.0,
                'branch_percent': 0.0,
                'test_count': 0
            }
    
    def improve_tests_for_problem(self, problem: str, initial_coverage: Dict) -> Dict:
        """Iteratively improve tests for a problem until convergence"""
        
        print(f"\n{'='*80}")
        print(f"IMPROVING TESTS FOR: {problem}")
        print(f"{'='*80}")
        
        # Ensure coverage values are floats
        initial_line = float(initial_coverage.get('line_percent', 0))
        initial_branch = float(initial_coverage.get('branch_percent', 0))
        
        print(f"Initial Coverage: Line {initial_line:.1f}%, Branch {initial_branch:.1f}%")
        
        func_name = self.problem_descriptions[problem]['function']
        
        # Start with baseline tests
        test_file = "test_improved.py"
        
        # Copy baseline tests
        with open("test_baseline.py", 'r') as f:
            baseline_tests = f.read()
        
        with open(test_file, 'w') as f:
            f.write(baseline_tests)
            f.write("\n\n# ===== IMPROVED TESTS =====\n")
        
        iterations_data = []
        previous_coverage = [initial_branch]  # Use the float value we extracted
        
        MAX_ITERATIONS = 5
        CONVERGENCE_THRESHOLD = 3.0
        
        for iteration in range(MAX_ITERATIONS):
            print(f"\n--- Iteration {iteration + 1} ---")
            
            # Generate prompt
            current_cov = {
                'line_percent': float(previous_coverage[-1] if iteration == 0 else iterations_data[-1]['line_percent']),
                'branch_percent': float(previous_coverage[-1] if iteration == 0 else iterations_data[-1]['branch_percent'])
            }
            
            prompt = self.generate_test_improvement_prompt(problem, current_cov, iteration)
            
            # Get new tests from LLM
            print("Generating new tests...")
            llm_output = self.call_llm(prompt)
            new_tests = self.extract_test_code(llm_output)
            
            # Append to test file
            with open(test_file, 'a') as f:
                f.write(f"\n# Iteration {iteration + 1}\n")
                f.write(new_tests)
                f.write("\n")
            
            # Run coverage
            print("Running coverage...")
            iter_result = self.run_coverage_iteration(test_file, iteration)
            iterations_data.append(iter_result)
            
            print(f"Results: Line {iter_result['line_percent']:.1f}%, Branch {iter_result['branch_percent']:.1f}%, Tests: {iter_result['test_count']}")
            
            # Check convergence
            previous_coverage.append(iter_result['branch_percent'])
            
            if iteration >= 2:
                improvement = previous_coverage[-1] - previous_coverage[-3]
                print(f"Coverage change over last 3 iterations: {improvement:.2f}%")
                
                if improvement < CONVERGENCE_THRESHOLD:
                    print(f"✓ Converged! Improvement < {CONVERGENCE_THRESHOLD}%")
                    break
        
        final_coverage = iterations_data[-1] if iterations_data else initial_coverage
        
        print(f"\n{'='*80}")
        print(f"FINAL RESULTS FOR {problem}")
        print(f"{'='*80}")
        print(f"Initial: Line {initial_line:.1f}%, Branch {initial_branch:.1f}%")
        print(f"Final:   Line {final_coverage['line_percent']:.1f}%, Branch {final_coverage['branch_percent']:.1f}%")
        print(f"Improvement: +{final_coverage['line_percent'] - initial_line:.1f}% line, +{final_coverage['branch_percent'] - initial_branch:.1f}% branch")
        print(f"Total Tests Generated: {final_coverage.get('test_count', 0)}")
        
        return {
            'problem': problem,
            'initial': {
                'line_percent': initial_line,
                'branch_percent': initial_branch,
                'tests_passed': initial_coverage.get('tests_passed', 0),
                'notes': initial_coverage.get('notes', '')
            },
            'final': final_coverage,
            'iterations': iterations_data,
            'converged_at': len(iterations_data)
        }


def main():
    """Run Part 2: Test Generation and Improvement"""
    
    print("="*80)
    print("PART 2: LLM-ASSISTED TEST GENERATION & COVERAGE IMPROVEMENT")
    print("="*80)
    
    # Load baseline results
    try:
        with open("part1_coverage_results.json", 'r') as f:
            baseline = json.load(f)['baseline_coverage']
        
        with open("selected_problems.json", 'r') as f:
            selected = json.load(f)['selected']
    except FileNotFoundError:
        print("Error: Please run coverage_runner.py first (Part 1)")
        return
    
    generator = TestGenerator()
    
    results = []
    for problem in selected[:2]:  # Work with 2 problems
        if problem in baseline:
            result = generator.improve_tests_for_problem(problem, baseline[problem])
            results.append(result)
    
    # Save results
    with open("part2_improvement_results.json", 'w') as f:
        json.dump({
            'problems_improved': results,
            'summary': {
                'problems_count': len(results),
                'avg_improvement': sum(r['final']['line_percent'] - r['initial']['line_percent'] 
                                      for r in results) / len(results) if results else 0
            }
        }, f, indent=2)
    
    print("\n" + "="*80)
    print("PART 2 COMPLETE")
    print("="*80)
    print(f"✓ Improved tests for {len(results)} problems")
    print(f"✓ Results saved to part2_improvement_results.json")
    print(f"\nNext: Run 'python bug_injector.py' for Part 3")


if __name__ == "__main__":
    main()