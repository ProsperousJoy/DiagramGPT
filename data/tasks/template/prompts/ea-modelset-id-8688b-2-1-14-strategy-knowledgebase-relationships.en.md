Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 9 elements and 9 relationships.
Title: 2.1.14 Strategy Knowledgebase Relationships

Elements:
E1. Label (no label)
E2. Label (no label)
E3. ValueStream "Business Strategy"
E4. Goal "Goal"
E5. ValueStream "Value Stream"
E6. Goal "Objective"
E7. Capability "Business Capability"
E8. CourseOfAction "Change"
E9. CourseOfAction "Course of Action"

Relationships:
R1. Association with isDirected=true from E6 to E4 "achieves"
R2. Association with isDirected=true from E6 to E8 "rationale for"
R3. Association with isDirected=true from E6 to E7 "targets"
R4. Association with isDirected=true from E6 to E5 "targets"
R5. Association with isDirected=true from E3 to E4 "incorporates"
R6. Association with isDirected=true from E3 to E6 "achieves"
R7. Association with isDirected=true from E9 to E6 "needs"
R8. Realization from E9 to E6 "realizes"
R9. Association with isDirected=true from E8 to E7 "affects"
