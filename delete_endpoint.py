"""
Delete the SageMaker endpoint and associated resources to stop incurring charges.
"""
import boto3

sagemaker = boto3.client('sagemaker')

endpoint_name = 'all-minilm-l6-v2-endpoint'
config_name = f'{endpoint_name}-config'
model_name = f'{endpoint_name}-model'

print("Deleting SageMaker resources...")
print("=" * 60)

# Step 1: Delete the endpoint
try:
    print(f"[1/3] Deleting endpoint: {endpoint_name}")
    sagemaker.delete_endpoint(EndpointName=endpoint_name)
    print("  ✓ Endpoint deleted (or deletion in progress)")
except Exception as e:
    print(f"  ⚠ {e}")

# Step 2: Delete the endpoint configuration
try:
    print(f"[2/3] Deleting endpoint config: {config_name}")
    sagemaker.delete_endpoint_config(EndpointConfigName=config_name)
    print("  ✓ Endpoint config deleted")
except Exception as e:
    print(f"  ⚠ {e}")

# Step 3: Delete the model
try:
    print(f"[3/3] Deleting model: {model_name}")
    sagemaker.delete_model(ModelName=model_name)
    print("  ✓ Model deleted")
except Exception as e:
    print(f"  ⚠ {e}")

print("=" * 60)
print("✓ Cleanup complete!")
print("\nNote: The endpoint stops billing immediately after deletion.")
print("You can verify with:")
print(f"  aws sagemaker describe-endpoint --endpoint-name {endpoint_name}")
