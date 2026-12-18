# PR Annotation: 3241527624

## 📊 PR Metadata

- **PR ID:** 3241527624
- **PR Number:** #11601
- **Agent:** GitHub Copilot
- **Task Type:** Bug Fix
- **GitHub URL:** https://github.com/gradio-app/gradio/pull/11601

## 📈 Code Change Statistics

- **Files Changed:** 4
  - Source files: 2
  - Test files: 1
  - Doc files: 1
  - Config files: 0
- **Lines:** +90 / -10 (total churn: 100)
- **File types:** .ts:2|.svelte:1|.md:1

---

## 📝 PR Title

```
Fix like/dislike buttons to appear on every message when group_consecutive_messages=False
```

## 📄 PR Description (Body)

```
When `group_consecutive_messages=False` was set on a Gradio Chatbot component, like/dislike buttons only appeared on the last message in a group of consecutive messages from the same role, instead of appearing on every message individually.

## Problem

Consider this scenario with multiple consecutive assistant messages:

```python
import gradio as gr
from gradio import ChatMessage

with gr.Blocks() as demo:
    chatbot = gr.Chatbot(
        type="messages", 
        group_consecutive_messages=False,  # Should show buttons on each message
        feedback_options=["Like", "Dislike"]
    )
    
    # Multiple consecutive assistant messages
    messages = [
        ChatMessage(role="user", content="What is the weather?"),
        ChatMessage(role="assistant", content="I'll check the weather for you."),
        ChatMessage(role="assistant", content="Connecting to weather API..."),
        ChatMessage(role="assistant", content="API Error occurred."),
        ChatMessage(role="assistant", content="Trying again..."),
        ChatMessage(role="assistant", content="Weather is 72°F and sunny."),
    ]
```

**Before this fix**: Only the last assistant message would show like/dislike buttons, even though `group_consecutive_messages=False` was set.

**After this fix**: Each assistant message gets its own like/dislike buttons, allowing users to provide feedback on individual messages.

## Root Cause

The `group_messages` function in `js/chatbot/shared/utils.ts` always grouped consecutive messages by role, regardless of the `group_consecutive_messages` setting. This meant that multiple consecutive assistant messages were treated as a single group for the purpose of displaying like/dislike buttons.

## Solution

1. **Modified `group_messages` function** to accept a third parameter `display_consecutive_in_same_bubble` with a default value of `true` (maintaining backward compatibility)
2. **Added logic** to treat each message as its own group when `display_consecutive_in_same_bubble=false`
3. **Updated the call** in `ChatBot.svelte` to pass the `display_consecutive_in_same_bubble` parameter

## Testing

- ✅ Verified that the exact scenario from the issue now works correctly
- ✅ Confirmed backward compatibility is maintained when `group_consecutive_messages=True`
- ✅ Added comprehensive test cases to verify both old and new behavior
- ✅ Tested with various message combinations to ensure robustness

This fix is especially important for tool usage scenarios where users want to rate the performance of individual tool calls and assistant responses.

Fixes #11597.

> [!WARNING]
>
> <details>
> <summary>Firewall rules blocked me from connecting to one or more addresses</summary>
>
> #### I tried to connect to the following addresses, but was blocked by firewall rules:
>
> - `api.gradio.app`
>   - Triggering command: `python /tmp/test_app.py` (dns block)
> - `huggingface.co`
>   - Triggering command: `python /tmp/test_app.py` (dns block)
>
> If you need me to access, download, or install something from one of these locations, you can either:
>
> - Configure [Actions setup steps](https://gh.io/copilot/actions-setup-steps) to set up my environment, which run before the firewall is enabled
> - Add the appropriate URLs or hosts to my [firewall allow list](https://gh.io/copilot/firewall-config)
>
> </details>



<!-- START COPILOT CODING AGENT TIPS -->
---

💬 Share your feedback on Copilot coding agent for the chance to win a $200 gift card! Click [here](https://survey.alchemer.com/s3/8343779/Copilot-Coding-agent) to start the survey.
```

---

