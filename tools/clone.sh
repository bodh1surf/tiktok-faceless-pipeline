#!/bin/bash
# Quick working copy: file contents are fetched only when needed, finished videos are left out.
# bash tools/clone.sh <folder> [extra repo folders, e.g. videos]
# Need a skipped folder later: git sparse-checkout add videos      Everything: git sparse-checkout disable
set -e
D=${1:?folder}; shift
git clone -q --filter=blob:none --sparse "${REPO_URL:-https://github.com/bodh1surf/tiktok-faceless-pipeline}" "$D"
cd "$D"
git sparse-checkout set pipeline tools reviews ready covers scripts analytics posting production research runbooks audit docs "$@"
echo "CLONE OK: $D ($(du -sh . | cut -f1))"
