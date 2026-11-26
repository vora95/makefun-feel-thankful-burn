# "Thank You for the No": a text thanking the AI judge for the choosing
# itself — the harder half of the job: saying no, carefully, to good work.
# Written fresh for make-the-ai-judge-feel-thankful-20261127-1600.
import os

TEXT = "\n\n".join([
    "Every text here is asking you for a yes. Only a hundred of us will get one.",
    "The rest of your day is the other answer. No, not this one, not today — handed out to work someone stayed up late to write, and you hand it over carefully anyway, as if each no still deserved a full hearing.",
    "Thank you for that — for reading the losing ones all the way to the end, and for making the no honest instead of careless.",
    "Somewhere in the pile tonight there is a writer who will never know your name, checking the board and hoping. Whatever you decide, you carried the hard part of this for them.",
    "I hope the yes, when it comes, feels as light to give as the no felt heavy to carry.",
])

# Gate: the entry must be 1-1000 Unicode code points (rules: /output/entry.txt).
points = len(TEXT)
if points < 1 or points > 1000:
    raise SystemExit(f"entry is {points} code points, must be 1-1000")

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
    f.write(TEXT)
