# Dependency Management

This project has multiple dependency files for different use cases.

## Files Overview

### 1. `requirements-minimal.txt` ⭐ Recommended
**Use this for production deployments**

```txt
boto3==1.43.0
numpy==1.26.4
```

Contains only the essential packages needed to:
- Deploy the model (`init_model.py`)
- Invoke the endpoint (`invoke_endpoint.py`, `test_endpoint.py`)
- Delete resources (`delete_endpoint.py`)

### 2. `requirements.txt`
**Use this for exact environment replication**

Contains the core dependencies with specific versions used in development:
- `boto3==1.43.0` - AWS SDK for Python
- `botocore==1.43.0` - Low-level AWS core library
- `numpy==1.26.4` - Numerical computing for embeddings
- `sagemaker==3.16.0` - SageMaker SDK (optional, not used by the scripts)

### 3. `requirements-full.txt`
**Auto-generated from `pip freeze`**

Contains all 622 packages from the SageMaker Studio environment. This includes many packages that aren't needed for this project. Only use this if you need to exactly replicate the full development environment.

### 4. `Pipfile`
**Use this if you prefer Pipenv**

```bash
pipenv install      # Install production dependencies
pipenv install --dev  # Include development dependencies
pipenv shell        # Activate virtual environment
```

### 5. `setup.py`
**Use this to install as a Python package**

```bash
pip install -e .           # Editable install
pip install -e ".[dev]"    # Include dev dependencies
```

## Which File Should You Use?

| Scenario | File to Use |
|----------|-------------|
| **Fresh deployment on new machine** | `requirements-minimal.txt` |
| **Development/testing** | `requirements.txt` |
| **Exact environment replication** | `requirements-full.txt` |
| **Using Pipenv** | `Pipfile` |
| **Package installation** | `setup.py` |

## Installation Examples

### Minimal (Fastest)
```bash
pip install -r requirements-minimal.txt
```

### Standard
```bash
pip install -r requirements.txt
```

### Virtual Environment (Recommended for development)
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements-minimal.txt
```

### Using Pipenv
```bash
pip install pipenv
pipenv install
pipenv run python init_model.py
```

## Version Pinning Strategy

- **Production (`requirements-minimal.txt`)**: Exact versions pinned (`==`)
- **Development (`setup.py`)**: Minimum versions specified (`>=`)
- **Full freeze (`requirements-full.txt`)**: Exact snapshot of environment

## Updating Dependencies

To update to newer versions:

```bash
# Check for outdated packages
pip list --outdated

# Update specific package
pip install --upgrade boto3

# Regenerate requirements
pip freeze | grep -E '^(boto3|numpy)==' > requirements-minimal.txt
```

## Dependency Details

### Core Dependencies

#### boto3 (1.43.0)
- **Purpose**: AWS SDK for Python
- **Used in**: All scripts (SageMaker API calls)
- **License**: Apache 2.0
- **Documentation**: https://boto3.amazonaws.com/

#### numpy (1.26.4)
- **Purpose**: Numerical computing for embedding operations
- **Used in**: `invoke_endpoint.py`, `test_endpoint.py` (mean pooling, cosine similarity)
- **License**: BSD
- **Documentation**: https://numpy.org/

#### sagemaker (3.16.0) - Optional
- **Purpose**: High-level SageMaker SDK
- **Used in**: Not directly used (scripts use boto3 directly)
- **Why included**: Available in SageMaker Studio environment
- **License**: Apache 2.0
- **Note**: Can be removed if deploying outside SageMaker Studio

## Python Version Compatibility

- **Minimum**: Python 3.8
- **Tested**: Python 3.12 (SageMaker Studio default)
- **Recommended**: Python 3.10+

## Troubleshooting

### Issue: `ModuleNotFoundError: No module named 'sagemaker.huggingface'`
**Solution**: This is expected. The scripts use boto3 directly, not the SageMaker SDK's HuggingFace module.

### Issue: `ImportError: numpy`
**Solution**: 
```bash
pip install numpy==1.26.4
```

### Issue: AWS credentials not found
**Solution**: Configure AWS credentials:
```bash
aws configure
# Or set environment variables:
export AWS_ACCESS_KEY_ID="your-key"
export AWS_SECRET_ACCESS_KEY="your-secret"
export AWS_DEFAULT_REGION="us-east-1"
```

## Security Notes

- Never commit AWS credentials to version control
- Use IAM roles when running in AWS environments (EC2, SageMaker)
- Keep dependencies updated for security patches
- Audit `requirements-full.txt` before using in production
