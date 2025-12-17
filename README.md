# Environment Smoke Test Suite

Quick validation tests for Java/JDK, PyTorch, and AWS setup on your development machine.

## Quick Start

### 1. Create and Activate Virtual Environment

**Windows PowerShell:**
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**Windows CMD:**
```cmd
python -m venv .venv
.venv\Scripts\activate.bat
```

**Linux/macOS:**
```bash
python -m venv .venv
source .venv/bin/activate
```

### 2. Install Dependencies

```powershell
pip install -r requirements.txt
```

### 3. Run Tests

```powershell
python tests\run_all.py
```

## What Gets Tested

- **Java/JDK**: Verifies Java is installed and accessible via `java -version`
- **PyTorch**: Tests PyTorch installation, tensor operations, and CUDA availability
- **AWS**: Validates AWS credentials by calling `sts:GetCallerIdentity`

## AWS Credentials Not Configured

**This is normal on development machines.** The AWS test will fail with a clear message if credentials are not configured. This is expected behavior and does not indicate a problem with your environment setup.

To configure AWS credentials (optional):
- Use `aws configure` (if AWS CLI is installed)
- Set environment variables: `AWS_ACCESS_KEY_ID` and `AWS_SECRET_ACCESS_KEY`
- Create credentials file at `%USERPROFILE%\.aws\credentials` (Windows) or `~/.aws/credentials` (Linux/macOS)

See `tests/README_TESTS.md` for detailed troubleshooting and setup instructions.

## Individual Tests

Run specific tests:
```powershell
python tests\test_java.py
python tests\test_torch.py
python tests\test_aws.py
```

## Requirements

- Python 3.8+
- Java JDK 17+ (for Java test)
- See `requirements.txt` for Python dependencies

