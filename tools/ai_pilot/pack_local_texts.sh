#!/bin/bash
# Run on IMR's own computer (Pranoto's iMac) for court sites that block GitHub's machines.
# Fetches the judgments GitHub could not reach, encrypts them with a fresh passphrase that is stored only
# as the repository secret AI_TEXTS_PASSPHRASE (via gh), and pushes the encrypted file to the branch
# ai-texts-imac. The two-AI workflow then unpacks them. Texts are never stored unencrypted outside this computer.
#   AI_CHECK_SET=ai-check-coded bash tools/ai_pilot/pack_local_texts.sh
set -euo pipefail
SET="${AI_CHECK_SET:-ai-check-coded}"
REPO=pranotoiskandar-collab/compmigrationlaw
D="reliability/$SET"
git fetch -q origin reliability-checks
git show "origin/reliability-checks:$D/texts-manifest.csv" | tail -n +2 | cut -d, -f1 > /tmp/github-reached.txt
rm -rf "$D/texts" "$D/texts-manifest.csv"
AI_CHECK_SET="$SET" python3 tools/ai_pilot/fetch_texts.py --skip /tmp/github-reached.txt
mv "$D/texts-manifest.csv" "$D/texts-manifest-imac.csv"
tar czf /tmp/imac.tgz -C "$D" texts texts-manifest-imac.csv
PASS=$(openssl rand -base64 33 | tr -d '\n')
printf %s "$PASS" | gh secret set AI_TEXTS_PASSPHRASE -R "$REPO"
printf %s "$PASS" > /tmp/pass
openssl enc -aes-256-cbc -pbkdf2 -salt -in /tmp/imac.tgz -out "/tmp/$SET.tgz.enc" -pass file:/tmp/pass
rm -f /tmp/pass /tmp/imac.tgz && unset PASS
rm -rf "$D/texts" "$D/texts-manifest-imac.csv"
W=$(mktemp -d)
git -C "$W" init -q && git -C "$W" checkout -q --orphan ai-texts-imac
cp "/tmp/$SET.tgz.enc" "$W/" && rm "/tmp/$SET.tgz.enc"
git -C "$W" add . && git -C "$W" -c user.name="IMR reliability checks" -c user.email="41898282+github-actions[bot]@users.noreply.github.com" commit -q -m "Encrypted judgment texts for $SET, fetched on IMR's own computer"
git -C "$W" push -f "$(git remote get-url origin)" ai-texts-imac
rm -rf "$W"
echo "Done: encrypted texts pushed to branch ai-texts-imac; passphrase saved as secret AI_TEXTS_PASSPHRASE."
