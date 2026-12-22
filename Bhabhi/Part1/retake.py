# Generate the alternate takes selected in dialogue.py using the shared decoder.
import sys,runpy
sys.argv=['speak.py','--extra','--low-memory','1','2','3','4','5']
runpy.run_path('speak.py',run_name='__main__')
