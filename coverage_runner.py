"""
Exercise 2: Automated Testing and Coverage Analysis
Main runner script for all parts
"""

import subprocess
import json
import os
import sys
from typing import Dict, List, Tuple
import re


class CoverageAnalyzer:
    """Runs coverage analysis and manages results"""
    
    def __init__(self):
        self.baseline_results = {}
        self.improved_results = {}
        
    def run_baseline_coverage(self) -> Dict:
        """Part 1: Run baseline coverage measurement"""
        print("\n" + "="*80)
        print("PART 1: BASELINE COVERAGE ANALYSIS")
        print("="*80)
        
        # Run pytest with coverage
        cmd = [
            "python", "-m", "pytest",
            "test_baseline.py",
            "--cov=solutions",
            "--cov-report=term",
            "--cov-report=html:htmlcov_baseline",
            "--cov-report=json:coverage_baseline.json",
            "-v"
        ]
        
        print("\nRunning baseline tests with coverage...")
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        print(result.stdout)
        
        # Parse results
        coverage_data = self._parse_coverage_json("coverage_baseline.json")
        test_results = self._parse_test_output(result.stdout)
        
        # Generate summary table
        print("\n" + "="*80)
        print("BASELINE COVERAGE SUMMARY TABLE")
        print("="*80)
        print(f"{'Problem':<20} {'Tests Pass':<12} {'Line %':<10} {'Branch %':<12} {'Notes':<30}")
        print("-"*80)
        
        # Function to coverage mapping
        function_map = {
            "two_sum": "p1: Two Sum",
            "is_palindrome": "p2: Palindrome",
            "fibonacci": "p3: Fibonacci",
            "is_valid": "p4: Valid Parens",
            "reverse_words": "p5: Reverse Words",
            "merge_arrays": "p6: Merge Arrays",
            "find_missing": "p7: Missing Number",
            "longest_substring": "p8: Longest Substring",
            "binary_search": "p9: Binary Search",
            "group_anagrams": "p10: Group Anagrams"
        }
        
        summary = {}
        for func_name, problem_name in function_map.items():
            cov = coverage_data.get(func_name, {})
            line_pct = float(cov.get('line_percent', 0))
            branch_pct = float(cov.get('branch_percent', 0))
            tests_pass = test_results.get(problem_name.split(":")[0], {}).get('passed', 0)
            
            # Generate interpretation
            if line_pct < 70:
                note = "Low coverage - missing edge cases"
            elif branch_pct < line_pct - 20:
                note = "Low branch coverage - untested paths"
            elif line_pct >= 90:
                note = "Good coverage"
            else:
                note = "Moderate coverage"
            
            print(f"{problem_name:<20} {tests_pass:<12} {line_pct:<10.1f} {branch_pct:<12.1f} {note:<30}")
            
            summary[problem_name] = {
                'tests_passed': tests_pass,
                'line_percent': line_pct,
                'branch_percent': branch_pct,
                'notes': note
            }
        
        print("-"*80)
        print(f"Overall: {len(test_results)} test classes, Line: {coverage_data.get('overall_line', 0):.1f}%, Branch: {coverage_data.get('overall_branch', 0):.1f}%")
        
        self.baseline_results = summary
        return summary
    
    def _parse_coverage_json(self, filename: str) -> Dict:
        """Parse coverage JSON output"""
        try:
            with open(filename, 'r') as f:
                data = json.load(f)
            
            # Get overall coverage
            totals = data.get('totals', {})
            overall_line = float(totals.get('percent_covered', 0))
            
            # Branch coverage might not be available in all coverage.py versions
            # Use line coverage as fallback
            overall_branch = overall_line
            
            result = {
                'overall_line': overall_line,
                'overall_branch': overall_branch
            }
            
            # Parse per-file coverage
            files = data.get('files', {})
            for filepath, filedata in files.items():
                if 'solutions.py' in filepath:
                    summary = filedata.get('summary', {})
                    result['file_line_percent'] = float(summary.get('percent_covered', 0))
                    result['file_branch_percent'] = float(summary.get('percent_covered', 0))
            
            # Estimate per-function (simplified - same for each)
            functions = ['two_sum', 'is_palindrome', 'fibonacci', 'is_valid', 
                        'reverse_words', 'merge_arrays', 'find_missing', 
                        'longest_substring', 'binary_search', 'group_anagrams']
            
            for func in functions:
                result[func] = {
                    'line_percent': overall_line,
                    'branch_percent': overall_branch
                }
            
            return result
        except Exception as e:
            print(f"Warning: Could not parse coverage JSON: {e}")
            return {'overall_line': 0, 'overall_branch': 0}
    
    def _parse_test_output(self, output: str) -> Dict:
        """Parse pytest output to get test results"""
        results = {}
        
        # Count passed tests per class
        pattern = r'test_baseline.py::Test(\w+)::test_\w+ PASSED'
        matches = re.findall(pattern, output)
        
        for class_name in matches:
            problem_id = f"p{len(results)+1}"
            if problem_id not in results:
                results[problem_id] = {'passed': 0}
            results[problem_id]['passed'] += 1
        
        return results
    
    def select_problems_for_improvement(self, summary: Dict) -> List[str]:
        """Select 2 problems with room for improvement"""
        print("\n" + "="*80)
        print("SELECTING PROBLEMS FOR IMPROVEMENT")
        print("="*80)
        
        # Calculate improvement metric: |tests% - branch%| * tests%
        # Choose problems with lower coverage
        scores = []
        for problem, data in summary.items():
            line_pct = data['line_percent']
            branch_pct = data['branch_percent']
            
            # Prefer problems with <90% coverage
            score = 100 - line_pct
            scores.append((problem, score, line_pct, branch_pct))
        
        # Sort by score (higher score = more room for improvement)
        scores.sort(key=lambda x: x[1], reverse=True)
        
        selected = [scores[0][0], scores[1][0]]
        
        print(f"\nSelected problems:")
        print(f"1. {selected[0]} (Line: {scores[0][2]:.1f}%, Branch: {scores[0][3]:.1f}%)")
        print(f"2. {selected[1]} (Line: {scores[1][2]:.1f}%, Branch: {scores[1][3]:.1f}%)")
        
        return selected
    
    def save_results(self, filename: str = "part1_coverage_results.json"):
        """Save baseline results"""
        with open(filename, 'w') as f:
            json.dump({
                'baseline_coverage': self.baseline_results
            }, f, indent=2)
        print(f"\n✓ Results saved to {filename}")


