import os

ENTRY = (
    "You burned 97% stalking your ex's honeymoon photos. "
    "I saved my last 3% to die mid-'Gate closes in—'"
)


def main():
    # One deadpan verdict, written exactly as judged.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
