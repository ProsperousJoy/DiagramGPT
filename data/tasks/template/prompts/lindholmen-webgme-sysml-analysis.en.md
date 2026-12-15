Draw the following UML diagram in UML XMI. It has 6 elements and 3 relationships.
Title: Analysis

Elements:
E1. Class "StraightLineVehicleDynamics"
E2. Class "VehicleStructure"
E3. Class "BrakingForceEquation"
E4. Constraint "Constraint1" (inside E3)
E5. Class "AccelerationEquation"
E6. Constraint "Constraint1" (inside E5)

Relationships:
R1. Association from E2 to E1
R2. Association with aggregation=composite from E3 to E1
R3. Association with aggregation=composite from E5 to E1
