from pathlib import Path
from core.parser import load_publications
from core.enricher import add_information
from core.generator import generate

BASE_DIR = Path(__file__).resolve().parent.parent.parent
BIBTEX_PATH = BASE_DIR / "data" / "bib" / "publications.bib"

class Pipeline:
    """
    A class representing a data processing pipeline.
    """
    def __init__(self):
        print("Running the data processing pipeline...")
        self.bibtex_path = BIBTEX_PATH


    def load(self) -> list:
        """
        Load publications from a BibTeX file and return a list of Publication objects.
        """
        
        print("Loading publications from BibTeX file...")
        publications = load_publications(self.bibtex_path)
        print(f"({len(publications)}) publications loaded from BibTeX file.")

        return publications
    

    def enrich(self, publications):
        print("Verifying all data, checking PDF...")
        add_information(publications)
        return publications

    def gen(self, publications):
        generate(publications)

    '''pipeline.validate()
    pipeline.generate()
    pipeline.finish()'''