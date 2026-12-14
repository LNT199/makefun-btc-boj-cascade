import os


def build_entry():
    # Final call: BoJ hike -> yen jump -> carry dump -> stop cascade.
    call = "BTC closes Fri Dec 18 at $45,850:"
    trigger = "BoJ hikes to 1.50% that morning,"
    reaction = "the yen jumps,"
    unwind = "carry desks dump into thin liquidity,"
    cascade = "and stops below $46,000 cascade."
    parts = [call, trigger, reaction, unwind, cascade]
    return " ".join(parts)


def main():
    entry = build_entry()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(entry)
    print(entry)


if __name__ == "__main__":
    main()
