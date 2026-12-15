Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 10 elemen dan 3 hubungan.
Judul: UIClassDiagram

Elemen:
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

Hubungan:
R1. Dependency dari E1 ke E5 "<<uses>>"
R2. Dependency dari E7 ke E5 "Dependency0"
R3. Association dari ? ke ? "editorClass"
