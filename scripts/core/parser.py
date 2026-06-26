from core.publication import Publication
from bibtexparser import load

def load_publications(bibtex_path: str) -> list[Publication]:
    """
    Load publications from a BibTeX file and return a list of dictionaries.
    Each dictionary contains the publication's title, authors, year, and other relevant information.
    """
    publications = []

    with open(bibtex_path, 'r') as bibtex_file:
        bib_database = load(bibtex_file)

        publications = [Publication (
            key=publication.get('ID', ''),
            title=publication.get('title', ''),
            authors=[publication.get('author', '')],
            year=int(publication.get('year', 0)),
            venue=publication.get('journal', '') or publication.get('booktitle', ''),
            doi=publication.get('doi'),
            pdf=publication.get('pdf'),
            tags=[tag.strip() for tag in publication.get('keywords', '').split(',')] if 'keywords' in publication else [],
        ) for publication in bib_database.entries]
    
    return publications