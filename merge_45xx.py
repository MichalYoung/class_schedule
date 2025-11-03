"""At UO, each 5xx course has a 4xx equivalent (but not vice versa).
Rather than show 422 and 522 as distinct courses, for example, we
want to show 422/522 as one class.  This script merges entries in
the .tbl file.
"""
from typing import List
import argparse
import io
import sys

def cli() -> object:
    """Returns an environment with binding for input file"""
    parser = argparse.ArgumentParser(description="Scrape schedule information from course catalog page")
    parser.add_argument("input", type=argparse.FileType("r"),
                        nargs="?", default=sys.stdin,
                        help="Input file, an html page dumped from UO class schedule; default stdin")
    parser.add_argument("output", type=argparse.FileType("w"),
                        nargs="?", default=sys.stdout,
                        help="Output file; defaults to stdout")
    args = parser.parse_args()
    return args

# So we can access row elements by name
schema = ["day", "times", "crn", "subj", "num"]
slot = {}
for slot_num in range(len(schema)):
    slot[schema[slot_num]] = slot_num

def read_tbl(f: io.TextIOBase) -> List[List[str]]:
    tbl = []
    for line in f:
        fields = line.split()
        assert len(fields) == len(schema)
        tbl.append(fields)
    return tbl

def consolidate(tbl: List[List[str]]) -> List[List[str]]:
    """Consolidates 5xx course entries with corresponding 4xx course entries"""
    # Two pass algorithm.
    has_5xx = set()
    for row in tbl:
        num = row[slot["num"]]
        if num.startswith("5"):
            fourxx_version = "4" + num[1:]
            has_5xx.add(fourxx_version)
            row[slot["num"]] = fourxx_version + "/" + num
            # Now 5xx renamed to 4xx/5xx
    pruned = []
    for row in tbl:
        num = row[slot["num"]]
        if num not in has_5xx:
            pruned.append(row)
    return pruned

def write_tbl(f: io.TextIOBase, tbl: List[List[str]]):
    for row in tbl:
        line = " ".join(row)
        print(line, file=f)

def main():
    args = cli()
    tbl = read_tbl(args.input)
    consolidated = consolidate(tbl)
    write_tbl(args.output, consolidated)

if __name__ == "__main__":
    main()










