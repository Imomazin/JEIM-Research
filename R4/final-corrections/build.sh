set -e
S=/root/.claude/skills/synced/40161ffa-e695-4cf2-afcb-e65af0122a51_0544811b-4a1b-40be-af41-acc1880ecdb3/docx/scripts
python3 track.py tracked /tmp/doc_tr.xml && python3 track.py clean /tmp/doc_cl.xml
for m in tr cl; do rm -rf b_$m; cp -r un b_$m; cp /tmp/doc_$m.xml b_$m/word/document.xml; cp fig/figure1.png b_$m/word/media/image1.png; cp fig/figure2.png b_$m/word/media/image2.png; (cd b_$m && rm -f ../$m.docx && zip -XrDyq ../$m.docx .); done
python3 $S/office/validate.py tr.docx --original baseline.docx --author Claude 2>&1 | tail -1; python3 $S/office/validate.py cl.docx --original baseline.docx 2>&1 | tail -1
python3 $S/accept_changes.py tr.docx tr_acc.docx >/dev/null 2>&1
for f in tr_acc cl; do pandoc -t plain --wrap=none $f.docx -o $f.txt; done; diff tr_acc.txt cl.txt >/dev/null && echo IDENTICAL
