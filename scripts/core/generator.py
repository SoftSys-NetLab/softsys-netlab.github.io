import shutil
from pathlib import Path
from jinja2 import Template

PATH = Path("content") / "publications"
TEMPLATE = Path("scripts") / "templates" /"publication.md.j2"

def delete_folder():
    for item in PATH.iterdir():
        if item.is_dir():
            shutil.rmtree(item)
            print(f'Removed {item} folder.')

def create_folder(element):
    new_folder = PATH / element.key
    print(new_folder)
    new_folder.mkdir(parents=True, exist_ok=True)

    data = {
        "title": element.title,
        "year": element.year,
        "venue": element.venue,
        "authors": element.authors,
        "tags": element.tags
    }

    conteudo_template = TEMPLATE.read_text(encoding="utf-8")
    template = Template(conteudo_template)
    md_final = template.render(data)

    output = new_folder / f'index.md'
    output.write_text(md_final, encoding="utf-8")


def generate(publications):
    delete_folder()
    for element in publications:
        create_folder(element)