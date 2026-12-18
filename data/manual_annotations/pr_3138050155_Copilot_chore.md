# PR Annotation: 3138050155

## 📊 PR Metadata

- **PR ID:** 3138050155
- **PR Number:** #4980
- **Agent:** GitHub Copilot
- **Task Type:** Chore
- **GitHub URL:** https://github.com/celestiaorg/celestia-app/pull/4980

## 📈 Code Change Statistics

- **Files Changed:** 1
  - Source files: 0
  - Test files: 0
  - Doc files: 1
  - Config files: 0
- **Lines:** +29 / -7 (total churn: 36)
- **File types:** .md:1

---

## 📝 PR Title

```
chore: Modify copilot instructions to emphasize test-first development
```

## 📄 PR Description (Body)

```
This PR modifies the local GitHub Copilot instructions to tell it to write tests first, enabling better iteration on code through Test-Driven Development (TDD).

## Changes Made

### 1. Enhanced General Guidelines
- Added **"Write tests first"** as the primary guideline (#1)
- Emphasizes writing tests that define expected behavior before implementing functionality

### 2. New Test-First Development Section
Added a dedicated section with a 5-step TDD workflow:
1. **Write failing tests first** - Create tests that define expected behavior
2. **Run tests to confirm they fail** - Verify tests fail for the right reasons
3. **Write minimal code to make tests pass** - Implement only what's needed
4. **Refactor with confidence** - Improve code while keeping tests green
5. **Add edge case tests** - Expand test coverage for error conditions

### 3. Enhanced Testing Guidelines
- Added emphasis on writing tests before implementation
- Included guidance to run tests frequently during development for rapid feedback
- Maintained existing best practices for table-driven tests and testify usage

### 4. Formatting Improvements
- Fixed markdown formatting issues with proper spacing around headings and lists
- Ensured compliance with project's markdown linting rules

## Impact

These changes will guide Copilot to:
- Start with tests when implementing new features or fixing bugs
- Use tests to drive and validate implementation decisions
- Iterate more effectively through the red-green-refactor cycle
- Catch issues earlier in the development process

The modifications are minimal and focused, preserving all existing good practices while emphasizing the test-first approach.

Fixes #4979.

<!-- START COPILOT CODING AGENT TIPS -->
---

💡 You can make Copilot smarter by setting up custom instructions, customizing its development environment and configuring Model Context Protocol (MCP) servers. Learn more [Copilot coding agent tips](https://gh.io/copilot-coding-agent-tips) in the docs.
```

---

## 📁 Files Changed

.github/copilot-instructions.md

---

## 🔧 Code Patches (Full Diffs)

@@ -6,49 +6,71 @@ These instructions guide GitHub Copilot to generate code that follows the coding
 
 Whenever you generate code or documentation:
 
-1. Use extremely simple, direct language—no unnecessary adverbs.
-2. Make the code self-explanatory. Only add comments when an implicit operation must be called out.
-3. Follow instructions exactly. Think critically about security: always double-check for hidden bugs or vulnerabilities.
-4. Produce readable yet concise code without premature abstraction.
-5. When writing Go, adhere to the latest official Go best practices (idiomatic naming, error handling, package layout, etc.).
-6. Keep suggestions minimal and focused. Avoid excessive detail or overly prescriptive guidance.
+1. **Write tests first** - Always start by writing tests that define the expected behavior before implementing functionality. This enables better iteration on code.
+2. Use extremely simple, direct language—no unnecessary adverbs.
+3. Make the code self-explanatory. Only add comments when an implicit operation must be called out.
+4. Follow instructions exactly. Think critically about security: always double-check for hidden bugs or vulnerabilities.
+5. Produce readable yet concise code without premature abstraction.
+6. When writing Go, adhere to the latest official Go best practices (idiomatic naming, error handling, package layout, etc.).
+7. Keep suggestions minimal and focused. Avoid excessive detail or overly prescriptive guidance.
+
+## Test-First Development
+
+Follow this workflow when implementing new features or fixing bugs:
+
+1. **Write failing tests first** - Create tests that define the expected behavior before writing implementation code
+2. **Run tests to confirm they fail** - Verify the tests fail for the right reasons  
+3. **Write minimal code to make tests pass** - Implement only what's needed to satisfy the tests
+4. **Refactor with confidence** - Improve the code while keeping tests green
+5. **Add edge case tests** - Expand test coverage for error conditions and boundary cases
+
+This approach enables better iteration on code and helps catch issues early.
 
 ## Go-Specific Guidelines
 
 ### Function Structure
+
 - Keep functions focused and single-purpose
 - Prefer early returns to reduce nesting
 - Validate inputs at the beginning of functions
 - Use guard clauses to handle edge cases early
 
 ### Testing
+
+- **Always write tests before implementation** - Tests should define behavior and guide development
 - Follow table-driven test patterns established in the codebase
 - Use `testify/assert` and `testify/require` for assertions
 - Name test cases descriptively to explain what is being tested
 - Include both positive and negative test cases
 - Test edge cases and error conditions
+- Run tests frequently during development to get rapid feedback
 
 ## Blockchain-Specific Guidelines
 
 ### Security Considerations
+
 - Always validate user inputs, especially in message handlers
 - Be cautious with arithmetic operations that could overflow
 - Verify permissions and authority before state modifications
 - Consider replay attacks and ensure proper nonce/sequence handling
 - Be mindful of gas consumption and potential DoS vectors
 
 ## Code Organization
+
 - Analyze the project structure entirely before deciding where something should go.
 - Prefer standard library solutions when possible
 
 ### Linting
+
 - Use golangci-lint before submitting
 
 ### Documentation
+
 - Document all exported functions, types, and constants
 - Use godoc-style comments that start with the item name
 - Keep documentation concise
 - Only document mid code for non-obvious behavior or side effects
 
 ## Pull Request Rules
-- When naming a PR or commits, always follow conventional commits https://www.conventionalcommits.org/en/v1.0.0/#summary
+
+- When naming a PR or commits, always follow conventional commits <https://www.conventionalcommits.org/en/v1.0.0/#summary>

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR description accurately describes the addition of test-first development guidelines, new TDD workflow section, and enhanced testing guidelines, all of which are present in the code changes with matching content.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Code changes match the description exactly: "Write tests first" added as guideline #1, new Test-First Development section with 5-step workflow, enhanced testing guidelines, and formatting improvements are all implemented as described.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the code changes match the description exactly. The test-first development guidelines, new TDD workflow section, enhanced testing guidelines, and formatting improvements are all implemented as described.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
