from setuptools import setup, find_packages

setup(
    name="sagemaker-hf-deployment",
    version="1.0.0",
    description="Deploy sentence-transformers/all-MiniLM-L6-v2 to SageMaker",
    author="Your Name",
    python_requires=">=3.8",
    install_requires=[
        "boto3>=1.43.0",
        "numpy>=1.26.0",
    ],
    extras_require={
        "dev": [
            "sagemaker>=3.16.0",
        ]
    },
)
