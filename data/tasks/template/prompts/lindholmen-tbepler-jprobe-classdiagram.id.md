Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 13 elemen dan 12 hubungan.
Judul: ClassDiagram

Elemen:
E1. Class "FunctionDialogHandler"
E2. Class "FunctionExecutionDialog"
E3. Class "JButton"
E4. Class "ParametersPanel"
E5. Class "JDialog"
E6. Class "DataParamsPanel"
E7. Class "FieldParamsPanel"
E8. Class "Class1"
E9. Class "DataPanel"
E10. Class "FieldPanel"
E11. Class "JLabel"
E12. Class "DataComboBox"
E13. Class "FieldEditor"

Hubungan:
R1. Generalization dari E2 ke E5
R2. Association dengan aggregation=composite dari E2 ke E3 "functionExecutionDialog_jButton_1"
R3. Association dengan aggregation=composite dari E2 ke E4 "functionExecutionDialog_parameterPanel_1"
R4. Association dengan aggregation=composite dari E4 ke E6 "parameterPanel_dataPanel_1"
R5. Association dengan aggregation=composite dari E4 ke E7 "parameterPanel_fieldPanel_1"
R6. Association dengan aggregation=composite dari E6 ke E9 "dataParamsPanel_dataPanel_1"
R7. Association dengan aggregation=composite dari E7 ke E10 "fieldParamsPanel_fieldPanel_1"
R8. Association dengan aggregation=composite dari E1 ke E2 "functionDialogHandler_functionExecutionDialog_1"
R9. Association dengan aggregation=composite dari E9 ke E11 "dataPanel_jLabel_1"
R10. Association dengan aggregation=composite dari E9 ke E12 "dataPanel_dataComboBox_1"
R11. Association dengan aggregation=composite dari E10 ke E11 "fieldPanel_jLabel_1"
R12. Association dengan aggregation=composite dari E10 ke E13 "fieldPanel_fieldEditor_1"
