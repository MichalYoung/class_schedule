"""
Scrape an HTML file saved from class schedule
and produce a line-oriented text file that can be 
processed by the conflict finder.
"""

from bs4 import BeautifulSoup
import argparse
import sys
import io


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


def scrape(input: io.IOBase, output: io.IOBase):
    """Scrape a file, callable from another module"""
    soup = BeautifulSoup(input, "lxml")
    table = soup.find("table", class_="datadisplaytable")
    rows = table.find_all("tr")

    for row in rows:
        columns = row.find_all("td", class_="dddefault")
        if len(columns) < 11:
            continue
        cols = list(map(content, columns))
        course_num = "{} {}".format(cols[0], cols[1])
        desc = cols[2]
        crn = cols[4]
        time = str(cols[7])
        days = str(cols[8])
        if stoplist(course_num, desc, time, days):
            continue
        if desc in ["+ Dis", "+ Lab"]:
            course_num += "+"
        for day in days:
            print("{} {} {} {}".format(day, time, crn, course_num), file=output)


def content(tag):
    """All text under tag, as a single string"""
    return " ".join(tag.strings)

def stoplist(course_num, desc, time, days):
    """Things we don't want to see in the schedule"""
    # if "+ Lab" in desc:
    #   return True
    # if "+ Dis" in desc:
    #    return True
    if time == "tba":
        return True
    if days == "\xa0" or days == "":
        # UO class schedule often contains \xa0 for
        # days of a class that has no fixed schedule
        return True
    if time == "-" or time == "" or time == "\xa0":
        return True
    return False


def main():
    args = cli()
    scrape(args.input, args.output)

if __name__ == "__main__":
    main()


    