## 📁 Files Changed

js/chatbot/Chatbot.test.ts|js/chatbot/shared/ChatBot.svelte|js/chatbot/shared/utils.ts|.changeset/cuddly-pianos-sit.md

---

## 🔧 Code Patches (Full Diffs)

@@ -3,6 +3,7 @@ import { cleanup, render, fireEvent } from "@self/tootils";
 import Chatbot from "./Index.svelte";
 import type { LoadingStatus } from "@gradio/statustracker";
 import type { FileData } from "@gradio/client";
+import { group_messages } from "./shared/utils";
 
 const loading_status: LoadingStatus = {
 	eta: 0,
@@ -248,4 +249,65 @@ describe("Chatbot", () => {
 			botMessage?.innerHTML.includes("<thinking>processing query...</thinking>")
 		);
 	});
+
+	test("groups messages correctly when display_consecutive_in_same_bubble is true", () => {
+		const messages = [
+			{ role: "user", content: "Hello", type: "text", index: 0 },
+			{ role: "assistant", content: "Hi there", type: "text", index: 1 },
+			{ role: "assistant", content: "How can I help?", type: "text", index: 2 },
+			{ role: "user", content: "Thanks", type: "text", index: 3 }
+		];
+
+		const grouped = group_messages(messages, "messages", true);
+		
+		// Should have 3 groups: user, assistant (2 messages), user
+		assert.equal(grouped.length, 3);
+		assert.equal(grouped[0].length, 1); // First user message
+		assert.equal(grouped[1].length, 2); // Two consecutive assistant messages
+		assert.equal(grouped[2].length, 1); // Second user message
+	});
+
+	test("groups messages correctly when display_consecutive_in_same_bubble is false", () => {
+		const messages = [
+			{ role: "user", content: "Hello", type: "text", index: 0 },
+			{ role: "assistant", content: "Hi there", type: "text", index: 1 },
+			{ role: "assistant", content: "How can I help?", type: "text", index: 2 },
+			{ role: "user", content: "Thanks", type: "text", index: 3 }
+		];
+
+		const grouped = group_messages(messages, "messages", false);
+		
+		// Should have 4 groups: each message should be its own group
+		assert.equal(grouped.length, 4);
+		assert.equal(grouped[0].length, 1); // First user message
+		assert.equal(grouped[1].length, 1); // First assistant message
+		assert.equal(grouped[2].length, 1); // Second assistant message
+		assert.equal(grouped[3].length, 1); // Second user message
+	});
+
+	test("displays like/dislike buttons on every message when group_consecutive_messages is false", async () => {
+		const messages = [
+			{ role: "user", content: "Hello" },
+			{ role: "assistant", content: "Hi there" },
+			{ role: "assistant", content: "How can I help?" },
+			{ role: "user", content: "Thanks" },
+			{ role: "assistant", content: "You're welcome!" }
+		];
+
+		const { container } = await render(Chatbot, {
+			loading_status,
+			label: "chatbot",
+			value: messages,
+			type: "messages",
+			group_consecutive_messages: false,
+			feedback_options: ["Like", "Dislike"]
+		});
+
+		// Count the number of like/dislike button panels
+		const buttonPanels = container.querySelectorAll(".message-buttons");
+		
+		// Should have like/dislike buttons for each assistant message
+		// (3 assistant messages total)
+		assert.equal(buttonPanels.length, 3);
+	});
 });
---FILE---
@@ -175,7 +175,7 @@
 			dispatch("change");
 		}
 	}
