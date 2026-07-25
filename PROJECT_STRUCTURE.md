# Project Structure

```
sagemaker-hf-deployment/
├── init_model.py                    # Deploy model to SageMaker endpoint
├── invoke_endpoint.py          # Simple endpoint invocation example
├── test_endpoint.py            # Comprehensive testing (similarity, search)
├── delete_endpoint.py          # Cleanup script to delete resources
├── setup.py                    # Package configuration
│
├── requirements-minimal.txt    # ⭐ Minimal deps (boto3, numpy)
├── requirements.txt            # Core deps with versions
├── requirements-full.txt       # Full environment snapshot (622 packages)
├── Pipfile                     # Pipenv configuration
│
├── README.md                   # Main documentation
├── DEPENDENCIES.md             # Dependency management guide
├── VERSION_CONTROL.md          # Git workflow guide
├── PROJECT_STRUCTURE.md        # This file
│
└── .gitignore                  # Git ignore rules
```

## File Purposes

### Execution Scripts (Production)

**init_model.py** (3.5KB)
- Deploys sentence-transformers/all-MiniLM-L6-v2 to SageMaker
- Uses boto3 directly (no HuggingFace SDK dependency)
- Auto-detects SageMaker execution role
- Creates: Model, EndpointConfig, Endpoint
- Takes ~5-10 minutes to complete

**invoke_endpoint.py** (1.9KB)
- Simple endpoint invocation example
- Shows how to call from outside SageMaker
- Includes mean pooling for token embeddings
- Demonstrates cosine similarity calculation
- Can be run from any machine with AWS credentials

**test_endpoint.py** (2.6KB)
- Comprehensive endpoint testing
- Test 1: Similar sentence comparison (0.74 similarity)
- Test 2: Semantic search ranking
- Good for validating deployment

**delete_endpoint.py** (1.3KB)
- Cleanup script to stop billing
- Deletes: Endpoint, EndpointConfig, Model
- Idempotent (safe to run multiple times)

### Dependency Files

| File | Size | Use Case |
|------|------|----------|
| `requirements-minimal.txt` | 178B | ⭐ **Production** (boto3, numpy only) |
| `requirements.txt` | 369B | **Development** (core deps with versions) |
| `requirements-full.txt` | 62KB | **Exact replication** (all 622 packages) |
| `Pipfile` | 200B | **Pipenv users** (virtual env management) |
| `setup.py` | 410B | **Package install** (pip install -e .) |

### Documentation

**README.md** (4.1KB)
- Quick start guide
- Installation instructions
- Deployment steps
- Usage examples
- Cost management
- Troubleshooting

**DEPENDENCIES.md** (4.4KB)
- Dependency file comparison
- Installation options
- Version pinning strategy
- Update procedures
- Troubleshooting

**VERSION_CONTROL.md** (This file)
- Git workflow guide
- Branching strategies
- Tagging releases
- CI/CD examples
- Best practices

**PROJECT_STRUCTURE.md**
- File organization overview
- Purpose of each file
- Size reference

## Quick Reference

### Install Dependencies
```bash
pip install -r requirements-minimal.txt
```

### Deploy Model
```bash
python init_model.py  # Takes 5-10 minutes
```

### Test Endpoint
```bash
python invoke_endpoint.py     # Simple test
python test_endpoint.py       # Comprehensive test
```

### Delete Endpoint
```bash
python delete_endpoint.py     # Stop billing
```

### Version Control
```bash
git init
git add .
git commit -m "Initial commit"
git remote add origin <your-repo>
git push -u origin main
```

## Dependency Tree

```
Production Runtime:
├── boto3 (AWS SDK)
│   └── botocore (low-level AWS)
└── numpy (numerical computing)

Development Only:
└── sagemaker (optional, not used)

Full Environment:
└── 622 packages (SageMaker Studio)
```

## File Sizes

```
Scripts:          ~10KB total
Dependencies:     ~63KB total (full freeze)
Documentation:    ~15KB total
Total:            ~88KB (excluding full requirements)
```

## Usage Patterns

### Pattern 1: Quick Deploy and Test
```bash
pip install boto3 numpy
python init_model.py
python test_endpoint.py
python delete_endpoint.py
```

### Pattern 2: Development Setup
```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python init_model.py
# ... develop ...
python test_endpoint.py
```

### Pattern 3: Version Control
```bash
git clone <repo>
pip install -r requirements-minimal.txt
python init_model.py
```

## Notes

- **No model files**: Model downloaded from HuggingFace at deploy time
- **No credentials**: Uses IAM roles or AWS CLI configuration
- **No artifacts**: All resources created in AWS cloud
- **Stateless**: Can be run from any machine with AWS access

## Cost Breakdown

- **Deployment**: Free (one-time model download)
- **Endpoint**: ~$0.23/hour (ml.m5.xlarge)
- **Invocations**: Free (included in endpoint cost)
- **Storage**: Negligible (no S3 storage needed)

**Remember to delete the endpoint when not in use!**
