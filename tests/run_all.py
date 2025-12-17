"""Run all tests and report PASS/FAIL status."""
import sys
import importlib.util
from pathlib import Path


def run_test(module_name, test_function):
    """Import and run a test module, return True if PASS, False if FAIL."""
    try:
        # Import the test module
        module_path = Path(__file__).parent / f"{module_name}.py"
        spec = importlib.util.spec_from_file_location(module_name, module_path)
        if spec is None or spec.loader is None:
            print(f"FAIL: Could not load {module_name}.py")
            return False
        
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        
        # Run the test function
        if hasattr(module, test_function):
            return module.__dict__[test_function]()
        else:
            print(f"FAIL: {module_name}.py does not have {test_function}()")
            return False
    except Exception as e:
        print(f"FAIL: Error running {module_name}: {e}")
        return False


def main():
    """Run all tests and print summary."""
    print("=" * 60)
    print("Running All Tests")
    print("=" * 60)
    print()
    
    tests = [
        ("test_java", "test_java", "Java/JDK"),
        ("test_torch", "test_torch", "PyTorch"),
        ("test_aws", "test_aws", "AWS"),
    ]
    
    results = {}
    
    for module_name, test_function, display_name in tests:
        print(f"[{display_name}]")
        print("-" * 60)
        success = run_test(module_name, test_function)
        results[display_name] = success
        status = "PASS" if success else "FAIL"
        print(f"Status: {status}")
        print()
    
    # Print summary
    print("=" * 60)
    print("Test Summary")
    print("=" * 60)
    for display_name, success in results.items():
        status = "PASS" if success else "FAIL"
        print(f"{display_name}: {status}")
    
    print()
    all_passed = all(results.values())
    if all_passed:
        print("All tests PASSED!")
        return 0
    else:
        print("Some tests FAILED. See output above for details.")
        return 1


if __name__ == "__main__":
    sys.exit(main())

