"""
Script to invoke the SageMaker endpoint from outside SageMaker using boto3.
This can be run from your local machine or any environment with AWS credentials.
"""
import boto3
import json
import numpy as np

# Initialize the SageMaker runtime client
sagemaker_runtime = boto3.client('sagemaker-runtime', region_name='us-east-1')  # Change region as needed

# The endpoint name you deployed
endpoint_name = 'all-minilm-l6-v2-endpoint'

# Sample sentences to encode
sentences = [
    "This is an example sentence",
    "Each sentence is converted to a vector"
]

# Prepare the payload
payload = {
    "inputs": sentences
}

# Invoke the endpoint
response = sagemaker_runtime.invoke_endpoint(
    EndpointName=endpoint_name,
    ContentType='application/json',
    Body=json.dumps(payload)
)

# Parse the response
result = json.loads(response['Body'].read().decode())

# HuggingFace feature-extraction returns:
# Structure: [batch_size][1][num_tokens][hidden_dim]
# We need to extract and pool the token embeddings

embeddings = []
for batch_item in result:
    # batch_item[0] contains the token embeddings for this sentence
    token_embeddings = np.array(batch_item[0])  # Shape: [num_tokens, hidden_dim]
    # Mean pool over tokens (axis=0) to get sentence embedding
    sentence_embedding = np.mean(token_embeddings, axis=0)  # Shape: [hidden_dim]
    embeddings.append(sentence_embedding)

print(f"✓ Generated {len(embeddings)} sentence embeddings")
print(f"✓ Embedding dimension: {len(embeddings[0])}")
print(f"\nFirst embedding (first 10 values):")
print(embeddings[0][:10])

# Example: Calculate cosine similarity between two sentences
def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

if len(embeddings) >= 2:
    similarity = cosine_similarity(embeddings[0], embeddings[1])
    print(f"\nCosine similarity between the two sentences: {similarity:.4f}")
