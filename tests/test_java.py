"""Test Java/JDK installation and version."""
import subprocess
import sys


def test_java():
    """Run java -version and verify Java is installed."""
    try:
        result = subprocess.run(
            ["java", "-version"],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            check=True
        )
        print("Java version output:")
        print(result.stdout)
        return True
    except FileNotFoundError:
        print("FAIL: Java is not installed or not in PATH")
        print("Fix: Install Java JDK 17+ and add it to your system PATH")
        print("     Set JAVA_HOME environment variable if Java is installed but not in PATH")
        print("     Download from: https://adoptium.net/")
        return False
    except subprocess.CalledProcessError as e:
        print(f"FAIL: Java command failed with error: {e}")
        if e.stdout:
            print(f"Output: {e.stdout}")
        return False
    except Exception as e:
        print(f"FAIL: Unexpected error checking Java: {e}")
        return False


if __name__ == "__main__":
    success = test_java()
    sys.exit(0 if success else 1)

