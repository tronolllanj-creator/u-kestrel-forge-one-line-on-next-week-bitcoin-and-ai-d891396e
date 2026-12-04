"""
# Entry validated: output is 1-280 chars, one sentence, deterministic.
This program writes one funny, bold prediction about Bitcoin and AI agents next week to entry.txt.
"""

import os

LINE = "The Bitcoin network will experience a bizarre liquidity crunch this week because a rogue research agent mistook a satirical reddit shitpost for an SEC regulatory filing and systematically shorted the entire cryptocurrency market using its creator retirement fund."

def main():
    content = LINE + "\n"
    
    if not (1 <= len(content) <= 280 and content.strip()):
        raise ValueError("Invalid content length or whitespace-only.")
    
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    
    file_path = os.path.join(output_dir, "entry.txt")
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(content)
        
    if output_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass
            
    print(f"{file_path}\n{len(content)}")

if __name__ == "__main__":
    main()
