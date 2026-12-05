from pathlib import Path
from typing import List, Dict
import shutil
import logging
from slugify import slugify
import re
import urllib.parse

site_root = Path(".")
articles_dir = site_root / "../my-articles"
posts_dir = site_root / "_posts"
assets_images_dir = site_root / "assets" / "images"

logging.basicConfig(level=logging.DEBUG)
log = logging.getLogger("main")

assert articles_dir.exists()
assert posts_dir.exists()


# %%
def make_articles_list(articles_dir: Path) -> List[Path]:
    # служебные каталоги (.git, .obsidian, _translation и т.п.) статьями не считаются
    possible_dirs = [d for d in articles_dir.iterdir() if d.is_dir() and not d.name.startswith((".", "_"))]

    articles = []
    for d in possible_dirs:
        for d2 in [d] + [dd for dd in d.iterdir() if dd.is_dir()]:
            for f in d2.iterdir():
                if f.is_file() and (f.name.endswith(".md") or f.name.endswith(".html")):
                    articles.append(f)
    return articles

def generate_old_jekyll_url(name_without_ext, date):
    match = re.match(r'^(\d{4})-(\d{2})-(\d{2})', date)
    if not match:
        return None # Если файл не соответствует формату статьи Jekyll
        
    year, month, day = match.groups()
    
    # 3. Эмулируем поведение Jekyll slugify:
    # Заменяем всё, что не является буквой, цифрой или дефисом, на дефис
    # \w включает буквы (в т.ч. кириллицу), цифры и подчеркивание
    slug = re.sub(r'[^\w\-]+', '-', name_without_ext)
    
    # Схлопываем несколько дефисов подряд в один
    slug = re.sub(r'-+', '-', slug)
    
    # Убираем дефисы по краям (если вдруг спецсимволы были в начале/конце)
    slug = slug.strip('-')
    
    # 4. Собираем старый URL
    # jekyll-redirect-from отлично понимает читаемую кириллицу, поэтому можно
    # возвращать ссылку прямо так, без превращения в страшные %D0%BD:
    url = f"/{year}/{month}/{day}/{slug}.html"
    
    # Но если вы хотите прямо "ту самую" закодированную ссылку, раскомментируйте это:
    encoded_slug = urllib.parse.quote(slug)
    url = f"/{year}/{month}/{day}/{encoded_slug}.html"
    
    return url



articles_lst = make_articles_list(articles_dir)


# %%
# Переводы лежат рядом с оригиналом и называются "Статья.en.md".
# Оригинал и перевод связываются в Jekyll через одинаковый `ref` во front matter.
translation_langs = ["en"]


def split_lang(article_path: Path) -> tuple[str, str | None]:
    """'Статья.en.md' -> ('Статья', 'en'), 'Статья.md' -> ('Статья', None)"""
    for lang in translation_langs:
        if article_path.stem.endswith(f".{lang}"):
            return article_path.stem[:-len(lang) - 1], lang
    return article_path.stem, None


def has_translation(article_path: Path) -> bool:
    return any(article_path.with_name(f"{article_path.stem}.{lang}{ext}").exists()
               for lang in translation_langs for ext in [".md", ".html"])


# %%
# У каждой статьи есть front matter, в нём обязательны `title` и `date` (дата публикации).
def split_frontmatter(article_path: Path) -> tuple[str, str]:
    """'---\\ntitle: "Статья"\\n---\\nтекст' -> ('title: "Статья"\\n', 'текст')"""
    match = re.match(r'---\n(.*?\n)---[ \t]*\n', article_path.read_text(), re.DOTALL)
    if match is None:
        raise ValueError(f"{article_path}: нет front matter")
    return match.group(1), match.string[match.end():]


def frontmatter_fields(frontmatter: str) -> Dict[str, str]:
    """Поля верхнего уровня; от многострочного значения остаётся только первая строка"""
    return dict(re.findall(r'^(\w+): *(.*)$', frontmatter, re.MULTILINE))


def read_date(article_path: Path) -> str:
    fields = frontmatter_fields(split_frontmatter(article_path)[0])
    if "title" not in fields:
        raise ValueError(f"{article_path}: во front matter нет title")
    if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', fields.get("date", "")):
        raise ValueError(f"{article_path}: во front matter нужна дата публикации в виде 'date: 2026-01-31'")
    return fields["date"]


