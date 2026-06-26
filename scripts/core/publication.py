from dataclasses import dataclass

@dataclass
class Publication:
    key: str
    title: str
    authors: list[str]
    year: int
    venue: str
    doi: str | None
    pdf: str | None
    tags: list[str]

    def __str__(self) -> str:
        return f"Publication\n\
        key={self.key}\n\
        title={self.title}\n\
        authors={self.authors}\n\
        year={self.year}\n\
        venue={self.venue}\n\
        doi={self.doi}\n\
        pdf={self.pdf}\n\
        tags={self.tags}"