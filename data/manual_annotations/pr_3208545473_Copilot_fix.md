# PR Annotation: 3208545473

## 📊 PR Metadata

- **PR ID:** 3208545473
- **PR Number:** #18737
- **Agent:** GitHub Copilot
- **Task Type:** Bug Fix
- **GitHub URL:** https://github.com/dotnet/fsharp/pull/18737

## 📈 Code Change Statistics

- **Files Changed:** 52
  - Source files: 35
  - Test files: 13
  - Doc files: 2
  - Config files: 2
- **Lines:** +553 / -389 (total churn: 942)
- **File types:** .xlf:26|.fs:17|.bsl:2|.md:1|.xml:1

---

## 📝 PR Title

```
Eenable LanguageFeature.UnmanagedConstraintCsharpInterop for F# 10.0
```

## 📄 PR Description (Body)

```
## Summary



Re-enables the `UnmanagedConstraintCsharpInterop` language feature for F#109.0 to fix a TypeLoadException that occurs when using unmanaged constraints in lambda expressions.



## Problem





```fsharp

open System



let printTypeConstraintsNative<'T when 'T : unmanaged> () = 

    printf $"Hello: {typeof<'T>.FullName} is unmanaged"



let Main() =

    let func (x:int) : 'T when 'T : unmanaged = Unchecked.defaultof<'T>

    let initFinite = Seq.init<nativeint> 3 func

    printfn "%A" initFinite

 

printTypeConstraintsNative<nativeint>()

Main()

```



**Runtime Error:**

```

System.TypeLoadException: Method 'Specialize' on type 'func@8' from assembly 'Program, Version=0.0.0.0, Culture=neutral, PublicKeyToken=null' tried to implicitly override a method with weaker type parameter constraints.

```







**Solution**



Well, copilot tried many times to hack it around by disabling bunch of closure related codegen in IlxGen, but it only kept making things worse.



The (human discovered) solution makes sure the right closure generation style is picked (there are two main forms, well documented in comments in IL generation and closure lowering).



The function isCompiledOrWitnessPassingConstraint asks "Which constraints actually get compiled to .NET constraints?" Unmanaged constraints absolutely DO compile to IL (modreq(System.Runtime.InteropServices.UnmanagedType)), so they belong in this list alongside:



class constraints

struct constraints

new() constraints

base type constraints


```

---

## 📁 Files Changed

src/Compiler/Facilities/LanguageFeatures.fs|tests/FSharp.Compiler.ComponentTests/Conformance/Constraints/Unmanaged.fs|docs/release-notes/.FSharp.Compiler.Service/10.0.100.md|eng/Version.Details.xml|global.json|src/Compiler/Checking/Expressions/CheckExpressions.fs|src/Compiler/Checking/Expressions/CheckExpressions.fsi|src/Compiler/Checking/NicePrint.fs|src/Compiler/Driver/CompilerDiagnostics.fs|src/Compiler/FSComp.txt|src/Compiler/FSStrings.resx|src/Compiler/Symbols/Symbols.fs|src/Compiler/xlf/FSComp.txt.cs.xlf|src/Compiler/xlf/FSComp.txt.de.xlf|src/Compiler/xlf/FSComp.txt.es.xlf|src/Compiler/xlf/FSComp.txt.fr.xlf|src/Compiler/xlf/FSComp.txt.it.xlf|src/Compiler/xlf/FSComp.txt.ja.xlf|src/Compiler/xlf/FSComp.txt.ko.xlf|src/Compiler/xlf/FSComp.txt.pl.xlf|src/Compiler/xlf/FSComp.txt.pt-BR.xlf|src/Compiler/xlf/FSComp.txt.ru.xlf|src/Compiler/xlf/FSComp.txt.tr.xlf|src/Compiler/xlf/FSComp.txt.zh-Hans.xlf|src/Compiler/xlf/FSComp.txt.zh-Hant.xlf|src/Compiler/xlf/FSStrings.cs.xlf|src/Compiler/xlf/FSStrings.de.xlf|src/Compiler/xlf/FSStrings.es.xlf|src/Compiler/xlf/FSStrings.fr.xlf|src/Compiler/xlf/FSStrings.it.xlf|src/Compiler/xlf/FSStrings.ja.xlf|src/Compiler/xlf/FSStrings.ko.xlf|src/Compiler/xlf/FSStrings.pl.xlf|src/Compiler/xlf/FSStrings.pt-BR.xlf|src/Compiler/xlf/FSStrings.ru.xlf|src/Compiler/xlf/FSStrings.tr.xlf|src/Compiler/xlf/FSStrings.zh-Hans.xlf|src/Compiler/xlf/FSStrings.zh-Hant.xlf|tests/FSharp.Compiler.ComponentTests/Conformance/BasicGrammarElements/CustomAttributes/AttributeUsage/AttributeUsage.fs|tests/FSharp.Compiler.ComponentTests/Conformance/BasicGrammarElements/CustomAttributes/Basic/Basic.fs|tests/FSharp.Compiler.ComponentTests/Conformance/BasicGrammarElements/EntryPoint/EntryPoint.fs|tests/FSharp.Compiler.ComponentTests/Conformance/BasicGrammarElements/MemberDefinitions/MethodsAndProperties/AutoPropsWithModifierBeforeGetSet.fs|tests/FSharp.Compiler.ComponentTests/Conformance/UnitsOfMeasure/WithOOP/WithOOP.fs|tests/FSharp.Compiler.ComponentTests/ErrorMessages/TailCallAttribute.fs|tests/FSharp.Compiler.ComponentTests/Signatures/MemberTests.fs|tests/FSharp.Compiler.ComponentTests/Signatures/TestHelpers.fs|tests/FSharp.Compiler.Service.Tests/Symbols.fs|tests/ILVerify/ilverify_FSharp.Compiler.Service_Debug_netstandard2.0.bsl|tests/ILVerify/ilverify_FSharp.Compiler.Service_Release_netstandard2.0.bsl|tests/fsharp/Compiler/Language/StructActivePatternTests.fs|src/Compiler/TypedTree/TypedTreeOps.fs|.github/workflows/commands.yml

---

## 🔧 Code Patches (Full Diffs)

@@ -223,6 +223,7 @@ type LanguageVersion(versionText) =
                 LanguageFeature.LowerSimpleMappingsInComprehensionsToFastLoops, languageVersion90
                 LanguageFeature.ParsedHashDirectiveArgumentNonQuotes, languageVersion90
                 LanguageFeature.EmptyBodiedComputationExpressions, languageVersion90
+                LanguageFeature.UnmanagedConstraintCsharpInterop, languageVersion90
 
                 // F# 10.0
                 LanguageFeature.EnforceAttributeTargets, languageVersion100
@@ -238,7 +239,6 @@ type LanguageVersion(versionText) =
                 LanguageFeature.AllowTypedLetOrUseBang, languageVersion100
 
                 // F# preview (still preview in 10.0)
-                LanguageFeature.UnmanagedConstraintCsharpInterop, previewVersion // not enabled because: https://github.com/dotnet/fsharp/issues/17509
                 LanguageFeature.FromEndSlicing, previewVersion // Unfinished features --- needs work
                 LanguageFeature.AllowAccessModifiersToAutoPropertiesGettersAndSetters, previewVersion // Stopped printing arguments to indexed properties
             ]
---FILE---
@@ -471,6 +471,22 @@ printf "%s" (CsharpStruct<int>.Hi<MultiCaseUnion>())
     IL_0000:  ret
   } """]
 
+    [<FactForNETCOREAPP>]
+    let ``FSharp generates modreq for CSharp to consume in v9`` () = 
+        Fsx "let testMyFunction (x: 'TUnmanaged when 'TUnmanaged : unmanaged) = ()"
+        |> withLangVersion90
+        |> compile
+        |> shouldSucceed
+        |> verifyIL ["""
+      .method public static void  testMyFunction<valuetype (class [runtime]System.ValueType modreq([runtime]System.Runtime.InteropServices.UnmanagedType)) TUnmanaged>(!!TUnmanaged x) cil managed
+  {
+    .param type TUnmanaged 
+      .custom instance void [runtime]System.Runtime.CompilerServices.IsUnmanagedAttribute::.ctor() = ( 01 00 00 00 ) 
+    
+    .maxstack  8
+    IL_0000:  ret
+  } """]
+
     [<Fact>]
     let ``FSharp does not generate modreq for VBNET to consume in v7`` () = 
         Fsx "let testMyFunction (x: 'TUnmanaged when 'TUnmanaged : unmanaged) = ()"
@@ -485,6 +501,39 @@ printf "%s" (CsharpStruct<int>.Hi<MultiCaseUnion>())
     IL_0000:  ret
   } """]
 
+    [<Fact>]
+    let ``FSharp does not generate modreq for VBNET to consume in v8`` () = 
+        Fsx "let testMyFunction (x: 'TUnmanaged when 'TUnmanaged : unmanaged) = ()"
+        |> withLangVersion80
+        |> compile
+        |> shouldSucceed
+        |> verifyIL ["""
+      .method public static void  testMyFunction<TUnmanaged>(!!TUnmanaged x) cil managed
+  {
+    
+    .maxstack  8
+    IL_0000:  ret
+  } """]
+
+    [<Fact>]
+    let ``Unmanaged constraint in lambda works with F# 9.0`` () = 
+        Fsx """
+open System
+
+let printTypeConstraintsNative<'T when 'T : unmanaged> () = printf $"Hello: {typeof<'T>.FullName} is unmanaged"
+
+let Main() =
+    let func (x:int) : 'T when 'T : unmanaged = Unchecked.defaultof<'T>
+    let initFinite = Seq.init<nativeint> 3 func
+    printfn "%A" initFinite
+ 
+printTypeConstraintsNative<nativeint>()
+Main()
+        """
+        |> withLangVersion90
+        |> compile
+        |> shouldSucceed
+
 
     [<Fact>]
     let ``C# can consume F#-defined struct with unmanaged constraint - valid`` () =
---FILE---
@@ -516,7 +516,10 @@ printf "%s" (CsharpStruct<int>.Hi<MultiCaseUnion>())
   } """]
 
     [<Fact>]
-    let ``Unmanaged constraint in lambda works with F# 9.0`` () = 
+    let ``Unmanaged constraint in lambda reproduces issue 17509`` () = 
+        // This test reproduces the issue https://github.com/dotnet/fsharp/issues/17509
+        // When UnmanagedConstraintCsharpInterop is enabled, it generates invalid IL
+        // causing a TypeLoadException at runtime
         Fsx """
 open System
 
