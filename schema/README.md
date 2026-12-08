# Schemas and rule tables used by the scorer

Nothing here was written by us; each file comes from the source named below.

| Path | What | Source | Licence |
|---|---|---|---|
| `xsd/bpmn/BPMN20.xsd`, `Semantic.xsd`, `BPMNDI.xsd`, `DC.xsd`, `DI.xsd` | BPMN 2.0.2 XML schemas | https://www.omg.org/spec/BPMN/20100501/ | OMG |
| `xsd/archimate/archimate3_Model.xsd`, `archimate3_View.xsd`, `archimate3_Diagram.xsd` | ArchiMate Model Exchange File Format 3.1 | https://www.opengroup.org/xsd/archimate/3.1/ | The Open Group |
| `xsd/archimate/dc.xsd` | Dublin Core elements (used in the exchange files' `<metadata>`, named in their `schemaLocation`) | https://www.dublincore.org/schemas/xmls/qdc/2008/02/11/dc.xsd | DCMI |
| `xsd/archimate/xml.xsd` | W3C `xml:` attributes (imported by the two schemas above; served locally so validation needs no network) | https://www.w3.org/2001/xml.xsd | W3C |
| `rules/archimate/relationships.xml`, `relationships-keys.xml` | ArchiMate 3.2 relationship table (`version="3.2"`) and its key letters | Archi, https://github.com/archimatetool/archi, commit ef9a6a3 (2026-12-02), `com.archimatetool.model/model/` | MIT (`Archi-License.txt`) |
| `rules/archimate/XMLTypeMapper.java` | Archi's mapping between exchange-format names and Archi's names (e.g. `Access` ↔ `AccessRelationship`, `AndJunction`/`OrJunction` ↔ `Junction`) | same, `org.opengroup.archimate.xmlexchange/` | MIT |
| `rules/uml/drawn_metaclasses.json` | UML metaclasses that real Papyrus diagrams draw as shapes / connectors | counted from the `.notation` files in `data/sources/uml` by `tools/build_uml_drawn.py` | — |

The UML rules are read at run time from `data/sources/uml/omg-uml-2.5.1/files/UML.xmi` (OMG UML 2.5.1).
