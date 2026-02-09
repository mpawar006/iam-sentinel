import argparse
import json
import subprocess
import sys

def get_policy_suggestion(prompt):
    print(f"\n[REASONING] Asking Copilot for: {prompt}")
    try:
        # UPDATED: Adding the -i flag as suggested by the CLI error output
        # This forces the interactive mode which seems required for your version
        result = subprocess.run(
            ["gh", "copilot", "-i", "suggest", "-p", prompt],
            capture_output=False,
            text=True
        )
        return result
    except Exception as e:
        print(f"❌ Error calling Copilot CLI: {e}")
        return None

def main():
    parser = argparse.ArgumentParser(description="IAM Sentinel - AI Least-Privilege Agent")
    parser.add_argument("--scenario", help="The scenario key from policy_library.json")
    args = parser.parse_args()

    try:
        with open('policy_library.json', 'r') as f:
            library = json.load(f)
        
        if args.scenario in library['scenarios']:
            prompt = library['scenarios'][args.scenario]
            get_policy_suggestion(prompt)
        else:
            print(f"❌ Scenario '{args.scenario}' not found in library.")
    except FileNotFoundError:
        print("❌ policy_library.json not found.")

if __name__ == "__main__":
    main()
