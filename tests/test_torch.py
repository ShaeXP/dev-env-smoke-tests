"""Test PyTorch installation and basic functionality."""
import sys


def test_torch():
    """Test PyTorch import, version, tensor operations, and CUDA availability."""
    try:
        import torch
        print(f"PyTorch version: {torch.__version__}")
        
        # Create two tensors and perform matrix multiplication
        print("\nTesting tensor operations...")
        tensor_a = torch.randn(3, 4)
        tensor_b = torch.randn(4, 5)
        result = torch.matmul(tensor_a, tensor_b)
        print(f"Matrix multiplication result shape: {result.shape}")
        
        # Check CUDA availability
        cuda_available = torch.cuda.is_available()
        print(f"CUDA available: {cuda_available}")
        if cuda_available:
            print(f"CUDA device count: {torch.cuda.device_count()}")
            print(f"Current CUDA device: {torch.cuda.current_device()}")
            print(f"CUDA device name: {torch.cuda.get_device_name(0)}")
        
        return True
    except ImportError:
        print("FAIL: PyTorch is not installed")
        print("Fix: Install PyTorch with: pip install torch")
        print("     For CUDA support: pip install torch --index-url https://download.pytorch.org/whl/cu118")
        return False
    except Exception as e:
        print(f"FAIL: Error testing PyTorch: {e}")
        return False


if __name__ == "__main__":
    success = test_torch()
    sys.exit(0 if success else 1)

