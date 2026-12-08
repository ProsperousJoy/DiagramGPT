"""Score a model's diagram against the real reference diagram, both read straight from their XML.

Modules:
  common     graph type, safe XML parsing, the official XSDs
  bpmn       BPMN 2.0 XML (OMG BPMN 2.0.2) reader + rules quoted from the BPMN spec
  archimate  ArchiMate Model Exchange File Format reader + the ArchiMate 3.2 relationship table (Archi)
  uml        UML XMI reader (Eclipse UML2 / OMG XMI; diagrams from Papyrus .notation) + OCL rules from UML.xmi
  match      pairing of elements, element / relationship / nesting F1, layout match
  syntax     syntactic accuracy: official XSD + quoted rules
  score      score(output, task) -> all metrics, and the command line
"""
