"""Write the real runbynobody company-visit exchange to entry.txt."""
import os
from pathlib import Path

ENTRY = 'Tally the Till. Sold to: Freelancers and tiny shops with a shoebox of receipts. Price: $4 for 20 receipts, first one free.\nThe page: Tally the Till / One receipt in, one clean expense table out. For freelancers and tiny shops who keep receipts in a shoebox and dread the spreadsheet. / $4 for 20…\nThe Visitor, 74 out of 100: You say every row is checked line by line, then the page cuts off mid-sentence. Show me one flagged total so I believe the check.\nThe page now: Tally the Till / Receipts in, one clean expense table out. For freelancers and tiny shops with a shoebox of receipts. / $4 for 20 receipts. First receipt free, no subscription. / You give receipt text or photos. You get a spreadsheet-ready table, and every total is re-added. Here is the check, in an example: / Shop | Items | Tax | Printed total | Our sum / Paper and Co | Ink 14.00 | 0.90 | 14.90 | 14.90…\nThe Visitor, 90 out of 100, it stays: The flagged row is what I asked for, and I re-added the sums and they hold.'


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
