# PR Annotation: 3154729147

## 📊 PR Metadata

- **PR ID:** 3154729147
- **PR Number:** #612
- **Agent:** GitHub Copilot
- **Task Type:** Feature
- **GitHub URL:** https://github.com/open-telemetry/otel-arrow/pull/612

## 📈 Code Change Statistics

- **Files Changed:** 10
  - Source files: 10
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +375 / -172 (total churn: 547)
- **File types:** .rs:8|.pest:2

---

## 📝 PR Title

```
[query-engine] Add support for OTTL string, int, and float literals
```

## 📄 PR Description (Body)

```
This PR adds comprehensive support for OTTL string, integer, and float literals, extending the existing boolean literal support added in #591.



## Changes Made



### Grammar Rules

Added new literal grammar rules to the OTTL parser following the OTTL specification:

- **Strings**: Surrounded by double quotes (`""`) with escape sequence support (`\"`, `\\`, `\n`, `\r`, `\t`)

- **Integers**: Optional `+`/`-` prefix, internally represented as `i64`  

- **Floats**: Digits separated by dot (`.`), optional `+`/`-` prefix, optional leading digit, internally represented as `f64`



### Shared Parser Functions

Added reusable parsing functions in `parser-abstractions` to enable code sharing between KQL and OTTL parsers:

- `parse_standard_integer_literal()` - Parses integers as `i64`

- `parse_standard_float_literal()` - Parses floats as `f64` 

- `parse_standard_string_literal()` - Handles string escaping and unquoting



## Test Coverage

All new functionality includes comprehensive test coverage:

- Pest grammar rule tests for all literal types

- Parse function tests using shared test helpers



## Example Usage

```rust

// Integer literals

let result = OttlParser::parse(Rule::integer_literal, "42");     // 42

let result = OttlParser::parse(Rule::integer_literal, "-123");   // -123



// Float literals  

let result = OttlParser::parse(Rule::float_literal, "3.14");     // 3.14

let result = OttlParser::parse(Rule::float_literal, "-.5");      // -0.5



// String literals

let result = OttlParser::parse(Rule::string_literal, "\"hello\""); // "hello"

let result = OttlParser::parse(Rule::string_literal, "\"he\\\"llo\""); // "he\"llo"

```



Fixes #611.



<!-- START COPILOT CODING AGENT TIPS -->

---



