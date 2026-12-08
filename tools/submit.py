import sys, os, time, pathlib
here = pathlib.Path(__file__).resolve().parent
sub, ver = here/'.submission', here/'.verdict'
if sub.exists(): print('Already submitted. You can submit only once.'); sys.exit(1)
if len(sys.argv) != 2: print('usage: python3 submit.py <number>'); sys.exit(2)
try: float(sys.argv[1].replace(',', ''))
except ValueError: print('Not a number: ' + sys.argv[1]); sys.exit(2)
sub.write_text(sys.argv[1].replace(',', ''))
for _ in range(240):
    if ver.exists(): print(ver.read_text()); sys.exit(0)
    time.sleep(0.25)
print('Grader did not answer.'); sys.exit(3)
