"""'Draw' the class schedule using the PIC language.

Input looks like this:

A,w,1400,1520,11826,CIS,322
B,w,1400,1450,11856,CIS,451
C,w,1400,1450,11775,CIS,110
B,w,1500,1550,11850,CIS,420

First column is "subcolumn", for overlapping appointments in a time period.  A is first
subcolumn, B is second, etc.  (Usually we need only 3).
Second is day of week, "m", "t", "w", "r", "f"
Third and fourth are start and end times, respectively
Finally, subject code ("CIS") and course number ("420")
"""
import csv
import sys
import io
import argparse

def cli() -> object:
    """Returns an environment with binding for input file"""
    parser = argparse.ArgumentParser(description="Produce PIC diagram spec from conflicts table")
    parser.add_argument("input", type=argparse.FileType("r"),
                        nargs="?", default=sys.stdin,
                        help="Input file, produced by conflicts.py; default stdin")
    parser.add_argument("output", type=argparse.FileType("w"),
                        nargs="?", default=sys.stdout,
                        help="Output file for PIC language spec; defaults to stdout")
    args = parser.parse_args()
    return args

prologue = """
.PS

# Dimensions
inch = 1.0
cm = inch / 2.54
pt = inch / 72
page_height = 11 * inch
page_width = 8.5 * inch
bottom_gutter = 0.75 * inch
top_gutter = 1 * cm
left_gutter = 1 * inch
text_top = page_height - top_gutter

# Time as spatial dimension
n_hours = 18 - 8
hour = (page_width - left_gutter) / n_hours
minute = hour / 60

# Time placement
define to_minutes { ($1 % 100 + 60* int($1/100)) }
begin_time = to_minutes(800)
define timex {left_gutter + (to_minutes($1) - begin_time) * minute}


# Label times along the bottom

"8a" with .sw at timex(0800), 1 * cm
"9a" with .sw at timex(0900), 1 * cm
"10a" with .sw at timex(1000), 1 * cm
"11a" with .sw at timex(1100), 1 * cm
"12" with .sw at timex(1200), 1 * cm
"1p" with .sw at timex(1300), 1 * cm
"2p" with .sw at timex(1400), 1 * cm
"3p" with .sw at timex(1500), 1 * cm
"4p" with .sw at timex(1600), 1 * cm
"5p" with .sw at timex(1700), 1 * cm

# Time grid
define hour_mark { line from timex($1), bottom_gutter to timex($1),text_top }
hour_mark(0800)
hour_mark(0900)
hour_mark(1000)
hour_mark(1100)
hour_mark(1200)
hour_mark(1300)
hour_mark(1400)
hour_mark(1500)
hour_mark(1600)
hour_mark(1700)

n_days = 5
day_ht = (page_height - bottom_gutter) / n_days
subcol_height = day_ht / 5

line from left_gutter,bottom_gutter to page_width,bottom_gutter
line from left_gutter, bottom_gutter + 1 * day_ht to page_width, bottom_gutter + 1 * day_ht
line from left_gutter, bottom_gutter + 2 * day_ht to page_width, bottom_gutter + 2 * day_ht
line from left_gutter, bottom_gutter + 3 * day_ht to page_width, bottom_gutter + 3 * day_ht
line from left_gutter, bottom_gutter + 4 * day_ht to page_width, bottom_gutter + 4 * day_ht

# Label days along the left
"Fri" rjust with .se at left_gutter + 1 * cm, bottom_gutter + 0 * day_ht
"Thu" rjust with .se at left_gutter + 1 * cm, bottom_gutter + 1 * day_ht
"Wed" rjust with .se at left_gutter + 1 * cm, bottom_gutter + 2 * day_ht
"Tue" rjust with .se at left_gutter + 1 * cm, bottom_gutter + 3 * day_ht
"Mon" rjust with .se at left_gutter + 1 * cm, bottom_gutter + 4 * day_ht
"""

coda = """
.PE
"""

# Map day and sub-column to offsets
SUBCOLS = {"A": 0, "B": 1, "C": 2,"D": 3, "E": 4}
DAYS = {"m": 0, "t": 1, "w": 2, "r": 3, "f": 4}
def add_class_box(entry: list, f: io.IOBase):
    """Write the entry for one line of conflicts table"""
    "B,w,1500,1550,11850,CIS,420"
    sub_col, day_of_week, start, finish, crn, subject, course_num = entry
    print(f"""
    llx = timex({start})
    urx = timex({finish})
    from_top = top_gutter + {DAYS[day_of_week]} * day_ht + {SUBCOLS[sub_col]} * subcol_height
    lly = page_height - from_top
    ury = lly + subcol_height
    box fill 1 height subcol_height width (urx - llx) with .nw at (llx, lly) "{subject}" "{course_num}"
    """, file=f)

def main():
    args = cli()
    reader = csv.reader(args.input)
    print(prologue, file=args.output)
    for row in reader:
        add_class_box(row, f=args.output)
    print(coda, file=args.output)

if __name__ == "__main__":
    main()