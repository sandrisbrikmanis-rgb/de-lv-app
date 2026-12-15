#!/bin/bash
# prep_hu.sh cN k-NN … — pirms pārbaudītāja: meaning violetie pa daļām (arī pēc komata), nesadalīti violetie, iekavu piezīmes violetajos, check;
# uzraksta /home/claude/w/cprompt_cN.txt (no checker_hu.txt)
TAG=$1; shift
ES=/home/claude/de-lv-app/courses/es
cd $ES
python3 tools/claude_threads/fin_mk/split_meaning_mk.py hu "$@"
python3 tools/claude_threads/split_purple.py hu "$@"
python3 tools/claude_threads/purple_paren.py hu "$@"
python3 tools/claude_threads/fin_hu/join_hu.py "$@" | tail -1
python3 tools/claude_threads/fin_hu/blue_hu.py "$@" | tail -1
FILES=$(printf 'cards/hu/%s.json ' "$@")
HUNSPELL_CACHE=/home/claude/cache ES_HUNSPELL=/home/claude/es/cache/es_ES python3 tools/check_cards_lang.py hu $FILES > /home/claude/w/check_$TAG.txt
tail -1 /home/claude/w/check_$TAG.txt
grep -o '^[EW] [^:]*: [^„(\[]*' /home/claude/w/check_$TAG.txt | sed 's/^\([EW]\) [^ ]* [^ ]* /\1 /' | sort | uniq -c | sort -rn | head -15
sed "s/FILES/$*/; s/review_TAG/review_$TAG/g; s/check_TAG/check_$TAG/g" tools/claude_threads/checker_hu.txt > /home/claude/w/cprompt_$TAG.txt
