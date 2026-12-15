Draw the following UML diagram in UML XMI. It has 13 elements and 12 relationships.
Title: Generate content using templates

Elements:
E1. Interaction "Renderer Int. - Generate content from template"
E2. Lifeline "Actor" (inside E1)
E3. BehaviorExecutionSpecification "BehaviorExecSpec" (inside E1)
E4. Lifeline "instance : TemplateRenderer" (inside E1)
E5. BehaviorExecutionSpecification "BehaviorExecSpec0" (inside E1)
E6. BehaviorExecutionSpecification "BehaviorExecSpec2" (inside E1)
E7. BehaviorExecutionSpecification "BehaviorExecSpec6" (inside E1)
E8. Lifeline "variables : AssociativeArray" (inside E1)
E9. BehaviorExecutionSpecification "BehaviorExecSpec1" (inside E1)
E10. Lifeline "templateEngine : TemplateEngine" (inside E1)
E11. BehaviorExecutionSpecification "BehaviorExecSpec3" (inside E1)
E12. BehaviorExecutionSpecification "BehaviorExecSpec4" (inside E1)
E13. BehaviorExecutionSpecification "BehaviorExecSpec5" (inside E1)

Relationships:
R1. Message with messageSort=createMessage from E2 to E4 "Create instance"
R2. Message with messageSort=createMessage from E4 to E8 "Create variables container"
R3. Message with messageSort=synchCall from E2 to E4 "6:render()"
R4. Message with messageSort=reply from E4 to E2 "9:generatedContent"
R5. Message with messageSort=synchCall from E4 to E10 "10:setTemplateFileName(templatesBasePath + templateName)"
R6. Message with messageSort=synchCall from E4 to E10 "11:setVariables(globals + variables)"
R7. Message with messageSort=synchCall from E4 to E10 "12:render()"
R8. Message with messageSort=reply from E10 to E4 "13:generatedContent"
R9. Message with messageSort=synchCall from E2 to E4 "12:setTemplateEngine(templateEngine)"
R10. Message with messageSort=synchCall from E2 to E4 "13:setTemplateName(templateName)"
R11. Message with messageSort=synchCall from E2 to E8 "set(key, value)"
R12. Message with messageSort=createMessage from E2 to E10 "instantiate templateEngine"
