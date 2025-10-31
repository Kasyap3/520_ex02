"""
Exercise 2: Complete Runner
Executes all parts sequentially
"""

import subprocess
import sys
import os


def run_command(script_name: str, description: str):
    """Run a Python script and handle errors"""
    print("\n" + "="*80)
    print(f"RUNNING: {description}")
    print("="*80)
    
    result = subprocess.run([sys.executable, script_name], capture_output=False)
    
    if result.returncode != 0:
        print(f"\n✗ Error running {script_name}")
        print(f"Please check the output above and fix any issues.")
        return False
    
    print(f"\n✓ {description} completed successfully")
    return True


def check_dependencies():
    """Check and install required packages"""
    print("Checking dependencies...")
    
    required = ["pytest", "pytest-cov", "coverage"]
    missing = []
    
    for package in required:
        try:
            __import__(package.replace("-", "_"))
        except ImportError:
            missing.append(package)
    
    if missing:
        print(f"\nInstalling missing packages: {', '.join(missing)}")
        subprocess.run([
            sys.executable, "-m", "pip", "install",
            *missing, "--break-system-packages"
        ])
        print("✓ Packages installed")
    else:
        print("✓ All dependencies present")


def main():
    """Execute complete Exercise 2 workflow"""
    
    print("""
╔════════════════════════════════════════════════════════════════════════════════╗
║                    EXERCISE 2: AUTOMATED TESTING & COVERAGE                    ║
║                           Complete Workflow Runner                             ║
╚════════════════════════════════════════════════════════════════════════════════╝
    """)
    
    # Check dependencies
    check_dependencies()
    
    # Part 1: Baseline Coverage
    if not run_command("coverage_runner.py", "Part 1: Baseline Coverage Analysis"):
        print("\n⚠ Part 1 failed. Please fix errors before continuing.")
        return
    
    input("\nPress Enter to continue to Part 2...")
    
    # Part 2: Test Generation
    if not run_command("test_generator.py", "Part 2: LLM-Assisted Test Generation"):
        print("\n⚠ Part 2 failed. Check for errors.")
        # Continue anyway as we might have partial results
    
    input("\nPress Enter to continue to Part 3...")
    
    # Part 3: Bug Injection
    if not run_command("bug_injector.py", "Part 3: Fault Detection Check"):
        print("\n⚠ Part 3 failed. Check for errors.")
    
    input("\nPress Enter to generate final report...")
    
    # Generate Report
    run_command("report_generator.py", "Report Generation")
    
    print("\n" + "="*80)
    print("EXERCISE 2 COMPLETE!")
    print("="*80)
    print("\n📁 Generated Files:")
    print("   - EXERCISE2_REPORT.md         (Main report - convert to PDF)")
    print("   - test_improved.py            (Improved test suite)")
    print("   - htmlcov_baseline/           (Coverage HTML reports)")
    print("   - part1_coverage_results.json (Part 1 data)")
    print("   - part2_improvement_results.json (Part 2 data)")
    print("   - part3_fault_detection.json  (Part 3 data)")
    print("\n📊 Next Steps:")
    print("   1. Review EXERCISE2_REPORT.md")
    print("   2. Convert to PDF using pandoc or Markdown PDF")
    print("   3. Open htmlcov_baseline/index.html in browser to view coverage")
    print("   4. Submit PDF report with GitHub link")
    print("\n🔗 GitHub Repository: https://github.com/Kasyap3/520_Asg1")
    print("="*80)


if __name__ == "__main__":
    main()
