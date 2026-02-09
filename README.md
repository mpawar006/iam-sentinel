# 🛡️ IAM Sentinel - AI Least-Privilege Agent

**IAM Sentinel** is a security-first automation tool designed to bridge the gap between complex cloud architectural requirements and verified, production-ready IAM policies. 

Built for the **GitHub Copilot CLI Challenge**, this project demonstrates how AI-driven reasoning can be integrated into a robust DevOps pipeline to enforce the principle of Least Privilege.

## 🚀 Key Features
* **🤖 AI Reasoning Engine:** Leverages the GitHub Copilot CLI to translate natural language scenarios into precise JSON policies.
* **✅ Automated Validation:** Integrated with **Boto3**, the tool dry-runs policies against the **AWS IAM Policy Simulator** to ensure functional accuracy before deployment.
* **📦 Professional Hygiene:** Developed with strictly isolated Python virtual environments and secure credential management.
* **📊 Audit Reporting:** Generates automated Markdown reports for security stakeholders, documenting every validated permission.

## 🛠️ Tech Stack
* **Language:** Python 3.13.5
* **Cloud:** AWS (IAM, S3)
* **AI:** GitHub Copilot CLI
* **Automation:** Boto3, Subprocess, JSON

## 📂 Project Structure
* `iam_sentinel.py`: The core agent that triggers the AI reasoning loop.
* `policy_library.json`: A library of common cloud architectural scenarios.
* `policy_validator.py`: Automated validation logic using the AWS SDK.
* `report_generator.py`: Generates the final security audit reports.

## 📊 Latest Validation Result
All policies are verified to follow AWS best practices, separating bucket-level and object-level permissions.

| AWS Action | Resource Target | Status |
| :--- | :--- | :--- |
| s3:ListBucket | `arn:aws:s3:::sentinel-data-storage` | ✅ ALLOWED |
| s3:GetObject | `arn:aws:s3:::sentinel-data-storage/*` | ✅ ALLOWED |

---
**Maintained by:** Mahesh Pawar | Cloud Architect 
