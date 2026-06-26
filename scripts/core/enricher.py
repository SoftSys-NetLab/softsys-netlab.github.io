from pathlib import Path
"""
TODO Verificar se há chave duplicada
TODO Verificar DOI
TODO Verificar PDF
"""

PDF_FOLDER = Path("static") / "papers"

def add_information(publications):
    """
    Essentially, it just gets PDF file
    """ 
    for publication in publications:
        fullpath = PDF_FOLDER / f"{publication.key}.pdf"
        if fullpath.is_file():
            publication.pdf = fullpath