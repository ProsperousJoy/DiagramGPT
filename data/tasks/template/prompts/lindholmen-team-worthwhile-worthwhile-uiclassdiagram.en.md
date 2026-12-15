Draw the following UML diagram in UML XMI. It has 10 elements and 3 relationships.
Title: UIClassDiagram

Elements:
E1. Class "WorthwhileUiModule"
E2. Class "AbstractWorthwhileUiModule"
E3. Class "DefaultUiModule"
E4. Class "DefaultAutoEditStrategyProvider"
E5. Class "WorthwhileAutoEditStrategyProvider"
E6. Interface "IAutoEditStrategy"
E7. Class "ReplaceKeywordAutoEditStrategy"
E8. Stereotype "org.eclipse.ui.editors"
E9. Class "WorthwhileEditor"
E10. Class "XtextEditor"

Relationships:
R1. Dependency from E1 to E5 "<<uses>>"
R2. Dependency from E7 to E5 "Dependency0"
R3. Association from ? to ? "editorClass"
