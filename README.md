# Showing class schedule in a diagram

## tl;dr

File run.sh is a script with each step from scraping html
of the class schedule through generating PDF and SVG
with the 'pic' diagram language processor. 

## Goal
Input should be class schedule for one term,
in html format. 
Output should be a chart showing each class
in columns for days of week, rows for times. 
Overlapping classes are in "subcolumns" so they
don't actually overlap in space, but are in
the same column. 

## Status
scrape.py pulls  basic information from a fixed 
html file, dumped from class schedule. 

conflicts.py dumps records that look like this: 

``` 
A,f,1000,1120,11854,CIS,432
B,f,1000,1050,18225,CIS,111
A,f,1200,1250,17810,CIS,102
```
First column of output is "subcolumn", so CIS 432
and CIS 111 overlap in time so they are drawn 
in different sub-columns of column "f" for Friday,
in rows for 10:00-11:20am and 10:00-10:50am respectively. 
CIS 102 can occupy the same subcolumn as CIS 432
because 12:00-12:50 does not overlap 10:00-11:20
on Friday. 

## Graphical representation

Output of conflicts.py in CSV format is read by
draw_pic.py to create a "pic" script, which can be 
processed by dpic or pic for graphics. 

Typically: dpic -v conflicts.txt >22W.svg
or          dpic -f conflicts.txt >22W.ps
or          dpic -d conflicts.txt >22W.pdf

