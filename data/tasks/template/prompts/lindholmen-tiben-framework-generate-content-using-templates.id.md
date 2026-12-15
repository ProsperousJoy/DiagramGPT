Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 13 elemen dan 12 hubungan.
Judul: Generate content using templates

Elemen:
E1. Interaction "Renderer Int. - Generate content from template"
E2. Lifeline "Actor" (di dalam E1)
E3. BehaviorExecutionSpecification "BehaviorExecSpec" (di dalam E1)
E4. Lifeline "instance : TemplateRenderer" (di dalam E1)
E5. BehaviorExecutionSpecification "BehaviorExecSpec0" (di dalam E1)
E6. BehaviorExecutionSpecification "BehaviorExecSpec2" (di dalam E1)
E7. BehaviorExecutionSpecification "BehaviorExecSpec6" (di dalam E1)
E8. Lifeline "variables : AssociativeArray" (di dalam E1)
E9. BehaviorExecutionSpecification "BehaviorExecSpec1" (di dalam E1)
E10. Lifeline "templateEngine : TemplateEngine" (di dalam E1)
E11. BehaviorExecutionSpecification "BehaviorExecSpec3" (di dalam E1)
E12. BehaviorExecutionSpecification "BehaviorExecSpec4" (di dalam E1)
E13. BehaviorExecutionSpecification "BehaviorExecSpec5" (di dalam E1)

Hubungan:
R1. Message dengan messageSort=createMessage dari E2 ke E4 "Create instance"
R2. Message dengan messageSort=createMessage dari E4 ke E8 "Create variables container"
R3. Message dengan messageSort=synchCall dari E2 ke E4 "6:render()"
R4. Message dengan messageSort=reply dari E4 ke E2 "9:generatedContent"
R5. Message dengan messageSort=synchCall dari E4 ke E10 "10:setTemplateFileName(templatesBasePath + templateName)"
R6. Message dengan messageSort=synchCall dari E4 ke E10 "11:setVariables(globals + variables)"
R7. Message dengan messageSort=synchCall dari E4 ke E10 "12:render()"
R8. Message dengan messageSort=reply dari E10 ke E4 "13:generatedContent"
R9. Message dengan messageSort=synchCall dari E2 ke E4 "12:setTemplateEngine(templateEngine)"
R10. Message dengan messageSort=synchCall dari E2 ke E4 "13:setTemplateName(templateName)"
R11. Message dengan messageSort=synchCall dari E2 ke E8 "set(key, value)"
R12. Message dengan messageSort=createMessage dari E2 ke E10 "instantiate templateEngine"