-	$: groupedMessages = value && group_messages(value, msg_format);
+	$: groupedMessages = value && group_messages(value, msg_format, display_consecutive_in_same_bubble);
 	$: options = value && get_last_bot_options();
 
 	function handle_action(
---FILE---
@@ -271,7 +271,8 @@ export function is_last_bot_message(
 
 export function group_messages(
 	messages: NormalisedMessage[],
-	msg_format: "messages" | "tuples"
+	msg_format: "messages" | "tuples",
+	display_consecutive_in_same_bubble: boolean = true
 ): NormalisedMessage[][] {
 	const groupedMessages: NormalisedMessage[][] = [];
 	let currentGroup: NormalisedMessage[] = [];
@@ -281,6 +282,13 @@ export function group_messages(
 		if (!(message.role === "assistant" || message.role === "user")) {
 			continue;
 		}
+		
+		// If display_consecutive_in_same_bubble is false, each message should be its own group
+		if (!display_consecutive_in_same_bubble) {
+			groupedMessages.push([message]);
+			continue;
+		}
+		
 		if (message.role === currentRole) {
 			currentGroup.push(message);
 		} else {
---FILE---
@@ -259,7 +259,7 @@ describe("Chatbot", () => {
 		];
 
 		const grouped = group_messages(messages, "messages", true);
-		
+
 		// Should have 3 groups: user, assistant (2 messages), user
 		assert.equal(grouped.length, 3);
 		assert.equal(grouped[0].length, 1); // First user message
@@ -276,7 +276,7 @@ describe("Chatbot", () => {
 		];
 
 		const grouped = group_messages(messages, "messages", false);
-		
+
 		// Should have 4 groups: each message should be its own group
 		assert.equal(grouped.length, 4);
 		assert.equal(grouped[0].length, 1); // First user message
@@ -305,7 +305,7 @@ describe("Chatbot", () => {
 
 		// Count the number of like/dislike button panels
 		const buttonPanels = container.querySelectorAll(".message-buttons");
-		
+
 		// Should have like/dislike buttons for each assistant message
 		// (3 assistant messages total)
 		assert.equal(buttonPanels.length, 3);
---FILE---
@@ -175,7 +175,9 @@
 			dispatch("change");
 		}
 	}
-	$: groupedMessages = value && group_messages(value, msg_format, display_consecutive_in_same_bubble);
+	$: groupedMessages =
+		value &&
+		group_messages(value, msg_format, display_consecutive_in_same_bubble);
 	$: options = value && get_last_bot_options();
 
 	function handle_action(
---FILE---
@@ -282,13 +282,13 @@ export function group_messages(
 		if (!(message.role === "assistant" || message.role === "user")) {
 			continue;
 		}
-		
+
 		// If display_consecutive_in_same_bubble is false, each message should be its own group
 		if (!display_consecutive_in_same_bubble) {
 			groupedMessages.push([message]);
 			continue;
 		}
-		
+
 		if (message.role === currentRole) {
 			currentGroup.push(message);
 		} else {
---FILE---
@@ -300,7 +300,9 @@ describe("Chatbot", () => {
 			value: messages,
 			type: "messages",
 			group_consecutive_messages: false,
-			feedback_options: ["Like", "Dislike"]
+			show_copy_button: false,
+			feedback_options: ["Like", "Dislike"],
+			likeable: true
 		});
 
 		// Count the number of like/dislike button panels
---FILE---
@@ -272,7 +272,7 @@ export function is_last_bot_message(
 export function group_messages(
 	messages: NormalisedMessage[],
 	msg_format: "messages" | "tuples",
-	display_consecutive_in_same_bubble: boolean = true
+	display_consecutive_in_same_bubble = true
 ): NormalisedMessage[][] {
 	const groupedMessages: NormalisedMessage[][] = [];
 	let currentGroup: NormalisedMessage[] = [];
---FILE---
@@ -0,0 +1,6 @@
+---
+"@gradio/chatbot": patch
+"gradio": patch
+---
+
+fix:Fix like/dislike buttons to appear on every message when group_consecutive_messages=False

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR description comprehensively explains the problem, root cause, and solution, which perfectly matches the code changes: modifying group_messages function to accept display_consecutive_in_same_bubble parameter, updating ChatBot.svelte, and adding comprehensive tests.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The code implementation exactly matches the described solution: the group_messages function now respects the display_consecutive_in_same_bubble parameter, the component passes it correctly, and the tests verify both behaviors as described.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR description and code changes are fully aligned, with the implementation precisely matching the described problem, solution, and testing approach.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