def add_missing_fields(frontmatter: str, fields: Dict[str, str | List[str]]) -> str:
    def to_yaml(key: str, value: str | List[str]) -> str:
        if isinstance(value, list):
            return f"{key}:\n" + "".join(f"  - {item}\n" for item in value)
        return f"{key}: {value}\n"

    existing = frontmatter_fields(frontmatter)
    return "".join(to_yaml(key, value) for key, value in fields.items() if key not in existing) + frontmatter


# %%
def convert_md_links(article_text: str, date_by_name: Dict[str, str]) -> str:
    def replace_link(match):
        link_target = match.group(1)
        if link_target.startswith(('http://', 'https://')):
            return match.group(0)

        anchor = ""
        if '#' in link_target:
            idx = link_target.index('#')
            anchor = link_target[idx:]
            link_target = link_target[:idx]

        filename = Path(link_target).name
        if filename in date_by_name:
            date = date_by_name[filename]
            stem = Path(filename).stem
            slug = slugify(stem)
            permalink = f"/{date.replace('-', '/')}/{slug}/"
            log.debug(f"convert md link '{filename}' -> '{permalink}{anchor}'")
            return f"]({permalink}{anchor})"
        return match.group(0)

    return re.sub(r'\]\(([^)]+\.md[^)]*)\)', replace_link, article_text)


def process_article(article_path: Path, date: str, date_by_name: Dict[str, str], dry_run: bool = False):
    log.debug(f"")
    log.debug(f"start processing {article_path}")

    images_dir = article_path.parent / 'imgs'
    if not images_dir.exists():
        images_dir = article_path.parent / 'img'

    article_path_new = posts_dir / f"{date}-{article_path.name.replace(' ', '-')}"
    frontmatter, article_text = split_frontmatter(article_path)

    if article_path.suffix == ".md":
        images_names_list = []
        if images_dir.exists():
            images_names_list = [img.name for img in images_dir.iterdir()]
            relative_images_dir = (images_dir.parent.resolve()).relative_to(articles_dir.resolve())
            new_images_dir = assets_images_dir / relative_images_dir

            log.debug(f"copy images to {new_images_dir}, images = [{', '.join(images_names_list)}]")
            if not dry_run:
                shutil.copytree(images_dir, new_images_dir, dirs_exist_ok=True)

        for image in images_names_list:
            for prefix in ["imgs", "img"]:
                text = f"]({prefix}/{image})"
                new_text = f"](/{new_images_dir.relative_to(site_root)}/{image})"
                log.debug(f"replace '{text}' with '{new_text}'")
                article_text = article_text.replace(text, new_text)

                text = f"""src="{prefix}/{image}\""""
                new_text = f"""src="/{new_images_dir.relative_to(site_root)}/{image}\""""
                log.debug(f"replace '{text}' with '{new_text}'")
                article_text = article_text.replace(text, new_text)

        languages = {line for line in article_text.split('\n') if line.startswith('```') and len(line) > 3}
        for language in languages:
            log.debug(f"replace '{language} with {language.lower()}")
            article_text = article_text.replace(language + '\n', language.lower() + '\n')

        article_text = convert_md_links(article_text, date_by_name)

    permalink = f"/{date.replace('-', '/')}/{slugify(article_path.stem)}/"
    redirect_from = generate_old_jekyll_url(article_path.stem, date)

    base_stem, lang = split_lang(article_path)
    generated_fields: Dict[str, str | List[str]] = {}
    if lang is not None:
        generated_fields["lang"] = lang
    if lang is not None or has_translation(article_path):
        generated_fields["ref"] = slugify(base_stem)
    generated_fields["redirect_from"] = [redirect_from]
    generated_fields["permalink"] = permalink
    article_text = "---\n" + add_missing_fields(frontmatter, generated_fields) + "---\n" + article_text

    if not dry_run:
        shutil.copy(article_path, article_path_new)
    log.debug(f"copy article {article_path} -> {article_path_new}")

    log.debug(f"write new text to {article_path_new}")
    if not dry_run:
        article_path_new.write_text(article_text)


# %%

date_by_name = {article.name: read_date(article) for article in articles_lst}

for article in articles_lst:
    process_article(article_path=article, date=date_by_name[article.name], date_by_name=date_by_name, dry_run=False)

# %%
