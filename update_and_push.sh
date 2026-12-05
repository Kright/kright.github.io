set -e

python3 _preprocessing_code/convert_articles_to_posts.py

readonly DATE="$(date '+%Y-%m-%d')"

git add .
git commit -m "update $DATE"
git push