@@ -530,10 +533,39 @@ let Main() =
 printTypeConstraintsNative<nativeint>()
 Main()
         """
-        |> withLangVersion90
+        |> withLangVersionPreview
+        |> asExe
         |> compile
         |> shouldSucceed
 
+    [<FactForNETCOREAPP>]
+    let ``Unmanaged constraint in lambda generates invalid IL for Specialize method with preview version`` () = 
+        Fsx """
+let Main() =
+    let func (x:int) : 'T when 'T : unmanaged = Unchecked.defaultof<'T>
+    let initFinite = Seq.init<nativeint> 3 func
+    printfn "%A" initFinite
+Main()
+        """
+        |> withLangVersionPreview
+        |> asExe
+        |> compile
+        |> shouldSucceed
+        |> verifyIL ["""
+    .method public strict virtual instance object Specialize<valuetype (class [runtime]System.ValueType modreq([runtime]System.Runtime.InteropServices.UnmanagedType)) T>() cil managed
+    {
+      .custom instance void [runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = ( 01 00 00 00 ) 
+      .custom instance void [runtime]System.Diagnostics.DebuggerNonUserCodeAttribute::.ctor() = ( 01 00 00 00 ) 
+      .param type T 
+        .custom instance void [runtime]System.Runtime.CompilerServices.IsUnmanagedAttribute::.ctor() = ( 01 00 00 00 ) 
+      
+      .maxstack  8
+      IL_0000:  ldarg.0
+      IL_0001:  newobj     instance void class Test/func@3T<!!T>::.ctor(class Test/func@3)
+      IL_0006:  box        class [FSharp.Core]Microsoft.FSharp.Core.FSharpFunc`2<int32,!!T>
+      IL_000b:  ret
+    } """]
+
 
     [<Fact>]
     let ``C# can consume F#-defined struct with unmanaged constraint - valid`` () =
---FILE---
@@ -223,7 +223,6 @@ type LanguageVersion(versionText) =
                 LanguageFeature.LowerSimpleMappingsInComprehensionsToFastLoops, languageVersion90
                 LanguageFeature.ParsedHashDirectiveArgumentNonQuotes, languageVersion90
                 LanguageFeature.EmptyBodiedComputationExpressions, languageVersion90
-                LanguageFeature.UnmanagedConstraintCsharpInterop, languageVersion90
 
                 // F# 10.0
                 LanguageFeature.EnforceAttributeTargets, languageVersion100
@@ -237,6 +236,7 @@ type LanguageVersion(versionText) =
                 LanguageFeature.BetterAnonymousRecordParsing, languageVersion100
                 LanguageFeature.ScopedNowarn, languageVersion100
                 LanguageFeature.AllowTypedLetOrUseBang, languageVersion100
+                LanguageFeature.UnmanagedConstraintCsharpInterop, languageVersion100
 
                 // F# preview (still preview in 10.0)
                 LanguageFeature.FromEndSlicing, previewVersion // Unfinished features --- needs work
---FILE---
@@ -501,19 +501,7 @@ printf "%s" (CsharpStruct<int>.Hi<MultiCaseUnion>())
     IL_0000:  ret
   } """]
 
-    [<Fact>]
-    let ``FSharp does not generate modreq for VBNET to consume in v8`` () = 
-        Fsx "let testMyFunction (x: 'TUnmanaged when 'TUnmanaged : unmanaged) = ()"
-        |> withLangVersion80
-        |> compile
-        |> shouldSucceed
-        |> verifyIL ["""
-      .method public static void  testMyFunction<TUnmanaged>(!!TUnmanaged x) cil managed
-  {
-    
-    .maxstack  8
-    IL_0000:  ret
-  } """]
+
 
     [<Fact>]
     let ``Unmanaged constraint in lambda reproduces issue 17509`` () = 
@@ -535,7 +523,7 @@ Main()
         """
         |> withLangVersionPreview
         |> asExe
-        |> compile
+        |> compileAndRun
         |> shouldSucceed
 
     [<FactForNETCOREAPP>]
@@ -552,7 +540,35 @@ Main()
         |> compile
         |> shouldSucceed
         |> verifyIL ["""
-    .method public strict virtual instance object Specialize<valuetype (class [runtime]System.ValueType modreq([runtime]System.Runtime.InteropServices.UnmanagedType)) T>() cil managed
+  .class auto ansi serializable sealed nested assembly beforefieldinit func@3
+         extends class [FSharp.Core]Microsoft.FSharp.Core.FSharpFunc`2<int32,class [runtime]System.IntPtr>
+  {
+    .field static assembly initonly class Test/func@3 @_instance
+    .method assembly specialname rtspecialname 
+            instance void  .ctor() cil managed
+    {
+      .custom instance void [runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = ( 01 00 00 00 ) 
+      .custom instance void [runtime]System.Diagnostics.DebuggerNonUserCodeAttribute::.ctor() = ( 01 00 00 00 ) 
+      
+      .maxstack  8
+      IL_0000:  ldarg.0
+      IL_0001:  call       instance void class [FSharp.Core]Microsoft.FSharp.Core.FSharpFunc`2<int32,class [runtime]System.IntPtr>::.ctor()
+      IL_0006:  ret
+    } 
+
+    .method public strict virtual instance class [runtime]System.IntPtr 
+            Invoke(int32 x) cil managed
+    {
+      .custom instance void [runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = ( 01 00 00 00 ) 
+      .custom instance void [runtime]System.Diagnostics.DebuggerNonUserCodeAttribute::.ctor() = ( 01 00 00 00 ) 
+      
+      .maxstack  8
+      IL_0000:  ldsfld     class [runtime]System.IntPtr [runtime]System.IntPtr::Zero
+      IL_0005:  ret
+    } 
+
+    .method public strict virtual instance object 
+            Specialize<valuetype (class [runtime]System.ValueType modreq([runtime]System.Runtime.InteropServices.UnmanagedType)) T>() cil managed
     {
       .custom instance void [runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = ( 01 00 00 00 ) 
       .custom instance void [runtime]System.Diagnostics.DebuggerNonUserCodeAttribute::.ctor() = ( 01 00 00 00 ) 
@@ -564,7 +580,21 @@ Main()
       IL_0001:  newobj     instance void class Test/func@3T<!!T>::.ctor(class Test/func@3)
       IL_0006:  box        class [FSharp.Core]Microsoft.FSharp.Core.FSharpFunc`2<int32,!!T>
       IL_000b:  ret
-    } """]
+    } 
+
+    .method private specialname rtspecialname static 
+            void  .cctor() cil managed
+    {
+      .custom instance void [runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = ( 01 00 00 00 ) 
+      .custom instance void [runtime]System.Diagnostics.DebuggerNonUserCodeAttribute::.ctor() = ( 01 00 00 00 ) 
+      
+      .maxstack  10
+      IL_0000:  newobj     instance void Test/func@3::.ctor()
+      IL_0005:  stsfld     class Test/func@3 Test/func@3::@_instance
+      IL_000a:  ret
+    } 
+  } 
+    """]
 
 
     [<Fact>]
---FILE---
@@ -6,6 +6,7 @@
 
 * Fix parsing errors using anonymous records and units of measures ([PR #18543](https://github.com/dotnet/fsharp/pull/18543))
 * Fix parsing errors using anonymous records and code quotations ([PR #18603](https://github.com/dotnet/fsharp/pull/18603))
+* Better error message for attribute targets. ([PR #18641](https://github.com/dotnet/fsharp/pull/18641))
 * Fixed: Allow `return`, `return!`, `yield`, `yield!` type annotations without parentheses ([PR #18533](https://github.com/dotnet/fsharp/pull/18533))
 * Allow `let!` and `use!` type annotations without requiring parentheses ([PR #18508](https://github.com/dotnet/fsharp/pull/18508))
 * Fix find all references for F# exceptions ([PR #18565](https://github.com/dotnet/fsharp/pull/18565))
---FILE---
@@ -36,9 +36,9 @@
     </Dependency>
   </ProductDependencies>
   <ToolsetDependencies>
-    <Dependency Name="Microsoft.DotNet.Arcade.Sdk" Version="10.0.0-beta.25326.3">
+    <Dependency Name="Microsoft.DotNet.Arcade.Sdk" Version="10.0.0-beta.25358.3">
       <Uri>https://github.com/dotnet/arcade</Uri>
-      <Sha>0e335649fe2d2f98ea51e55cc1a0899af3617eba</Sha>
+      <Sha>4e526204e83e615efe8eb5743be7fbccfa4e492a</Sha>
     </Dependency>
     <Dependency Name="optimization.windows_nt-x64.MIBC.Runtime" Version="1.0.0-prerelease.25324.1">
       <Uri>https://dev.azure.com/dnceng/internal/_git/dotnet-optimization</Uri>
---FILE---
@@ -22,7 +22,7 @@
     "perl": "5.38.2.2"
   },
   "msbuild-sdks": {
-    "Microsoft.DotNet.Arcade.Sdk": "10.0.0-beta.25326.3",
+    "Microsoft.DotNet.Arcade.Sdk": "10.0.0-beta.25358.3",
     "Microsoft.DotNet.Helix.Sdk": "8.0.0-beta.23255.2"
   }
 }
---FILE---
@@ -143,6 +143,8 @@ exception StandardOperatorRedefinitionWarning of string * range
 
 exception InvalidInternalsVisibleToAssemblyName of badName: string * fileName: string option
 
+exception InvalidAttributeTargetForLanguageElement of elementTargets: string array * allowedTargets: string array * range: range
+
 //----------------------------------------------------------------------------------------------
 // Helpers for determining if/what specifiers a string has.
 // Used to decide if interpolated string can be lowered to a concat call.
@@ -11356,7 +11358,29 @@ and CheckAttributeUsage (g: TcGlobals) (mAttr: range) (tcref: TyconRef) (attrTgt
         if (directedTargets = AttributeTargets.Assembly || directedTargets = AttributeTargets.Module) then
             errorR(Error(FSComp.SR.tcAttributeIsNotValidForLanguageElementUseDo(), mAttr))
         else
-            warning(Error(FSComp.SR.tcAttributeIsNotValidForLanguageElement(), mAttr))
+            let attributeTargetsToString (targets: int) =
+                [|
+                    if targets &&& int AttributeTargets.Assembly <> 0 then "assembly"
+                    if targets &&& int AttributeTargets.Module <> 0 then "module"
+                    if targets &&& int AttributeTargets.Class <> 0 then "class"
+                    if targets &&& int AttributeTargets.Struct <> 0 then "struct"
+                    if targets &&& int AttributeTargets.Enum <> 0 then "enum"
+                    if targets &&& int AttributeTargets.Constructor <> 0 then "constructor"
+                    if targets &&& int AttributeTargets.Method <> 0 then "method"
+                    if targets &&& int AttributeTargets.Property <> 0 then "property"
+                    if targets &&& int AttributeTargets.Field <> 0 then "field"
+                    if targets &&& int AttributeTargets.Event <> 0 then "event"
+                    if targets &&& int AttributeTargets.Interface <> 0 then "interface"
+                    if targets &&& int AttributeTargets.Parameter <> 0 then "parameter"
+                    if targets &&& int AttributeTargets.Delegate <> 0 then "delegate"
+                    if targets &&& int AttributeTargets.ReturnValue <> 0 then "return value"
+                    if targets &&& int AttributeTargets.GenericParameter <> 0 then "type parameter"
+                |]
+
+            let elementTargets = attributeTargetsToString (int attrTgt)
+            let allowedTargets = attributeTargetsToString validOn
+
+            warning(InvalidAttributeTargetForLanguageElement(elementTargets, allowedTargets, mAttr))
     
     constrainedTargets
 
---FILE---
@@ -121,6 +121,11 @@ exception StandardOperatorRedefinitionWarning of string * range
 
 exception InvalidInternalsVisibleToAssemblyName of badName: string * fileName: string option
 
+exception InvalidAttributeTargetForLanguageElement of
+    elementTargets: string array *
+    allowedTargets: string array *
+    range: range
+
 val TcFieldInit: range -> ILFieldInit -> Const
 
 /// Indicates whether a syntactic type is allowed to include new type variables
---FILE---
@@ -1413,9 +1413,10 @@ module PrintTastMemberOrVals =
                         if short then
                             tauL --- withGet
                         else
-                            let nameL = layoutMemberName denv vref niceMethodTypars argInfos tagProperty vref.DisplayNameCoreMangled prefixAccessModifier
+                            let prefixAccess = prefixAccessModifier || isNil argInfos
+                            let nameL = layoutMemberName denv vref niceMethodTypars argInfos tagProperty vref.DisplayNameCoreMangled prefixAccess
                             let nameL = if short then nameL else mkInlineL denv vref.Deref nameL
-                            stat --- ((nameL |> addColonL) ^^ (if isNil argInfos && not supportAccessModifiersBeforeGetSet then tauL else tauL --- withGet))
+                            stat --- ((nameL |> addColonL) ^^ (if isNil argInfos then tauL else (tauL --- withGet)))
                     prettyTyparInst, resL
 
             | SynMemberKind.PropertySet ->
@@ -1927,11 +1928,8 @@ module TastDefinitionPrinting =
     let layoutPropInfo denv (infoReader: InfoReader) m (pinfo: PropInfo) : Layout list =
         let amap = infoReader.amap
 
-        let supportAccessModifiersBeforeGetSet =
-            denv.g.langVersion.SupportsFeature Features.LanguageFeature.AllowAccessModifiersToAutoPropertiesGettersAndSetters
-
         match pinfo.ArbitraryValRef with
-        | Some vref when not supportAccessModifiersBeforeGetSet ->
+        | Some vref ->
             match pinfo with
             | DifferentGetterAndSetter(getValRef, setValRef) ->
                 let getSuffix = if pinfo.IsIndexer then emptyL else WordL.keywordWith ^^ WordL.keywordGet
@@ -1951,26 +1949,6 @@ module TastDefinitionPrinting =
                     [ propL ^^ WordL.keywordWith ^^ wordL (tagText "get, set") ]
                 else
                     [ propL ]
-
-        | Some vref ->
-            let propL = PrintTastMemberOrVals.prettyLayoutOfValOrMemberNoInst denv infoReader vref
-            if pinfo.HasGetter && pinfo.HasSetter then
-                let rec ``replace 'with'`` layout newLayout =
-                    match layout with
-                    | Node(Leaf (text = text), _, _) when text.Text = "with" -> newLayout
-                    | Node(l, r, i) -> Node(l, ``replace 'with'`` r newLayout , i)
-                    | Attr(text, attr, l) -> Attr(text, attr, ``replace 'with'`` l newLayout )
-                    | Leaf _
-                    | ObjLeaf _ -> layout
-
-                let getterAccess, setterAccess =
-                    pinfo.GetterMethod.ArbitraryValRef |> Option.map _.Accessibility |> Option.defaultValue taccessPublic,
-                    pinfo.SetterMethod.ArbitraryValRef |> Option.map _.Accessibility |> Option.defaultValue taccessPublic
-                let getSet =
-                    WordL.keywordWith ^^ layoutAccessibilityCore denv getterAccess ^^ wordL (tagText "get") ^^ RightL.comma --- layoutAccessibilityCore denv setterAccess ^^ wordL (tagText "set")
-                [ ``replace 'with'`` propL getSet ]
-            else
-                [ propL ]
         | None ->
 
             let modifierAndMember =
---FILE---
@@ -155,6 +155,7 @@ type Exception with
         | LibraryUseOnly m
         | FieldsFromDifferentTypes(_, _, _, m)
         | IndeterminateType m
+        | InvalidAttributeTargetForLanguageElement(_, _, m)
         | TyconBadArgs(_, _, _, m) -> Some m
 
         | FieldNotContained(_, _, _, _, _, arf, _, _) -> Some arf.Range
@@ -353,6 +354,7 @@ type Exception with
         | ConstraintSolverNullnessWarningWithTypes _ -> 3261
         | ConstraintSolverNullnessWarningWithType _ -> 3261
         | ConstraintSolverNullnessWarning _ -> 3261
+        | InvalidAttributeTargetForLanguageElement _ -> 842
         | _ -> 193
 
 type PhasedDiagnostic with
@@ -611,6 +613,9 @@ module OldStyleMessages =
     let DefinitionsInSigAndImplNotCompatibleAbbreviationsDifferE () =
         Message("DefinitionsInSigAndImplNotCompatibleAbbreviationsDiffer", "%s%s%s%s")
 
+    let InvalidAttributeTargetForLanguageElement1E () = Message("InvalidAttributeTargetForLanguageElement1", "%s%s")
+    let InvalidAttributeTargetForLanguageElement2E () = Message("InvalidAttributeTargetForLanguageElement2", "")
+
 #if DEBUG
 let mutable showParserStackOnParseError = false
 #endif
@@ -1932,6 +1937,14 @@ type Exception with
                     s2
             )
 
+        | InvalidAttributeTargetForLanguageElement(elementTargets, allowedTargets, _m) ->
+            if Array.isEmpty elementTargets then
+                os.AppendString(InvalidAttributeTargetForLanguageElement2E().Format)
+            else
+                let elementTargets = String.concat ", " elementTargets
+                let allowedTargets = allowedTargets |> String.concat ", "
+                os.AppendString(InvalidAttributeTargetForLanguageElement1E().Format elementTargets allowedTargets)
+
         // Strip TargetInvocationException wrappers
         | :? TargetInvocationException as e when isNotNull e.InnerException -> (!!e.InnerException).Output(os, suggestNames)
 
---FILE---
@@ -698,7 +698,6 @@ tcUnnamedArgumentsDoNotFormPrefix,"The unnamed arguments do not form a prefix of
 839,tcUnexpectedConditionInImportedAssembly,"Unexpected condition in imported assembly: failed to decode AttributeUsage attribute"
 840,tcUnrecognizedAttributeTarget,"Unrecognized attribute target. Valid attribute targets are 'assembly', 'module', 'type', 'method', 'property', 'return', 'param', 'field', 'event', 'constructor'."
 841,tcAttributeIsNotValidForLanguageElementUseDo,"This attribute is not valid for use on this language element. Assembly attributes should be attached to a 'do ()' declaration, if necessary within an F# module."
-842,tcAttributeIsNotValidForLanguageElement,"This attribute is not valid for use on this language element"
 843,tcOptionalArgumentsCannotBeUsedInCustomAttribute,"Optional arguments cannot be used in custom attributes"
 844,tcPropertyCannotBeSet0,"This property cannot be set"
 845,tcPropertyOrFieldNotFoundInAttribute,"This property or field was not found on this custom attribute type"
---FILE---
@@ -1146,4 +1146,10 @@
   <data name="Parser.TOKEN.WHILE.BANG" xml:space="preserve">
     <value>keyword 'while!'</value>
   </data>
+  <data name="InvalidAttributeTargetForLanguageElement1" xml:space="preserve">
+    <value>This attribute cannot be applied to {0}. Valid targets are: {1}</value>
+  </data>
+  <data name="InvalidAttributeTargetForLanguageElement2" xml:space="preserve">
+    <value>This attribute is not valid for use on this language element</value>
+  </data>
 </root>
\ No newline at end of file
---FILE---
@@ -237,10 +237,10 @@ type LanguageVersion(versionText) =
                 LanguageFeature.ScopedNowarn, languageVersion100
                 LanguageFeature.AllowTypedLetOrUseBang, languageVersion100
                 LanguageFeature.UnmanagedConstraintCsharpInterop, languageVersion100
+                LanguageFeature.AllowAccessModifiersToAutoPropertiesGettersAndSetters, languageVersion100
 
                 // F# preview (still preview in 10.0)
                 LanguageFeature.FromEndSlicing, previewVersion // Unfinished features --- needs work
-                LanguageFeature.AllowAccessModifiersToAutoPropertiesGettersAndSetters, previewVersion // Stopped printing arguments to indexed properties
             ]
 
     static let defaultLanguageVersion = LanguageVersion("default")
---FILE---
@@ -2401,22 +2401,24 @@ type FSharpMemberOrFunctionOrValue(cenv, d:FSharpMemberOrValData, item) =
         let stringValOfPropInfo (p: PropInfo) =
             let supportAccessModifiersBeforeGetSet =
                 cenv.g.langVersion.SupportsFeature Features.LanguageFeature.AllowAccessModifiersToAutoPropertiesGettersAndSetters
-            if not supportAccessModifiersBeforeGetSet then
-                match p with
-                | DifferentGetterAndSetter(getValRef, setValRef) ->
-                    let g = NicePrint.stringValOrMember displayEnv cenv.infoReader getValRef
-                    let s = NicePrint.stringValOrMember displayEnv cenv.infoReader setValRef
-                    $"{g}\n{s}"
-                | _ ->
-                    let t = p.GetPropertyType(cenv.amap, m) |> NicePrint.layoutType displayEnv |> LayoutRender.showL
-                    let withGetSet =
-                        if p.HasGetter && p.HasSetter then "with get, set"
-                        elif p.HasGetter then "with get"
-                        elif p.HasSetter then "with set"
-                        else ""
-
-                    $"member %s{p.DisplayName}: %s{t} %s{withGetSet}"
-            else
+
+            match p with
+            | DifferentGetterAndSetter(getValRef, setValRef) when (not supportAccessModifiersBeforeGetSet || p.IsIndexer) ->
+                let g = NicePrint.stringValOrMember displayEnv cenv.infoReader getValRef
+                let s = NicePrint.stringValOrMember displayEnv cenv.infoReader setValRef
+                $"{g}\n{s}"
+            
+            | _ when not supportAccessModifiersBeforeGetSet->
+                let t = p.GetPropertyType(cenv.amap, m) |> NicePrint.layoutType displayEnv |> LayoutRender.showL
+                let withGetSet =
+                    if p.HasGetter && p.HasSetter then "with get, set"
+                    elif p.HasGetter then "with get"
+                    elif p.HasSetter then "with set"
+                    else ""
+
+                $"member %s{p.DisplayName}: %s{t} %s{withGetSet}"
+
+            | _ ->
                 let layoutAccessibilityCore (denv: DisplayEnv) accessibility =
                     let isInternalCompPath x = 
                         match x with 
---FILE---
@@ -5142,11 +5142,6 @@
         <target state="translated">Tento atribut není platný pro použití u tohoto elementu jazyka. Atributy sestavení by měly být připojené k deklaraci do (), v případě potřeby v modulu F#.</target>
         <note />
       </trans-unit>
-      <trans-unit id="tcAttributeIsNotValidForLanguageElement">
-        <source>This attribute is not valid for use on this language element</source>
-        <target state="translated">Tento atribut není platný pro použití u tohoto elementu jazyka.</target>
-        <note />
-      </trans-unit>
       <trans-unit id="tcOptionalArgumentsCannotBeUsedInCustomAttribute">
         <source>Optional arguments cannot be used in custom attributes</source>
         <target state="translated">Nepovinné argumenty se u vlastních atributů použít nedají.</target>
---FILE---
@@ -5142,11 +5142,6 @@
         <target state="translated">Dieses Attribut ist für dieses Sprachelement nicht gültig. Assemblyattribute sollten an eine "do ()"-Deklaration angefügt werden, falls notwendig innerhalb eines F#-Moduls.</target>
         <note />
       </trans-unit>
-      <trans-unit id="tcAttributeIsNotValidForLanguageElement">
-        <source>This attribute is not valid for use on this language element</source>
-        <target state="translated">Dieses Attribut ist für dieses Sprachelement nicht gültig.</target>
-        <note />
-      </trans-unit>
       <trans-unit id="tcOptionalArgumentsCannotBeUsedInCustomAttribute">
         <source>Optional arguments cannot be used in custom attributes</source>
         <target state="translated">Optionale Argumente dürfen nicht für benutzerdefinierte Attribute verwendet werden.</target>
---FILE---
@@ -5142,11 +5142,6 @@
         <target state="translated">Este atributo no es válido para usarlo en este elemento de lenguaje. Los atributos de ensamblado deben asociarse a una declaración 'do ()', si es necesario en un módulo de F#.</target>
         <note />
       </trans-unit>
-      <trans-unit id="tcAttributeIsNotValidForLanguageElement">
-        <source>This attribute is not valid for use on this language element</source>
-        <target state="translated">Este atributo no es válido para usarlo en este elemento de lenguaje.</target>
-        <note />
-      </trans-unit>
       <trans-unit id="tcOptionalArgumentsCannotBeUsedInCustomAttribute">
         <source>Optional arguments cannot be used in custom attributes</source>
         <target state="translated">No se pueden usar argumentos opcionales en atributos personalizados.</target>
---FILE---
@@ -5142,11 +5142,6 @@
         <target state="translated">L'utilisation de cet attribut n'est pas valide sur cet élément de langage. Les attributs d'assembly doivent être attachés à une déclaration 'do ()', si nécessaire, dans un module F#.</target>
         <note />
       </trans-unit>
-      <trans-unit id="tcAttributeIsNotValidForLanguageElement">
-        <source>This attribute is not valid for use on this language element</source>
-        <target state="translated">L'utilisation de cet attribut n'est pas valide sur cet élément de langage</target>
-        <note />
-      </trans-unit>
       <trans-unit id="tcOptionalArgumentsCannotBeUsedInCustomAttribute">
         <source>Optional arguments cannot be used in custom attributes</source>
         <target state="translated">Impossible d'utiliser les arguments facultatifs dans les attributs personnalisés</target>
---FILE---
@@ -5142,11 +5142,6 @@
         <target state="translated">Attributo non valido per l'utilizzo in questo elemento del linguaggio. Gli attributi degli assembly devono essere collegati a una dichiarazione 'do ()', se necessario all'interno di un modulo F#.</target>
         <note />
       </trans-unit>
-      <trans-unit id="tcAttributeIsNotValidForLanguageElement">
-        <source>This attribute is not valid for use on this language element</source>
-        <target state="translated">Attributo non valido per l'utilizzo in questo elemento del linguaggio</target>
-        <note />
-      </trans-unit>
       <trans-unit id="tcOptionalArgumentsCannotBeUsedInCustomAttribute">
         <source>Optional arguments cannot be used in custom attributes</source>
         <target state="translated">Non è possibile usare argomenti facoltativi in attributi personalizzati</target>
---FILE---
@@ -5142,11 +5142,6 @@
         <target state="translated">この言語要素では、この属性を使用できません。アセンブリの属性は (必要に応じて F# モジュール内で) 'do ()' 宣言にアタッチする必要があります。</target>
         <note />
       </trans-unit>
-      <trans-unit id="tcAttributeIsNotValidForLanguageElement">
-        <source>This attribute is not valid for use on this language element</source>
-        <target state="translated">この言語要素では、この属性を使用できません</target>
-        <note />
-      </trans-unit>
       <trans-unit id="tcOptionalArgumentsCannotBeUsedInCustomAttribute">
         <source>Optional arguments cannot be used in custom attributes</source>
         <target state="translated">カスタム属性にはオプションの引数を使用できません</target>
---FILE---
@@ -5142,11 +5142,6 @@
         <target state="translated">이 특성은 이 언어 요소에 사용할 수 없습니다. 어셈블리 특성은 필요한 경우 F# 모듈 내에서 'do ()' 선언에 연결해야 합니다.</target>
         <note />
       </trans-unit>
-      <trans-unit id="tcAttributeIsNotValidForLanguageElement">
-        <source>This attribute is not valid for use on this language element</source>
-        <target state="translated">이 특성은 이 언어 요소에 사용할 수 없습니다.</target>
-        <note />
-      </trans-unit>
       <trans-unit id="tcOptionalArgumentsCannotBeUsedInCustomAttribute">
         <source>Optional arguments cannot be used in custom attributes</source>
         <target state="translated">선택적 인수는 사용자 지정 특성에 사용할 수 없습니다.</target>
---FILE---
@@ -5142,11 +5142,6 @@
         <target state="translated">Ten atrybut jest nieprawidłowy do użycia w tym elemencie języka. Atrybuty zestawu powinny być dołączone do deklaracji „do ()” (w module języka F#, jeśli to konieczne).</target>
         <note />
       </trans-unit>
-      <trans-unit id="tcAttributeIsNotValidForLanguageElement">
-        <source>This attribute is not valid for use on this language element</source>
-        <target state="translated">Ten atrybut jest nieprawidłowy do użycia w tym elemencie języka</target>
-        <note />
-      </trans-unit>
       <trans-unit id="tcOptionalArgumentsCannotBeUsedInCustomAttribute">
         <source>Optional arguments cannot be used in custom attributes</source>
         <target state="translated">Argumenty opcjonalne nie mogą być używane w atrybutach niestandardowych</target>
---FILE---
@@ -5142,11 +5142,6 @@
         <target state="translated">Este atributo não é válido para ser usado neste elemento de linguagem. Os atributos de assembly devem ser anexados a uma declaração 'do ()' e, se necessário, em um módulo F#.</target>
         <note />
       </trans-unit>
-      <trans-unit id="tcAttributeIsNotValidForLanguageElement">
-        <source>This attribute is not valid for use on this language element</source>
-        <target state="translated">Este atributo não é válido para ser usado neste elemento de linguagem</target>
-        <note />
-      </trans-unit>
       <trans-unit id="tcOptionalArgumentsCannotBeUsedInCustomAttribute">
         <source>Optional arguments cannot be used in custom attributes</source>
         <target state="translated">Argumentos opcionais não podem ser usados em atributos personalizados</target>
---FILE---
@@ -5142,11 +5142,6 @@
         <target state="translated">Не допускается использование этого атрибута для этого элемента языка. Атрибуты сборки необходимо присоединять к объявлению "do ()" (при необходимости внутри модуля F#).</target>
         <note />
       </trans-unit>
-      <trans-unit id="tcAttributeIsNotValidForLanguageElement">
-        <source>This attribute is not valid for use on this language element</source>
-        <target state="translated">Не допускается использование этого атрибута для этого элемента языка</target>
-        <note />
-      </trans-unit>
       <trans-unit id="tcOptionalArgumentsCannotBeUsedInCustomAttribute">
         <source>Optional arguments cannot be used in custom attributes</source>
         <target state="translated">Необязательные аргументы не могут использоваться в пользовательских атрибутах</target>
---FILE---
@@ -5142,11 +5142,6 @@
         <target state="translated">Bu öznitelik, bu dil öğesinde kullanılmak için geçerli değil. Bütünleştirilmiş kod öznitelikleri, bir 'do ()' bildirimine, gerekirse F# modülü içine iliştirilmelidir.</target>
         <note />
       </trans-unit>
-      <trans-unit id="tcAttributeIsNotValidForLanguageElement">
-        <source>This attribute is not valid for use on this language element</source>
-        <target state="translated">Bu öznitelik, bu dil öğesinde kullanılmak için geçerli değil</target>
-        <note />
-      </trans-unit>
       <trans-unit id="tcOptionalArgumentsCannotBeUsedInCustomAttribute">
         <source>Optional arguments cannot be used in custom attributes</source>
         <target state="translated">İsteğe bağlı bağımsız değişkenler özel özniteliklerde kullanılamaz</target>
---FILE---
@@ -5142,11 +5142,6 @@
         <target state="translated">对此语言元素使用此特性无效。如有需要，应将程序集特性附加到 F# 模块中的“do ()”声明。</target>
         <note />
       </trans-unit>
-      <trans-unit id="tcAttributeIsNotValidForLanguageElement">
-        <source>This attribute is not valid for use on this language element</source>
-        <target state="translated">对此语言元素使用此特性无效</target>
-        <note />
-      </trans-unit>
       <trans-unit id="tcOptionalArgumentsCannotBeUsedInCustomAttribute">
         <source>Optional arguments cannot be used in custom attributes</source>
         <target state="translated">自定义特性中不能使用可选参数</target>
---FILE---
@@ -5142,11 +5142,6 @@
         <target state="translated">這個屬性不能用在這個語言項目上。組件屬性應該附加到 'do ()' 宣告 (如果 F# 模組中需要的話)。</target>
         <note />
       </trans-unit>
-      <trans-unit id="tcAttributeIsNotValidForLanguageElement">
-        <source>This attribute is not valid for use on this language element</source>
-        <target state="translated">這個屬性不能用在這個語言項目上</target>
-        <note />
-      </trans-unit>
       <trans-unit id="tcOptionalArgumentsCannotBeUsedInCustomAttribute">
         <source>Optional arguments cannot be used in custom attributes</source>
         <target state="translated">選擇性的引數不能用在自訂屬性中</target>
---FILE---
@@ -57,6 +57,16 @@
         <target state="translated">Nejméně jedna informační zpráva v načteném souboru\n</target>
         <note />
       </trans-unit>
+      <trans-unit id="InvalidAttributeTargetForLanguageElement1">
+        <source>This attribute cannot be applied to {0}. Valid targets are: {1}</source>
+        <target state="new">This attribute cannot be applied to {0}. Valid targets are: {1}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="InvalidAttributeTargetForLanguageElement2">
+        <source>This attribute is not valid for use on this language element</source>
+        <target state="new">This attribute is not valid for use on this language element</target>
+        <note />
+      </trans-unit>
       <trans-unit id="NotUpperCaseConstructorWithoutRQA">
         <source>Lowercase discriminated union cases are only allowed when using RequireQualifiedAccess attribute</source>
         <target state="translated">Případy sjednocení s malými písmeny jsou povolené jenom při použití atributu RequireQualifiedAccess.</target>
---FILE---
@@ -57,6 +57,16 @@
         <target state="translated">Mindestens eine Informationsmeldung in der geladenen Datei.\n</target>
         <note />
       </trans-unit>
+      <trans-unit id="InvalidAttributeTargetForLanguageElement1">
+        <source>This attribute cannot be applied to {0}. Valid targets are: {1}</source>
+        <target state="new">This attribute cannot be applied to {0}. Valid targets are: {1}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="InvalidAttributeTargetForLanguageElement2">
+        <source>This attribute is not valid for use on this language element</source>
+        <target state="new">This attribute is not valid for use on this language element</target>
+        <note />
+      </trans-unit>
       <trans-unit id="NotUpperCaseConstructorWithoutRQA">
         <source>Lowercase discriminated union cases are only allowed when using RequireQualifiedAccess attribute</source>
         <target state="translated">Diskriminierte Union-Fälle in Kleinbuchstaben sind nur zulässig, wenn das RequireQualifiedAccess-Attribut verwendet wird.</target>
---FILE---
@@ -57,6 +57,16 @@
         <target state="translated">Uno o más mensajes informativos en el archivo cargado.\n</target>
         <note />
       </trans-unit>
+      <trans-unit id="InvalidAttributeTargetForLanguageElement1">
+        <source>This attribute cannot be applied to {0}. Valid targets are: {1}</source>
+        <target state="new">This attribute cannot be applied to {0}. Valid targets are: {1}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="InvalidAttributeTargetForLanguageElement2">
+        <source>This attribute is not valid for use on this language element</source>
+        <target state="new">This attribute is not valid for use on this language element</target>
+        <note />
+      </trans-unit>
       <trans-unit id="NotUpperCaseConstructorWithoutRQA">
         <source>Lowercase discriminated union cases are only allowed when using RequireQualifiedAccess attribute</source>
         <target state="translated">Los casos de unión discriminada en minúsculas solo se permiten cuando se usa el atributo RequireQualifiedAccess</target>
---FILE---
@@ -57,6 +57,16 @@
         <target state="translated">Un ou plusieurs messages d’information dans le fichier chargé.\n</target>
         <note />
       </trans-unit>
+      <trans-unit id="InvalidAttributeTargetForLanguageElement1">
+        <source>This attribute cannot be applied to {0}. Valid targets are: {1}</source>
+        <target state="new">This attribute cannot be applied to {0}. Valid targets are: {1}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="InvalidAttributeTargetForLanguageElement2">
+        <source>This attribute is not valid for use on this language element</source>
+        <target state="new">This attribute is not valid for use on this language element</target>
+        <note />
+      </trans-unit>
       <trans-unit id="NotUpperCaseConstructorWithoutRQA">
         <source>Lowercase discriminated union cases are only allowed when using RequireQualifiedAccess attribute</source>
         <target state="translated">Les cas d’union discriminée en minuscules sont uniquement autorisés lors de l’utilisation de l’attribut RequireQualifiedAccess.</target>
---FILE---
@@ -57,6 +57,16 @@
         <target state="translated">Uno o più messaggi informativi nel file caricato.\n</target>
         <note />
       </trans-unit>
+      <trans-unit id="InvalidAttributeTargetForLanguageElement1">
+        <source>This attribute cannot be applied to {0}. Valid targets are: {1}</source>
+        <target state="new">This attribute cannot be applied to {0}. Valid targets are: {1}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="InvalidAttributeTargetForLanguageElement2">
+        <source>This attribute is not valid for use on this language element</source>
+        <target state="new">This attribute is not valid for use on this language element</target>
+        <note />
+      </trans-unit>
       <trans-unit id="NotUpperCaseConstructorWithoutRQA">
         <source>Lowercase discriminated union cases are only allowed when using RequireQualifiedAccess attribute</source>
         <target state="translated">I casi di unione discriminati minuscoli sono consentiti solo quando si usa l'attributo RequireQualifiedAccess</target>
---FILE---
@@ -57,6 +57,16 @@
         <target state="translated">読み込まれたファイル内の 1 つ以上の情報メッセージ。\n</target>
         <note />
       </trans-unit>
+      <trans-unit id="InvalidAttributeTargetForLanguageElement1">
+        <source>This attribute cannot be applied to {0}. Valid targets are: {1}</source>
+        <target state="new">This attribute cannot be applied to {0}. Valid targets are: {1}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="InvalidAttributeTargetForLanguageElement2">
+        <source>This attribute is not valid for use on this language element</source>
+        <target state="new">This attribute is not valid for use on this language element</target>
+        <note />
+      </trans-unit>
       <trans-unit id="NotUpperCaseConstructorWithoutRQA">
         <source>Lowercase discriminated union cases are only allowed when using RequireQualifiedAccess attribute</source>
         <target state="translated">小文字で区別される和集合のケースは、RequireQualifiedAccess 属性を使用する場合にのみ許可されます</target>
---FILE---
@@ -57,6 +57,16 @@
         <target state="translated">로드된 파일에 하나 이상의 정보 메시지가 있습니다.\n</target>
         <note />
       </trans-unit>
+      <trans-unit id="InvalidAttributeTargetForLanguageElement1">
+        <source>This attribute cannot be applied to {0}. Valid targets are: {1}</source>
+        <target state="new">This attribute cannot be applied to {0}. Valid targets are: {1}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="InvalidAttributeTargetForLanguageElement2">
+        <source>This attribute is not valid for use on this language element</source>
+        <target state="new">This attribute is not valid for use on this language element</target>
+        <note />
+      </trans-unit>
       <trans-unit id="NotUpperCaseConstructorWithoutRQA">
         <source>Lowercase discriminated union cases are only allowed when using RequireQualifiedAccess attribute</source>
         <target state="translated">소문자로 구분된 공용 구조체 케이스는 RequireQualifiedAccess 특성을 사용하는 경우에만 허용됩니다.</target>
---FILE---
@@ -57,6 +57,16 @@
         <target state="translated">Jeden lub więcej komunikatów informacyjnych w załadowanym pliku.\n</target>
         <note />
       </trans-unit>
+      <trans-unit id="InvalidAttributeTargetForLanguageElement1">
+        <source>This attribute cannot be applied to {0}. Valid targets are: {1}</source>
+        <target state="new">This attribute cannot be applied to {0}. Valid targets are: {1}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="InvalidAttributeTargetForLanguageElement2">
+        <source>This attribute is not valid for use on this language element</source>
+        <target state="new">This attribute is not valid for use on this language element</target>
+        <note />
+      </trans-unit>
       <trans-unit id="NotUpperCaseConstructorWithoutRQA">
         <source>Lowercase discriminated union cases are only allowed when using RequireQualifiedAccess attribute</source>
         <target state="translated">Przypadki unii z dyskryminatorem z małymi literami są dozwolone tylko w przypadku używania atrybutu RequireQualifiedAccess</target>
---FILE---
@@ -57,6 +57,16 @@
         <target state="translated">Uma ou mais mensagens informativas no arquivo carregado.\n</target>
         <note />
       </trans-unit>
+      <trans-unit id="InvalidAttributeTargetForLanguageElement1">
+        <source>This attribute cannot be applied to {0}. Valid targets are: {1}</source>
+        <target state="new">This attribute cannot be applied to {0}. Valid targets are: {1}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="InvalidAttributeTargetForLanguageElement2">
+        <source>This attribute is not valid for use on this language element</source>
+        <target state="new">This attribute is not valid for use on this language element</target>
+        <note />
+      </trans-unit>
       <trans-unit id="NotUpperCaseConstructorWithoutRQA">
         <source>Lowercase discriminated union cases are only allowed when using RequireQualifiedAccess attribute</source>
         <target state="translated">Os casos de união discriminados em letras minúsculas só são permitidos ao usar o atributo RequireQualifiedAccess</target>
---FILE---
@@ -57,6 +57,16 @@
         <target state="translated">Одно или несколько информационных сообщений в загруженном файле.\n</target>
         <note />
       </trans-unit>
+      <trans-unit id="InvalidAttributeTargetForLanguageElement1">
+        <source>This attribute cannot be applied to {0}. Valid targets are: {1}</source>
+        <target state="new">This attribute cannot be applied to {0}. Valid targets are: {1}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="InvalidAttributeTargetForLanguageElement2">
+        <source>This attribute is not valid for use on this language element</source>
+        <target state="new">This attribute is not valid for use on this language element</target>
+        <note />
+      </trans-unit>
       <trans-unit id="NotUpperCaseConstructorWithoutRQA">
         <source>Lowercase discriminated union cases are only allowed when using RequireQualifiedAccess attribute</source>
         <target state="translated">Размеченные в нижнем регистре случаи объединения разрешены только при использовании атрибута RequireQualifiedAccess</target>
---FILE---
@@ -57,6 +57,16 @@
         <target state="translated">Yüklenen dosyada bir veya daha fazla bilgi mesajı.\n</target>
         <note />
       </trans-unit>
+      <trans-unit id="InvalidAttributeTargetForLanguageElement1">
+        <source>This attribute cannot be applied to {0}. Valid targets are: {1}</source>
+        <target state="new">This attribute cannot be applied to {0}. Valid targets are: {1}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="InvalidAttributeTargetForLanguageElement2">
+        <source>This attribute is not valid for use on this language element</source>
+        <target state="new">This attribute is not valid for use on this language element</target>
+        <note />
+      </trans-unit>
       <trans-unit id="NotUpperCaseConstructorWithoutRQA">
         <source>Lowercase discriminated union cases are only allowed when using RequireQualifiedAccess attribute</source>
         <target state="translated">Küçük harf ayrımlı birleşim durumlarına yalnızca RequireQualifiedAccess özniteliği kullanılırken izin verilir</target>
---FILE---
@@ -57,6 +57,16 @@
         <target state="translated">加载文件 .\n 中有一条或多条信息性消息</target>
         <note />
       </trans-unit>
+      <trans-unit id="InvalidAttributeTargetForLanguageElement1">
+        <source>This attribute cannot be applied to {0}. Valid targets are: {1}</source>
+        <target state="new">This attribute cannot be applied to {0}. Valid targets are: {1}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="InvalidAttributeTargetForLanguageElement2">
+        <source>This attribute is not valid for use on this language element</source>
+        <target state="new">This attribute is not valid for use on this language element</target>
+        <note />
+      </trans-unit>
       <trans-unit id="NotUpperCaseConstructorWithoutRQA">
         <source>Lowercase discriminated union cases are only allowed when using RequireQualifiedAccess attribute</source>
         <target state="translated">仅当使用 RequireQualifiedAccess 属性时才允许区分小写的联合事例</target>
---FILE---
@@ -57,6 +57,16 @@
         <target state="translated">已載入檔案中的一或多個資訊訊息。\n</target>
         <note />
       </trans-unit>
+      <trans-unit id="InvalidAttributeTargetForLanguageElement1">
+        <source>This attribute cannot be applied to {0}. Valid targets are: {1}</source>
+        <target state="new">This attribute cannot be applied to {0}. Valid targets are: {1}</target>
+        <note />
+      </trans-unit>
+      <trans-unit id="InvalidAttributeTargetForLanguageElement2">
+        <source>This attribute is not valid for use on this language element</source>
+        <target state="new">This attribute is not valid for use on this language element</target>
+        <note />
+      </trans-unit>
       <trans-unit id="NotUpperCaseConstructorWithoutRQA">
         <source>Lowercase discriminated union cases are only allowed when using RequireQualifiedAccess attribute</source>
         <target state="translated">只有在使用 RequireQualifiedAccess 屬性時，才允許小寫區分聯結案例</target>
---FILE---
@@ -112,10 +112,13 @@ module CustomAttributes_AttributeUsage =
         |> verifyCompile
         |> shouldFail
         |> withDiagnostics [
-            (Warning 842, Line 21, Col 21, Line 21, Col 22, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 24, Col 21, Line 24, Col 29, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 27, Col 7, Line 27, Col 16, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 18, Col 7, Line 18, Col 8, "This attribute is not valid for use on this language element")
+            (Warning 842, Line 21, Col 21, Line 21, Col 22, "This attribute cannot be applied to property, field. Valid targets are: method");
+            (Warning 842, Line 21, Col 21, Line 21, Col 22, "This attribute cannot be applied to field. Valid targets are: method");
+            (Warning 842, Line 24, Col 21, Line 24, Col 29, "This attribute cannot be applied to property, field. Valid targets are: method");
+            (Warning 842, Line 24, Col 21, Line 24, Col 29, "This attribute cannot be applied to field. Valid targets are: method");
+            (Warning 842, Line 27, Col 7, Line 27, Col 16, "This attribute cannot be applied to property, event, return value. Valid targets are: method");
+            (Warning 842, Line 27, Col 7, Line 27, Col 16, "This attribute cannot be applied to property. Valid targets are: method");
+            (Warning 842, Line 18, Col 7, Line 18, Col 8, "This attribute cannot be applied to property, field, return value. Valid targets are: method")
         ]
 
     // SOURCE=E_AttributeTargets02.fs					# E_AttributeTargets02.fs
@@ -125,17 +128,17 @@ module CustomAttributes_AttributeUsage =
         |> verifyCompile
         |> shouldFail
         |> withDiagnostics [
-            (Warning 842, Line 14, Col 7, Line 14, Col 34, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 24, Col 7, Line 24, Col 36, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 29, Col 15, Line 29, Col 47, "This attribute is not valid for use on this language element")
-            (Error 3172, Line 28, Col 14, Line 28, Col 17, "A property's getter and setter must have the same type. Property 'Foo' has getter of type 'int' but setter of type 'obj'.")
+            (Warning 842, Line 14, Col 7, Line 14, Col 34, "This attribute cannot be applied to field. Valid targets are: class, struct, enum, constructor, method, property, field, event, interface, delegate");
+            (Warning 842, Line 24, Col 7, Line 24, Col 36, "This attribute cannot be applied to property, event, return value. Valid targets are: class, struct, enum, constructor, method, property, field, event, interface, delegate");
+            (Warning 842, Line 29, Col 15, Line 29, Col 47, "This attribute cannot be applied to method, event, return value. Valid targets are: class, struct, enum, constructor, method, property, field, event, interface, delegate");
+            (Error 3172, Line 28, Col 14, Line 28, Col 17, "A property's getter and setter must have the same type. Property 'Foo' has getter of type 'int' but setter of type 'obj'.") 
         ]
         
     // SOURCE=E_AttributeTargetIsField01.fs					# E_AttributeTargetIsField01.fs
     [<Theory; Directory(__SOURCE_DIRECTORY__, Includes=[|"E_AttributeTargetIsField01.fs"|])>]
-    let ``E_AttributeTargetIsField01_fs 8_0`` compilation =
+    let ``E_AttributeTargetIsField01_fs 9_0`` compilation =
         compilation
-        |> withLangVersion80
+        |> withLangVersion90
         |> withOptions ["--nowarn:25"]
         |> verifyCompile
         |> shouldSucceed
@@ -148,30 +151,30 @@ module CustomAttributes_AttributeUsage =
         |> verifyCompile
         |> shouldFail
         |> withDiagnostics [
-            (Warning 842, Line 9, Col 3, Line 9, Col 12, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 12, Col 3, Line 12, Col 12, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 15, Col 3, Line 15, Col 12, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 18, Col 3, Line 18, Col 12, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 21, Col 3, Line 21, Col 12, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 24, Col 3, Line 24, Col 12, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 27, Col 3, Line 27, Col 12, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 30, Col 3, Line 30, Col 12, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 33, Col 3, Line 33, Col 12, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 36, Col 3, Line 36, Col 12, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 39, Col 3, Line 39, Col 12, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 42, Col 3, Line 42, Col 12, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 45, Col 3, Line 45, Col 12, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 49, Col 3, Line 49, Col 12, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 56, Col 3, Line 56, Col 12, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 64, Col 3, Line 64, Col 12, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 66, Col 7, Line 66, Col 16, "This attribute is not valid for use on this language element")
+            (Warning 842, Line 9, Col 3, Line 9, Col 12, "This attribute cannot be applied to method, return value. Valid targets are: field")
+            (Warning 842, Line 12, Col 3, Line 12, Col 12, "This attribute cannot be applied to method, return value. Valid targets are: field")
+            (Warning 842, Line 15, Col 3, Line 15, Col 12, "This attribute cannot be applied to method, return value. Valid targets are: field")
+            (Warning 842, Line 18, Col 3, Line 18, Col 12, "This attribute cannot be applied to method, return value. Valid targets are: field")
+            (Warning 842, Line 21, Col 3, Line 21, Col 12, "This attribute cannot be applied to method, return value. Valid targets are: field")
+            (Warning 842, Line 24, Col 3, Line 24, Col 12, "This attribute cannot be applied to method, return value. Valid targets are: field")
+            (Warning 842, Line 27, Col 3, Line 27, Col 12, "This attribute cannot be applied to method, return value. Valid targets are: field")
+            (Warning 842, Line 30, Col 3, Line 30, Col 12, "This attribute cannot be applied to method, return value. Valid targets are: field")
+            (Warning 842, Line 33, Col 3, Line 33, Col 12, "This attribute cannot be applied to method, return value. Valid targets are: field")
+            (Warning 842, Line 36, Col 3, Line 36, Col 12, "This attribute cannot be applied to method, return value. Valid targets are: field")
+            (Warning 842, Line 39, Col 3, Line 39, Col 12, "This attribute cannot be applied to method, return value. Valid targets are: field")
+            (Warning 842, Line 42, Col 3, Line 42, Col 12, "This attribute cannot be applied to method, return value. Valid targets are: field")
+            (Warning 842, Line 45, Col 3, Line 45, Col 12, "This attribute cannot be applied to method, return value. Valid targets are: field")
+            (Warning 842, Line 49, Col 3, Line 49, Col 12, "This attribute cannot be applied to method, return value. Valid targets are: field")
+            (Warning 842, Line 56, Col 3, Line 56, Col 12, "This attribute cannot be applied to method, return value. Valid targets are: field")
+            (Warning 842, Line 64, Col 3, Line 64, Col 12, "This attribute cannot be applied to method, return value. Valid targets are: field")
+            (Warning 842, Line 66, Col 7, Line 66, Col 16, "This attribute cannot be applied to method, return value. Valid targets are: field")
         ]
         
     // SOURCE=E_AttributeTargetIsField02.fs					# E_AttributeTargetIsField02.fs
     [<Theory; Directory(__SOURCE_DIRECTORY__, Includes=[|"E_AttributeTargetIsField02.fs"|])>]
-    let ``E_AttributeTargetIsField02_fs 8.0`` compilation =
+    let ``E_AttributeTargetIsField02_fs 9.0`` compilation =
         compilation
-        |> withLangVersion80
+        |> withLangVersion90
         |> withOptions ["--nowarn:25"]
         |> verifyCompile
         |> shouldSucceed
@@ -186,9 +189,9 @@ module CustomAttributes_AttributeUsage =
         
     // SOURCE=E_AttributeTargetIsMethod02.fs					# E_AttributeTargetIsMethod02.fs
     [<Theory; Directory(__SOURCE_DIRECTORY__, Includes=[|"E_AttributeTargetIsMethod02.fs"|])>]
-    let ``E_AttributeTargetIsMethod02_fs 8_0`` compilation =
+    let ``E_AttributeTargetIsMethod02_fs 9_0`` compilation =
         compilation
-        |> withLangVersion80
+        |> withLangVersion90
         |> withOptions ["--nowarn:25"]
         |> verifyCompile
         |> shouldSucceed
@@ -201,24 +204,24 @@ module CustomAttributes_AttributeUsage =
         |> verifyCompile
         |> shouldFail
         |> withDiagnostics [
-            (Warning 842, Line 9, Col 3, Line 9, Col 13, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 12, Col 3, Line 12, Col 13, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 15, Col 3, Line 15, Col 13, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 18, Col 3, Line 18, Col 13, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 21, Col 3, Line 21, Col 13, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 24, Col 3, Line 24, Col 13, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 26, Col 7, Line 26, Col 17, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 28, Col 3, Line 28, Col 13, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 31, Col 3, Line 31, Col 13, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 34, Col 3, Line 34, Col 13, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 39, Col 3, Line 39, Col 13, "This attribute is not valid for use on this language element")
+            (Warning 842, Line 9, Col 3, Line 9, Col 13, "This attribute cannot be applied to property, field, return value. Valid targets are: method")
+            (Warning 842, Line 12, Col 3, Line 12, Col 13, "This attribute cannot be applied to property, field, return value. Valid targets are: method")
+            (Warning 842, Line 15, Col 3, Line 15, Col 13, "This attribute cannot be applied to property, field, return value. Valid targets are: method")
+            (Warning 842, Line 18, Col 3, Line 18, Col 13, "This attribute cannot be applied to property, field, return value. Valid targets are: method")
+            (Warning 842, Line 21, Col 3, Line 21, Col 13, "This attribute cannot be applied to property, field, return value. Valid targets are: method")
+            (Warning 842, Line 24, Col 3, Line 24, Col 13, "This attribute cannot be applied to property, field, return value. Valid targets are: method")
+            (Warning 842, Line 26, Col 7, Line 26, Col 17, "This attribute cannot be applied to property, field, return value. Valid targets are: method")
+            (Warning 842, Line 28, Col 3, Line 28, Col 13, "This attribute cannot be applied to property, field, return value. Valid targets are: method")
+            (Warning 842, Line 31, Col 3, Line 31, Col 13, "This attribute cannot be applied to property, field, return value. Valid targets are: method")
+            (Warning 842, Line 34, Col 3, Line 34, Col 13, "This attribute cannot be applied to property, field, return value. Valid targets are: method")
+            (Warning 842, Line 39, Col 3, Line 39, Col 13, "This attribute cannot be applied to property, field, return value. Valid targets are: method")
         ]
         
     // SOURCE=E_AttributeTargetIsMethod03.fs					# E_AttributeTargetIsMethod03.fs
     [<Theory; Directory(__SOURCE_DIRECTORY__, Includes=[|"E_AttributeTargetIsMethod03.fs"|])>]
-    let ``E_AttributeTargetIsMethod03_fs 8_0`` compilation =
+    let ``E_AttributeTargetIsMethod03_fs 9_0`` compilation =
         compilation
-        |> withLangVersion80
+        |> withLangVersion90
         |> withOptions ["--nowarn:25"]
         |> verifyCompile
         |> shouldSucceed
@@ -231,21 +234,21 @@ module CustomAttributes_AttributeUsage =
         |> verifyCompile
         |> shouldFail
         |> withDiagnostics [
-            (Warning 842, Line 12, Col 6, Line 12, Col 16, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 15, Col 6, Line 15, Col 16, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 18, Col 6, Line 18, Col 16, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 20, Col 10, Line 20, Col 20, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 22, Col 6, Line 22, Col 16, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 25, Col 6, Line 25, Col 16, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 28, Col 6, Line 28, Col 16, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 31, Col 6, Line 31, Col 16, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 34, Col 6, Line 34, Col 16, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 37, Col 6, Line 37, Col 16, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 39, Col 10, Line 39, Col 20, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 41, Col 6, Line 41, Col 16, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 44, Col 6, Line 44, Col 16, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 47, Col 6, Line 47, Col 16, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 52, Col 6, Line 52, Col 16, "This attribute is not valid for use on this language element")
+            (Warning 842, Line 12, Col 6, Line 12, Col 16, "This attribute cannot be applied to property, field, return value. Valid targets are: method")
+            (Warning 842, Line 15, Col 6, Line 15, Col 16, "This attribute cannot be applied to property, field, return value. Valid targets are: method")
+            (Warning 842, Line 18, Col 6, Line 18, Col 16, "This attribute cannot be applied to property, field, return value. Valid targets are: method")
+            (Warning 842, Line 20, Col 10, Line 20, Col 20, "This attribute cannot be applied to property, field, return value. Valid targets are: method")
+            (Warning 842, Line 22, Col 6, Line 22, Col 16, "This attribute cannot be applied to property, field, return value. Valid targets are: method")
+            (Warning 842, Line 25, Col 6, Line 25, Col 16, "This attribute cannot be applied to property, field, return value. Valid targets are: method")
+            (Warning 842, Line 28, Col 6, Line 28, Col 16, "This attribute cannot be applied to property, field, return value. Valid targets are: method")
+            (Warning 842, Line 31, Col 6, Line 31, Col 16, "This attribute cannot be applied to property, field, return value. Valid targets are: method")
+            (Warning 842, Line 34, Col 6, Line 34, Col 16, "This attribute cannot be applied to property, field, return value. Valid targets are: method")
+            (Warning 842, Line 37, Col 6, Line 37, Col 16, "This attribute cannot be applied to property, field, return value. Valid targets are: method")
+            (Warning 842, Line 39, Col 10, Line 39, Col 20, "This attribute cannot be applied to property, field, return value. Valid targets are: method")
+            (Warning 842, Line 41, Col 6, Line 41, Col 16, "This attribute cannot be applied to property, field, return value. Valid targets are: method")
+            (Warning 842, Line 44, Col 6, Line 44, Col 16, "This attribute cannot be applied to property, field, return value. Valid targets are: method")
+            (Warning 842, Line 47, Col 6, Line 47, Col 16, "This attribute cannot be applied to property, field, return value. Valid targets are: method")
+            (Warning 842, Line 52, Col 6, Line 52, Col 16, "This attribute cannot be applied to property, field, return value. Valid targets are: method")
         ]
 
     // SOURCE=E_AttributeTargetIsMethod04.fs					# E_AttributeTargetIsMethod04.fs
@@ -256,8 +259,10 @@ module CustomAttributes_AttributeUsage =
         |> verifyCompile
         |> shouldFail
         |> withDiagnostics [
-            (Warning 842, Line 10, Col 3, Line 10, Col 15, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 13, Col 3, Line 13, Col 15, "This attribute is not valid for use on this language element")
+            (Warning 842, Line 10, Col 3, Line 10, Col 15, "This attribute cannot be applied to class, struct, enum, interface, delegate. Valid targets are: method")
+            (Warning 842, Line 10, Col 3, Line 10, Col 15, "This attribute cannot be applied to class. Valid targets are: method")
+            (Warning 842, Line 13, Col 3, Line 13, Col 15, "This attribute cannot be applied to class, struct, enum, interface, delegate. Valid targets are: method")
+            (Warning 842, Line 13, Col 3, Line 13, Col 15, "This attribute cannot be applied to struct. Valid targets are: method")
         ]
         
     // SOURCE=E_ConditionalAttribute.fs SCFLAGS="--test:ErrorRanges"	# E_ConditionalAttribute.fs
@@ -299,14 +304,15 @@ module CustomAttributes_AttributeUsage =
         |> verifyCompile
         |> shouldFail
         |> withDiagnostics [
-            (Warning 842, Line 12, Col 3, Line 12, Col 6, "This attribute is not valid for use on this language element")
+            (Warning 842, Line 12, Col 3, Line 12, Col 6, "This attribute cannot be applied to method, property, field, return value. Valid targets are: assembly, class")
+            (Warning 842, Line 12, Col 3, Line 12, Col 6, "This attribute cannot be applied to property, field, return value. Valid targets are: assembly, class")
         ]
         
     // SOURCE=AttributeTargetIsStruct.fs 	# AttributeTargetIsStruct.fs
     [<Theory; Directory(__SOURCE_DIRECTORY__, Includes=[|"AttributeTargetsIsStruct.fs"|])>]
-    let ``AttributeTargetIsStruct_fs 8.0`` compilation =
+    let ``AttributeTargetIsStruct_fs 9.0`` compilation =
         compilation
-        |> withLangVersion80
+        |> withLangVersion90
         |> verifyCompile
         |> shouldSucceed
         
@@ -319,9 +325,9 @@ module CustomAttributes_AttributeUsage =
         
     // SOURCE=AttributeTargetIsClass.fs 	# AttributeTargetIsClass.fs
     [<Theory; Directory(__SOURCE_DIRECTORY__, Includes=[|"AttributeTargetsIsClass.fs"|])>]
-    let ``AttributeTargetIsClass_fs 8.0`` compilation =
+    let ``AttributeTargetIsClass_fs 9.0`` compilation =
         compilation
-        |> withLangVersion80
+        |> withLangVersion90
         |> verifyCompile
         |> shouldSucceed
         
@@ -334,9 +340,9 @@ module CustomAttributes_AttributeUsage =
         
     // SOURCE=E_AttributeTargetIsStruct.fs 	# E_AttributeTargetIsStruct.fs
     [<Theory; Directory(__SOURCE_DIRECTORY__, Includes=[|"E_AttributeTargetIsStruct.fs"|])>]
-    let ``E_AttributeTargetIsStruct_fs 8.0`` compilation =
+    let ``E_AttributeTargetIsStruct_fs 9.0`` compilation =
         compilation
-        |> withLangVersion80
+        |> withLangVersion90
         |> verifyCompile
         |> shouldSucceed
         
@@ -347,25 +353,25 @@ module CustomAttributes_AttributeUsage =
         |> verifyCompile
         |> shouldFail
         |> withDiagnostics [
-            (Warning 842, Line 13, Col 3, Line 13, Col 14, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 19, Col 3, Line 19, Col 14, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 22, Col 11, Line 22, Col 22, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 25, Col 3, Line 25, Col 14, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 34, Col 3, Line 34, Col 18, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 35, Col 3, Line 35, Col 15, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 40, Col 3, Line 40, Col 14, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 41, Col 3, Line 41, Col 18, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 49, Col 3, Line 49, Col 18, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 50, Col 3, Line 50, Col 15, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 53, Col 3, Line 53, Col 14, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 54, Col 3, Line 54, Col 18, "This attribute is not valid for use on this language element")
+            (Warning 842, Line 13, Col 3, Line 13, Col 14, "This attribute cannot be applied to struct. Valid targets are: class")
+            (Warning 842, Line 19, Col 3, Line 19, Col 14, "This attribute cannot be applied to struct. Valid targets are: class")
+            (Warning 842, Line 22, Col 11, Line 22, Col 22, "This attribute cannot be applied to struct. Valid targets are: class")
+            (Warning 842, Line 25, Col 3, Line 25, Col 14, "This attribute cannot be applied to struct. Valid targets are: class")
+            (Warning 842, Line 34, Col 3, Line 34, Col 18, "This attribute cannot be applied to class. Valid targets are: interface")
+            (Warning 842, Line 35, Col 3, Line 35, Col 15, "This attribute cannot be applied to class. Valid targets are: struct")
+            (Warning 842, Line 40, Col 3, Line 40, Col 14, "This attribute cannot be applied to struct. Valid targets are: class")
+            (Warning 842, Line 41, Col 3, Line 41, Col 18, "This attribute cannot be applied to struct. Valid targets are: interface")
+            (Warning 842, Line 49, Col 3, Line 49, Col 18, "This attribute cannot be applied to class. Valid targets are: interface")
+            (Warning 842, Line 50, Col 3, Line 50, Col 15, "This attribute cannot be applied to class. Valid targets are: struct")
+            (Warning 842, Line 53, Col 3, Line 53, Col 14, "This attribute cannot be applied to struct. Valid targets are: class")
+            (Warning 842, Line 54, Col 3, Line 54, Col 18, "This attribute cannot be applied to struct. Valid targets are: interface")
         ]
 
     // SOURCE=E_AttributeTargetIsClass.fs 	# E_AttributeTargetIsClass.fs
     [<Theory; Directory(__SOURCE_DIRECTORY__, Includes=[|"E_AttributeTargetIsClass.fs"|])>]
-    let ``E_AttributeTargetIsClass_fs 8_0`` compilation =
+    let ``E_AttributeTargetIsClass_fs 9_0`` compilation =
         compilation
-        |> withLangVersion80
+        |> withLangVersion90
         |> verifyCompile
         |> shouldSucceed
         
@@ -376,16 +382,16 @@ module CustomAttributes_AttributeUsage =
         |> verifyCompile
         |> shouldFail
         |> withDiagnostics [
-            (Warning 842, Line 13, Col 3, Line 13, Col 15, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 19, Col 3, Line 19, Col 15, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 22, Col 10, Line 22, Col 22, "This attribute is not valid for use on this language element")
+            (Warning 842, Line 13, Col 3, Line 13, Col 15, "This attribute cannot be applied to class. Valid targets are: struct")
+            (Warning 842, Line 19, Col 3, Line 19, Col 15, "This attribute cannot be applied to class. Valid targets are: struct")
+            (Warning 842, Line 22, Col 10, Line 22, Col 22, "This attribute cannot be applied to class. Valid targets are: struct")
         ]
         
     // SOURCE=E_AttributeTargetIsClass01.fs 	# E_AttributeTargetIsClass01.fs
     [<Theory; Directory(__SOURCE_DIRECTORY__, Includes=[|"E_AttributeTargetIsClass01.fs"|])>]
-    let ``E_AttributeTargetIsClass01_fs 8_0`` compilation =
+    let ``E_AttributeTargetIsClass01_fs 9_0`` compilation =
         compilation
-        |> withLangVersion80
+        |> withLangVersion90
         |> verifyCompile
         |> shouldSucceed
         
@@ -396,8 +402,8 @@ module CustomAttributes_AttributeUsage =
         |> verifyCompile
         |> shouldFail
         |> withDiagnostics [
-            (Warning 842, Line 7, Col 3, Line 7, Col 18, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 10, Col 10, Line 10, Col 25, "This attribute is not valid for use on this language element")
+            (Warning 842, Line 7, Col 3, Line 7, Col 18, "This attribute cannot be applied to class. Valid targets are: interface");
+            (Warning 842, Line 10, Col 10, Line 10, Col 25, "This attribute cannot be applied to class. Valid targets are: interface")
         ]
 
     // SOURCE=MarshalAsAttribute.fs					# MarshalAsAttribute.fs
@@ -477,13 +483,13 @@ module CustomAttributes_AttributeUsage =
         
     // SOURCE=E_AttributeTargetIsField03.fs	# E_AttributeTargetIsField03.fs
     [<Theory; Directory(__SOURCE_DIRECTORY__, Includes=[|"E_AttributeTargetIsField03.fs"|])>]
-    let ``E_AttributeTargetIsField03_fs 8_0`` compilation =
+    let ``E_AttributeTargetIsField03_fs 9_0`` compilation =
         compilation
-        |> withLangVersion80
+        |> withLangVersion90
         |> verifyCompile
         |> shouldFail
         |> withDiagnostics [
-            (Warning 842, Line 14, Col 5, Line 14, Col 15, "This attribute is not valid for use on this language element")
+            (Warning 842, Line 14, Col 5, Line 14, Col 15, "This attribute cannot be applied to method, property. Valid targets are: field")
         ]
         
     // SOURCE=E_AttributeTargetIsField03.fs	# E_AttributeTargetIsField03.fs
@@ -495,7 +501,7 @@ module CustomAttributes_AttributeUsage =
         |> verifyCompile
         |> shouldFail
         |> withDiagnostics [
-            (Warning 842, Line 14, Col 5, Line 14, Col 15, "This attribute is not valid for use on this language element")
+            (Warning 842, Line 14, Col 5, Line 14, Col 15, "This attribute cannot be applied to method, property. Valid targets are: field")
         ]
     
     // SOURCE=E_AttributeTargetIsField03.fs	# E_AttributeTargetIsField03.fs
@@ -505,7 +511,7 @@ module CustomAttributes_AttributeUsage =
         |> verifyCompile
         |> shouldFail
         |> withDiagnostics [
-            (Warning 842, Line 14, Col 5, Line 14, Col 15, "This attribute is not valid for use on this language element")
+            (Warning 842, Line 14, Col 5, Line 14, Col 15, "This attribute cannot be applied to method, property. Valid targets are: field")
         ]
         
     // SOURCE=E_AttributeTargetIsField03.fs	# E_AttributeTargetIsField03.fs
@@ -516,16 +522,16 @@ module CustomAttributes_AttributeUsage =
         |> verifyCompile
         |> shouldFail
         |> withDiagnostics [
-            (Warning 842, Line 14, Col 5, Line 14, Col 15, "This attribute is not valid for use on this language element");
-            (Warning 3878, Line 14, Col 18, Line 14, Col 23, "This attribute is not valid for use on union cases with fields.");
+            (Warning 842, Line 14, Col 5, Line 14, Col 15, "This attribute cannot be applied to method, property. Valid targets are: field")
+            (Warning 3878, Line 14, Col 18, Line 14, Col 23, "This attribute is not valid for use on union cases with fields.")
             (Warning 3878, Line 15, Col 28, Line 15, Col 33, "This attribute is not valid for use on union cases with fields.")
         ]
         
     // SOURCE=E_AttributeTargetIsProperty01.fs	# E_AttributeTargetIsField03.fs
     [<Theory; Directory(__SOURCE_DIRECTORY__, Includes=[|"E_AttributeTargetIsProperty01.fs"|])>]
-    let ``E_AttributeTargetIsProperty01_fs 8_0`` compilation =
+    let ``E_AttributeTargetIsProperty01_fs 9_0`` compilation =
         compilation
-        |> withLangVersion80
+        |> withLangVersion90
         |> verifyCompile
         |> shouldSucceed
     
@@ -538,9 +544,9 @@ module CustomAttributes_AttributeUsage =
         
     // SOURCE=E_AttributeTargetIsCtor01.fs	# E_AttributeTargetIsCtor01.fs
     [<Theory; Directory(__SOURCE_DIRECTORY__, Includes=[|"E_AttributeTargetIsCtor01.fs"|])>]
-    let ``E_AttributeTargetIsCtor01_fs 8_0`` compilation =
+    let ``E_AttributeTargetIsCtor01_fs 9_0`` compilation =
         compilation
-        |> withLangVersion80
+        |> withLangVersion90
         |> verifyCompile
         |> shouldSucceed
     
@@ -551,17 +557,17 @@ module CustomAttributes_AttributeUsage =
         |> verifyCompile
         |> shouldFail
         |> withDiagnostics [
-            (Warning 842, Line 9, Col 15, Line 9, Col 27, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 11, Col 16, Line 11, Col 28, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 14, Col 15, Line 14, Col 27, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 17, Col 16, Line 17, Col 28, "This attribute is not valid for use on this language element")
+            (Warning 842, Line 9, Col 15, Line 9, Col 27, "This attribute cannot be applied to constructor. Valid targets are: method")
+            (Warning 842, Line 11, Col 16, Line 11, Col 28, "This attribute cannot be applied to constructor. Valid targets are: method")
+            (Warning 842, Line 14, Col 15, Line 14, Col 27, "This attribute cannot be applied to constructor. Valid targets are: method")
+            (Warning 842, Line 17, Col 16, Line 17, Col 28, "This attribute cannot be applied to constructor. Valid targets are: method")
         ]
         
     // SOURCE=AttributeTargetsIsEnum01.fs	# AttributeTargetsIsEnum01.fs
     [<Theory; Directory(__SOURCE_DIRECTORY__, Includes=[|"AttributeTargetsIsEnum01.fs"|])>]
-    let ``AttributeTargetsIsEnum01_fs 8.0`` compilation =
+    let ``AttributeTargetsIsEnum01_fs 9.0`` compilation =
         compilation
-        |> withLangVersion80
+        |> withLangVersion90
         |> verifyCompile
         |> shouldSucceed
     
@@ -574,9 +580,9 @@ module CustomAttributes_AttributeUsage =
         
     // SOURCE=E_AttributeTargetIsEnum01.fs	# E_AttributeTargetIsEnum01.fs
     [<Theory; Directory(__SOURCE_DIRECTORY__, Includes=[|"E_AttributeTargetIsEnum01.fs"|])>]
-    let ``E_AttributeTargetIsEnum01_fs 8_0`` compilation =
+    let ``E_AttributeTargetIsEnum01_fs 9_0`` compilation =
         compilation
-        |> withLangVersion80
+        |> withLangVersion90
         |> verifyCompile
         |> shouldSucceed
     
@@ -587,17 +593,17 @@ module CustomAttributes_AttributeUsage =
         |> verifyCompile
         |> shouldFail
         |> withDiagnostics [
-            (Warning 842, Line 19, Col 3, Line 19, Col 15, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 20, Col 3, Line 20, Col 14, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 21, Col 3, Line 21, Col 18, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 22, Col 3, Line 22, Col 17, "This attribute is not valid for use on this language element")
+            (Warning 842, Line 19, Col 3, Line 19, Col 15, "This attribute cannot be applied to enum. Valid targets are: struct")
+            (Warning 842, Line 20, Col 3, Line 20, Col 14, "This attribute cannot be applied to enum. Valid targets are: class")
+            (Warning 842, Line 21, Col 3, Line 21, Col 18, "This attribute cannot be applied to enum. Valid targets are: interface")
+            (Warning 842, Line 22, Col 3, Line 22, Col 17, "This attribute cannot be applied to enum. Valid targets are: delegate")
         ]        
 
      // SOURCE=AttributeTargetsIsDelegate01.fs	# AttributeTargetsIsDelegate01.fs
     [<Theory; Directory(__SOURCE_DIRECTORY__, Includes=[|"AttributeTargetsIsDelegate01.fs"|])>]
-    let ``AttributeTargetsIsDelegate01_fs 8.0`` compilation =
+    let ``AttributeTargetsIsDelegate01_fs 9.0`` compilation =
         compilation
-        |> withLangVersion80
+        |> withLangVersion90
         |> verifyCompile
         |> shouldSucceed
     
@@ -610,9 +616,9 @@ module CustomAttributes_AttributeUsage =
         
     // SOURCE=E_AttributeTargetIsDelegate01.fs	# E_AttributeTargetIsDelegate01.fs
     [<Theory; Directory(__SOURCE_DIRECTORY__, Includes=[|"E_AttributeTargetIsDelegate01.fs"|])>]
-    let ``E_AttributeTargetIsDelegate01_fs 8.0`` compilation =
+    let ``E_AttributeTargetIsDelegate01_fs 9.0`` compilation =
         compilation
-        |> withLangVersion80
+        |> withLangVersion90
         |> verifyCompile
         |> shouldSucceed
     
@@ -623,10 +629,10 @@ module CustomAttributes_AttributeUsage =
         |> verifyCompile
         |> shouldFail
         |> withDiagnostics [
-            (Warning 842, Line 19, Col 3, Line 19, Col 14, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 20, Col 3, Line 20, Col 15, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 21, Col 3, Line 21, Col 18, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 22, Col 3, Line 22, Col 13, "This attribute is not valid for use on this language element")
+            (Warning 842, Line 19, Col 3, Line 19, Col 14, "This attribute cannot be applied to delegate. Valid targets are: class")
+            (Warning 842, Line 20, Col 3, Line 20, Col 15, "This attribute cannot be applied to delegate. Valid targets are: struct")
+            (Warning 842, Line 21, Col 3, Line 21, Col 18, "This attribute cannot be applied to delegate. Valid targets are: interface")
+            (Warning 842, Line 22, Col 3, Line 22, Col 13, "This attribute cannot be applied to delegate. Valid targets are: enum")
         ]
 
     [<Fact>]
@@ -642,9 +648,9 @@ type InterruptibleLazy<'T> private (valueFactory: unit -> 'T) =
         
      // SOURCE=AttributeTargetsIsInterface.fs	# AttributeTargetsIsInterface.fs
     [<Theory; Directory(__SOURCE_DIRECTORY__, Includes=[|"AttributeTargetsIsInterface.fs"|])>]
-    let ``AttributeTargetsIsInterface_fs 8.0`` compilation =
+    let ``AttributeTargetsIsInterface_fs 9.0`` compilation =
         compilation
-        |> withLangVersion80
+        |> withLangVersion90
         |> verifyCompile
         |> shouldSucceed
     
@@ -658,9 +664,9 @@ type InterruptibleLazy<'T> private (valueFactory: unit -> 'T) =
         
     // SOURCE=E_AttributeTargetIsInterface.fs	# E_AttributeTargetIsInterface.fs
     [<Theory; Directory(__SOURCE_DIRECTORY__, Includes=[|"E_AttributeTargetIsInterface.fs"|])>]
-    let ``E_AttributeTargetIsInterface_fs 8_0`` compilation =
+    let ``E_AttributeTargetIsInterface_fs 9_0`` compilation =
         compilation
-        |> withLangVersion80
+        |> withLangVersion90
         |> verifyCompile
         |> shouldSucceed
     
@@ -671,17 +677,17 @@ type InterruptibleLazy<'T> private (valueFactory: unit -> 'T) =
         |> verifyCompile
         |> shouldFail
         |> withDiagnostics [
-            (Warning 842, Line 11, Col 3, Line 11, Col 14, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 14, Col 3, Line 14, Col 15, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 18, Col 3, Line 18, Col 14, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 19, Col 3, Line 19, Col 15, "This attribute is not valid for use on this language element")
+            (Warning 842, Line 11, Col 3, Line 11, Col 14, "This attribute cannot be applied to interface. Valid targets are: class")
+            (Warning 842, Line 14, Col 3, Line 14, Col 15, "This attribute cannot be applied to interface. Valid targets are: struct")
+            (Warning 842, Line 18, Col 3, Line 18, Col 14, "This attribute cannot be applied to interface. Valid targets are: class")
+            (Warning 842, Line 19, Col 3, Line 19, Col 15, "This attribute cannot be applied to interface. Valid targets are: struct")
         ]
 
     // SOURCE= E_AttributeTargetIsClass02.fs	# E_AttributeTargetIsClass02.fs
     [<Theory; Directory(__SOURCE_DIRECTORY__, Includes=[|"E_AttributeTargetIsClass02.fs"|])>]
-    let ``E_AttributeTargetIsClass02_fs 8.0`` compilation =
+    let ``E_AttributeTargetIsClass02_fs 9.0`` compilation =
         compilation
-        |> withLangVersion80
+        |> withLangVersion90
         |> verifyCompile
         |> shouldSucceed
     
@@ -692,18 +698,18 @@ type InterruptibleLazy<'T> private (valueFactory: unit -> 'T) =
         |> verifyCompile
         |> shouldFail
         |> withDiagnostics [
-            (Warning 842, Line 15, Col 3, Line 15, Col 18, "This attribute is not valid for use on this language element");
-            (Warning 842, Line 16, Col 3, Line 16, Col 15, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 20, Col 3, Line 20, Col 14, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 21, Col 3, Line 21, Col 18, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 26, Col 3, Line 26, Col 14, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 27, Col 3, Line 27, Col 18, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 34, Col 3, Line 34, Col 14, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 35, Col 3, Line 35, Col 18, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 43, Col 3, Line 43, Col 18, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 44, Col 3, Line 44, Col 15, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 47, Col 3, Line 47, Col 14, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 48, Col 3, Line 48, Col 18, "This attribute is not valid for use on this language element")
+            (Warning 842, Line 15, Col 3, Line 15, Col 18, "This attribute cannot be applied to class. Valid targets are: interface")
+            (Warning 842, Line 16, Col 3, Line 16, Col 15, "This attribute cannot be applied to class. Valid targets are: struct")
+            (Warning 842, Line 20, Col 3, Line 20, Col 14, "This attribute cannot be applied to struct. Valid targets are: class")
+            (Warning 842, Line 21, Col 3, Line 21, Col 18, "This attribute cannot be applied to struct. Valid targets are: interface")
+            (Warning 842, Line 26, Col 3, Line 26, Col 14, "This attribute cannot be applied to struct. Valid targets are: class")
+            (Warning 842, Line 27, Col 3, Line 27, Col 18, "This attribute cannot be applied to struct. Valid targets are: interface")
+            (Warning 842, Line 34, Col 3, Line 34, Col 14, "This attribute cannot be applied to struct. Valid targets are: class")
+            (Warning 842, Line 35, Col 3, Line 35, Col 18, "This attribute cannot be applied to struct. Valid targets are: interface")
+            (Warning 842, Line 43, Col 3, Line 43, Col 18, "This attribute cannot be applied to class. Valid targets are: interface")
+            (Warning 842, Line 44, Col 3, Line 44, Col 15, "This attribute cannot be applied to class. Valid targets are: struct")
+            (Warning 842, Line 47, Col 3, Line 47, Col 14, "This attribute cannot be applied to struct. Valid targets are: class")
+            (Warning 842, Line 48, Col 3, Line 48, Col 18, "This attribute cannot be applied to struct. Valid targets are: interface")
         ]
         
     // SOURCE= CLIMutableAttribute01.fs	# CLIMutableAttribute01.fs
@@ -760,9 +766,9 @@ type InterruptibleLazy<'T> private (valueFactory: unit -> 'T) =
 
     // SOURCE= E_AllowNullLiteral.fs	# E_AllowNullLiteral.fs
     [<Theory; Directory(__SOURCE_DIRECTORY__, Includes=[|"E_AllowNullLiteral.fs"|])>]
-    let ``E_AllowNullLiteral 8.0`` compilation =
+    let ``E_AllowNullLiteral 9.0`` compilation =
         compilation
-        |> withLangVersion80
+        |> withLangVersion90
         |> verifyCompile
         |> shouldFail
         |> withDiagnostics [
@@ -772,8 +778,8 @@ type InterruptibleLazy<'T> private (valueFactory: unit -> 'T) =
             (Error 934, Line 33, Col 10, Line 33, Col 11, "Records, union, abbreviations and struct types cannot have the 'AllowNullLiteral' attribute")
             (Error 934, Line 36, Col 10, Line 36, Col 11, "Records, union, abbreviations and struct types cannot have the 'AllowNullLiteral' attribute")
             (Error 934, Line 39, Col 10, Line 39, Col 13, "Records, union, abbreviations and struct types cannot have the 'AllowNullLiteral' attribute")
-            (Warning 842, Line 41, Col 7, Line 41, Col 23, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 44, Col 7, Line 44, Col 23, "This attribute is not valid for use on this language element")
+            (Warning 842, Line 41, Col 7, Line 41, Col 23, "This attribute cannot be applied to method, property, field, return value. Valid targets are: class, interface")
+            (Warning 842, Line 44, Col 7, Line 44, Col 23, "This attribute cannot be applied to method, property, field, return value. Valid targets are: class, interface")
             (Error 935, Line 54, Col 10, Line 54, Col 11, "Types with the 'AllowNullLiteral' attribute may only inherit from or implement types which also allow the use of the null literal")
         ]
     
@@ -785,14 +791,14 @@ type InterruptibleLazy<'T> private (valueFactory: unit -> 'T) =
         |> verifyCompile
         |> shouldFail
         |> withDiagnostics [
-            (Error 935, Line 15, Col 10, Line 15, Col 11, "Types with the 'AllowNullLiteral' attribute may only inherit from or implement types which also allow the use of the null literal")
-            (Error 934, Line 27, Col 10, Line 27, Col 11, "Records, union, abbreviations and struct types cannot have the 'AllowNullLiteral' attribute")
-            (Error 934, Line 30, Col 10, Line 30, Col 11, "Records, union, abbreviations and struct types cannot have the 'AllowNullLiteral' attribute")
-            (Error 934, Line 33, Col 10, Line 33, Col 11, "Records, union, abbreviations and struct types cannot have the 'AllowNullLiteral' attribute")
-            (Error 934, Line 36, Col 10, Line 36, Col 11, "Records, union, abbreviations and struct types cannot have the 'AllowNullLiteral' attribute")
-            (Error 934, Line 39, Col 10, Line 39, Col 13, "Records, union, abbreviations and struct types cannot have the 'AllowNullLiteral' attribute")
-            (Warning 842, Line 41, Col 7, Line 41, Col 23, "This attribute is not valid for use on this language element")
-            (Warning 842, Line 44, Col 7, Line 44, Col 23, "This attribute is not valid for use on this language element")
+            (Error 935, Line 15, Col 10, Line 15, Col 11, "Types with the 'AllowNullLiteral' attribute may only inherit from or implement types which also allow the use of the null literal");
+            (Error 934, Line 27, Col 10, Line 27, Col 11, "Records, union, abbreviations and struct types cannot have the 'AllowNullLiteral' attribute");
+            (Error 934, Line 30, Col 10, Line 30, Col 11, "Records, union, abbreviations and struct types cannot have the 'AllowNullLiteral' attribute");
+            (Error 934, Line 33, Col 10, Line 33, Col 11, "Records, union, abbreviations and struct types cannot have the 'AllowNullLiteral' attribute");
+            (Error 934, Line 36, Col 10, Line 36, Col 11, "Records, union, abbreviations and struct types cannot have the 'AllowNullLiteral' attribute");
+            (Error 934, Line 39, Col 10, Line 39, Col 13, "Records, union, abbreviations and struct types cannot have the 'AllowNullLiteral' attribute");
+            (Warning 842, Line 41, Col 7, Line 41, Col 23, "This attribute cannot be applied to method, property, field, return value. Valid targets are: class, interface");
+            (Warning 842, Line 44, Col 7, Line 44, Col 23, "This attribute cannot be applied to method, property, field, return value. Valid targets are: class, interface");
             (Error 935, Line 54, Col 10, Line 54, Col 11, "Types with the 'AllowNullLiteral' attribute may only inherit from or implement types which also allow the use of the null literal")
         ]
         
---FILE---
@@ -61,7 +61,7 @@ module CustomAttributes_Basic =
         |> verifyCompile
         |> shouldFail
         |> withDiagnostics [
-            (Warning 842, Line 15, Col 7, Line 15, Col 17, "This attribute is not valid for use on this language element")
+            (Warning 842, Line 15, Col 7, Line 15, Col 17, "This attribute cannot be applied to property, event, return value. Valid targets are: parameter")
         ]
 
     // SOURCE=E_AttributeApplication04.fs     SCFLAGS="--test:ErrorRanges"	# E_AttributeApplication04.fs
@@ -71,7 +71,8 @@ module CustomAttributes_Basic =
         |> verifyCompile
         |> shouldFail
         |> withDiagnostics [
-            (Warning 842, Line 14, Col 3, Line 14, Col 13, "This attribute is not valid for use on this language element")
+            (Warning 842, Line 14, Col 3, Line 14, Col 13, "This attribute cannot be applied to class, struct, enum, interface, delegate. Valid targets are: parameter")
+            (Warning 842, Line 14, Col 3, Line 14, Col 13, "This attribute cannot be applied to class. Valid targets are: parameter")
         ]
 
     // SOURCE=E_AttributeApplication05.fs     SCFLAGS="--test:ErrorRanges"	# E_AttributeApplication05.fs
---FILE---
@@ -75,7 +75,7 @@ module EntryPoint =
         |> compile
         |> shouldFail
         |> withDiagnostics [
-            (Warning 842, Line 9, Col 3, Line 9, Col 13, """This attribute is not valid for use on this language element""")
+            (Warning 842, Line 9, Col 3, Line 9, Col 13, "This attribute cannot be applied to class. Valid targets are: method")
         ]
 
     //	SOURCE=E_twoattributesonsamefunction001.fs      SCFLAGS="--test:ErrorRanges"	# E_twoattributesonsamefunction001.fs
---FILE---
@@ -165,9 +165,9 @@ but its signature specifies
     member A.E: int with set    
 The accessibility specified in the signature is more than that specified in the implementation")
         (Error 0034, Line 7, Col 16, Line 7, Col 17, "Module 'Program' contains
-    member A.E: int with internal get    
+    member internal A.E: int 
 but its signature specifies
-    member A.E: int with get    
+    member A.E: int 
 The accessibility specified in the signature is more than that specified in the implementation")
     ]
 
@@ -192,9 +192,9 @@ type A =
     |> compile
     |> shouldFail
     |> withDiagnostics [
-        (Error 3350, Line 5, Col 24, Line 5, Col 32, "Feature 'Allow access modifiers to auto properties getters and setters' is not available in F# 8.0. Please use language version 'PREVIEW' or greater.")
-        (Error 3350, Line 6, Col 24, Line 6, Col 32, "Feature 'Allow access modifiers to auto properties getters and setters' is not available in F# 8.0. Please use language version 'PREVIEW' or greater.")
-        (Error 3350, Line 7, Col 24, Line 7, Col 32, "Feature 'Allow access modifiers to auto properties getters and setters' is not available in F# 8.0. Please use language version 'PREVIEW' or greater.")
-        (Error 3350, Line 4, Col 32, Line 4, Col 40, "Feature 'Allow access modifiers to auto properties getters and setters' is not available in F# 8.0. Please use language version 'PREVIEW' or greater.")
-        (Error 3350, Line 6, Col 32, Line 6, Col 40, "Feature 'Allow access modifiers to auto properties getters and setters' is not available in F# 8.0. Please use language version 'PREVIEW' or greater.")
+        (Error 3350, Line 5, Col 24, Line 5, Col 32, "Feature 'Allow access modifiers to auto properties getters and setters' is not available in F# 8.0. Please use language version 10.0 or greater.")
+        (Error 3350, Line 6, Col 24, Line 6, Col 32, "Feature 'Allow access modifiers to auto properties getters and setters' is not available in F# 8.0. Please use language version 10.0 or greater.")
+        (Error 3350, Line 7, Col 24, Line 7, Col 32, "Feature 'Allow access modifiers to auto properties getters and setters' is not available in F# 8.0. Please use language version 10.0 or greater.")
+        (Error 3350, Line 4, Col 32, Line 4, Col 40, "Feature 'Allow access modifiers to auto properties getters and setters' is not available in F# 8.0. Please use language version 10.0 or greater.")
+        (Error 3350, Line 6, Col 32, Line 6, Col 40, "Feature 'Allow access modifiers to auto properties getters and setters' is not available in F# 8.0. Please use language version 10.0 or greater.")
     ]
---FILE---
@@ -48,7 +48,7 @@ module WithOOP =
         compilation
         |> getCompilation
         |> shouldFailWithDiagnostics [
-            (Warning 842, Line 8, Col 36, Line 8, Col 51, "This attribute is not valid for use on this language element")
+            (Warning 842, Line 8, Col 36, Line 8, Col 51, "This attribute cannot be applied to type parameter. Valid targets are: class, struct, enum, constructor, method, property, field, event, interface, delegate")
         ]
 
     [<Theory; FileInlineData("E_NoConstructorOnMeasure01.fsx")>]
---FILE---
@@ -265,7 +265,7 @@ namespace N
         |> compile
         |> shouldFail
         |> withDiagnostics [
-            (Warning 3569, Line 10, Col 17, Line 10, Col 26, "The member or function 'M2' has the 'TailCallAttribute' attribute, but is not being used in a tail recursive way.");
+            (Warning 3569, Line 10, Col 17, Line 10, Col 26, "The member or function 'M2' has the 'TailCallAttribute' attribute, but is not being used in a tail recursive way.")
             (Warning 3569, Line 15, Col 17, Line 15, Col 26, "The member or function 'M1' has the 'TailCallAttribute' attribute, but is not being used in a tail recursive way.")
         ]
 
@@ -1465,7 +1465,7 @@ namespace N
         |> compile
         |> shouldFail
         |> withDiagnostics [
-            (Warning 842, Line 6, Col 11, Line 6, Col 19, "This attribute is not valid for use on this language element")
+            (Warning 842, Line 6, Col 11, Line 6, Col 19, "This attribute cannot be applied to property, field, return value. Valid targets are: method")
             (Warning 3861, Line 7, Col 13, Line 7, Col 18, "The TailCall attribute should only be applied to recursive functions.")
         ] 
 
@@ -1483,7 +1483,7 @@ namespace N
         |> withLangVersion10
         |> compile
         |> shouldFail
-        |> withSingleDiagnostic (Warning 842, Line 6, Col 11, Line 6, Col 19, "This attribute is not valid for use on this language element")
+        |> withSingleDiagnostic (Warning 842, Line 6, Col 11, Line 6, Col 19, "This attribute cannot be applied to property, field, return value. Valid targets are: method")
 
     [<FSharp.Test.FactForNETCOREAPP>]
     let ``Warn about self-defined attribute`` () = // is the analysis available for users of older FSharp.Core versions
---FILE---
@@ -22,7 +22,7 @@ type Foo =
 
   new: unit -> Foo
 
-  member internal X: key1: obj * key2: obj -> bool with get
+  member X: key1: obj * key2: obj -> bool with internal get
 
   member X: key1: obj * key2: obj -> obj with set"""
 
@@ -46,4 +46,4 @@ type Foo =
 
   member Y: char with get
 
-  member internal Y: char with set"""
+  member Y: char with internal set"""
---FILE---
@@ -7,6 +7,8 @@ open FSharp.Test.Compiler
 let prependNewline v = String.Concat("\n", v)
 
 let assertEqualIgnoreLineEnding (x: string) (y: string) =
+    if (x<>y) then
+      printfn "Expected:\n%s\n\nActual:\n%s" x y
     Assert.Equal(x, y, ignoreLineEndingDifferences = true)
 
 let assertSingleSignatureBinding implementation signature =
---FILE---
@@ -786,6 +786,8 @@ module GetValSignatureText =
             | :? FSharpMemberOrFunctionOrValue as mfv ->
                 let expected = expected.Replace("\r", "")
                 let signature = mfv.GetValSignatureText(symbolUse.DisplayContext, symbolUse.Range)
+                if expected <> signature.Value then
+                    printfn $"Expected:\n{expected}\n\n\nActual:\n{signature.Value}"
                 Assert.Equal(expected, signature.Value)
             | symbol -> failwith $"Expected FSharpMemberOrFunctionOrValue, got %A{symbol}"
 
---FILE---
@@ -40,7 +40,7 @@
 [IL]: Error [StackUnexpected]: : <StartupCode$FSharp-Compiler-Service>.$ServiceLexing+clo@924-515::Invoke([FSharp.Core]Microsoft.FSharp.Core.FSharpFunc`2<System.Tuple`3<FSharp.Compiler.Parser+token,int32,int32>,Microsoft.FSharp.Core.Unit>)][offset 0x00000082][found Char] Unexpected type on the stack.
 [IL]: Error [StackUnexpected]: : <StartupCode$FSharp-Compiler-Service>.$ServiceLexing+clo@924-515::Invoke([FSharp.Core]Microsoft.FSharp.Core.FSharpFunc`2<System.Tuple`3<FSharp.Compiler.Parser+token,int32,int32>,Microsoft.FSharp.Core.Unit>)][offset 0x0000008B][found Char] Unexpected type on the stack.
 [IL]: Error [StackUnexpected]: : <StartupCode$FSharp-Compiler-Service>.$ServiceLexing+clo@924-515::Invoke([FSharp.Core]Microsoft.FSharp.Core.FSharpFunc`2<System.Tuple`3<FSharp.Compiler.Parser+token,int32,int32>,Microsoft.FSharp.Core.Unit>)][offset 0x00000094][found Char] Unexpected type on the stack.
-[IL]: Error [StackUnexpected]: : <StartupCode$FSharp-Compiler-Service>.$Symbols+fullName@2496-1::Invoke([FSharp.Core]Microsoft.FSharp.Core.Unit)][offset 0x00000015][found Char] Unexpected type on the stack.
+[IL]: Error [StackUnexpected]: : <StartupCode$FSharp-Compiler-Service>.$Symbols+fullName@2498-1::Invoke([FSharp.Core]Microsoft.FSharp.Core.Unit)][offset 0x00000015][found Char] Unexpected type on the stack.
 [IL]: Error [StackUnexpected]: : FSharp.Compiler.CreateILModule+MainModuleBuilder::ConvertProductVersionToILVersionInfo(string)][offset 0x00000011][found Char] Unexpected type on the stack.
 [IL]: Error [StackUnexpected]: : FSharp.Compiler.StaticLinking+TypeForwarding::followTypeForwardForILTypeRef([FSharp.Compiler.Service]FSharp.Compiler.AbstractIL.IL+ILTypeRef)][offset 0x00000010][found Char] Unexpected type on the stack.
 [IL]: Error [StackUnexpected]: : FSharp.Compiler.CompilerOptions::getCompilerOption([FSharp.Compiler.Service]FSharp.Compiler.CompilerOptions+CompilerOption, [FSharp.Core]Microsoft.FSharp.Core.FSharpOption`1<int32>)][offset 0x000000E6][found Char] Unexpected type on the stack.
@@ -60,7 +60,7 @@
 [IL]: Error [StackUnexpected]: : FSharp.Compiler.CompilerConfig+TcConfig::.ctor([FSharp.Compiler.Service]FSharp.Compiler.CompilerConfig+TcConfigBuilder, bool)][offset 0x00000634][found Char] Unexpected type on the stack.
 [IL]: Error [StackUnexpected]: : FSharp.Compiler.PatternMatchCompilation::isProblematicClause([FSharp.Compiler.Service]FSharp.Compiler.PatternMatchCompilation+MatchClause)][offset 0x00000065][found Byte] Unexpected type on the stack.
 [IL]: Error [StackUnexpected]: : <StartupCode$FSharp-Compiler-Service>.$FSharp.Compiler.PatternMatchCompilation::.cctor()][offset 0x00000015][found Boolean] Unexpected type on the stack.
-[IL]: Error [StackUnexpected]: : FSharp.Compiler.NicePrint+TastDefinitionPrinting+meths@2092-3::Invoke([FSharp.Compiler.Service]FSharp.Compiler.Infos+MethInfo)][offset 0x000000BE][found Char] Unexpected type on the stack.
+[IL]: Error [StackUnexpected]: : FSharp.Compiler.NicePrint+TastDefinitionPrinting+meths@2070-3::Invoke([FSharp.Compiler.Service]FSharp.Compiler.Infos+MethInfo)][offset 0x000000BE][found Char] Unexpected type on the stack.
 [IL]: Error [StackUnexpected]: : FSharp.Compiler.NicePrint+PrintUtilities::layoutXmlDoc([FSharp.Compiler.Service]FSharp.Compiler.TypedTreeOps+DisplayEnv, bool, [FSharp.Compiler.Service]FSharp.Compiler.Xml.XmlDoc, [FSharp.Compiler.Service]FSharp.Compiler.Text.Layout)][offset 0x00000033][found Char] Unexpected type on the stack.
 [IL]: Error [StackUnexpected]: : FSharp.Compiler.TypeProviders::ValidateNamespaceName(string, [FSharp.Compiler.Service]FSharp.Compiler.Tainted`1<Microsoft.FSharp.Core.CompilerServices.ITypeProvider>, [FSharp.Compiler.Service]FSharp.Compiler.Text.Range, string)][offset 0x00000063][found Char] Unexpected type on the stack.
 [IL]: Error [StackUnexpected]: : FSharp.Compiler.TypeProviders::ValidateExpectedName([FSharp.Compiler.Service]FSharp.Compiler.Text.Range, string[], string, [FSharp.Compiler.Service]FSharp.Compiler.Tainted`1<FSharp.Compiler.TypeProviders+ProvidedType>)][offset 0x000000AD][found Char] Unexpected type on the stack.
---FILE---
@@ -39,7 +39,7 @@
 [IL]: Error [StackUnexpected]: : <StartupCode$FSharp-Compiler-Service>.$ServiceLexing+clo@924-530::Invoke([FSharp.Core]Microsoft.FSharp.Core.FSharpFunc`2<System.Tuple`3<FSharp.Compiler.Parser+token,int32,int32>,Microsoft.FSharp.Core.Unit>)][offset 0x00000064][found Char] Unexpected type on the stack.
 [IL]: Error [StackUnexpected]: : <StartupCode$FSharp-Compiler-Service>.$ServiceLexing+clo@924-530::Invoke([FSharp.Core]Microsoft.FSharp.Core.FSharpFunc`2<System.Tuple`3<FSharp.Compiler.Parser+token,int32,int32>,Microsoft.FSharp.Core.Unit>)][offset 0x0000006D][found Char] Unexpected type on the stack.
 [IL]: Error [StackUnexpected]: : <StartupCode$FSharp-Compiler-Service>.$ServiceLexing+clo@924-530::Invoke([FSharp.Core]Microsoft.FSharp.Core.FSharpFunc`2<System.Tuple`3<FSharp.Compiler.Parser+token,int32,int32>,Microsoft.FSharp.Core.Unit>)][offset 0x00000076][found Char] Unexpected type on the stack.
-[IL]: Error [StackUnexpected]: : <StartupCode$FSharp-Compiler-Service>.$Symbols+fullName@2496-3::Invoke([FSharp.Core]Microsoft.FSharp.Core.Unit)][offset 0x00000030][found Char] Unexpected type on the stack.
+[IL]: Error [StackUnexpected]: : <StartupCode$FSharp-Compiler-Service>.$Symbols+fullName@2498-3::Invoke([FSharp.Core]Microsoft.FSharp.Core.Unit)][offset 0x00000030][found Char] Unexpected type on the stack.
 [IL]: Error [StackUnexpected]: : FSharp.Compiler.Driver+ProcessCommandLineFlags@286-1::Invoke(string)][offset 0x0000000B][found Char] Unexpected type on the stack.
 [IL]: Error [StackUnexpected]: : FSharp.Compiler.Driver+ProcessCommandLineFlags@286-1::Invoke(string)][offset 0x00000014][found Char] Unexpected type on the stack.
 [IL]: Error [StackUnexpected]: : FSharp.Compiler.CreateILModule+MainModuleBuilder::ConvertProductVersionToILVersionInfo(string)][offset 0x00000010][found Char] Unexpected type on the stack.
@@ -65,7 +65,7 @@
 [IL]: Error [StackUnexpected]: : FSharp.Compiler.IlxGen::HashRangeSorted([S.P.CoreLib]System.Collections.Generic.IDictionary`2<!!0,System.Tuple`2<int32,!!1>>)][offset 0x00000012][found ref '[FSharp.Compiler.Service]FSharp.Compiler.IlxGen+HashRangeSorted@1873<T1>'][expected ref '[FSharp.Core]Microsoft.FSharp.Core.FSharpFunc`2<System.Tuple`2<int32,T0>,T0>'] Unexpected type on the stack.
 [IL]: Error [StackUnexpected]: : FSharp.Compiler.PatternMatchCompilation::isProblematicClause([FSharp.Compiler.Service]FSharp.Compiler.PatternMatchCompilation+MatchClause)][offset 0x00000040][found Byte] Unexpected type on the stack.
 [IL]: Error [StackUnexpected]: : <StartupCode$FSharp-Compiler-Service>.$FSharp.Compiler.PatternMatchCompilation::.cctor()][offset 0x0000000B][found Boolean] Unexpected type on the stack.
-[IL]: Error [StackUnexpected]: : FSharp.Compiler.NicePrint+TastDefinitionPrinting+meths@2092-3::Invoke([FSharp.Compiler.Service]FSharp.Compiler.Infos+MethInfo)][offset 0x000000B3][found Char] Unexpected type on the stack.
+[IL]: Error [StackUnexpected]: : FSharp.Compiler.NicePrint+TastDefinitionPrinting+meths@2070-3::Invoke([FSharp.Compiler.Service]FSharp.Compiler.Infos+MethInfo)][offset 0x000000B3][found Char] Unexpected type on the stack.
 [IL]: Error [StackUnexpected]: : FSharp.Compiler.NicePrint+PrintUtilities::layoutXmlDoc([FSharp.Compiler.Service]FSharp.Compiler.TypedTreeOps+DisplayEnv, bool, [FSharp.Compiler.Service]FSharp.Compiler.Xml.XmlDoc, [FSharp.Compiler.Service]FSharp.Compiler.Text.Layout)][offset 0x00000034][found Char] Unexpected type on the stack.
 [IL]: Error [StackUnexpected]: : FSharp.Compiler.TypeProviders::ValidateNamespaceName(string, [FSharp.Compiler.Service]FSharp.Compiler.Tainted`1<Microsoft.FSharp.Core.CompilerServices.ITypeProvider>, [FSharp.Compiler.Service]FSharp.Compiler.Text.Range, string)][offset 0x00000074][found Char] Unexpected type on the stack.
 [IL]: Error [StackUnexpected]: : FSharp.Compiler.TypeProviders::ValidateExpectedName([FSharp.Compiler.Service]FSharp.Compiler.Text.Range, string[], string, [FSharp.Compiler.Service]FSharp.Compiler.Tainted`1<FSharp.Compiler.TypeProviders+ProvidedType>)][offset 0x000000A8][found Char] Unexpected type on the stack.
---FILE---
@@ -177,7 +177,7 @@ let (|Foo|_|) x = ValueNone
 let (|Foo|_|) x = ValueNone
 """
             [|(FSharpDiagnosticSeverity.Warning, 842, (2, 3, 2, 9),
-               "This attribute is not valid for use on this language element");
+               "This attribute cannot be applied to method, property, field, return value. Valid targets are: class, struct, parameter, return value")
               (FSharpDiagnosticSeverity.Error, 3350, (3, 6, 3, 13),
                "Feature 'Boolean-returning and return-type-directed partial active patterns' is not available in F# 8.0. Please use language version 9.0 or greater.")|]
 
---FILE---
@@ -9970,6 +9970,7 @@ let isCompiledOrWitnessPassingConstraint (g: TcGlobals) cx =
       | TyparConstraint.IsNonNullableStruct _ 
       | TyparConstraint.IsReferenceType _
       | TyparConstraint.RequiresDefaultConstructor _
+      | TyparConstraint.IsUnmanaged _ //  implies "struct" and also causes a modreq
       | TyparConstraint.CoercesTo _ -> true
       | TyparConstraint.MayResolveMember _ when g.langVersion.SupportsFeature LanguageFeature.WitnessPassing -> true
       | _ -> false
---FILE---
@@ -474,7 +474,7 @@ printf "%s" (CsharpStruct<int>.Hi<MultiCaseUnion>())
     [<FactForNETCOREAPP>]
     let ``FSharp generates modreq for CSharp to consume in v9`` () = 
         Fsx "let testMyFunction (x: 'TUnmanaged when 'TUnmanaged : unmanaged) = ()"
-        |> withLangVersion90
+        |> withLangVersion10
         |> compile
         |> shouldSucceed
         |> verifyIL ["""
@@ -487,21 +487,6 @@ printf "%s" (CsharpStruct<int>.Hi<MultiCaseUnion>())
     IL_0000:  ret
   } """]
 
-    [<Fact>]
-    let ``FSharp does not generate modreq for VBNET to consume in v7`` () = 
-        Fsx "let testMyFunction (x: 'TUnmanaged when 'TUnmanaged : unmanaged) = ()"
-        |> withLangVersion70
-        |> compile
-        |> shouldSucceed
-        |> verifyIL ["""
-      .method public static void  testMyFunction<TUnmanaged>(!!TUnmanaged x) cil managed
-  {
-    
-    .maxstack  8
-    IL_0000:  ret
-  } """]
-
-
 
     [<Fact>]
     let ``Unmanaged constraint in lambda reproduces issue 17509`` () = 
@@ -525,6 +510,7 @@ Main()
         |> asExe
         |> compileAndRun
         |> shouldSucceed
+        |> verifyOutput "Hello: System.IntPtr is unmanagedseq [0n; 0n; 0n]"
 
     [<FactForNETCOREAPP>]
     let ``Unmanaged constraint in lambda generates invalid IL for Specialize method with preview version`` () = 
@@ -540,61 +526,15 @@ Main()
         |> compile
         |> shouldSucceed
         |> verifyIL ["""
-  .class auto ansi serializable sealed nested assembly beforefieldinit func@3
-         extends class [FSharp.Core]Microsoft.FSharp.Core.FSharpFunc`2<int32,class [runtime]System.IntPtr>
-  {
-    .field static assembly initonly class Test/func@3 @_instance
-    .method assembly specialname rtspecialname 
-            instance void  .ctor() cil managed
+    .method assembly strict virtual instance class [FSharp.Core]Microsoft.FSharp.Core.FSharpFunc`2<int32,!!T> DirectInvoke<valuetype (class [runtime]System.ValueType modreq([runtime]System.Runtime.InteropServices.UnmanagedType)) T>() cil managed
     {
-      .custom instance void [runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = ( 01 00 00 00 ) 
-      .custom instance void [runtime]System.Diagnostics.DebuggerNonUserCodeAttribute::.ctor() = ( 01 00 00 00 ) 
-      
-      .maxstack  8
-      IL_0000:  ldarg.0
-      IL_0001:  call       instance void class [FSharp.Core]Microsoft.FSharp.Core.FSharpFunc`2<int32,class [runtime]System.IntPtr>::.ctor()
-      IL_0006:  ret
-    } 
-
-    .method public strict virtual instance class [runtime]System.IntPtr 
-            Invoke(int32 x) cil managed
-    {
-      .custom instance void [runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = ( 01 00 00 00 ) 
-      .custom instance void [runtime]System.Diagnostics.DebuggerNonUserCodeAttribute::.ctor() = ( 01 00 00 00 ) 
-      
-      .maxstack  8
-      IL_0000:  ldsfld     class [runtime]System.IntPtr [runtime]System.IntPtr::Zero
-      IL_0005:  ret
-    } 
-
-    .method public strict virtual instance object 
-            Specialize<valuetype (class [runtime]System.ValueType modreq([runtime]System.Runtime.InteropServices.UnmanagedType)) T>() cil managed
-    {
-      .custom instance void [runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = ( 01 00 00 00 ) 
-      .custom instance void [runtime]System.Diagnostics.DebuggerNonUserCodeAttribute::.ctor() = ( 01 00 00 00 ) 
       .param type T 
         .custom instance void [runtime]System.Runtime.CompilerServices.IsUnmanagedAttribute::.ctor() = ( 01 00 00 00 ) 
       
       .maxstack  8
-      IL_0000:  ldarg.0
-      IL_0001:  newobj     instance void class Test/func@3T<!!T>::.ctor(class Test/func@3)
-      IL_0006:  box        class [FSharp.Core]Microsoft.FSharp.Core.FSharpFunc`2<int32,!!T>
-      IL_000b:  ret
-    } 
-
-    .method private specialname rtspecialname static 
-            void  .cctor() cil managed
-    {
-      .custom instance void [runtime]System.Runtime.CompilerServices.CompilerGeneratedAttribute::.ctor() = ( 01 00 00 00 ) 
-      .custom instance void [runtime]System.Diagnostics.DebuggerNonUserCodeAttribute::.ctor() = ( 01 00 00 00 ) 
-      
-      .maxstack  10
-      IL_0000:  newobj     instance void Test/func@3::.ctor()
-      IL_0005:  stsfld     class Test/func@3 Test/func@3::@_instance
-      IL_000a:  ret
-    } 
-  } 
-    """]
+      IL_0000:  ldsfld     class Test/'func@3-1'<!0> class Test/'func@3-1'<!!T>::@_instance
+      IL_0005:  ret
+    } """]
 
 
     [<Fact>]
---FILE---
@@ -5,12 +5,11 @@ on:
     types: [created]
 
 jobs:
-  # This first job by definiton runs user-supplied code - you must NOT elevate its permissions to `write`
-  # Malicious code could change nuget source URL, build targets or even compiler itself to pass a GH token
-  # And use it to create branches, spam issues etc. Any write-actions happen in the second job, which does not allow
-  # user extension points (i.e. plain scripts, must NOT run scripts from within checked-out code)
-  detect-and-run:
+  parsing_job:
     runs-on: ubuntu-latest
+    permissions:
+      issues: write  # Allow adding a reaction via the comment-pipeline
+      pull-requests: write
     outputs:
       command: ${{ steps.parse.outputs.command }}
       arg: ${{ steps.parse.outputs.arguments }}
@@ -28,11 +27,20 @@ jobs:
             /run test-baseline
           github-token: ${{ secrets.GITHUB_TOKEN }}
 
+  # This second job by definiton runs user-supplied code - you must NOT elevate its permissions to `write`
+  # Malicious code could change nuget source URL, build targets or even compiler itself to pass a GH token
+  # And use it to create branches, spam issues etc. Any write-actions happen in the second job, which does not allow
+  # user extension points (i.e. plain scripts, must NOT run scripts from within checked-out code)
+  run-parsed-command:
+    needs: parsing_job
+    runs-on: ubuntu-latest
+    if: needs.parsing_job.outputs.command != ''
+    steps:
+
       - name: Checkout the repository
         uses: actions/checkout@v4
           
       - name: Checkout PR branch
-        if: ${{ steps.parse.outputs.command }}
         run: gh auth setup-git && gh pr checkout ${{ github.event.issue.number }}
         env:
           GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
@@ -46,7 +54,7 @@ jobs:
         run: dotnet tool restore
         
       - name: Setup .NET 9.0.0 Runtime for test execution
-        if: ${{ steps.parse.outputs.command == '/run test-baseline' }}
+        if: ${{ needs.parsing_job.outputs.command == '/run test-baseline' }}
         uses: actions/setup-dotnet@v4
         with:
           dotnet-version: '9.0.x'
@@ -57,17 +65,17 @@ jobs:
           TEST_UPDATE_BSL: 1
         continue-on-error: true
         run: |
-          case "${{ steps.parse.outputs.command }}" in
+          case "${{ needs.parsing_job.outputs.command }}" in
             "/run fantomas") dotnet fantomas . ;;
             "/run xlf") dotnet build src/Compiler /t:UpdateXlf ;;
             "/run ilverify") pwsh tests/ILVerify/ilverify.ps1 ;;
-            "/run test-baseline") dotnet test ./FSharp.Compiler.Service.sln --filter "${{ steps.parse.outputs.arguments }}" -c Release || true ;;
+            "/run test-baseline") dotnet test ./FSharp.Compiler.Service.sln --filter "${{ needs.parsing_job.outputs.arg }}" -c Release || true ;;
             *) echo "Unknown command" && exit 1 ;;
           esac
 
       - name: Create patch & metadata
         id: meta
-        if: steps.parse.outputs.command
+        if: needs.parsing_job.outputs.command
         run: |
           echo "run_step_outcome=${{ steps.run-cmd.outcome }}" > result
           if [[ "${{ steps.run-cmd.outcome }}" == "success" ]]; then
@@ -87,12 +95,12 @@ jobs:
             result
 
   apply-and-report:
-    needs: detect-and-run
+    needs: [parsing_job, run-parsed-command]
     runs-on: ubuntu-latest
     permissions:
       contents: write
       pull-requests: write
-    if: needs.detect-and-run.outputs.command != ''
+    if: needs.parsing_job.outputs.command != '' && needs.run-parsed-command.result == 'success'
     steps:
       - name: Checkout the repository
         uses: actions/checkout@v4
@@ -121,7 +129,7 @@ jobs:
           git config user.name "GH Actions"
           git config user.email "actions@github.com"          
           git add -u
-          git commit -m "Apply patch from ${{ needs.detect-and-run.outputs.command }}"
+          git commit -m "Apply patch from ${{ needs.parsing_job.outputs.command }}"
           upstream=$(git rev-parse --abbrev-ref --symbolic-full-name @{u})
           remote=${upstream%%/*}
           branch=${upstream#*/}
@@ -140,7 +148,7 @@ jobs:
       - name: Generate and publish report
         if: always()
         env:
-          COMMAND: ${{ needs.detect-and-run.outputs.command }}
+          COMMAND: ${{ needs.parsing_job.outputs.command }}
           OUTCOME: ${{ steps.read-meta.outputs.run_step_outcome }}
           PATCH: ${{ steps.read-meta.outputs.hasPatch }}
         run: |
---FILE---
@@ -501,7 +501,7 @@ let printTypeConstraintsNative<'T when 'T : unmanaged> () = printf $"Hello: {typ
 let Main() =
     let func (x:int) : 'T when 'T : unmanaged = Unchecked.defaultof<'T>
     let initFinite = Seq.init<nativeint> 3 func
-    printfn "%A" initFinite
+    printf "%A" initFinite
  
 printTypeConstraintsNative<nativeint>()
 Main()

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** medium

**Notes (brief reason):** The description correctly identifies the core fix (adding IsUnmanaged to isCompiledOrWitnessPassingConstraint) and the feature version change, but contains typos ("Eenable", "F#109.0") and the description mentions human discovery while the agent is Copilot, creating some confusion about authorship.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Despite typos in title and description, the technical solution is accurately described - the code adds IsUnmanaged constraint to the compiled constraint check function and moves the feature from preview to F# 10.0, exactly as stated.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** The technical fix is correctly described and implemented, but presentation issues (typos, unclear authorship attribution) prevent full alignment between description and code changes.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
