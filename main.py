import argparse
from ingestion.fetcher import fetch_html
from extraction.parser import extract_fields
from tagging.rule_based import apply_rules
from tagging.semantic import apply_semantic_tags
from output.writer import save_output

def main(url, out_dir):
    print("[INFO] Fetching FOA...")
    html = fetch_html(url)

    print("[INFO] Extracting fields...")
    data = extract_fields(html, url)

    print("[INFO] Applying rule-based tags...")
    data["rule_tags"] = apply_rules(data["description"])

    print("[INFO] Applying semantic tags...")
    data["semantic_tags"] = apply_semantic_tags(data["description"])

    print("[INFO] Saving output...")
    save_output(data, out_dir)

    print("[SUCCESS] Done! Check output folder.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--url", required=True)
    parser.add_argument("--out_dir", default="./out")

    args = parser.parse_args()
    main(args.url, args.out_dir)