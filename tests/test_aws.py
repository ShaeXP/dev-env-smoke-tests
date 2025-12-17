"""Test AWS credentials and boto3 connectivity."""
import sys


def test_aws():
    """Test AWS credentials by calling STS GetCallerIdentity."""
    try:
        import boto3
        from botocore.exceptions import ClientError, NoCredentialsError
        
        print("Testing AWS credentials...")
        sts = boto3.client('sts')
        
        try:
            response = sts.get_caller_identity()
            account = response.get('Account', 'N/A')
            arn = response.get('Arn', 'N/A')
            user_id = response.get('UserId', 'N/A')
            
            print(f"AWS Account: {account}")
            print(f"AWS ARN: {arn}")
            print(f"AWS User ID: {user_id}")
            return True
        except NoCredentialsError:
            print("FAIL: AWS credentials not found")
            print("Fix: Configure AWS credentials using one of:")
            print("     1. AWS CLI: aws configure")
            print("     2. Environment variables: AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY")
            print("     3. Credentials file: ~/.aws/credentials (or %USERPROFILE%\\.aws\\credentials on Windows)")
            print("     4. IAM role (if running on EC2)")
            return False
        except ClientError as e:
            error_code = e.response.get('Error', {}).get('Code', 'Unknown')
            error_msg = e.response.get('Error', {}).get('Message', str(e))
            print(f"FAIL: AWS API error ({error_code}): {error_msg}")
            print("Fix: Check your AWS credentials and IAM permissions")
            return False
            
    except ImportError:
        print("FAIL: boto3 is not installed")
        print("Fix: Install boto3 with: pip install boto3")
        return False
    except Exception as e:
        print(f"FAIL: Unexpected error testing AWS: {e}")
        return False


if __name__ == "__main__":
    success = test_aws()
    sys.exit(0 if success else 1)

