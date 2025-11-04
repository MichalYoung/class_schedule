"""This was an experiment in retrieving a page from the class schedule automatically
through the "requests" library, which is roughly like "curl" for Python.  It failed.
The web API for Duckweb is apparently constructed of wet cardboard. It *really does* require
all those selectors with value "dummy" or empty, and even requires some to be repeated.
"""

import requests

url = "https://duckweb.uoregon.edu/pls/prod/hwskdhnt.P_ListCrse"

"""
https://duckweb.uoregon.edu/pls/prod/hwskdhnt.P_ListCrse?term_in=201502
	sel_attr=%25
	sel_attr=dummy
	sel_camp=%25
	sel_camp=dummy
	sel_cred=dummy
	sel_crn=
	sel_crse=
	sel_day=dummy
	sel_from_cred=
	sel_insm=dummy
	sel_instr=dummy
	sel_levl=%25
	sel_levl=dummy
	sel_open=dummy
	sel_ptrm=dummy
	sel_schd=dummy
	sel_sess=dummy
	sel_subj=CIS
	sel_subj=dummy
	sel_title=
	sel_to_cred=
	sel_tuition=dummy
	sel_weekend=dummy
	begin_hh=0
	begin_mi=0
	begin_ap=a
	end_hh=0
	end_mi=0
	end_ap=a
	submit_btn=Summary
"""

query =  { 'term_in': '201502',
           #'sel_subj': 'dummy',
           'sel_day': 'dummy',
           'sel_schd': 'dummy', 
           'sel_insm': 'dummy',
           #'sel_camp': 'dummy',
           #'sel_levl': 'dummy',
           'sel_sess': 'dummy',
           'sel_instr': 'dummy',
           'sel_ptrm': 'dummy',
           #'sel_attr': 'dummy',
           'sel_cred': 'dummy',
           'sel_tuition': 'dummy',
           'sel_open': 'dummy',
           'sel_weekend': 'dummy',
           'sel_title': '',
           'sel_to_cred': '',
           'sel_from_cred': '',
           'sel_subj': 'CIS',
           'sel_crse': '',
           'sel_crn': '',
           'sel_camp': '%',
           'sel_levl': '%',
           'sel_attr': '%',
           'begin_hh': '0',
           'begin_mi': '0', 
           'begin_ap': 'a', 
           'end_hh': '0', 
           'end_mi': '0',
           'end_ap': 'a',
           'submit_btn': 'Summary'
           }

r = requests.get(url, params=query)
print(r.url)
print(r.text)
