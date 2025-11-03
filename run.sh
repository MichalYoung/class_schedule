#! /bin/bash
#
# All the steps to draw a timeline of courses taken from one page of the
# class schedule.
# Usage:  run.sh data/22W.html  22W.ps
#    (after saving CIS schedule page to data/22W.html)
#
SRC=$1
TRG=$2
# python3 scrape.py ${SRC} | python3 merge_45xx.py >data/table.txt
python3 conflict.py <data/table.txt | python3 draw_pic.py >TMP.dpic
dpic -d TMP.dpic >${TRG}
