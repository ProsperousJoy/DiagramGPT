Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 32 elemen dan 45 hubungan.
Judul: Cecil OM

Elemen:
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

Hubungan:
R1. Association dari E1 ke E2 "ReadAssembly"
R2. Association dari E1 ke E6 "ReadModule"
R3. Association dari E1 ke E7
R4. Association dari E19 ke E23
R5. Association dari E19 ke E21
R6. Association dari E19 ke E22
R7. Aggregation dari E25 ke E26
R8. Association dari E2 ke E6
R9. Association dari E2 ke E4
R10. Association dari E2 ke E5
R11. Association dari E6 ke E11
R12. Association dari E6 ke E10
R13. Association dari E6 ke E8
R14. Association dari E6 ke E9
R15. Association dari E12 ke E16
R16. Association dari E12 ke E15
R17. Association dari E12 ke E17
R18. Association dari E12 ke E14
R19. Association dari E12 ke E13
R20. Aggregation dari E11 ke E12
R21. Association dari E23 ke E25
R22. Association dari E23 ke E24
R23. Association dari E18 ke E32
R24. Aggregation dari E20 ke E19 "SetMethod, GetMethod"
R25. Aggregation dari E16 ke E19 "1"
R26. Aggregation dari E15 ke E18
R27. Aggregation dari E17 ke E20
R28. Association dari E26 ke E28
R29. Association dari E26 ke E30
R30. Association dari E28 ke E29
R31. Association dari E29 ke E21
R32. Association dari E29 ke E22
R33. Association dari E30 ke E31
R34. Association dari E31 ke E32
R35. Association dari E27 ke E21
R36. Association dari E27 ke E22
R37. Realization dari E7 ke E4 "Realization"
R38. Realization dari E7 ke E5 "Realizes"
R39. Serving dari E5 ke E9 "Used by"
R40. Realization dari E9 ke E14 "Realizes"
R41. Serving dari E21 ke E22 "Used by"
R42. Serving dari E4 ke E8 "Used by"
R43. Realization dari E8 ke E13 "Realizes"
R44. Association dari E13 ke E21 "Associated with"
R45. Association dari E14 ke E22 "Associated with"
