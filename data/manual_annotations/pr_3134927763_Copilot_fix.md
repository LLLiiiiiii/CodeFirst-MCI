# PR Annotation: 3134927763

## 📊 PR Metadata

- **PR ID:** 3134927763
- **PR Number:** #251157
- **Agent:** GitHub Copilot
- **Task Type:** Bug Fix
- **GitHub URL:** https://github.com/microsoft/vscode/pull/251157

## 📈 Code Change Statistics

- **Files Changed:** 1
  - Source files: 1
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +23 / -5 (total churn: 28)
- **File types:** .ts:1

---

## 📝 PR Title

```
Fix infinite looping in notebook addFindMatchToSelection (Cmd+D)
```

## 📄 PR Description (Body)

```
## Problem

When using `Cmd+D` (Add Selection to Next Find Match) in notebooks, the operation keeps looping indefinitely instead of becoming a no-op once all find results are covered by selections. This differs from regular editors where pressing `Cmd+D` stops being effective when all matches are already selected.

## Root Cause

The issue was in the `findAndTrackNextSelection` method in `notebookMulticursor.ts`. When in the `Selecting` state, the method calls `notebookTextModel.findNextMatch()` which cycles through matches infinitely, unlike regular editors where `findNextMatch` returns `null` when no more unique matches are available.

## Solution

Added a check before calling `findNextMatch` that compares:
- `totalMatches`: Count of all available matches in the notebook  
- `totalSelections`: Count of all current selections across tracked cells

When `totalSelections >= totalMatches`, the method returns early (no-op), preventing the infinite loop and matching the behavior of regular editors.

```typescript
// Check if all matches are already covered by selections to avoid infinite looping
const allMatches = notebookTextModel.findMatches(this.word, false, true, USUAL_WORD_SEPARATORS);
const totalMatches = allMatches.reduce((sum, cellMatch) => sum + cellMatch.matches.length, 0);
const totalSelections = this.trackedCells.reduce((sum, trackedCell) => sum + trackedCell.matchSelections.length, 0);

if (totalSelections >= totalMatches) {
    // All matches are already selected, make this a no-op like in regular editors
    return;
}
```

## Testing

The fix ensures that pressing `Cmd+D` in notebooks will stop being effective once all find results are covered by selections, exactly like in regular text editors. The operation becomes a no-op when all matches are already selected, preventing the infinite cycling behavior.

Fixes #235117.
```

---

## 📁 Files Changed

src/vs/workbench/contrib/notebook/browser/contrib/multicursor/notebookMulticursor.ts

---

## 🔧 Code Patches (Full Diffs)

@@ -545,6 +545,16 @@ export class NotebookMultiCursorController extends Disposable implements INotebo
 				return; // should not happen
 			}
 
+			// Check if all matches are already covered by selections to avoid infinite looping
+			const allMatches = notebookTextModel.findMatches(this.word, false, true, USUAL_WORD_SEPARATORS);
+			const totalMatches = allMatches.reduce((sum, cellMatch) => sum + cellMatch.matches.length, 0);
+			const totalSelections = this.trackedCells.reduce((sum, trackedCell) => sum + trackedCell.matchSelections.length, 0);
+			
+			if (totalSelections >= totalMatches) {
+				// All matches are already selected, make this a no-op like in regular editors
+				return;
+			}
+
 			const findResult = notebookTextModel.findNextMatch(
 				this.word,
 				{ cellIndex: index, position: focusedCell.getSelections()[focusedCell.getSelections().length - 1].getEndPosition() },
---FILE---
@@ -96,6 +96,7 @@ export class NotebookMultiCursorController extends Disposable implements INotebo
 		position: Position;
 	} | undefined;
 	private trackedCells: TrackedCell[];
+	private totalMatchesCount: number;
 
 	private readonly _onDidChangeAnchorCell;
 	readonly onDidChangeAnchorCell: Event<void>;
