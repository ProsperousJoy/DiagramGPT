Draw the following UML diagram in UML XMI. It has 13 elements and 12 relationships.
Title: ClassDiagram

Elements:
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

Relationships:
R1. Generalization from E2 to E5
R2. Association with aggregation=composite from E2 to E3 "functionExecutionDialog_jButton_1"
R3. Association with aggregation=composite from E2 to E4 "functionExecutionDialog_parameterPanel_1"
R4. Association with aggregation=composite from E4 to E6 "parameterPanel_dataPanel_1"
R5. Association with aggregation=composite from E4 to E7 "parameterPanel_fieldPanel_1"
R6. Association with aggregation=composite from E6 to E9 "dataParamsPanel_dataPanel_1"
R7. Association with aggregation=composite from E7 to E10 "fieldParamsPanel_fieldPanel_1"
R8. Association with aggregation=composite from E1 to E2 "functionDialogHandler_functionExecutionDialog_1"
R9. Association with aggregation=composite from E9 to E11 "dataPanel_jLabel_1"
R10. Association with aggregation=composite from E9 to E12 "dataPanel_dataComboBox_1"
R11. Association with aggregation=composite from E10 to E11 "fieldPanel_jLabel_1"
R12. Association with aggregation=composite from E10 to E13 "fieldPanel_fieldEditor_1"
