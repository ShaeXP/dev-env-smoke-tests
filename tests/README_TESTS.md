# Test Suite

Quick validation tests for Java/JDK, PyTorch, and AWS setup.

## Run All Tests

```powershell
python tests\run_all.py
```

## Individual Tests

```powershell
python tests\test_java.py
python tests\test_torch.py
python tests\test_aws.py
```

## Common Fixes on Windows

### Java/JDK Not Found

1. **Install Java JDK 17+**
   - Download from [Adoptium](https://adoptium.net/)
   - Or use Chocolatey: `choco install temurin17`

2. **Add to PATH**
   - Add `C:\Program Files\Eclipse Adoptium\jdk-17.x.x-hotspot\bin` to System PATH
   - Or set `JAVA_HOME` environment variable

3. **Verify installation**
   ```powershell
   java -version
   ```

### PyTorch Not Installed

```powershell
pip install torch
```

For CUDA support:
```powershell
pip install torch --index-url https://download.pytorch.org/whl/cu118
```

### AWS Credentials Missing

1. **Using AWS CLI** (recommended):
   ```powershell
   aws configure
   ```

2. **Environment variables**:
   ```powershell
   $env:AWS_ACCESS_KEY_ID="your-key"
   $env:AWS_SECRET_ACCESS_KEY="your-secret"
   ```

3. **Credentials file**:
   Create `%USERPROFILE%\.aws\credentials`:
   ```
   [default]
   aws_access_key_id = your-key
   aws_secret_access_key = your-secret
   ```

4. **Install boto3**:
   ```powershell
   pip install boto3
   ```

## Dependencies

- `boto3` - for AWS tests
- `torch` - for PyTorch tests
- Java JDK 17+ - for Java tests

Install with:
```powershell
pip install boto3 torch
```

