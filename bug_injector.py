"""
Part 3: Fault Detection Check
Inject bugs and verify tests catch them
"""

import subprocess
import json
import shutil
from typing import Dict, List


class BugInjector:
    """Injects realistic bugs and tests detection"""
    
    def __init__(self):
        self.bug_catalog = {
            "two_sum": [
                {
                    "name": "Off-by-one in return",
                    "description": "Returns wrong indices (i+1 instead of i)",
                    "buggy_code": """def two_sum(nums, target):
    num_dict = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in num_dict:
            return [num_dict[complement]+1, i+1]  # BUG: Off-by-one
        num_dict[num] = i
    return []"""
                },
                {
                    "name": "Missing result handling",
                    "description": "Returns None instead of empty list",
                    "buggy_code": """def two_sum(nums, target):
    num_dict = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in num_dict:
            return [num_dict[complement], i]
        num_dict[num] = i
    return None  # BUG: Should return []"""
                }
            ],
            "fibonacci": [
                {
                    "name": "Off-by-one in loop",
                    "description": "Loop range incorrect",
                    "buggy_code": """def fibonacci(n):
    if n == 0:
        return 0
    if n == 1:
        return 1
    a, b = 0, 1
    for _ in range(2, n):  # BUG: Should be range(2, n+1)
        a, b = b, a + b
    return b"""
                },
                {
                    "name": "Wrong base case",
                    "description": "Returns 0 for n=1 instead of 1",
                    "buggy_code": """def fibonacci(n):
    if n == 0:
        return 0
    if n == 1:
        return 0  # BUG: Should return 1
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b"""
                }
            ],
            "is_palindrome": [
                {
                    "name": "Case sensitivity bug",
                    "description": "Doesn't handle case properly",
                    "buggy_code": """def is_palindrome(s):
    s = ''.join(c for c in s if c.isalnum())  # BUG: Missing .lower()
    return s == s[::-1]"""
                }
            ],
            "find_missing": [
                {
                    "name": "Wrong formula",
                    "description": "Uses n+1 instead of n",
                    "buggy_code": """def find_missing(nums):
    n = len(nums) + 1  # BUG: Should be len(nums)
    expected_sum = n * (n + 1) // 2
    actual_sum = sum(nums)
    return expected_sum - actual_sum"""
                }
            ],
            "longest_substring": [
                {
                    "name": "Empty string handling",
                    "description": "Missing empty string check",
                    "buggy_code": """def longest_substring(s):
    # BUG: Missing empty string check
    left = 0
    max_length = 0
    char_set = set()
    for right in range(len(s)):
        while s[right] in char_set:
            char_set.remove(s[left])
            left += 1
        char_set.add(s[right])
        max_length = max(max_length, right - left + 1)
    return max_length"""
                }
            ]
        }
    
    def inject_bug(self, function_name: str, bug_index: int = 0) -> Dict:
        """Inject a specific bug into solutions.py"""
        
        if function_name not in self.bug_catalog:
            return {"error": "Function not in bug catalog"}
        
        bugs = self.bug_catalog[function_name]
        if bug_index >= len(bugs):
            bug_index = 0
        
        bug_info = bugs[bug_index]
        
        print(f"\nInjecting bug: {bug_info['name']}")
        print(f"Description: {bug_info['description']}")
        
        # Backup original
        shutil.copy("solutions.py", "solutions_backup.py")
        
        # Read original
        with open("solutions.py", 'r') as f:
            content = f.read()
        
        # Find and replace function
        import re
        pattern = rf'def {function_name}\([^)]*\):.*?(?=\ndef |\Z)'
        
        # Use the buggy code
        buggy_content = re.sub(pattern, bug_info['buggy_code'], content, flags=re.DOTALL)
        
        # Write buggy version
        with open("solutions.py", 'w') as f:
            f.write(buggy_content)
        
        return bug_info
    
    def restore_original(self):
        """Restore original solutions.py"""
        try:
            shutil.copy("solutions_backup.py", "solutions.py")
            print("✓ Restored original solutions.py")
        except FileNotFoundError:
            print("Warning: No backup found")
    
    def run_tests_on_buggy_code(self, test_file: str = "test_improved.py") -> Dict:
        """Run tests on buggy code and see if they catch the bug"""
        
        print("\nRunning tests on buggy code...")
        
        cmd = [
            "python", "-m", "pytest",
            test_file,
            "-v", "--tb=short"
        ]
        
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        # Parse results
        passed = result.stdout.count(" PASSED")
        failed = result.stdout.count(" FAILED")
        
        # Extract failed test names
        import re
        failed_tests = re.findall(r'FAILED (.*?) -', result.stdout)
        
        detected = failed > 0
        
        return {
            'detected': detected,
            'passed': passed,
            'failed': failed,
            'failed_tests': failed_tests,
            'output': result.stdout
        }
    
    def analyze_bug_detection(self, function_name: str, problem_name: str) -> Dict:
        """Complete bug injection and detection analysis"""
        
        print(f"\n{'='*80}")
        print(f"BUG DETECTION ANALYSIS: {problem_name}")
        print(f"{'='*80}")
        
        # Inject bug
        bug_info = self.inject_bug(function_name)
        
        if "error" in bug_info:
            print(f"Error: {bug_info['error']}")
            return {}
        
        # Run tests
        test_results = self.run_tests_on_buggy_code()
        
        # Restore original
        self.restore_original()
        
        # Analysis
        print(f"\n--- Results ---")
        print(f"Bug Detected: {'✓ YES' if test_results['detected'] else '✗ NO'}")
        print(f"Tests Failed: {test_results['failed']}")
        print(f"Tests Passed: {test_results['passed']}")
        
        if test_results['detected']:
            print(f"\nFailed Tests (caught the bug):")
            for test in test_results['failed_tests'][:5]:
                print(f"  - {test}")
        else:
            print("\n⚠ Warning: Bug was NOT detected by tests!")
        
        # Link to coverage
        conclusion = self._generate_conclusion(bug_info, test_results)
        print(f"\n--- Conclusion ---")
        print(conclusion)
        
        return {
            'problem': problem_name,
            'function': function_name,
            'bug_injected': bug_info['name'],
            'bug_description': bug_info['description'],
            'detected': test_results['detected'],
            'failed_tests_count': test_results['failed'],
            'failed_tests': test_results['failed_tests'],
            'conclusion': conclusion
        }
    
    def _generate_conclusion(self, bug_info: Dict, test_results: Dict) -> str:
        """Generate conclusion linking coverage to fault detection"""
        
        if test_results['detected']:
            return f"""The improved test suite successfully caught the bug "{bug_info['name']}". 
This demonstrates that increased branch coverage directly correlates with fault detection. 
The specific bug ('{bug_info['description']}') was exposed by tests that exercised 
the affected code path. Without comprehensive test coverage of edge cases and boundary 
conditions, this bug would have remained undetected."""
        else:
            return f"""The bug "{bug_info['name']}" was NOT detected, indicating gaps in test coverage. 
This shows that even with improved tests, certain code paths or edge cases may still be 
untested. The bug ('{bug_info['description']}') requires additional test cases that 
specifically target this behavior. This demonstrates the limitation that high coverage 
percentages don't always guarantee fault detection - test quality matters as much as quantity."""


