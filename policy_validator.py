import boto3
import json
import sys

def validate_policy(file_path):
    print(f"🔍 Validating: {file_path}")
    with open(file_path, 'r') as f:
        policy_doc = json.load(f)

    iam = boto3.client('iam')

    # Precise mapping for S3: Bucket actions vs Object actions
    tests = [
        {"action": "s3:ListBucket", "resource": "arn:aws:s3:::sentinel-data-storage"},
        {"action": "s3:GetObject", "resource": "arn:aws:s3:::sentinel-data-storage/test.txt"},
        {"action": "s3:PutObject", "resource": "arn:aws:s3:::sentinel-data-storage/test.txt"}
    ]

    try:
        print("\n--- Validation Results ---")
        for test in tests:
            response = iam.simulate_custom_policy(
                PolicyInputList=[json.dumps(policy_doc)],
                ActionNames=[test['action']],
                ResourceArns=[test['resource']]
            )

            for result in response['EvaluationResults']:
                status = "✅ ALLOWED" if result['EvalDecision'] == 'allowed' else "❌ DENIED"
                print(f"Action: {test['action']} -> {status}")
                
    except Exception as e:
        print(f"❌ Validation Error: {e}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        validate_policy(sys.argv[1])
    else:
        print("Usage: python policy_validator.py <policy_file.json>")
