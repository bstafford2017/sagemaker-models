"""
Comprehensive test of the SageMaker endpoint with various examples.
"""
import boto3
import json
import numpy as np

# Initialize client
sagemaker_runtime = boto3.client('sagemaker-runtime', region_name='us-east-1')
endpoint_name = 'all-minilm-l6-v2-endpoint'

def get_embeddings(sentences):
    """Get embeddings for a list of sentences."""
    payload = {"inputs": sentences}

    response = sagemaker_runtime.invoke_endpoint(
        EndpointName=endpoint_name,
        ContentType='application/json',
        Body=json.dumps(payload)
    )

    result = json.loads(response['Body'].read().decode())

    # Extract and pool token embeddings
    embeddings = []
    for batch_item in result:
        token_embeddings = np.array(batch_item[0])
        sentence_embedding = np.mean(token_embeddings, axis=0)
        embeddings.append(sentence_embedding)

    return embeddings

def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

# Test 1: Similar sentences
print("=" * 70)
print("Test 1: Similar Sentences")
print("=" * 70)
similar_sentences = [
    "The cat is sleeping on the couch",
    "A cat is resting on the sofa",
    "The dog is running in the park"
]

embeddings = get_embeddings(similar_sentences)
print(f"✓ Generated {len(embeddings)} embeddings of dimension {len(embeddings[0])}\n")

print("Similarity matrix:")
for i in range(len(similar_sentences)):
    for j in range(i+1, len(similar_sentences)):
        sim = cosine_similarity(embeddings[i], embeddings[j])
        print(f"  '{similar_sentences[i][:30]}...' vs")
        print(f"  '{similar_sentences[j][:30]}...'")
        print(f"  → Similarity: {sim:.4f}\n")

# Test 2: Semantic search
print("=" * 70)
print("Test 2: Semantic Search")
print("=" * 70)
query = "machine learning algorithms"
documents = [
    "Deep learning and neural networks are powerful ML techniques",
    "I love cooking pasta with fresh tomatoes",
    "Supervised and unsupervised learning are core ML concepts",
    "The weather today is sunny and warm"
]

all_texts = [query] + documents
all_embeddings = get_embeddings(all_texts)
query_embedding = all_embeddings[0]
doc_embeddings = all_embeddings[1:]

print(f"Query: '{query}'\n")
print("Ranked documents by relevance:")
scores = [(i, cosine_similarity(query_embedding, doc_emb))
          for i, doc_emb in enumerate(doc_embeddings)]
scores.sort(key=lambda x: x[1], reverse=True)

for rank, (doc_idx, score) in enumerate(scores, 1):
    print(f"{rank}. [{score:.4f}] {documents[doc_idx]}")

print("\n" + "=" * 70)
print("✓ All tests completed successfully!")
print("=" * 70)
