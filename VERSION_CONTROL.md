# Version Control Setup

This document explains how to version control this SageMaker deployment project.

## Quick Start

```bash
cd /home/sagemaker-user/git/hugging-face-model
git init
git add .
git commit -m "Initial commit: SageMaker HuggingFace deployment"
git remote add origin <your-repo-url>
git push -u origin main
```

## Files Included

### Python Scripts
- `init_model.py` - Deploy model to SageMaker
- `invoke_endpoint.py` - Simple endpoint invocation
- `test_endpoint.py` - Comprehensive endpoint testing
- `delete_endpoint.py` - Cleanup script

### Dependency Management
- `requirements-minimal.txt` ⭐ Minimal dependencies (recommended)
- `requirements.txt` - Core dependencies with versions
- `requirements-full.txt` - Complete environment snapshot
- `Pipfile` - Pipenv configuration
- `setup.py` - Package installation configuration

### Documentation
- `README.md` - Main documentation
- `DEPENDENCIES.md` - Dependency management guide
- `VERSION_CONTROL.md` - This file

### Configuration
- `.gitignore` - Git ignore rules

## Recommended Git Workflow

### 1. Initialize Repository
```bash
git init
```

### 2. Create Initial Commit
```bash
git add .
git commit -m "Initial commit: SageMaker sentence-transformers deployment

- Deploy sentence-transformers/all-MiniLM-L6-v2 to SageMaker
- Includes deployment, invocation, and cleanup scripts
- Multiple dependency management options
- Comprehensive documentation"
```

### 3. Connect to Remote Repository

#### GitHub
```bash
# Create repo on GitHub first, then:
git remote add origin https://github.com/YOUR_USERNAME/sagemaker-hf-deployment.git
git branch -M main
git push -u origin main
```

#### GitLab
```bash
git remote add origin https://gitlab.com/YOUR_USERNAME/sagemaker-hf-deployment.git
git branch -M main
git push -u origin main
```

#### AWS CodeCommit
```bash
git remote add origin https://git-codecommit.us-east-1.amazonaws.com/v1/repos/sagemaker-hf-deployment
git push -u origin main
```

## What's Ignored (.gitignore)

The `.gitignore` file excludes:
- Python cache files (`__pycache__/`, `*.pyc`)
- Virtual environments (`venv/`, `env/`)
- IDE files (`.vscode/`, `.idea/`)
- AWS credentials (`.aws/`, `.env`)
- Build artifacts (`dist/`, `*.egg-info/`)
- Logs (`*.log`)
- Pipenv lock file (`Pipfile.lock`)

## Tagging Releases

```bash
# Tag the current version
git tag -a v1.0.0 -m "Initial release: SageMaker HF deployment"
git push origin v1.0.0

# List all tags
git tag -l
```

## Branching Strategy

### Simple Project (Recommended)
```bash
main (stable, production-ready)
```

### Multi-environment
```bash
main (production)
├── dev (development)
└── staging (pre-production testing)
```

## Example: Making Changes

```bash
# Create a feature branch
git checkout -b feature/add-batch-processing

# Make changes to files
# ... edit code ...

# Stage and commit
git add invoke_endpoint.py
git commit -m "Add batch processing support to endpoint invocation"

# Push to remote
git push origin feature/add-batch-processing

# Merge to main (after review)
git checkout main
git merge feature/add-batch-processing
git push origin main
```

## Dependency Updates

When updating dependencies:

```bash
# Update packages
pip install --upgrade boto3 numpy

# Regenerate requirements
pip freeze | grep -E '^(boto3|numpy)==' > requirements-minimal.txt

# Commit the changes
git add requirements-minimal.txt
git commit -m "Update dependencies: boto3 1.43.0 -> 1.44.0"
git push
```

## Pre-commit Checklist

Before committing:

- [ ] Test all scripts locally
- [ ] Update version in `setup.py` if needed
- [ ] Update `README.md` with new features
- [ ] Verify `.gitignore` excludes sensitive files
- [ ] Check for hardcoded credentials (should use none)
- [ ] Run basic tests: `python test_endpoint.py`

## Collaborating

### Cloning the Repository
```bash
git clone <repository-url>
cd sagemaker-hf-deployment
pip install -r requirements-minimal.txt
```

### Pulling Latest Changes
```bash
git pull origin main
pip install -r requirements-minimal.txt  # Install any new dependencies
```

## CI/CD Integration

### GitHub Actions Example
Create `.github/workflows/test.yml`:
```yaml
name: Test
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-python@v4
        with:
          python-version: '3.10'
      - run: pip install -r requirements.txt
      - run: python -m py_compile init_model.py invoke_endpoint.py test_endpoint.py
```

## Version Numbering

Following Semantic Versioning (semver.org):

- **v1.0.0** - Initial release
- **v1.0.x** - Bug fixes
- **v1.x.0** - New features (backward compatible)
- **vX.0.0** - Breaking changes

## Troubleshooting

### Issue: Large files rejected by Git
```bash
# Check file sizes
find . -type f -size +50M

# Use Git LFS for large files if needed
git lfs install
git lfs track "*.pkl"
git add .gitattributes
```

### Issue: Accidentally committed credentials
```bash
# Remove from history (use with caution)
git filter-branch --force --index-filter \
  "git rm --cached --ignore-unmatch .env" \
  --prune-empty --tag-name-filter cat -- --all

# Force push (destructive)
git push origin --force --all
```

## Best Practices

1. **Never commit AWS credentials** - Use IAM roles or environment variables
2. **Keep dependencies minimal** - Use `requirements-minimal.txt` for production
3. **Write descriptive commit messages** - Explain why, not just what
4. **Use branches for features** - Keep main stable
5. **Tag releases** - Makes it easy to rollback
6. **Document changes** - Update README and CHANGELOG
7. **Test before pushing** - Run scripts to verify functionality

## Resources

- Git Documentation: https://git-scm.com/doc
- GitHub Flow: https://guides.github.com/introduction/flow/
- Semantic Versioning: https://semver.org/
- Conventional Commits: https://www.conventionalcommits.org/
