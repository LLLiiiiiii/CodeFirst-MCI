# PR Annotation: 3185504393

## 📊 PR Metadata

- **PR ID:** 3185504393
- **PR Number:** #7146
- **Agent:** GitHub Copilot
- **Task Type:** Feature
- **GitHub URL:** https://github.com/microsoft/vscode-pull-request-github/pull/7146

## 📈 Code Change Statistics

- **Files Changed:** 1
  - Source files: 1
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +128 / -42 (total churn: 170)
- **File types:** .ts:1

---

## 📝 PR Title

```
Implement seamless terminal commit flow for GPG signing and git hooks in Copilot Remote Agent
```

## 📄 PR Description (Body)

```
## Problem

When GitHub Copilot Remote Agent attempts to auto-commit changes but encounters GPG signing requirements or git hooks, the operation would fail abruptly with an error message:

```
Could not 'git commit' pending changes. If GPG signing or git hooks are enabled, please first commit or stash your changes and try again.
```

This forced users to:
1. Manually commit their changes
2. Restart the entire Copilot Remote Agent process
3. Deal with a broken workflow experience

## Solution

This PR implements a seamless terminal commit flow that automatically handles GPG signing and git hooks without interrupting the user's workflow.

### New Flow

When auto-commit fails, the system now:

1. **Shows friendly notification**: Explains the situation clearly
2. **Opens VS Code terminal**: Automatically creates terminal with correct working directory
3. **Pre-fills command**: Includes helpful comments and the git commit command
4. **Waits intelligently**: Monitors repository state to detect successful commits
5. **Continues seamlessly**: Automatically proceeds with push operation once commit succeeds
6. **Handles cancellation**: Gracefully aborts if user closes terminal

### Example Terminal Output
```bash
# GitHub Copilot Remote Agent - Interactive Commit
# Complete this commit to continue with your coding session
git commit -m "Checkpoint for Copilot Agent async session"
```

## Technical Implementation

### Core Method: `handleInteractiveCommit()`
- Opens VS Code terminal with `vscode.window.createTerminal()`
- Monitors git state changes via `repository.state.onDidChange()`
- Detects successful commits by checking HEAD changes and staged files
- Handles terminal closure via `vscode.window.onDidCloseTerminal()`
- Includes 5-minute timeout protection
- Proper resource cleanup and error handling

### Integration
Modified the commit error handling in `invokeRemoteAgent()`:

```typescript
try {
    await repository.commit(commitMessage);
} catch (e) {
    // NEW: Instead of failing immediately, open interactive terminal
    vscode.window.showInformationMessage(
        'Automatic commit failed due to GPG signing or git hooks. Please complete the commit in the terminal to continue.'
    );
    
    const commitSuccessful = await this.handleInteractiveCommit(repository, commitMessage);
    if (!commitSuccessful) {
        return { error: 'Commit was not completed. GitHub Copilot Remote Agent operation was cancelled.', state: 'error' };
    }
}
```

## Benefits

- ✅ **Zero workflow interruption**: Process continues exactly where it left off
- ✅ **Automatic setup**: Terminal opens in correct directory with pre-filled command
- ✅ **Smart detection**: System knows when to continue without user intervention
- ✅ **Graceful handling**: Supports cancellation, timeout, and error scenarios
- ✅ **User friendly**: Clear notifications and guidance throughout

## Testing

- Validated compilation without errors
- Verified VS Code API usage patterns
- Ready for manual testing with GPG setup and git hooks

This change transforms a frustrating error scenario into a smooth, guided experience that leverages VS Code's terminal capabilities to bridge automatic operations with interactive requirements.

Fixes microsoft/vscode#252263

<!-- START COPILOT CODING AGENT TIPS -->
---

💬 Share your feedback on Copilot coding agent for the chance to win a $200 gift card! Click [here](https://survey.alchemer.com/s3/8343779/Copilot-Coding-agent) to start the survey.
```

---

## 📁 Files Changed

src/github/copilotRemoteAgent.ts

---

## 🔧 Code Patches (Full Diffs)

@@ -290,6 +290,84 @@ export class CopilotRemoteAgentManager extends Disposable {
 		return vscode.l10n.t('🚀 Coding agent will continue work in [#{0}]({1}).  Track progress [here]({2}).', number, link, webviewUri.toString());
 	}
 
