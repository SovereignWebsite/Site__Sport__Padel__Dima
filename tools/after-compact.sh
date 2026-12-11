#!/usr/bin/env bash
# SessionStart hook (matcher "compact"): after Claude compacts this session, print what the keeper must reread.
# Prints paths and public fingerprints only, never file text: the agent reads the files itself.
# Shape copied from Site__Agent__Conductor tools/after-compact.sh (dev, read 11 Dec 2026); Dinis's rule, 11 Dec 2026
# 10:44:10Z, relayed by cl-8.padel.conductor gen 11: a new generation only after 600k, with a hook that fires on compaction.
cd "$(git rev-parse --show-toplevel 2>/dev/null || pwd)" || exit 0
echo "== COMPACTED: reload before anything else (CLAUDE.md is reloaded by Claude itself) =="
echo "1. Run date -u. 2. Re-read restart.md (top, from the contact rule to the end of 'Current holder'), now.md (newest first, top sections), role.md, agent.json. 3. get_session: context_usage and autocompact_state. 4. Record the compaction in now.md (time, tokens before and after). 5. No new generation before 600k. 6. Never use Claude's memory tools."
SID="${CLAUDE_CODE_REMOTE_SESSION_ID:-}"; SID="session_${SID#cse_}"
KEYFILE=$(grep -l -- "$SID" site/keys/*.json 2>/dev/null | head -1)
echo "Session: $SID; public key file naming it: ${KEYFILE:-none found (make your key with tools/setup-signing.sh)}"
[ -n "$KEYFILE" ] && echo "Public fingerprints: $(python3 -I -c "import json,sys;d=json.load(open(sys.argv[1]));print('agent',d.get('agent'),'encryption',d.get('fingerprint'),'signing',d.get('signing_fingerprint'))" "$KEYFILE" 2>/dev/null)"
if git config --local --get user.signingkey >/dev/null 2>&1; then echo "Git signing: set in this clone"; else echo "Git signing: NOT SET, run tools/setup-signing.sh again before committing"; fi
echo "Held: the contact change (docs/drafts/2026-12-05__contact-us.patch) goes to dev only on Dinis's yes to that exact version."
exit 0