@@ -125,6 +126,7 @@ export class NotebookMultiCursorController extends Disposable implements INotebo
 		super();
 		this.word = '';
 		this.trackedCells = [];
+		this.totalMatchesCount = 0;
 		this._onDidChangeAnchorCell = this._register(new Emitter<void>());
 		this.onDidChangeAnchorCell = this._onDidChangeAnchorCell.event;
 		this.anchorDisposables = this._register(new DisposableStore());
@@ -480,6 +482,7 @@ export class NotebookMultiCursorController extends Disposable implements INotebo
 		this.trackedCells = [];
 		this.startPosition = undefined;
 		this.word = '';
+		this.totalMatchesCount = 0;
 	}
 
 	public async findAndTrackNextSelection(focusedCell: ICellViewModel): Promise<void> {
@@ -496,6 +499,13 @@ export class NotebookMultiCursorController extends Disposable implements INotebo
 			}
 			this.word = word.word;
 
+			// Record the total number of matches at the beginning of the selection process for performance
+			const notebookTextModel = this.notebookEditor.textModel;
+			if (notebookTextModel) {
+				const allMatches = notebookTextModel.findMatches(this.word, false, true, USUAL_WORD_SEPARATORS);
+				this.totalMatchesCount = allMatches.reduce((sum, cellMatch) => sum + cellMatch.matches.length, 0);
+			}
+
 			const index = this.notebookEditor.getCellIndex(focusedCell);
 			if (index === undefined) {
 				return;
@@ -546,11 +556,9 @@ export class NotebookMultiCursorController extends Disposable implements INotebo
 			}
 
 			// Check if all matches are already covered by selections to avoid infinite looping
-			const allMatches = notebookTextModel.findMatches(this.word, false, true, USUAL_WORD_SEPARATORS);
-			const totalMatches = allMatches.reduce((sum, cellMatch) => sum + cellMatch.matches.length, 0);
 			const totalSelections = this.trackedCells.reduce((sum, trackedCell) => sum + trackedCell.matchSelections.length, 0);
 			
-			if (totalSelections >= totalMatches) {
+			if (totalSelections >= this.totalMatchesCount) {
 				// All matches are already selected, make this a no-op like in regular editors
 				return;
 			}
---FILE---
@@ -480,6 +480,7 @@ export class NotebookMultiCursorController extends Disposable implements INotebo
 		this.cursorsDisposables.clear();
 		this.cursorsControllers.clear();
 		this.trackedCells = [];
+		this.totalMatchesCount = 0;
 		this.startPosition = undefined;
 		this.word = '';
 		this.totalMatchesCount = 0;
@@ -557,7 +558,7 @@ export class NotebookMultiCursorController extends Disposable implements INotebo
 
 			// Check if all matches are already covered by selections to avoid infinite looping
 			const totalSelections = this.trackedCells.reduce((sum, trackedCell) => sum + trackedCell.matchSelections.length, 0);
-			
+
 			if (totalSelections >= this.totalMatchesCount) {
 				// All matches are already selected, make this a no-op like in regular editors
 				return;
---FILE---
@@ -483,7 +483,6 @@ export class NotebookMultiCursorController extends Disposable implements INotebo
 		this.totalMatchesCount = 0;
 		this.startPosition = undefined;
 		this.word = '';
-		this.totalMatchesCount = 0;
 	}
 
 	public async findAndTrackNextSelection(focusedCell: ICellViewModel): Promise<void> {

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The description accurately explains the infinite loop problem, root cause, and solution by comparing totalMatches with totalSelections to prevent looping, which matches the code implementation.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR description correctly identifies the bug, explains why it occurs in notebooks but not regular editors, and documents the fix of checking if all matches are already selected before calling findNextMatch, matching the implementation.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR description accurately reflects the bug fix: identifying the infinite looping issue in notebook Cmd+D, explaining the root cause (findNextMatch cycles infinitely), and documenting the solution of comparing totalMatches with totalSelections to return early when all matches are covered.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