def main():
    """Run Part 3: Fault Detection"""
    
    print("="*80)
    print("PART 3: FAULT DETECTION CHECK")
    print("="*80)
    
    # Load selected problems
    try:
        with open("selected_problems.json", 'r') as f:
            selected = json.load(f)['selected']
    except FileNotFoundError:
        print("Error: Run coverage_runner.py and test_generator.py first")
        return
    
    # Map problems to functions
    problem_to_function = {
        "p1: Two Sum": "two_sum",
        "p2: Palindrome": "is_palindrome",
        "p3: Fibonacci": "fibonacci",
        "p7: Missing Number": "find_missing",
        "p8: Longest Substring": "longest_substring"
    }
    
    injector = BugInjector()
    results = []
    
    for problem in selected[:2]:
        function_name = problem_to_function.get(problem)
        if function_name:
            result = injector.analyze_bug_detection(function_name, problem)
            if result:
                results.append(result)
    
    # Save results
    with open("part3_fault_detection.json", 'w') as f:
        json.dump({
            'bug_detection_results': results,
            'summary': {
                'bugs_detected': sum(1 for r in results if r['detected']),
                'total_bugs': len(results)
            }
        }, f, indent=2)
    
    print("\n" + "="*80)
    print("PART 3 COMPLETE")
    print("="*80)
    print(f"✓ Tested {len(results)} bug injections")
    print(f"✓ Bugs detected: {sum(1 for r in results if r['detected'])}/{len(results)}")
    print(f"✓ Results saved to part3_fault_detection.json")
    print(f"\nNext: Run 'python report_generator.py' to create final report")


if __name__ == "__main__":
    main()
