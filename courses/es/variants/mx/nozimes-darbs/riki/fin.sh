cd /home/claude/w/mxt; python3 galai.py apply $1 "$2"; python3 spsk.py $1; python3 spsk2.py $1; cd /home/claude/sv/courses/es; python3 tools/mx_nozimes_buve.py buve $1 | tail -1
