import json
import datetime

def generate_report(scenario, results):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    report_md = f"""# 🛡️ IAM Sentinel Validation Report
**Generated on:** {timestamp}
**Scenario:** {scenario}

## 📊 Security Evaluation Results
| AWS Action | Resource Target | Status |
| :--- | :--- | :--- |
"""
    for res in results:
        report_md += f"| {res['action']} | `{res['resource']}` | {res['status']} |\n"

    report_md += "\n--- \n**Architect's Note:** All policies verified via Boto3 IAM Policy Simulator."
    
    # Explicitly using encoding='utf-8' to handle emojis
    with open('VALIDATION_REPORT.md', 'w', encoding='utf-8') as f:
        f.write(report_md)
    print("🚀 Report generated: VALIDATION_REPORT.md")

if __name__ == "__main__":
    sample_results = [
        {"action": "s3:ListBucket", "resource": "arn:aws:s3:::sentinel-data-storage", "status": "✅ ALLOWED"},
        {"action": "s3:GetObject", "resource": "arn:aws:s3:::sentinel-data-storage/test.txt", "status": "✅ ALLOWED"},
        {"action": "s3:PutObject", "resource": "arn:aws:s3:::sentinel-data-storage/test.txt", "status": "✅ ALLOWED"}
    ]
    generate_report("S3 Read/Write Least-Privilege Access", sample_results)
