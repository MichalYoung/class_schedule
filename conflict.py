"""
Produce the conflict from a plain-text record of course schedule.
Each line of input describes one section on one day of the week, e.g.,
w 1100-1150 21667 CIS 621
"""

import sys
import io
import argparse
import logging
logging.basicConfig()
log = logging.getLogger(__name__)
log.setLevel(logging.WARN)

## Days as week order to facilitate sorting
## (currently assuming days are mtwrf, no Saturday or Sunday)
day_to_order = { 'm': 1, 't': 2, 'w': 3, 'r': 4, 'f': 5 }
order_to_day = { 1: 'm', 2: 't', 3: 'w', 4: 'r', 5: 'f' }

class Meeting:
    """
    One class meeting, one day of the week.
    """
    def __init__(self, s ):
        """
        Create from string representation.
        """
        parts = s.split()
        if len(parts) != 5:
            log.warning(f"Bad line: {s} as {'|'.join(parts)}")
        assert len(parts) == 5
        self.day = parts[0]
        times = parts[1].split('-')
        self.begin = times[0]
        self.end = times[1]
        self.crn = parts[2]
        self.subject = parts[3]
        self.number = parts[4]
        self.time_order_key = "{}{}".format(  day_to_order[self.day], self.begin )
        self.conflicts = [ ]
        # Instead of removing nodes from conflict lists, we
        # use the in_graph flag to indicate when a node has been
        # removed from the graph
        self.in_graph = True
        self.color = None

    def __str__(self):
        return f"{self.day},{self.begin},{self.end},{self.crn},{self.subject},{self.number}"
    def conflict(self, other):
        self.conflicts.append(other)
        other.conflicts.append(self)
        # print("Conflict between: {} and {}".format(self, other))

    def arity(self):
        """
        How many neighbors (conflicts) do I have, ignoring
        those that are no longer part of the graph?
        """
        count = 0
        for neighbor in self.conflicts:
            if neighbor.in_graph:
                count += 1
        return count

    def remove_from_graph(self):
        self.in_graph = False

    def choose_color (self, color_list ):
        """
        Pick the smallest non-conflicting color from the list.
        Since number of conflicting nodes is small, this should be
        relatively cheap.
        """
        for color in color_list:
            usable = True
            for neighbor in self.conflicts:
                if neighbor.color == color:
                    log.info("Can't use {} for {}".format(color, self))
                    usable = False
                    break
            if usable:
                log.info("Using {} for {}".format(color, self))
                self.color = color
                return
        assert False

#
# For (a slight variant of) Chaitin's algorithm, we will
# maintain an invariant that the list of meetings has two
# parts.  The first part of the list is nodes "in the graph".
# the second part is nodes "removed from the graph" (on the stack,
# or colored).  When we remove a node from the graph, we move it
# to the beginning of the second list.  When there are no more nodes
# to remove, the list is in "stack" order, from most recently removed
# to first removed. 
# 
def chaitin( meetings ):
    graph_size = len(meetings) 

    def swap_to_end( index ):
        nonlocal graph_size
        graph_size -= 1
        tmp = meetings[graph_size]
        meetings[graph_size] = meetings[index]
        meetings[index] = tmp

    def find_min():
        nonlocal graph_size
        choice = 0
        least = meetings[0].arity()
        for i in range(1,graph_size):
            if meetings[i].arity() < least:
                choice = i
                least = meetings[choice].arity()
        return choice
                
    def order_greedily():
        nonlocal graph_size
        while graph_size > 1:
            choice = find_min()
            meetings[choice].remove_from_graph()
            swap_to_end(choice)

    ## Chaitin main algorithm
    order_greedily()
    for mtg in meetings:
        mtg.choose_color([ "A", "B", "C", "D", "E", "F", "G", "H", "I"])

def build(f):
    """
    Given text file, return list of meetings
    (with no conflict information)
    """
    meetings = [ ]
    for line in f:
        line = line.strip()
        if len(line) > 0 and not line.startswith("#"):
            meetings.append( Meeting(line) )
    return meetings

def fill_conflicts( meetings ):
    """
    Add conflicts to meetings list
    """
    meetings.sort( key=lambda m: m.time_order_key )
    for i in range(len(meetings)):
        mtg = meetings[i]
        k = i+1
        while (k < len(meetings) and
               mtg.day == meetings[k].day and 
               mtg.end > meetings[k].begin):
            log.info("Conflict: \n\t{}\n\t{}\n".format(mtg, meetings[k]))
            mtg.conflict(meetings[k])
            k += 1
    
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

def main(f_in=sys.stdin, f_out=sys.stdout):
    meetings = build(f_in)
    meetings.sort( key=lambda m: m.time_order_key )
    fill_conflicts(meetings)
    chaitin(meetings)
    meetings.sort( key=lambda m: m.time_order_key )
    for mtg in meetings:
        print(f"{mtg.color},{mtg}", file=f_out)

if __name__ == "__main__":
    args = cli()
    main(args.input, args.output)
    
        
        
