"""Bibliographic rows of the chapters of Lynch, ed. (2003), Pacific Linguistics 550."""


def chapter(id, author, title, pages, notes, suffix=""):
    return dict(id=id, author=author, year="2003", year_suffix=suffix, title=title, kind="comparative", pub_type="chapter",
                container_title="Issues in Austronesian historical phonology", editors="Lynch, John", pages=pages, place="Canberra",
                publisher="Pacific Linguistics", series="Pacific Linguistics 550",
                url_or_doi="https://doi.org/10.15144/PL-550." + pages.split("-")[0], notes=notes)
