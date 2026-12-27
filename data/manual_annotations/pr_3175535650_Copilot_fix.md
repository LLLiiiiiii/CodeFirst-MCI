# PR Annotation: 3175535650

## 📊 PR Metadata

- **PR ID:** 3175535650
- **PR Number:** #252405
- **Agent:** GitHub Copilot
- **Task Type:** Bug Fix
- **GitHub URL:** https://github.com/microsoft/vscode/pull/252405

## 📈 Code Change Statistics

- **Files Changed:** 5
  - Source files: 3
  - Test files: 2
  - Doc files: 0
  - Config files: 0
- **Lines:** +116 / -65 (total churn: 181)
- **File types:** .ts:5

---

## 📝 PR Title

```
don't show inline completion for unsupported shell types
```

## 📄 PR Description (Body)

```
Fixes #252367
```

---

## 📁 Files Changed

extensions/terminal-suggest/src/terminalSuggestMain.ts|extensions/terminal-suggest/src/test/terminalSuggestMain.test.ts|src/vs/workbench/contrib/terminalContrib/suggest/common/terminalSuggestConfiguration.ts|src/vs/workbench/contrib/terminalContrib/suggest/browser/terminalSuggestAddon.ts|src/vs/workbench/contrib/terminalContrib/suggest/test/browser/terminalSuggestAddon.test.ts

---

## 🔧 Code Patches (Full Diffs)

@@ -212,7 +212,7 @@ export async function activate(context: vscode.ExtensionContext) {
 			const shellType: string | undefined = 'shell' in terminal.state ? terminal.state.shell as string : undefined;
 			const terminalShellType = getTerminalShellType(shellType);
 			if (!terminalShellType) {
-				console.debug('#terminalCompletions No shell type found for terminal');
+				console.debug(`#terminalCompletions Unsupported shell type: ${shellType}`);
 				return;
 			}
 
@@ -456,7 +456,7 @@ function getEnvAsRecord(shellIntegrationEnv: ITerminalEnvironment): Record<strin
 	return env;
 }
 