💡 You can make Copilot smarter by setting up custom instructions, customizing its development environment and configuring Model Context Protocol (MCP) servers. Learn more [Copilot coding agent tips](https://gh.io/copilot-coding-agent-tips) in the docs.
```

---

## 📁 Files Changed

rust/experimental/query_abstraction/intermediate_language/src/grammar_objects.rs|rust/experimental/query_abstraction/kql_plugin/src/kql_plugin.rs|rust/experimental/query_abstraction/ottl_plugin/src/ottl.pest|rust/experimental/query_abstraction/ottl_plugin/src/ottl_parser.rs|rust/experimental/query_abstraction/ottl_plugin/src/ottl_plugin.rs|rust/experimental/query_engine/ottl-parser/src/ottl.pest|rust/experimental/query_engine/ottl-parser/src/ottl_parser.rs|rust/experimental/query_engine/parser-abstractions/src/parser_abstractions.rs|rust/experimental/query_engine/parser-abstractions/src/test_helpers.rs|rust/experimental/query_engine/kql-parser/src/kql_parser.rs

---

## 🔧 Code Patches (Full Diffs)

@@ -267,7 +267,8 @@ impl Debug for Identifier {
 #[derive(Clone, PartialEq)]
 pub enum Literal {
     Bool(bool),
-    Int(i32),
+    Int(i64),
+    Float(f64),
     String(String),
 }
 
@@ -276,6 +277,7 @@ impl Debug for Literal {
         match self {
             Literal::Bool(val) => write!(f, "Bool({})", val),
             Literal::Int(val) => write!(f, "Int({})", val),
+            Literal::Float(val) => write!(f, "Float({})", val),
             Literal::String(val) => write!(f, "String(\"{}\")", val),
         }
     }
---FILE---
@@ -373,7 +373,7 @@ impl KqlPlugin {
     }
 
     fn process_literal(literal: Pair<Rule>) -> Literal {
-        if let Ok(value) = literal.as_str().parse::<i32>() {
+        if let Ok(value) = literal.as_str().parse::<i64>() {
             Literal::Int(value)
         } else if literal.as_str() == "true" {
             Literal::Bool(true)
---FILE---
@@ -13,9 +13,14 @@ COMMENT = _{ "/*" ~ (!"*/" ~ ANY)* ~ "*/" }
 // ----------------------------------------------

 true_token = @{ "true" }

 false_token = @{ "false" }

-integer_token = @{ 

-    "-"?

-    ~ ("0" | ASCII_NONZERO_DIGIT ~ ASCII_DIGIT*)

+integer_token = @{ 
+    ("+" | "-")?
+    ~ ("0" | ASCII_NONZERO_DIGIT ~ ASCII_DIGIT*)
+    ~ !("." ~ ASCII_DIGIT)
+}
+float_token = @{
+    ("+" | "-")?
+    ~ ((ASCII_DIGIT+ ~ "." ~ ASCII_DIGIT+) | ("." ~ ASCII_DIGIT+))
 }

 string_token = @{ "\"" ~ (!"\"" ~ ANY)* ~ "\"" }

 equals_token = @{ "==" }

@@ -35,7 +40,7 @@ where_token = @{ "where" }
 

 // Basic Grammar

 // ----------------------------------------------

-literal = { true_token | false_token | integer_token | string_token }

+literal = { true_token | false_token | float_token | integer_token | string_token }

 identifier = @{ ("_" | ASCII_ALPHANUMERIC)+ }

 

 expression_base = { identifier | literal | enclosed_expression }

---FILE---
@@ -33,8 +33,25 @@ mod tests {
     #[test]
     fn test_integer_token() {
         assert!(OttlParser::parse(Rule::integer_token, "123").is_ok());
+        assert!(OttlParser::parse(Rule::integer_token, "-123").is_ok());
+        assert!(OttlParser::parse(Rule::integer_token, "+123").is_ok());
         assert!(OttlParser::parse(Rule::integer_token, ".53").is_err());
         assert!(OttlParser::parse(Rule::integer_token, "abc").is_err());
+        assert!(OttlParser::parse(Rule::integer_token, "12.3").is_err());
+    }
+
+    #[test]
+    fn test_float_token() {
+        assert!(OttlParser::parse(Rule::float_token, "1.0").is_ok());
+        assert!(OttlParser::parse(Rule::float_token, "-1.0").is_ok());
+        assert!(OttlParser::parse(Rule::float_token, "+1.0").is_ok());
+        assert!(OttlParser::parse(Rule::float_token, ".5").is_ok());
+        assert!(OttlParser::parse(Rule::float_token, "-.5").is_ok());
+        assert!(OttlParser::parse(Rule::float_token, "+.5").is_ok());
+        assert!(OttlParser::parse(Rule::float_token, "123.456").is_ok());
+        assert!(OttlParser::parse(Rule::float_token, "1").is_err());
+        assert!(OttlParser::parse(Rule::float_token, "abc").is_err());
+        assert!(OttlParser::parse(Rule::float_token, "1.").is_err());
     }
 
     #[test]
---FILE---
@@ -434,14 +434,26 @@ impl OttlPlugin {
     }
 
     fn process_literal(literal: Pair<Rule>) -> Literal {
-        if let Ok(value) = literal.as_str().parse::<i32>() {
-            Literal::Int(value)
-        } else if literal.as_str() == "true" {
-            Literal::Bool(true)
-        } else if literal.as_str() == "false" {
-            Literal::Bool(false)
+        if let Some(inner) = literal.into_inner().next() {
+            match inner.as_rule() {
+                Rule::true_token => Literal::Bool(true),
+                Rule::false_token => Literal::Bool(false),
+                Rule::integer_token => {
+                    let value = inner.as_str().parse::<i64>().unwrap();
+                    Literal::Int(value)
+                }
+                Rule::float_token => {
+                    let value = inner.as_str().parse::<f64>().unwrap();
+                    Literal::Float(value)
+                }
+                Rule::string_token => {
+                    let s = inner.as_str().trim_matches('"').to_string();
+                    Literal::String(s)
+                }
+                _ => panic!("Unexpected token in literal: {:?}", inner.as_rule()),
+            }
         } else {
-            Literal::String(literal.as_str().trim_matches('"').to_string())
+            panic!("Expected inner token in literal");
         }
     }
 }
@@ -472,6 +484,27 @@ mod tests {
             .unwrap();
         let result = OttlPlugin::process_literal(literal);
         assert_eq!(result, Literal::String("hello".to_string()));
+
+        let literal = OttlParser::parse(Rule::literal, "3.14")
+            .unwrap()
+            .next()
+            .unwrap();
+        let result = OttlPlugin::process_literal(literal);
+        assert_eq!(result, Literal::Float(3.14));
+
+        let literal = OttlParser::parse(Rule::literal, "-123")
+            .unwrap()
+            .next()
+            .unwrap();
+        let result = OttlPlugin::process_literal(literal);
+        assert_eq!(result, Literal::Int(-123));
+
+        let literal = OttlParser::parse(Rule::literal, "-.5")
+            .unwrap()
+            .next()
+            .unwrap();
+        let result = OttlPlugin::process_literal(literal);
+        assert_eq!(result, Literal::Float(-0.5));
     }
 
     #[test]
---FILE---
@@ -11,4 +11,20 @@ COMMENT = _{ ("/*" ~ (!"*/" ~ ANY)* ~ "*/") | ("//" ~ (!"\n" ~ ANY)*) }
 
 // Literals
 true_literal = @{ "true" }
-false_literal = @{ "false" }
\ No newline at end of file
+false_literal = @{ "false" }
+integer_literal = @{
+    ("+" | "-")?
+    ~ ("0" | ASCII_NONZERO_DIGIT ~ ASCII_DIGIT*)
+    ~ !("." ~ ASCII_DIGIT)
+}
+float_literal = @{
+    ("+" | "-")?
+    ~ ((ASCII_DIGIT+ ~ "." ~ ASCII_DIGIT+) | ("." ~ ASCII_DIGIT+))
+}
+double_quote_string_char = _{
+    !("\"" | "\\") ~ ANY
+    | "\\" ~ ("\"" | "\\" | "n" | "r" | "t")
+}
+string_literal = @{
+    "\"" ~ double_quote_string_char* ~ "\""
+}
\ No newline at end of file
---FILE---
@@ -27,6 +27,39 @@ mod pest_tests {
             &["False", "FALSE", "fals", "fAlSe", "true"],
         );
     }
+
+    #[test]
+    fn test_integer_literal() {
+        pest_test_helpers::test_pest_rule::<OttlParser, Rule>(
+            Rule::integer_literal,
+            &["123", "-123", "+123", "0"],
+            &[".53", "abc", "12.3"],
+        );
+    }
+
+    #[test]
+    fn test_float_literal() {
+        pest_test_helpers::test_pest_rule::<OttlParser, Rule>(
+            Rule::float_literal,
+            &["1.0", "-1.0", "+1.0", ".5", "-.5", "+.5", "123.456"],
+            &["1", "abc", "1.", "."],
+        );
+    }
+
+    #[test]
+    fn test_string_literal() {
+        pest_test_helpers::test_pest_rule::<OttlParser, Rule>(
+            Rule::string_literal,
+            &[
+                "\"hello\"",
+                "\"\"",
+                "\"hello world\"",
+                "\"he\\\"llo\"",
+                "\"he\\nllo\"",
+            ],
+            &["hello", "'hello'", "\"hello", "hello\""],
+        );
+    }
 }
 
 #[cfg(test)]
@@ -42,4 +75,42 @@ mod parse_tests {
             &[("true", true), ("false", false)],
         );
     }
+
+    #[test]
+    fn test_parse_integer_literal() {
+        parse_test_helpers::test_parse_integer_literal::<OttlParser, Rule>(
+            Rule::integer_literal,
+            &[("123", 123), ("-123", -123), ("+123", 123), ("0", 0)],
+        );
+    }
+
+    #[test]
+    fn test_parse_float_literal() {
+        parse_test_helpers::test_parse_float_literal::<OttlParser, Rule>(
+            Rule::float_literal,
+            &[
+                ("1.0", 1.0),
+                ("-1.0", -1.0),
+                ("+1.0", 1.0),
+                (".5", 0.5),
+                ("-.5", -0.5),
+                ("+.5", 0.5),
+                ("123.456", 123.456),
+            ],
+        );
+    }
+
+    #[test]
+    fn test_parse_string_literal() {
+        parse_test_helpers::test_parse_string_literal::<OttlParser, Rule>(
+            Rule::string_literal,
+            &[
+                ("\"hello\"", "hello"),
+                ("\"\"", ""),
+                ("\"hello world\"", "hello world"),
+                ("\"he\\\"llo\"", "he\"llo"),
+                ("\"he\\nllo\"", "he\nllo"),
+            ],
+        );
+    }
 }
---FILE---
@@ -1,6 +1,7 @@
 use data_engine_expressions::*;
 use pest::RuleType;
 use pest::iterators::Pair;
+use crate::parser_error::ParserError;
 
 /// Use a Pest rule to create a `QueryLocation`
 /// This function extracts the start and end positions, as well as line and column numbers, from a Pest rule pair.
@@ -30,3 +31,103 @@ pub fn parse_standard_bool_literal<R: RuleType>(
 
     StaticScalarExpression::Boolean(BooleanScalarExpression::new(query_location, value))
 }
+
+/// Parses an integer literal from a Pest rule pair and returns a `StaticScalarExpression` wrapping an `IntegerScalarExpression`.
+/// Internally represents integers as i64.
+pub fn parse_standard_integer_literal<R: RuleType>(
+    integer_literal_rule: Pair<R>,
+) -> Result<StaticScalarExpression, ParserError> {
+    let query_location = to_query_location(&integer_literal_rule);
+    
+    let raw_value = integer_literal_rule.as_str();
+    let parsed_value = raw_value.parse::<i64>();
+    if parsed_value.is_err() {
+        return Err(ParserError::SyntaxError(
+            to_query_location(&integer_literal_rule),
+            format!(
+                "'{}' could not be parsed as a literal of type 'integer'",
+                raw_value
+            ),
+        ));
+    }
+
+    Ok(StaticScalarExpression::Integer(
+        IntegerScalarExpression::new(query_location, parsed_value.unwrap()),
+    ))
+}
+
+/// Parses a float literal from a Pest rule pair and returns a `StaticScalarExpression` wrapping a `DoubleScalarExpression`.
+/// Internally represents floats as f64.
+pub fn parse_standard_float_literal<R: RuleType>(
+    float_literal_rule: Pair<R>,
+) -> Result<StaticScalarExpression, ParserError> {
+    let query_location = to_query_location(&float_literal_rule);
+    
+    let raw_value = float_literal_rule.as_str();
+    let parsed_value = raw_value.parse::<f64>();
+    if parsed_value.is_err() {
+        return Err(ParserError::SyntaxError(
+            to_query_location(&float_literal_rule),
+            format!(
+                "'{}' could not be parsed as a literal of type 'float'",
+                raw_value
+            ),
+        ));
+    }
+
+    Ok(StaticScalarExpression::Double(DoubleScalarExpression::new(
+        query_location,
+        parsed_value.unwrap(),
+    )))
+}
+
+/// Parses a string literal from a Pest rule pair and returns a `StaticScalarExpression` wrapping a `StringScalarExpression`.
+/// Handles basic escape sequences: \", \\, \n, \r, \t
+pub fn parse_standard_string_literal<R: RuleType>(
+    string_literal_rule: Pair<R>,
+) -> StaticScalarExpression {
+    let query_location = to_query_location(&string_literal_rule);
+    
+    let raw_string = string_literal_rule.as_str();
+    let mut chars = raw_string.chars();
+    let mut s = String::with_capacity(raw_string.len());
+    let mut position = 1;
+    let mut last_char = '\0';
+
+    let mut c = chars.next();
+    loop {
+        if c.is_none() {
+            break;
+        }
+
+        let mut current_char = c.unwrap();
+        let mut skip_push = false;
+
+        if position == 1 || current_char == '\\' {
+            skip_push = true;
+        } else if last_char == '\\' {
+            match current_char {
+                '"' => current_char = '"',
+                '\\' => current_char = '\\',
+                'n' => current_char = '\n',
+                'r' => current_char = '\r',
+                't' => current_char = '\t',
+                _ => panic!("Unexpected escape character"),
+            }
+        }
+
+        last_char = current_char;
+        position += 1;
+
+        c = chars.next();
+        if c.is_none() {
+            break;
+        }
+
+        if !skip_push {
+            s.push(current_char);
+        }
+    }
+
+    StaticScalarExpression::String(StringScalarExpression::new(query_location, s.as_str()))
+}
---FILE---
@@ -98,4 +98,61 @@ pub mod parse_test_helpers {
             }
         }
     }
+
+    pub fn test_parse_integer_literal<P, R>(
+        parser_rule: R,
+        inputs: &[(&str, i64)],
+    ) where
+        P: Parser<R>,
+        R: RuleType + Copy,
+    {
+        for (input, expected) in inputs {
+            let mut result = P::parse(parser_rule, input).unwrap();
+            let pair = result.next().unwrap();
+            let expr = parse_standard_integer_literal(pair).unwrap();
+
+            match expr {
+                StaticScalarExpression::Integer(v) => assert_eq!(*expected, v.get_value()),
+                _ => panic!("Unexpected type returned from parse_integer_literal"),
+            }
+        }
+    }
+
+    pub fn test_parse_float_literal<P, R>(
+        parser_rule: R,
+        inputs: &[(&str, f64)],
+    ) where
+        P: Parser<R>,
+        R: RuleType + Copy,
+    {
+        for (input, expected) in inputs {
+            let mut result = P::parse(parser_rule, input).unwrap();
+            let pair = result.next().unwrap();
+            let expr = parse_standard_float_literal(pair).unwrap();
+
+            match expr {
+                StaticScalarExpression::Double(v) => assert_eq!(*expected, v.get_value()),
+                _ => panic!("Unexpected type returned from parse_float_literal"),
+            }
+        }
+    }
+
+    pub fn test_parse_string_literal<P, R>(
+        parser_rule: R,
+        inputs: &[(&str, &str)],
+    ) where
+        P: Parser<R>,
+        R: RuleType + Copy,
+    {
+        for (input, expected) in inputs {
+            let mut result = P::parse(parser_rule, input).unwrap();
+            let pair = result.next().unwrap();
+            let expr = parse_standard_string_literal(pair);
+
+            match expr {
+                StaticScalarExpression::String(v) => assert_eq!(*expected, v.get_value()),
+                _ => panic!("Unexpected type returned from parse_string_literal"),
+            }
+        }
+    }
 }
---FILE---
@@ -267,8 +267,7 @@ impl Debug for Identifier {
 #[derive(Clone, PartialEq)]
 pub enum Literal {
     Bool(bool),
-    Int(i64),
-    Float(f64),
+    Int(i32),
     String(String),
 }
 
@@ -277,7 +276,6 @@ impl Debug for Literal {
         match self {
             Literal::Bool(val) => write!(f, "Bool({})", val),
             Literal::Int(val) => write!(f, "Int({})", val),
-            Literal::Float(val) => write!(f, "Float({})", val),
             Literal::String(val) => write!(f, "String(\"{}\")", val),
         }
     }
---FILE---
@@ -373,7 +373,7 @@ impl KqlPlugin {
     }
 
     fn process_literal(literal: Pair<Rule>) -> Literal {
-        if let Ok(value) = literal.as_str().parse::<i64>() {
+        if let Ok(value) = literal.as_str().parse::<i32>() {
             Literal::Int(value)
         } else if literal.as_str() == "true" {
             Literal::Bool(true)
---FILE---
@@ -13,14 +13,9 @@ COMMENT = _{ "/*" ~ (!"*/" ~ ANY)* ~ "*/" }
 // ----------------------------------------------

 true_token = @{ "true" }

 false_token = @{ "false" }

-integer_token = @{ 
-    ("+" | "-")?
-    ~ ("0" | ASCII_NONZERO_DIGIT ~ ASCII_DIGIT*)
-    ~ !("." ~ ASCII_DIGIT)
-}
-float_token = @{
-    ("+" | "-")?
-    ~ ((ASCII_DIGIT+ ~ "." ~ ASCII_DIGIT+) | ("." ~ ASCII_DIGIT+))
+integer_token = @{ 

+    "-"?

+    ~ ("0" | ASCII_NONZERO_DIGIT ~ ASCII_DIGIT*)

 }

 string_token = @{ "\"" ~ (!"\"" ~ ANY)* ~ "\"" }

 equals_token = @{ "==" }

@@ -40,7 +35,7 @@ where_token = @{ "where" }
 

 // Basic Grammar

 // ----------------------------------------------

-literal = { true_token | false_token | float_token | integer_token | string_token }

+literal = { true_token | false_token | integer_token | string_token }

 identifier = @{ ("_" | ASCII_ALPHANUMERIC)+ }

 

 expression_base = { identifier | literal | enclosed_expression }

---FILE---
@@ -33,25 +33,8 @@ mod tests {
     #[test]
     fn test_integer_token() {
         assert!(OttlParser::parse(Rule::integer_token, "123").is_ok());
-        assert!(OttlParser::parse(Rule::integer_token, "-123").is_ok());
-        assert!(OttlParser::parse(Rule::integer_token, "+123").is_ok());
         assert!(OttlParser::parse(Rule::integer_token, ".53").is_err());
         assert!(OttlParser::parse(Rule::integer_token, "abc").is_err());
-        assert!(OttlParser::parse(Rule::integer_token, "12.3").is_err());
-    }
-
-    #[test]
-    fn test_float_token() {
-        assert!(OttlParser::parse(Rule::float_token, "1.0").is_ok());
-        assert!(OttlParser::parse(Rule::float_token, "-1.0").is_ok());
-        assert!(OttlParser::parse(Rule::float_token, "+1.0").is_ok());
-        assert!(OttlParser::parse(Rule::float_token, ".5").is_ok());
-        assert!(OttlParser::parse(Rule::float_token, "-.5").is_ok());
-        assert!(OttlParser::parse(Rule::float_token, "+.5").is_ok());
-        assert!(OttlParser::parse(Rule::float_token, "123.456").is_ok());
-        assert!(OttlParser::parse(Rule::float_token, "1").is_err());
-        assert!(OttlParser::parse(Rule::float_token, "abc").is_err());
-        assert!(OttlParser::parse(Rule::float_token, "1.").is_err());
     }
 
     #[test]
---FILE---
@@ -434,26 +434,14 @@ impl OttlPlugin {
     }
 
     fn process_literal(literal: Pair<Rule>) -> Literal {
-        if let Some(inner) = literal.into_inner().next() {
-            match inner.as_rule() {
-                Rule::true_token => Literal::Bool(true),
-                Rule::false_token => Literal::Bool(false),
-                Rule::integer_token => {
-                    let value = inner.as_str().parse::<i64>().unwrap();
-                    Literal::Int(value)
-                }
-                Rule::float_token => {
-                    let value = inner.as_str().parse::<f64>().unwrap();
-                    Literal::Float(value)
-                }
-                Rule::string_token => {
-                    let s = inner.as_str().trim_matches('"').to_string();
-                    Literal::String(s)
-                }
-                _ => panic!("Unexpected token in literal: {:?}", inner.as_rule()),
-            }
+        if let Ok(value) = literal.as_str().parse::<i32>() {
+            Literal::Int(value)
+        } else if literal.as_str() == "true" {
+            Literal::Bool(true)
+        } else if literal.as_str() == "false" {
+            Literal::Bool(false)
         } else {
-            panic!("Expected inner token in literal");
+            Literal::String(literal.as_str().trim_matches('"').to_string())
         }
     }
 }
@@ -484,27 +472,6 @@ mod tests {
             .unwrap();
         let result = OttlPlugin::process_literal(literal);
         assert_eq!(result, Literal::String("hello".to_string()));
-
-        let literal = OttlParser::parse(Rule::literal, "3.14")
-            .unwrap()
-            .next()
-            .unwrap();
-        let result = OttlPlugin::process_literal(literal);
-        assert_eq!(result, Literal::Float(3.14));
-
-        let literal = OttlParser::parse(Rule::literal, "-123")
-            .unwrap()
-            .next()
-            .unwrap();
-        let result = OttlPlugin::process_literal(literal);
-        assert_eq!(result, Literal::Int(-123));
-
-        let literal = OttlParser::parse(Rule::literal, "-.5")
-            .unwrap()
-            .next()
-            .unwrap();
-        let result = OttlPlugin::process_literal(literal);
-        assert_eq!(result, Literal::Float(-0.5));
     }
 
     #[test]
---FILE---
@@ -13,23 +13,30 @@ use crate::date_utils;
 #[allow(dead_code)]
 pub(crate) struct KqlParser;
 
-/// The goal of this code is to unescape string literal values as they come in
-/// when parsed from pest:
-/// * `'some \\' string'` -> `some ' string`
-/// * `\"some \\\" string\"` -> `some \" string`
+/// KQL-specific string literal parser that handles both single and double quotes.
+/// Uses the shared standard parser for double quotes but handles single quotes locally
+/// since KQL supports `\'` escape sequence which is not part of the OTTL standard.
 #[allow(dead_code)]
-pub(crate) fn parse_string_literal(string_literal_rule: Pair<Rule>) -> StaticScalarExpression {
-    let query_location = to_query_location(&string_literal_rule);
-
+pub(crate) fn parse_kql_string_literal(string_literal_rule: Pair<Rule>) -> StaticScalarExpression {
     let raw_string = string_literal_rule.as_str();
+    
+    // If it's a double-quoted string, use the shared parser
+    if raw_string.starts_with('"') {
+        return parse_standard_string_literal(string_literal_rule);
+    }
+    
+    // Handle single-quoted strings with KQL-specific escape sequences
+    let query_location = to_query_location(&string_literal_rule);
     let mut chars = raw_string.chars();
     let mut s = String::with_capacity(raw_string.len());
     let mut position = 1;
     let mut last_char = '\0';
 
     let mut c = chars.next();
     loop {
-        debug_assert!(c.is_some());
+        if c.is_none() {
+            break;
+        }
 
         let mut current_char = c.unwrap();
         let mut skip_push = false;
@@ -64,52 +71,11 @@ pub(crate) fn parse_string_literal(string_literal_rule: Pair<Rule>) -> StaticSca
     StaticScalarExpression::String(StringScalarExpression::new(query_location, s.as_str()))
 }
 
-#[allow(dead_code)]
-pub(crate) fn parse_double_literal(
-    double_literal_rule: Pair<Rule>,
-) -> Result<StaticScalarExpression, ParserError> {
-    let query_location = to_query_location(&double_literal_rule);
-
-    let raw_value = double_literal_rule.as_str();
-    let parsed_value = raw_value.parse::<f64>();
-    if parsed_value.is_err() {
-        return Err(ParserError::SyntaxError(
-            to_query_location(&double_literal_rule),
-            format!(
-                "'{}' could not be parsed as a literal of type 'double'",
-                raw_value
-            ),
-        ));
-    }
 
-    Ok(StaticScalarExpression::Double(DoubleScalarExpression::new(
-        query_location,
-        parsed_value.unwrap(),
-    )))
-}
 
-#[allow(dead_code)]
-pub(crate) fn parse_integer_literal(
-    integer_literal_rule: Pair<Rule>,
-) -> Result<StaticScalarExpression, ParserError> {
-    let query_location = to_query_location(&integer_literal_rule);
-
-    let raw_value = integer_literal_rule.as_str();
-    let parsed_value = raw_value.parse::<i64>();
-    if parsed_value.is_err() {
-        return Err(ParserError::SyntaxError(
-            to_query_location(&integer_literal_rule),
-            format!(
-                "'{}' could not be parsed as a literal of type 'integer'",
-                raw_value
-            ),
-        ));
-    }
 
-    Ok(StaticScalarExpression::Integer(
-        IntegerScalarExpression::new(query_location, parsed_value.unwrap()),
-    ))
-}
+
+
 
 #[allow(dead_code)]
 pub(crate) fn parse_datetime_expression(
@@ -226,8 +192,8 @@ pub(crate) fn parse_real_expression(
         Rule::negative_infinity_token => Ok(StaticScalarExpression::Double(
             DoubleScalarExpression::new(query_location, f64::NEG_INFINITY),
         )),
-        Rule::double_literal => parse_double_literal(real_rule),
-        Rule::integer_literal => match parse_integer_literal(real_rule)? {
+        Rule::double_literal => parse_standard_float_literal(real_rule),
+        Rule::integer_literal => match parse_standard_integer_literal(real_rule)? {
             StaticScalarExpression::Integer(v) => Ok(StaticScalarExpression::Double(
                 DoubleScalarExpression::new(query_location, v.get_value() as f64),
             )),
@@ -257,11 +223,11 @@ pub(crate) fn parse_scalar_expression(
         Rule::true_literal | Rule::false_literal => Ok(ScalarExpression::Static(
             parse_standard_bool_literal(scalar_rule),
         )),
-        Rule::double_literal => Ok(ScalarExpression::Static(parse_double_literal(scalar_rule)?)),
-        Rule::integer_literal => Ok(ScalarExpression::Static(parse_integer_literal(
+        Rule::double_literal => Ok(ScalarExpression::Static(parse_standard_float_literal(scalar_rule)?)),
+        Rule::integer_literal => Ok(ScalarExpression::Static(parse_standard_integer_literal(
             scalar_rule,
         )?)),
-        Rule::string_literal => Ok(ScalarExpression::Static(parse_string_literal(scalar_rule))),
+        Rule::string_literal => Ok(ScalarExpression::Static(parse_kql_string_literal(scalar_rule))),
         Rule::accessor_expression => parse_accessor_expression(scalar_rule, state),
         Rule::scalar_expression => parse_scalar_expression(scalar_rule, state),
         _ => panic!("Unexpected rule in scalar_expression: {}", scalar_rule),
@@ -447,7 +413,7 @@ pub(crate) fn parse_accessor_expression(
             Rule::integer_literal => {
                 let location = to_query_location(&pair);
 
-                match parse_integer_literal(pair)? {
+                match parse_standard_integer_literal(pair)? {
                     StaticScalarExpression::Integer(v) => {
                         let i = v.get_value();
 
@@ -466,7 +432,7 @@ pub(crate) fn parse_accessor_expression(
                     _ => panic!("Unexpected type returned from parse_integer_literal"),
                 }
             }
-            Rule::string_literal => match parse_string_literal(pair) {
+            Rule::string_literal => match parse_kql_string_literal(pair) {
                 StaticScalarExpression::String(v) => {
                     value_accessor.push_selector(ValueSelector::MapKey(v))
                 }
@@ -1069,7 +1035,7 @@ mod parse_tests {
         let run_test = |input: &str, expected: f64| {
             let mut result = KqlParser::parse(Rule::double_literal, input).unwrap();
 
-            let f = parse_double_literal(result.next().unwrap());
+            let f = parse_standard_float_literal(result.next().unwrap());
 
             assert!(f.is_ok());
 
@@ -1096,7 +1062,7 @@ mod parse_tests {
         let run_test = |input: &str, expected: i64| {
             let mut result = KqlParser::parse(Rule::integer_literal, input).unwrap();
 
-            let i = parse_integer_literal(result.next().unwrap());
+            let i = parse_standard_integer_literal(result.next().unwrap());
 
             assert!(i.is_ok());
 
@@ -1118,7 +1084,7 @@ mod parse_tests {
         assert!(result.is_ok());
 
         let mut pairs = result.unwrap();
-        let i = parse_integer_literal(pairs.next().unwrap());
+        let i = parse_standard_integer_literal(pairs.next().unwrap());
 
         assert!(i.is_err());
 
@@ -1133,7 +1099,7 @@ mod parse_tests {
         let run_test = |input: &str, expected: &str| {
             let mut result = KqlParser::parse(Rule::string_literal, input).unwrap();
 
-            let actual = parse_string_literal(result.next().unwrap());
+            let actual = parse_kql_string_literal(result.next().unwrap());
 
             match actual {
                 StaticScalarExpression::String(v) => assert_eq!(expected, v.get_value()),
---FILE---
@@ -19,12 +19,12 @@ pub(crate) struct KqlParser;
 #[allow(dead_code)]
 pub(crate) fn parse_kql_string_literal(string_literal_rule: Pair<Rule>) -> StaticScalarExpression {
     let raw_string = string_literal_rule.as_str();
-    
+
     // If it's a double-quoted string, use the shared parser
     if raw_string.starts_with('"') {
         return parse_standard_string_literal(string_literal_rule);
     }
-    
+
     // Handle single-quoted strings with KQL-specific escape sequences
     let query_location = to_query_location(&string_literal_rule);
     let mut chars = raw_string.chars();
@@ -71,12 +71,6 @@ pub(crate) fn parse_kql_string_literal(string_literal_rule: Pair<Rule>) -> Stati
     StaticScalarExpression::String(StringScalarExpression::new(query_location, s.as_str()))
 }
 
-
-
-
-
-
-
 #[allow(dead_code)]
 pub(crate) fn parse_datetime_expression(
     datetime_expression_rule: Pair<Rule>,
@@ -223,11 +217,15 @@ pub(crate) fn parse_scalar_expression(
         Rule::true_literal | Rule::false_literal => Ok(ScalarExpression::Static(
             parse_standard_bool_literal(scalar_rule),
         )),
-        Rule::double_literal => Ok(ScalarExpression::Static(parse_standard_float_literal(scalar_rule)?)),
+        Rule::double_literal => Ok(ScalarExpression::Static(parse_standard_float_literal(
+            scalar_rule,
+        )?)),
         Rule::integer_literal => Ok(ScalarExpression::Static(parse_standard_integer_literal(
             scalar_rule,
         )?)),
-        Rule::string_literal => Ok(ScalarExpression::Static(parse_kql_string_literal(scalar_rule))),
+        Rule::string_literal => Ok(ScalarExpression::Static(parse_kql_string_literal(
+            scalar_rule,
+        ))),
         Rule::accessor_expression => parse_accessor_expression(scalar_rule, state),
         Rule::scalar_expression => parse_scalar_expression(scalar_rule, state),
         _ => panic!("Unexpected rule in scalar_expression: {}", scalar_rule),
---FILE---
@@ -1,7 +1,7 @@
+use crate::parser_error::ParserError;
 use data_engine_expressions::*;
 use pest::RuleType;
 use pest::iterators::Pair;
-use crate::parser_error::ParserError;
 
 /// Use a Pest rule to create a `QueryLocation`
 /// This function extracts the start and end positions, as well as line and column numbers, from a Pest rule pair.
@@ -38,7 +38,7 @@ pub fn parse_standard_integer_literal<R: RuleType>(
     integer_literal_rule: Pair<R>,
 ) -> Result<StaticScalarExpression, ParserError> {
     let query_location = to_query_location(&integer_literal_rule);
-    
+
     let raw_value = integer_literal_rule.as_str();
     let parsed_value = raw_value.parse::<i64>();
     if parsed_value.is_err() {
@@ -62,7 +62,7 @@ pub fn parse_standard_float_literal<R: RuleType>(
     float_literal_rule: Pair<R>,
 ) -> Result<StaticScalarExpression, ParserError> {
     let query_location = to_query_location(&float_literal_rule);
-    
+
     let raw_value = float_literal_rule.as_str();
     let parsed_value = raw_value.parse::<f64>();
     if parsed_value.is_err() {
@@ -87,7 +87,7 @@ pub fn parse_standard_string_literal<R: RuleType>(
     string_literal_rule: Pair<R>,
 ) -> StaticScalarExpression {
     let query_location = to_query_location(&string_literal_rule);
-    
+
     let raw_string = string_literal_rule.as_str();
     let mut chars = raw_string.chars();
     let mut s = String::with_capacity(raw_string.len());
---FILE---
@@ -99,10 +99,8 @@ pub mod parse_test_helpers {
         }
     }
 
-    pub fn test_parse_integer_literal<P, R>(
-        parser_rule: R,
-        inputs: &[(&str, i64)],
-    ) where
+    pub fn test_parse_integer_literal<P, R>(parser_rule: R, inputs: &[(&str, i64)])
+    where
         P: Parser<R>,
         R: RuleType + Copy,
     {
@@ -118,10 +116,8 @@ pub mod parse_test_helpers {
         }
     }
 
-    pub fn test_parse_float_literal<P, R>(
-        parser_rule: R,
-        inputs: &[(&str, f64)],
-    ) where
+    pub fn test_parse_float_literal<P, R>(parser_rule: R, inputs: &[(&str, f64)])
+    where
         P: Parser<R>,
         R: RuleType + Copy,
     {
@@ -137,10 +133,8 @@ pub mod parse_test_helpers {
         }
     }
 
-    pub fn test_parse_string_literal<P, R>(
-        parser_rule: R,
-        inputs: &[(&str, &str)],
-    ) where
+    pub fn test_parse_string_literal<P, R>(parser_rule: R, inputs: &[(&str, &str)])
+    where
         P: Parser<R>,
         R: RuleType + Copy,
     {

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Grammar, parser, and test updates all implement the new string, integer, and float literal support described in the PR.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Code changes consistently extend literals and shared parsing utilities exactly as summarized in the title and description.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both perspectives see a tight match between the literal-support description and the implemented grammar, parsing, and tests.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
