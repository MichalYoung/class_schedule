#! /bin/bash
#
# Demonstrate how the various scripts are chained to produce a
# graphic of class time slots.  Ordinarily you'll be interested in
# just *some* of the courses, so you wouldn't ordinarily want to
# run this script from beginning to end.
#
# Requirements:
#    - You need "beautiful soup 4" installed for Python.  A good approach is
#      to build a Python "virtual environment" like this:
#           python3 -m venv env
#           source env/bin/activate
#           pip install -r requirements.txt
#     then each time you want to use this script, repeat just
#     the "source env/bin/activate" step to make the installed modules available.
#   - Save the html of the class schedule web page from which you want to
#     pull the schedule data.  See data/26W for an example.  This is a manual step
#     because the web API is really wonky.
#
PY=python3         # Python interpreter (Python 3.10 or higher)
DATA=./data/26W    # Find html file there, and place temp files there
PAGE=cs.html

echo "Scraping page, then merging 4xx with 5xx and omitting labs"
$PY scrape.py ${DATA}/${PAGE} \
   | $PY merge_45xx.py \
   | awk '{ if ($0 !~ /[+]/ ) print }' \
   > ${DATA}/table.txt

echo "Determine overlapping courses to assign sub-columns"
$PY conflict.py ${DATA}/table.txt ${DATA}/columns.txt

echo "Crappy graphics using the PIC diagram language"
$PY draw_pic.py ${DATA}/columns.txt ${DATA}/schedule.pic

echo "Got dpic?  This should produce SVG and PDF versions."
# ix has /usr/bin/pic which should be compatible.
# dpic is also available for linux
# (but I'm sure there are better, more modern alternatives for building diagrams like this)
dpic -v ${DATA}/schedule.pic >${DATA}/schedule.svg
dpic -d ${DATA}/schedule.pic  >${DATA}/schedule.pdf

echo "Look in ${DATA} to find .svg and .pdf files"
