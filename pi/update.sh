#!/bin/bash
set -e
source "$(dirname "$0")/rpa.env"
pip install --upgrade --force-reinstall \
  "git+https://github.com/<you>/rpa-uat-demo.git@${REPO_REF}"
echo "Installed ref ${REPO_REF} for ${APP_ENV}"