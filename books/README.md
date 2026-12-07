# Books and specs

Shared references for writing prompts and for your own approaches (RAG, few-shot, rules).
PDFs are **not committed**: their licenses forbid posting them on networked computers, including private repos.
Everyone keeps their own copy in this folder so paths are identical.

| Book | Edition | How to get it | Script? |
| --- | --- | --- | --- |
| BPMN specification (OMG) | 2.0.2 | Free download | `tools/get_books.sh` |
| UML specification (OMG) | 2.5.1 | Free download | `tools/get_books.sh` |
| ArchiMate specification (The Open Group) | 3.2 | Read online: https://pubs.opengroup.org/architecture/archimate32-doc/ — PDF needs a free Open Group login | manual, save as `books/ArchiMate-3.2.pdf` |
| TOGAF Standard (The Open Group) | 10th ed. | Free Open Group login: https://www.opengroup.org/togaf | manual, save in `books/` |
| Larman, *Applying UML and Patterns* | 3rd ed. | Library or purchase only | manual, `books/private/` |

What *is* committed, because it is our own work derived from the specs (facts, not copied text):
- `schema/vocab.yaml` — allowed element and relationship types per diagram type
- `tools/check_notation.py` rule tables — notation rules taken from the specs

Note on `schema/archimate_relationships.json`: the official ArchiMate 3.2 Appendix B pages require a login,
so the table was built from the Archi project's `relationships.xml` (MIT licence, marked ArchiMate 3.2):
https://github.com/archimatetool/archi . Spot-check a few rows against the spec if you have access.