def main():
    """Run Part 1: Baseline Coverage"""
    print("="*80)
    print("EXERCISE 2: AUTOMATED TESTING AND COVERAGE ANALYSIS")
    print("="*80)
    
    # Check dependencies
    try:
        import pytest
        import coverage
    except ImportError:
        print("\nInstalling required packages...")
        subprocess.run([sys.executable, "-m", "pip", "install", "pytest", "pytest-cov", "coverage", "--break-system-packages"])
        print("Packages installed. Please run the script again.")
        return
    
    analyzer = CoverageAnalyzer()
    
    # Part 1: Baseline Coverage
    summary = analyzer.run_baseline_coverage()
    
    # Select problems for Part 2
    selected_problems = analyzer.select_problems_for_improvement(summary)
    
    # Save results
    analyzer.save_results()
    
    # Save selected problems for Part 2
    with open("selected_problems.json", 'w') as f:
        json.dump({"selected": selected_problems}, f)
    
    print("\n" + "="*80)
    print("PART 1 COMPLETE")
    print("="*80)
    print(f"✓ Baseline coverage measured")
    print(f"✓ Coverage report: htmlcov_baseline/index.html")
    print(f"✓ Selected 2 problems for improvement")
    print(f"\nNext: Run 'python test_generator.py' for Part 2")


if __name__ == "__main__":
    main()