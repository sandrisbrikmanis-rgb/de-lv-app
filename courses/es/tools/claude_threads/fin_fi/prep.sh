#!/bin/bash
# prep.sh cN k-NN … — pirms pārbaudītāja: meaning violetie pa daļām (arī pēc komata), nesadalīti violetie visās sadaļās,
# galotnes pie spāņu vārdiem (ziņo), check; uzraksta /home/claude/w/cprompt_cN.txt
TAG=$1; shift
ES=/home/claude/de-lv-app/courses/es
cd $ES
python3 tools/claude_threads/fin_mk/split_meaning_mk.py fi "$@"
python3 /home/claude/w/fin/split_purple.py fi "$@"
python3 /home/claude/w/fin/fi_scan.py "$@" | tail -40
FILES=$(printf 'cards/fi/%s.json ' "$@")
ES_HUNSPELL=/home/claude/es/cache/es_ES python3 tools/check_cards_lang.py fi $FILES > /home/claude/w/check_$TAG.txt
tail -1 /home/claude/w/check_$TAG.txt
grep -o '^[EW] [^:]*: [^„(\[]*' /home/claude/w/check_$TAG.txt | sed 's/^\([EW]\) [^ ]* [^ ]* /\1 /' | sort | uniq -c | sort -rn | head -15
sed "s/FILES/$*/; s/review_TAG/review_$TAG/g" tools/claude_threads/checker_fi.txt > /home/claude/w/cprompt_$TAG.txt
