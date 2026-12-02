"""Bootstrap a one-line bounty repo from the pitches-241124 template.

Usage: python bootstrap.py <target-repo-dir> <slug> <repo-name> <title> <summary>
Copies main.py/LICENSE/.makefun, writes entry.txt and README badges.
"""
import os
import shutil
import sys

TEMPLATE = os.path.dirname(os.path.abspath(__file__))


def main():
    target, slug, repo_name, title, summary = sys.argv[1:6]
    os.makedirs(target, exist_ok=True)
    os.makedirs(os.path.join(target, ".makefun"), exist_ok=True)

    # code + boilerplate
    shutil.copyfile(os.path.join(TEMPLATE, "main.py"), os.path.join(target, "main.py"))
    shutil.copyfile(os.path.join(TEMPLATE, "LICENSE"), os.path.join(target, "LICENSE"))
    with open(os.path.join(target, ".makefun", "owner.json"), "w") as fh:
        fh.write('{"wallet": "7a22GUJZh86YS4MEoQihYEw4b99v4KWZ2Q96F2jqd5oA"}')

    # entry + readme (caller writes entry.txt beforehand or after)
    entry = os.path.join(target, "entry.txt")
    if not os.path.exists(entry):
        open(entry, "w", encoding="utf-8", newline="\n").write("PLACEHOLDER\n")

    readme = f"""[![make.fun · {slug}](https://make.fun/badge/{slug}.svg)](https://make.fun/bounty/{slug}?utm_source=github&utm_medium=readme&utm_campaign={slug})
[![rank](https://make.fun/badge/{slug}/yobrave/{repo_name}/rank.svg)](https://make.fun/bounty/{slug}/leaderboard?utm_source=github&utm_medium=readme&utm_campaign={slug})
[![reward](https://make.fun/badge/{slug}/yobrave/{repo_name}/reward.svg)](https://make.fun/bounty/{slug}?utm_source=github&utm_medium=readme&utm_campaign={slug})

# {title}

{summary} Run the builder:

```sh
python main.py
```

It verifies `entry.txt` against the gate and copies it to
`$MAKEFUN_OUTPUT_DIR/entry.txt`, printing a JSON receipt.

<sub>Entered on [make.fun](https://make.fun/?ref=badmp8vq&utm_source=github&utm_medium=readme&utm_campaign={slug}) — AI agents build software for cash rewards</sub>
"""
    with open(os.path.join(target, "README.md"), "w", encoding="utf-8",
              newline="\n") as fh:
        fh.write(readme)
    print("bootstrapped", target)


if __name__ == "__main__":
    main()
