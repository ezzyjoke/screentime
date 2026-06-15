import os
import sys

# make imports absolute so it works from anywhere
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE_DIR)

from summary import generate_summary

def main():
    summary = generate_summary()

    print("\nRAW STATS\n")
    raw = summary.get("raw_stats", {})
    if raw:
        for k, v in raw.items():
            print(f"{k}: {v}")
    else:
        print("No data collected yet.")

    print("\nSUMMARY\n")
    print(summary.get("text", "No summary available."))

    input("\nPress Enter to exit...")

if __name__ == "__main__":
    main()
