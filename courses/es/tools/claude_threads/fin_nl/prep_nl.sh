#!/bin/bash
# prep_nl.sh cN k-NN … — pirms pārbaudītāja: meaning violetie pa daļām (arī pēc komata), nesadalīti violetie, iekavu piezīmes violetajos, check;
# uzraksta /home/claude/w/cprompt_cN.txt (no checker_nl.txt)
TAG=$1; shift
ES=/home/claude/de-lv-app/courses/es
cd $ES
python3 tools/claude_threads/fin_mk/split_meaning_mk.py nl "$@"
python3 tools/claude_threads/split_purple.py nl "$@"
python3 tools/claude_threads/purple_paren.py nl "$@"
python3 tools/claude_threads/fin_nl/blue_nl.py "$@" | tail -1
FILES=$(printf 'cards/nl/%s.json ' "$@")
HUNSPELL_CACHE=/home/claude/cache ES_HUNSPELL=/home/claude/es/cache/es_ES python3 tools/check_cards_lang.py nl $FILES > /home/claude/w/check_$TAG.txt
tail -1 /home/claude/w/check_$TAG.txt
grep -o '^[EW] [^:]*: [^„(\[]*' /home/claude/w/check_$TAG.txt | sed 's/^\([EW]\) [^ ]* [^ ]* /\1 /' | sort | uniq -c | sort -rn | head -15
sed "s/FILES/$*/; s/review_TAG/review_$TAG/g; s/check_TAG/check_$TAG/g" tools/claude_threads/checker_nl.txt > /home/claude/w/cprompt_$TAG.txt
