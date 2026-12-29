#!/bin/bash
# kop/beigas.sh <l>: pārbaude, būve, bibliotēka, commit, push
set -e; l=$1; L=${l^^}; W=/home/claude/w; C=/home/claude/de-lv-app/courses/en; cd $C
python3 tools/cards_i18n.py check $l visi | tail -1 | tee /tmp/ck_$l; grep -q 'KĻŪDAS 0' /tmp/ck_$l
python3 tools/cards_i18n.py build $l; python3 tools/lesson_i18n.py build $l 2>&1 | tail -1
cd $W; DAT=$(date +%F) python3 kop/bib.py $l HEAD; mkdir -p bib/_riki; cp "/mnt/user-data/uploads/X - Orbiglot/Biblioteka/_riki/"* bib/_riki/; python3 bib/_riki/pielikt_numurus.py $L bib
cd /home/claude/de-lv-app; git checkout -q -- courses/en/tools/__pycache__ 2>/dev/null || true
git add courses/en/cards courses/en/lessons courses/en/variants/us/lessons courses/en/vardnica; git reset -q -- '*__pycache__*' || true
git commit -qm "$L: vārdnīcu pārbaude (kartītes un nodarbības)" || true; for i in 1 2 3; do git fetch -q origin anglu-valoda; git rebase -q origin/anglu-valoda && git push -q origin HEAD:anglu-valoda && break; sleep 5; done; git log --oneline -1
mkdir -p "/mnt/user-data/outputs/Biblioteka/$L"; cp $W/bib/$L/* "/mnt/user-data/outputs/Biblioteka/$L/"
