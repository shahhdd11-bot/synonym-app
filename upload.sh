#!/bin/bash
git add app.py db.py upload.sh
git commit -m "$1"

git push -u origin main
git add app.py db.py upload.sh Dockerfile