+	/**
+	 * Opens a terminal and waits for user to successfully commit
+	 * @param repository The git repository
+	 * @param commitMessage The commit message to suggest
+	 * @returns Promise<boolean> true if commit was successful, false if cancelled
+	 */
+	private async handleInteractiveCommit(repository: Repository, commitMessage: string): Promise<boolean> {
+		return new Promise<boolean>((resolve) => {
+			const startingCommit = repository.state.HEAD?.commit;
+			
+			// Create terminal with git commit command
+			const terminal = vscode.window.createTerminal({
+				name: 'GitHub Copilot Commit',
+				cwd: repository.rootUri.fsPath,
+				message: vscode.l10n.t('Complete the commit to continue with GitHub Copilot Remote Agent')
+			});
+			
+			// Show terminal and send commit command
+			terminal.show();
+			terminal.sendText(`git commit -m "${commitMessage}"`);
+			
+			let disposed = false;
+			let timeoutId: NodeJS.Timeout;
+			let stateListener: vscode.Disposable | undefined;
+			let disposalListener: vscode.Disposable | undefined;
+			
+			const cleanup = () => {
+				if (disposed) return;
+				disposed = true;
+				clearTimeout(timeoutId);
+				stateListener?.dispose();
+				disposalListener?.dispose();
+				terminal.dispose();
+			};
+			
+			// Listen for repository state changes
+			stateListener = repository.state.onDidChange(() => {
+				// Check if commit was successful (HEAD changed and no more staged changes)
+				if (repository.state.HEAD?.commit !== startingCommit && 
+					repository.state.indexChanges.length === 0) {
+					cleanup();
+					resolve(true);
+				}
+			});
+			
+			// Set a timeout to avoid waiting forever
+			timeoutId = setTimeout(() => {
+				cleanup();
+				vscode.window.showWarningMessage(
+					vscode.l10n.t('Commit timeout. Please try the operation again after committing your changes.')
+				);
+				resolve(false);
+			}, 5 * 60 * 1000); // 5 minutes timeout
+			
+			// Listen for terminal disposal (user closed it)
+			disposalListener = vscode.window.onDidCloseTerminal((closedTerminal) => {
+				if (closedTerminal === terminal) {
+					// Give a brief moment for potential state changes to propagate
+					setTimeout(() => {
+						if (!disposed) {
+							cleanup();
+							// Check one more time if commit happened just before terminal was closed
+							if (repository.state.HEAD?.commit !== startingCommit && 
+								repository.state.indexChanges.length === 0) {
+								resolve(true);
+							} else {
+								vscode.window.showInformationMessage(
+									vscode.l10n.t('Commit cancelled. GitHub Copilot Remote Agent operation was aborted.')
+								);
+								resolve(false);
+							}
+						}
+					}, 1000);
+				}
+			});
+		});
+	}
+
 	async invokeRemoteAgent(prompt: string, problemContext: string, autoPushAndCommit = true): Promise<RemoteAgentResult> {
 		const capiClient = await this.copilotApi;
 		if (!capiClient) {
@@ -317,11 +395,21 @@ export class CopilotRemoteAgentManager extends Disposable {
 				await repository.createBranch(asyncBranch, true);
 				await repository.add([]);
 				if (repository.state.indexChanges.length > 0) {
+					const commitMessage = 'Checkpoint for Copilot Agent async session';
 					try {
-						await repository.commit('Checkpoint for Copilot Agent async session');
+						await repository.commit(commitMessage);
 					} catch (e) {
+						// Instead of immediately failing, open terminal for interactive commit
 						// https://github.com/microsoft/vscode/pull/252263
-						return { error: vscode.l10n.t('Could not \'git commit\' pending changes. If GPG signing or git hooks are enabled, please first commit or stash your changes and try again. ({0})', e.message), state: 'error' };
+						vscode.window.showInformationMessage(
+							vscode.l10n.t('Automatic commit failed due to GPG signing or git hooks. Please complete the commit in the terminal to continue.'),
+							{ modal: false }
+						);
+						
+						const commitSuccessful = await this.handleInteractiveCommit(repository, commitMessage);
+						if (!commitSuccessful) {
+							return { error: vscode.l10n.t('Commit was not completed. GitHub Copilot Remote Agent operation was cancelled.'), state: 'error' };
+						}
 					}
 				}
 				await repository.push(remote.remoteName, asyncBranch, true);
---FILE---
@@ -309,6 +309,8 @@ export class CopilotRemoteAgentManager extends Disposable {
 			
 			// Show terminal and send commit command
 			terminal.show();
+			terminal.sendText(`# GitHub Copilot Remote Agent - Interactive Commit`);
+			terminal.sendText(`# Complete this commit to continue with your coding session`);
 			terminal.sendText(`git commit -m "${commitMessage}"`);
 			
 			let disposed = false;
---FILE---
@@ -292,32 +292,29 @@ export class CopilotRemoteAgentManager extends Disposable {
 
 	/**
 	 * Opens a terminal and waits for user to successfully commit
-	 * @param repository The git repository
-	 * @param commitMessage The commit message to suggest
-	 * @returns Promise<boolean> true if commit was successful, false if cancelled
+	 * This is a fallback for when the commit cannot be done automatically (eg: GPG signing password needed)
 	 */
 	private async handleInteractiveCommit(repository: Repository, commitMessage: string): Promise<boolean> {
 		return new Promise<boolean>((resolve) => {
 			const startingCommit = repository.state.HEAD?.commit;
-			
+
 			// Create terminal with git commit command
 			const terminal = vscode.window.createTerminal({
-				name: 'GitHub Copilot Commit',
+				name: 'GitHub Coding Agent',
 				cwd: repository.rootUri.fsPath,
-				message: vscode.l10n.t('Complete the commit to continue with GitHub Copilot Remote Agent')
+				message: vscode.l10n.t('Commit your changes to continue Coding Agent session')
 			});
-			
+
 			// Show terminal and send commit command
 			terminal.show();
-			terminal.sendText(`# GitHub Copilot Remote Agent - Interactive Commit`);
-			terminal.sendText(`# Complete this commit to continue with your coding session`);
+			terminal.sendText(`# Complete this commit to continue with your Coding Agent session. Ctrl+C to cancel.`);
 			terminal.sendText(`git commit -m "${commitMessage}"`);
-			
+
 			let disposed = false;
 			let timeoutId: NodeJS.Timeout;
 			let stateListener: vscode.Disposable | undefined;
 			let disposalListener: vscode.Disposable | undefined;
-			
+
 			const cleanup = () => {
 				if (disposed) return;
 				disposed = true;
@@ -326,17 +323,17 @@ export class CopilotRemoteAgentManager extends Disposable {
 				disposalListener?.dispose();
 				terminal.dispose();
 			};
-			
+
 			// Listen for repository state changes
 			stateListener = repository.state.onDidChange(() => {
 				// Check if commit was successful (HEAD changed and no more staged changes)
-				if (repository.state.HEAD?.commit !== startingCommit && 
+				if (repository.state.HEAD?.commit !== startingCommit &&
 					repository.state.indexChanges.length === 0) {
 					cleanup();
 					resolve(true);
 				}
 			});
-			
+
 			// Set a timeout to avoid waiting forever
 			timeoutId = setTimeout(() => {
 				cleanup();
@@ -345,7 +342,7 @@ export class CopilotRemoteAgentManager extends Disposable {
 				);
 				resolve(false);
 			}, 5 * 60 * 1000); // 5 minutes timeout
-			
+
 			// Listen for terminal disposal (user closed it)
 			disposalListener = vscode.window.onDidCloseTerminal((closedTerminal) => {
 				if (closedTerminal === terminal) {
@@ -354,15 +351,8 @@ export class CopilotRemoteAgentManager extends Disposable {
 						if (!disposed) {
 							cleanup();
 							// Check one more time if commit happened just before terminal was closed
-							if (repository.state.HEAD?.commit !== startingCommit && 
-								repository.state.indexChanges.length === 0) {
-								resolve(true);
-							} else {
-								vscode.window.showInformationMessage(
-									vscode.l10n.t('Commit cancelled. GitHub Copilot Remote Agent operation was aborted.')
-								);
-								resolve(false);
-							}
+							resolve(repository.state.HEAD?.commit !== startingCommit &&
+								repository.state.indexChanges.length === 0);
 						}
 					}, 1000);
 				}
@@ -395,23 +385,29 @@ export class CopilotRemoteAgentManager extends Disposable {
 			const asyncBranch = `copilot/vscode${Date.now()}`;
 			try {
 				await repository.createBranch(asyncBranch, true);
-				await repository.add([]);
-				if (repository.state.indexChanges.length > 0) {
-					const commitMessage = 'Checkpoint for Copilot Agent async session';
-					try {
-						await repository.commit(commitMessage);
-					} catch (e) {
-						// Instead of immediately failing, open terminal for interactive commit
-						// https://github.com/microsoft/vscode/pull/252263
-						vscode.window.showInformationMessage(
-							vscode.l10n.t('Automatic commit failed due to GPG signing or git hooks. Please complete the commit in the terminal to continue.'),
-							{ modal: false }
-						);
-						
-						const commitSuccessful = await this.handleInteractiveCommit(repository, commitMessage);
-						if (!commitSuccessful) {
-							return { error: vscode.l10n.t('Commit was not completed. GitHub Copilot Remote Agent operation was cancelled.'), state: 'error' };
+				const commitMessage = 'Checkpoint for VS Code Coding Agent Session';
+				try {
+					await repository.commit(commitMessage, { all: true });
+					if (repository.state.HEAD?.name !== asyncBranch || repository.state.workingTreeChanges.length > 0 || repository.state.indexChanges.length > 0) {
+						throw new Error(vscode.l10n.t('Uncommitted changes still detected.'));
+					}
+				} catch (e) {
+					// Instead of immediately failing, open terminal for interactive commit
+					const commitSuccessful = await vscode.window.withProgress({
+						title: vscode.l10n.t('Waiting for commit to complete in the integrated terminal...'),
+						cancellable: true,
+						location: vscode.ProgressLocation.Notification
+					}, async (progress, token) => {
+						const commitPromise = this.handleInteractiveCommit(repository, commitMessage);
+						if (token) {
+							token.onCancellationRequested(() => {
+								return false;
+							});
 						}
+						return await commitPromise;
+					});
+					if (!commitSuccessful) {
+						return { error: vscode.l10n.t('Commit was unsuccessful.  Manually commit or stash your changes and try again.'), state: 'error' };
 					}
 				}
 				await repository.push(remote.remoteName, asyncBranch, true);

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** New terminal-based commit flow, error handling, and progress UX in the code match the described goal of handling GPG signing and hooks seamlessly.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Diffs show the interactive commit helper and adjusted commit pipeline implementing exactly the behavior outlined in the PR body.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both views agree that the implementation fully realizes the promised seamless commit fallback for GPG and hooks with only minor naming tweaks.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
