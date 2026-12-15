#!/bin/bash
# prep_is.sh cN k-NN … — pirms pārbaudītāja: meaning violetie pa daļām (arī pēc komata), nesadalīti violetie, iekavu piezīmes violetajos, check;
# uzraksta /home/claude/w/cprompt_cN.txt (no checker_is.txt)
TAG=$1; shift
ES=/home/claude/de-lv-app/courses/es
cd $ES
python3 tools/claude_threads/fin_mk/split_meaning_mk.py is "$@"
python3 tools/claude_threads/split_purple.py is "$@"
python3 tools/claude_threads/purple_paren.py is "$@"
python3 tools/claude_threads/fin_is/blue_is.py "$@" | tail -1
FILES=$(printf 'cards/is/%s.json ' "$@")
HUNSPELL_CACHE=/home/claude/cache ES_HUNSPELL=/home/claude/es/cache/es_ES python3 tools/check_cards_lang.py is $FILES > /home/claude/w/check_$TAG.txt
tail -1 /home/claude/w/check_$TAG.txt
grep -o '^[EW] [^:]*: [^„(\[]*' /home/claude/w/check_$TAG.txt | sed 's/^\([EW]\) [^ ]* [^ ]* /\1 /' | sort | uniq -c | sort -rn | head -15
sed "s/FILES/$*/; s/review_TAG/review_$TAG/g; s/check_TAG/check_$TAG/g" tools/claude_threads/checker_is.txt > /home/claude/w/cprompt_$TAG.txt
