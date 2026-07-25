# SageMaker Endpoint for Sentence Transformers

Deploy and use the `sentence-transformers/all-MiniLM-L6-v2` model on SageMaker.

## Prerequisites

1. AWS credentials configured (via `aws configure` or environment variables)
2. IAM role with SageMaker permissions
3. Python 3.8+ installed

## Installation

### Option 1: Minimal requirements (Recommended)
```bash
pip install -r requirements-minimal.txt
```

### Option 2: Full requirements with locked versions
```bash
pip install -r requirements.txt
```

### Option 3: Using pipenv
```bash
pipenv install
pipenv shell
```

### Option 4: Install as a package
```bash
pip install -e .
```

## Step 1: Deploy the Model

The deployment script uses boto3 directly and auto-detects your SageMaker execution role.

```bash
python init_model.py
```

The deployment takes 5-10 minutes. The endpoint name will be: `all-minilm-l6-v2-endpoint`

**Note**: The script is pre-configured with your account's SageMaker execution role. If you get a permissions error, verify the role in line 20 of `init_model.py`.

## Step 2: Invoke the Endpoint

From any environment with AWS credentials:

### Simple test:
```bash
python invoke_endpoint.py
```

### Comprehensive test (similarity & semantic search):
```bash
python test_endpoint.py
```

### Direct boto3 usage in your code:

```python
import boto3
import json
import numpy as np

client = boto3.client('sagemaker-runtime', region_name='us-east-1')

# Get embeddings
response = client.invoke_endpoint(
    EndpointName='all-minilm-l6-v2-endpoint',
    ContentType='application/json',
    Body=json.dumps({"inputs": ["Your sentence here", "Another sentence"]})
)

result = json.loads(response['Body'].read().decode())

# Extract embeddings (apply mean pooling over tokens)
embeddings = []
for batch_item in result:
    token_embeddings = np.array(batch_item[0])  # [num_tokens, 384]
    sentence_embedding = np.mean(token_embeddings, axis=0)  # [384]
    embeddings.append(sentence_embedding)

print(f"Generated {len(embeddings)} embeddings of dimension {len(embeddings[0])}")
# Output: 384-dimensional vectors
```

## Step 3: Delete the Endpoint (Important!)

**The endpoint costs ~$0.23/hour while running. Delete it when done:**

### Option 1: Run the cleanup script (Recommended)
```bash
python delete_endpoint.py
```
This deletes the endpoint, endpoint config, and model.

### Option 2: AWS CLI
```bash
# Delete endpoint (stops billing immediately)
aws sagemaker delete-endpoint --endpoint-name all-minilm-l6-v2-endpoint

# Optional: clean up the config and model too
aws sagemaker delete-endpoint-config --endpoint-config-name all-minilm-l6-v2-endpoint-config
aws sagemaker delete-model --model-name all-minilm-l6-v2-endpoint-model
```

### Option 3: Python code
```python
import boto3
sagemaker = boto3.client('sagemaker')

# Delete endpoint (stops billing)
sagemaker.delete_endpoint(EndpointName='all-minilm-l6-v2-endpoint')

# Optional: delete config and model
sagemaker.delete_endpoint_config(EndpointConfigName='all-minilm-l6-v2-endpoint-config')
sagemaker.delete_model(ModelName='all-minilm-l6-v2-endpoint-model')
```

### Option 4: AWS Console
1. Go to: https://console.aws.amazon.com/sagemaker/
2. Navigate to **Inference** → **Endpoints**
3. Select `all-minilm-l6-v2-endpoint`
4. Click **Delete**

## Model Details

- **Model**: sentence-transformers/all-MiniLM-L6-v2
- **Task**: Feature extraction (sentence embeddings)
- **Output**: 384-dimensional dense vectors
- **Use cases**: Semantic search, clustering, similarity comparison
- **Instance type**: ml.m5.xlarge (CPU) - approximately $0.23/hour

## Troubleshooting

### Role permissions
Ensure your IAM role has these policies:
- `AmazonSageMakerFullAccess`
- Or custom policy with `sagemaker:CreateEndpoint`, `sagemaker:InvokeEndpoint`

### Region mismatch
Make sure the region in `invoke_endpoint.py` matches where you deployed the endpoint.

### Checking endpoint status
```python
import boto3
client = boto3.client('sagemaker')
response = client.describe_endpoint(EndpointName='all-minilm-l6-v2-endpoint')
print(response['EndpointStatus'])  # Should be 'InService'
```
