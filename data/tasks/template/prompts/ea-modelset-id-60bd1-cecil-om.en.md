Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 32 elements and 45 relationships.
Title: Cecil OM

Elements:
E1. Artifact "File (.exe or .dll)"
E2. Artifact "AssemblyDefinition"
E3. Label "Console.WriteLine ("Code added in ", method.Name); The first thing to do is getting the System.Reflection.MethodInfo which correspond to the Console.WriteLine (string value) method. //Gets the MethodInfo of Console.WriteLine() method MethodInfo writeLineMethod = typeof(Console).GetMethod("WriteLine", new Type[]{typeof(string)}); Next, you have to get all methods of each type of the MyLibrary assembly in order to insert the MSIL instructions. //Getting the path of the "MyLibrary.dll" assembly string pathBin = "../../../MyLibrary/bin/debug/MyLibrary.dll"; //Gets the AssemblyDefinition of "MyLibrary" AssemblyDefinition assembly = AssemblyDefinition.ReadAssembly(pathBin); //Gets all types of the MainModule of the assembly foreach(TypeDefinition type in assembly.MainModule.Types) { if(type.Name != "<Module>") { //Gets all methods of the current type foreach(MethodDefinition method in type.Methods) { //Gets the CilWorker of the method for working with CIL instructions CilWorker worker = method.Body.CilWorker; //Creating a sentence according to the current method string sentence; sentence = String.Concat("Code added in ", method.Name); //Import the Console.WriteLine() method MethodReference writeLine; writeLine = assembly.MainModule.Import(writeLineMethod); //Creates the MSIL instruction for inserting the sentence Instruction insertSentence; insertSentence = worker.Create(OpCodes.Ldstr, sentence); //Creates the CIL instruction for calling the //Console.WriteLine(string value) method Instruction callWriteLine; callWriteLine = worker.Create(OpCodes.Call, writeLine); //Getting the first instruction of the current method Instruction ins = method.Body.Instructions[0]; //Inserts the insertSentence instruction before the first //instruction method.Body.CilWorker.InsertBefore(ins, insertSentence); //Inserts the callWriteLineMethod after the //insertSentence instruction worker.InsertAfter(insertSentence, callWriteLine); } } } The last thing to do is saving the assembly which contains the modifying types: //Save the modified "MyLibrary" assembly assembly.Write(pathBin); After executing this code, you can use the modifying assembly in a new Console project. You have to add a reference to this assembly. MyLibrary.Person p = new MyLibrary.Person(); p.Name = "Harry May"; p.Birthday = new DateTime(1982, 01, 26); int age = p.GetAge(); Console.ReadLine(); This code produces also this result: set_Name was called set_Birthday was called GetAge was called"
E4. ApplicationComponent "Application Component"
E5. SystemSoftware "System Software"
E6. Artifact "ModuleDefinition (MainModule)"
E7. Artifact "Artifact"
E8. ApplicationFunction "Application Function"
E9. TechnologyFunction "Infrastructure Function"
E10. Artifact "AssemblyReferences"
E11. Artifact "Types"
E12. Artifact "TypeDefinition"
E13. ApplicationService "Application Service"
E14. TechnologyService "Infrastructure Service"
E15. Artifact "Fields"
E16. Artifact "Methods, Constructors"
E17. Artifact "Properties"
E18. Artifact "FieldDefinition"
E19. Artifact "MethodDefinition (ctors & methods)"
E20. Artifact "PropertyDefinition"
E21. TechnologyInterface "Infrastructure Interface"
E22. ApplicationInterface "Application Interface"
E23. Artifact "Body"
E24. Artifact "CilWorker"
E25. Artifact "Instructions"
E26. Artifact "Instruction"
E27. Artifact "ReturnType (e.g. System.Void)"
E28. Artifact "Instruction (instruction.OpCode == OpCodes.Call)"
E29. Artifact "MethodReference"
E30. Artifact "Instruction (instruction.OpCode == OpCodes.Ldfld)"
E31. Artifact "FieldReference"
E32. DataObject "Data Object"

Relationships:
R1. Association from E1 to E2 "ReadAssembly"
R2. Association from E1 to E6 "ReadModule"
R3. Association from E1 to E7
R4. Association from E19 to E23
R5. Association from E19 to E21
R6. Association from E19 to E22
R7. Aggregation from E25 to E26
R8. Association from E2 to E6
R9. Association from E2 to E4
R10. Association from E2 to E5
R11. Association from E6 to E11
R12. Association from E6 to E10
R13. Association from E6 to E8
R14. Association from E6 to E9
R15. Association from E12 to E16
R16. Association from E12 to E15
R17. Association from E12 to E17
R18. Association from E12 to E14
R19. Association from E12 to E13
R20. Aggregation from E11 to E12
R21. Association from E23 to E25
R22. Association from E23 to E24
R23. Association from E18 to E32
R24. Aggregation from E20 to E19 "SetMethod, GetMethod"
R25. Aggregation from E16 to E19 "1"
R26. Aggregation from E15 to E18
R27. Aggregation from E17 to E20
R28. Association from E26 to E28
R29. Association from E26 to E30
R30. Association from E28 to E29
R31. Association from E29 to E21
R32. Association from E29 to E22
R33. Association from E30 to E31
R34. Association from E31 to E32
R35. Association from E27 to E21
R36. Association from E27 to E22
R37. Realization from E7 to E4 "Realization"
R38. Realization from E7 to E5 "Realizes"
R39. Serving from E5 to E9 "Used by"
R40. Realization from E9 to E14 "Realizes"
R41. Serving from E21 to E22 "Used by"
R42. Serving from E4 to E8 "Used by"
R43. Realization from E8 to E13 "Realizes"
R44. Association from E13 to E21 "Associated with"
R45. Association from E14 to E22 "Associated with"