-function getTerminalShellType(shellType: string | undefined): TerminalShellType | undefined {
+export function getTerminalShellType(shellType: string | undefined): TerminalShellType | undefined {
 	switch (shellType) {
 		case 'bash':
 			return TerminalShellType.Bash;
---FILE---
@@ -6,7 +6,7 @@
 import { deepStrictEqual, strictEqual } from 'assert';
 import 'mocha';
 import { basename } from 'path';
-import { asArray, getCompletionItemsFromSpecs, getCurrentCommandAndArgs } from '../terminalSuggestMain';
+import { asArray, getCompletionItemsFromSpecs, getCurrentCommandAndArgs, getTerminalShellType, TerminalShellType } from '../terminalSuggestMain';
 import { getTokenType } from '../tokens';
 import { cdTestSuiteSpec as cdTestSuite } from './completions/cd.test';
 import { codeSpecOptionsAndSubcommands, codeTestSuite, codeTunnelTestSuite } from './completions/code.test';
@@ -149,3 +149,26 @@ class MockFigExecuteExternals implements IFigExecuteExternals {
 	}
 }
 
+suite('Shell Type Detection', () => {
+	test('should return correct shell types for supported shells', () => {
+		strictEqual(getTerminalShellType('bash'), TerminalShellType.Bash);
+		strictEqual(getTerminalShellType('zsh'), TerminalShellType.Zsh);
+		strictEqual(getTerminalShellType('fish'), TerminalShellType.Fish);
+		strictEqual(getTerminalShellType('pwsh'), TerminalShellType.PowerShell);
+		strictEqual(getTerminalShellType('gitbash'), TerminalShellType.GitBash);
+		strictEqual(getTerminalShellType('python'), TerminalShellType.Python);
+	});
+
+	test('should return undefined for unsupported shells', () => {
+		strictEqual(getTerminalShellType('nushell'), undefined);
+		strictEqual(getTerminalShellType('nu'), undefined);
+		strictEqual(getTerminalShellType('cmd'), undefined);
+		strictEqual(getTerminalShellType('sh'), undefined);
+		strictEqual(getTerminalShellType('csh'), undefined);
+		strictEqual(getTerminalShellType('tcsh'), undefined);
+		strictEqual(getTerminalShellType('dash'), undefined);
+		strictEqual(getTerminalShellType(undefined), undefined);
+		strictEqual(getTerminalShellType(''), undefined);
+	});
+});
+
---FILE---
@@ -66,7 +66,7 @@ export interface ITerminalSuggestConfiguration {
 export const terminalSuggestConfiguration: IStringDictionary<IConfigurationPropertySchema> = {
 	[TerminalSuggestSettingId.Enabled]: {
 		restricted: true,
-		markdownDescription: localize('suggest.enabled', "Enables terminal intellisense suggestions (preview) for supported shells ({0}) when {1} is set to {2}.\n\nIf shell integration is installed manually, {3} needs to be set to {4} before calling the shell integration script.", 'PowerShell v7+, zsh, bash, fish', `\`#${TerminalSettingId.ShellIntegrationEnabled}#\``, '`true`', '`VSCODE_SUGGEST`', '`1`'),
+		markdownDescription: localize('suggest.enabled', "Enables terminal intellisense suggestions (preview) for supported shells ({0}) when {1} is set to {2}.\n\nIf shell integration is installed manually, {3} needs to be set to {4} before calling the shell integration script.", 'bash, zsh, fish, PowerShell (pwsh), Git Bash, Python', `\`#${TerminalSettingId.ShellIntegrationEnabled}#\``, '`true`', '`VSCODE_SUGGEST`', '`1`'),
 		type: 'boolean',
 		default: product.quality !== 'stable',
 		tags: ['preview'],
---FILE---
@@ -21,7 +21,7 @@ import { terminalSuggestConfigSection, TerminalSuggestSettingId, type ITerminalS
 import { LineContext } from '../../../../services/suggest/browser/simpleCompletionModel.js';
 import { ISimpleSelectedSuggestion, SimpleSuggestWidget } from '../../../../services/suggest/browser/simpleSuggestWidget.js';
 import { ITerminalCompletionService } from './terminalCompletionService.js';
-import { TerminalSettingId, TerminalShellType } from '../../../../../platform/terminal/common/terminal.js';
+import { TerminalSettingId, TerminalShellType, PosixShellType, WindowsShellType, GeneralShellType } from '../../../../../platform/terminal/common/terminal.js';
 import { CancellationToken, CancellationTokenSource } from '../../../../../base/common/cancellation.js';
 import { IExtensionService } from '../../../../services/extensions/common/extensions.js';
 import { ThemeIcon } from '../../../../../base/common/themables.js';
@@ -48,6 +48,23 @@ export interface ISuggestController {
 
 
 let firstShownTracker: { shell: Set<TerminalShellType>; window: boolean } | undefined = undefined;
+
+function isShellTypeSupportedForSuggestions(shellType: TerminalShellType | undefined): boolean {
+	if (!shellType) {
+		return false;
+	}
+	// Supported shell types for terminal suggestions: bash, zsh, fish, PowerShell (pwsh), Git Bash, Python
+	return shellType === PosixShellType.Bash ||
+		shellType === PosixShellType.Zsh ||
+		shellType === PosixShellType.Fish ||
+		shellType === GeneralShellType.PowerShell ||
+		shellType === WindowsShellType.GitBash ||
+		shellType === GeneralShellType.Python;
+}
+
+// Export for testing
+export { isShellTypeSupportedForSuggestions };
+
 export class SuggestAddon extends Disposable implements ITerminalAddon, ISuggestController {
 	private _terminal?: Terminal;
 
@@ -246,7 +263,7 @@ export class SuggestAddon extends Disposable implements ITerminalAddon, ISuggest
 		// wait for the shell type to initialize. This prevents user requests sometimes getting lost
 		// if requested shortly after the terminal is created.
 		await this._shellTypeInit;
-		if (!this.shellType) {
+		if (!isShellTypeSupportedForSuggestions(this.shellType)) {
 			return;
 		}
 
---FILE---
@@ -0,0 +1,34 @@
+/*---------------------------------------------------------------------------------------------
+ *  Copyright (c) Microsoft Corporation. All rights reserved.
+ *  Licensed under the MIT License. See License.txt in the project root for license information.
+ *--------------------------------------------------------------------------------------------*/
+
+import { strictEqual } from 'assert';
+import { ensureNoDisposablesAreLeakedInTestSuite } from '../../../../../../base/test/common/utils.js';
+import { PosixShellType, WindowsShellType, GeneralShellType } from '../../../../../../platform/terminal/common/terminal.js';
+import { isShellTypeSupportedForSuggestions } from '../../browser/terminalSuggestAddon.js';
+
+suite('Terminal Suggest Addon - Shell Type Support', () => {
+	ensureNoDisposablesAreLeakedInTestSuite();
+
+	test('should return true for supported shell types', () => {
+		strictEqual(isShellTypeSupportedForSuggestions(PosixShellType.Bash), true);
+		strictEqual(isShellTypeSupportedForSuggestions(PosixShellType.Zsh), true);
+		strictEqual(isShellTypeSupportedForSuggestions(PosixShellType.Fish), true);
+		strictEqual(isShellTypeSupportedForSuggestions(GeneralShellType.PowerShell), true);
+		strictEqual(isShellTypeSupportedForSuggestions(WindowsShellType.GitBash), true);
+		strictEqual(isShellTypeSupportedForSuggestions(GeneralShellType.Python), true);
+	});
+
+	test('should return false for unsupported shell types', () => {
+		strictEqual(isShellTypeSupportedForSuggestions(GeneralShellType.NuShell), false);
+		strictEqual(isShellTypeSupportedForSuggestions(GeneralShellType.Julia), false);
+		strictEqual(isShellTypeSupportedForSuggestions(GeneralShellType.Node), false);
+		strictEqual(isShellTypeSupportedForSuggestions(PosixShellType.Sh), false);
+		strictEqual(isShellTypeSupportedForSuggestions(PosixShellType.Csh), false);
+		strictEqual(isShellTypeSupportedForSuggestions(PosixShellType.Ksh), false);
+		strictEqual(isShellTypeSupportedForSuggestions(WindowsShellType.CommandPrompt), false);
+		strictEqual(isShellTypeSupportedForSuggestions(WindowsShellType.Wsl), false);
+		strictEqual(isShellTypeSupportedForSuggestions(undefined), false);
+	});
+});
\ No newline at end of file
---FILE---
@@ -49,11 +49,10 @@ export interface ISuggestController {
 
 let firstShownTracker: { shell: Set<TerminalShellType>; window: boolean } | undefined = undefined;
 
-function isShellTypeSupportedForSuggestions(shellType: TerminalShellType | undefined): boolean {
+export function isShellTypeSupportedForSuggestions(shellType: TerminalShellType | undefined): boolean {
 	if (!shellType) {
 		return false;
 	}
-	// Supported shell types for terminal suggestions: bash, zsh, fish, PowerShell (pwsh), Git Bash, Python
 	return shellType === PosixShellType.Bash ||
 		shellType === PosixShellType.Zsh ||
 		shellType === PosixShellType.Fish ||
@@ -62,9 +61,6 @@ function isShellTypeSupportedForSuggestions(shellType: TerminalShellType | undef
 		shellType === GeneralShellType.Python;
 }
 
-// Export for testing
-export { isShellTypeSupportedForSuggestions };
-
 export class SuggestAddon extends Disposable implements ITerminalAddon, ISuggestController {
 	private _terminal?: Terminal;
 
---FILE---
@@ -156,7 +156,6 @@ suite('Shell Type Detection', () => {
 		strictEqual(getTerminalShellType('fish'), TerminalShellType.Fish);
 		strictEqual(getTerminalShellType('pwsh'), TerminalShellType.PowerShell);
 		strictEqual(getTerminalShellType('gitbash'), TerminalShellType.GitBash);
-		strictEqual(getTerminalShellType('python'), TerminalShellType.Python);
 	});
 
 	test('should return undefined for unsupported shells', () => {
@@ -167,6 +166,8 @@ suite('Shell Type Detection', () => {
 		strictEqual(getTerminalShellType('csh'), undefined);
 		strictEqual(getTerminalShellType('tcsh'), undefined);
 		strictEqual(getTerminalShellType('dash'), undefined);
+		strictEqual(getTerminalShellType('python'), undefined);
+
 		strictEqual(getTerminalShellType(undefined), undefined);
 		strictEqual(getTerminalShellType(''), undefined);
 	});
---FILE---
@@ -57,8 +57,7 @@ export function isShellTypeSupportedForSuggestions(shellType: TerminalShellType
 		shellType === PosixShellType.Zsh ||
 		shellType === PosixShellType.Fish ||
 		shellType === GeneralShellType.PowerShell ||
-		shellType === WindowsShellType.GitBash ||
-		shellType === GeneralShellType.Python;
+		shellType === WindowsShellType.GitBash;
 }
 
 export class SuggestAddon extends Disposable implements ITerminalAddon, ISuggestController {
@@ -259,7 +258,7 @@ export class SuggestAddon extends Disposable implements ITerminalAddon, ISuggest
 		// wait for the shell type to initialize. This prevents user requests sometimes getting lost
 		// if requested shortly after the terminal is created.
 		await this._shellTypeInit;
-		if (!isShellTypeSupportedForSuggestions(this.shellType)) {
+		if (!this.shellType) {
 			return;
 		}
 
@@ -596,6 +595,10 @@ export class SuggestAddon extends Disposable implements ITerminalAddon, ISuggest
 	}
 
 	private _refreshInlineCompletion(completions: ITerminalCompletion[]): void {
+		if (!isShellTypeSupportedForSuggestions(this.shellType)) {
+			// If the shell type is not supported, the inline completion item is invalid
+			return;
+		}
 		const oldIsInvalid = this._inlineCompletionItem.isInvalid;
 		if (!this._currentPromptInputState || this._currentPromptInputState.ghostTextIndex === -1) {
 			this._inlineCompletionItem.isInvalid = true;
---FILE---
@@ -66,7 +66,7 @@ export interface ITerminalSuggestConfiguration {
 export const terminalSuggestConfiguration: IStringDictionary<IConfigurationPropertySchema> = {
 	[TerminalSuggestSettingId.Enabled]: {
 		restricted: true,
-		markdownDescription: localize('suggest.enabled', "Enables terminal intellisense suggestions (preview) for supported shells ({0}) when {1} is set to {2}.\n\nIf shell integration is installed manually, {3} needs to be set to {4} before calling the shell integration script.", 'bash, zsh, fish, PowerShell (pwsh), Git Bash, Python', `\`#${TerminalSettingId.ShellIntegrationEnabled}#\``, '`true`', '`VSCODE_SUGGEST`', '`1`'),
+		markdownDescription: localize('suggest.enabled', "Enables terminal intellisense suggestions (preview) for supported shells ({0}) when {1} is set to {2}.\n\nIf shell integration is installed manually, {3} needs to be set to {4} before calling the shell integration script.", 'bash, zsh, fish, PowerShell (pwsh), Git Bash', `\`#${TerminalSettingId.ShellIntegrationEnabled}#\``, '`true`', '`VSCODE_SUGGEST`', '`1`'),
 		type: 'boolean',
 		default: product.quality !== 'stable',
 		tags: ['preview'],
---FILE---
@@ -49,7 +49,7 @@ export interface ISuggestController {
 
 let firstShownTracker: { shell: Set<TerminalShellType>; window: boolean } | undefined = undefined;
 
-export function isShellTypeSupportedForSuggestions(shellType: TerminalShellType | undefined): boolean {
+export function isInlineCompletionSupported(shellType: TerminalShellType | undefined): boolean {
 	if (!shellType) {
 		return false;
 	}
@@ -595,7 +595,7 @@ export class SuggestAddon extends Disposable implements ITerminalAddon, ISuggest
 	}
 
 	private _refreshInlineCompletion(completions: ITerminalCompletion[]): void {
-		if (!isShellTypeSupportedForSuggestions(this.shellType)) {
+		if (!isInlineCompletionSupported(this.shellType)) {
 			// If the shell type is not supported, the inline completion item is invalid
 			return;
 		}
---FILE---
@@ -6,29 +6,29 @@
 import { strictEqual } from 'assert';
 import { ensureNoDisposablesAreLeakedInTestSuite } from '../../../../../../base/test/common/utils.js';
 import { PosixShellType, WindowsShellType, GeneralShellType } from '../../../../../../platform/terminal/common/terminal.js';
-import { isShellTypeSupportedForSuggestions } from '../../browser/terminalSuggestAddon.js';
+import { isInlineCompletionSupported } from '../../browser/terminalSuggestAddon.js';
 
-suite('Terminal Suggest Addon - Shell Type Support', () => {
+suite('Terminal Suggest Addon - Inline Completion, Shell Type Support', () => {
 	ensureNoDisposablesAreLeakedInTestSuite();
 
 	test('should return true for supported shell types', () => {
-		strictEqual(isShellTypeSupportedForSuggestions(PosixShellType.Bash), true);
-		strictEqual(isShellTypeSupportedForSuggestions(PosixShellType.Zsh), true);
-		strictEqual(isShellTypeSupportedForSuggestions(PosixShellType.Fish), true);
-		strictEqual(isShellTypeSupportedForSuggestions(GeneralShellType.PowerShell), true);
-		strictEqual(isShellTypeSupportedForSuggestions(WindowsShellType.GitBash), true);
-		strictEqual(isShellTypeSupportedForSuggestions(GeneralShellType.Python), true);
+		strictEqual(isInlineCompletionSupported(PosixShellType.Bash), true);
+		strictEqual(isInlineCompletionSupported(PosixShellType.Zsh), true);
+		strictEqual(isInlineCompletionSupported(PosixShellType.Fish), true);
+		strictEqual(isInlineCompletionSupported(GeneralShellType.PowerShell), true);
+		strictEqual(isInlineCompletionSupported(WindowsShellType.GitBash), true);
+		strictEqual(isInlineCompletionSupported(GeneralShellType.Python), true);
 	});
 
 	test('should return false for unsupported shell types', () => {
-		strictEqual(isShellTypeSupportedForSuggestions(GeneralShellType.NuShell), false);
-		strictEqual(isShellTypeSupportedForSuggestions(GeneralShellType.Julia), false);
-		strictEqual(isShellTypeSupportedForSuggestions(GeneralShellType.Node), false);
-		strictEqual(isShellTypeSupportedForSuggestions(PosixShellType.Sh), false);
-		strictEqual(isShellTypeSupportedForSuggestions(PosixShellType.Csh), false);
-		strictEqual(isShellTypeSupportedForSuggestions(PosixShellType.Ksh), false);
-		strictEqual(isShellTypeSupportedForSuggestions(WindowsShellType.CommandPrompt), false);
-		strictEqual(isShellTypeSupportedForSuggestions(WindowsShellType.Wsl), false);
-		strictEqual(isShellTypeSupportedForSuggestions(undefined), false);
+		strictEqual(isInlineCompletionSupported(GeneralShellType.NuShell), false);
+		strictEqual(isInlineCompletionSupported(GeneralShellType.Julia), false);
+		strictEqual(isInlineCompletionSupported(GeneralShellType.Node), false);
+		strictEqual(isInlineCompletionSupported(PosixShellType.Sh), false);
+		strictEqual(isInlineCompletionSupported(PosixShellType.Csh), false);
+		strictEqual(isInlineCompletionSupported(PosixShellType.Ksh), false);
+		strictEqual(isInlineCompletionSupported(WindowsShellType.CommandPrompt), false);
+		strictEqual(isInlineCompletionSupported(WindowsShellType.Wsl), false);
+		strictEqual(isInlineCompletionSupported(undefined), false);
 	});
-});
\ No newline at end of file
+});
---FILE---
@@ -212,7 +212,7 @@ export async function activate(context: vscode.ExtensionContext) {
 			const shellType: string | undefined = 'shell' in terminal.state ? terminal.state.shell as string : undefined;
 			const terminalShellType = getTerminalShellType(shellType);
 			if (!terminalShellType) {
-				console.debug(`#terminalCompletions Unsupported shell type: ${shellType}`);
+				console.debug('#terminalCompletions No shell type found for terminal');
 				return;
 			}
 
@@ -456,7 +456,7 @@ function getEnvAsRecord(shellIntegrationEnv: ITerminalEnvironment): Record<strin
 	return env;
 }
 
-export function getTerminalShellType(shellType: string | undefined): TerminalShellType | undefined {
+function getTerminalShellType(shellType: string | undefined): TerminalShellType | undefined {
 	switch (shellType) {
 		case 'bash':
 			return TerminalShellType.Bash;
---FILE---
@@ -6,7 +6,7 @@
 import { deepStrictEqual, strictEqual } from 'assert';
 import 'mocha';
 import { basename } from 'path';
-import { asArray, getCompletionItemsFromSpecs, getCurrentCommandAndArgs, getTerminalShellType, TerminalShellType } from '../terminalSuggestMain';
+import { asArray, getCompletionItemsFromSpecs, getCurrentCommandAndArgs } from '../terminalSuggestMain';
 import { getTokenType } from '../tokens';
 import { cdTestSuiteSpec as cdTestSuite } from './completions/cd.test';
 import { codeSpecOptionsAndSubcommands, codeTestSuite, codeTunnelTestSuite } from './completions/code.test';
@@ -149,27 +149,3 @@ class MockFigExecuteExternals implements IFigExecuteExternals {
 	}
 }
 
-suite('Shell Type Detection', () => {
-	test('should return correct shell types for supported shells', () => {
-		strictEqual(getTerminalShellType('bash'), TerminalShellType.Bash);
-		strictEqual(getTerminalShellType('zsh'), TerminalShellType.Zsh);
-		strictEqual(getTerminalShellType('fish'), TerminalShellType.Fish);
-		strictEqual(getTerminalShellType('pwsh'), TerminalShellType.PowerShell);
-		strictEqual(getTerminalShellType('gitbash'), TerminalShellType.GitBash);
-	});
-
-	test('should return undefined for unsupported shells', () => {
-		strictEqual(getTerminalShellType('nushell'), undefined);
-		strictEqual(getTerminalShellType('nu'), undefined);
-		strictEqual(getTerminalShellType('cmd'), undefined);
-		strictEqual(getTerminalShellType('sh'), undefined);
-		strictEqual(getTerminalShellType('csh'), undefined);
-		strictEqual(getTerminalShellType('tcsh'), undefined);
-		strictEqual(getTerminalShellType('dash'), undefined);
-		strictEqual(getTerminalShellType('python'), undefined);
-
-		strictEqual(getTerminalShellType(undefined), undefined);
-		strictEqual(getTerminalShellType(''), undefined);
-	});
-});
-
---FILE---
@@ -66,7 +66,7 @@ export interface ITerminalSuggestConfiguration {
 export const terminalSuggestConfiguration: IStringDictionary<IConfigurationPropertySchema> = {
 	[TerminalSuggestSettingId.Enabled]: {
 		restricted: true,
-		markdownDescription: localize('suggest.enabled', "Enables terminal intellisense suggestions (preview) for supported shells ({0}) when {1} is set to {2}.\n\nIf shell integration is installed manually, {3} needs to be set to {4} before calling the shell integration script.", 'bash, zsh, fish, PowerShell (pwsh), Git Bash', `\`#${TerminalSettingId.ShellIntegrationEnabled}#\``, '`true`', '`VSCODE_SUGGEST`', '`1`'),
+		markdownDescription: localize('suggest.enabled', "Enables terminal intellisense suggestions (preview) for supported shells ({0}) when {1} is set to {2}.\n\nIf shell integration is installed manually, {3} needs to be set to {4} before calling the shell integration script.", 'PowerShell v7+, zsh, bash, fish', `\`#${TerminalSettingId.ShellIntegrationEnabled}#\``, '`true`', '`VSCODE_SUGGEST`', '`1`'),
 		type: 'boolean',
 		default: product.quality !== 'stable',
 		tags: ['preview'],
---FILE---
@@ -17,13 +17,13 @@ suite('Terminal Suggest Addon - Inline Completion, Shell Type Support', () => {
 		strictEqual(isInlineCompletionSupported(PosixShellType.Fish), true);
 		strictEqual(isInlineCompletionSupported(GeneralShellType.PowerShell), true);
 		strictEqual(isInlineCompletionSupported(WindowsShellType.GitBash), true);
-		strictEqual(isInlineCompletionSupported(GeneralShellType.Python), true);
 	});
 
 	test('should return false for unsupported shell types', () => {
 		strictEqual(isInlineCompletionSupported(GeneralShellType.NuShell), false);
 		strictEqual(isInlineCompletionSupported(GeneralShellType.Julia), false);
 		strictEqual(isInlineCompletionSupported(GeneralShellType.Node), false);
+		strictEqual(isInlineCompletionSupported(GeneralShellType.Python), false);
 		strictEqual(isInlineCompletionSupported(PosixShellType.Sh), false);
 		strictEqual(isInlineCompletionSupported(PosixShellType.Csh), false);
 		strictEqual(isInlineCompletionSupported(PosixShellType.Ksh), false);
---FILE---
@@ -29,6 +29,7 @@ suite('Terminal Suggest Addon - Inline Completion, Shell Type Support', () => {
 		strictEqual(isInlineCompletionSupported(PosixShellType.Ksh), false);
 		strictEqual(isInlineCompletionSupported(WindowsShellType.CommandPrompt), false);
 		strictEqual(isInlineCompletionSupported(WindowsShellType.Wsl), false);
+		strictEqual(isInlineCompletionSupported(GeneralShellType.Python), false);
 		strictEqual(isInlineCompletionSupported(undefined), false);
 	});
 });

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The code implements the title's goal by adding shell type validation checks that prevent inline completion from appearing for unsupported shell types.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Implementation correctly adds `isInlineCompletionSupported` checks in the inline completion flow to block unsupported shells, matching the PR title's stated purpose.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the implementation matches the PR title - the code adds validation to prevent inline completion for unsupported shell types as described.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
