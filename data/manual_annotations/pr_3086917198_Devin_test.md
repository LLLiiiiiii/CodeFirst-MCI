# PR Annotation: 3086917198

## 📊 PR Metadata

- **PR ID:** 3086917198
- **PR Number:** #66
- **Agent:** Devin
- **Task Type:** Test
- **GitHub URL:** https://github.com/OpenRouterTeam/ai-sdk-provider/pull/66

## 📈 Code Change Statistics

- **Files Changed:** 1
  - Source files: 0
  - Test files: 1
  - Doc files: 0
  - Config files: 0
- **Lines:** +84 / -0 (total churn: 84)
- **File types:** .ts:1

---

## 📝 PR Title

```
test: add e2e test for Qwen3 tool call streaming truncation issue
```

## 📄 PR Description (Body)

```
# Test for Qwen3 Tool Call Streaming Truncation Issue

This PR adds an end-to-end test that reproduces a streaming truncation issue specifically occurring with Qwen3-235B's tool call responses in OpenRouter.

## Issue Details
- When using Qwen3-235B through OpenRouter, tool call arguments get truncated mid-JSON (e.g., `{"query": "latest news", "c` instead of the complete `{"query": "latest news", "count": 5}`)
- The sequence ends prematurely with a reasoning field containing `/tool_call>`
- The test verifies that the SDK correctly handles this edge case by coercing invalid JSON to an empty object

## Test Implementation
- Creates mock response chunks that simulate the truncation issue
- Verifies the streaming output contains the expected tool call delta with truncated arguments
- Checks that a reasoning part with `/tool_call>` content is present
- Confirms that the SDK coerces invalid JSON arguments to an empty object `{}`

## Link to Devin run
https://app.devin.ai/sessions/1289ebbccea141e787ae452cc850ad00

Requested by: Louis (louis@openrouter.ai)

```

---

## 📁 Files Changed

src/openrouter-chat-language-model.test.ts

---

## 🔧 Code Patches (Full Diffs)

@@ -995,4 +995,88 @@ describe('doStream', () => {
       'custom_value',
     );
   });
+
+  it('should handle truncated Qwen3 tool call arguments with reasoning field', async () => {
+    server.responseChunks = [
+      `data: {"id":"chatcmpl-qwen3-truncation-test","object":"chat.completion.chunk","created":1711357598,"model":"qwen/qwen3-235b",` +
+        `"system_fingerprint":"fp_qwen3_test","choices":[{"index":0,"delta":{"role":"assistant"},"logprobs":null,"finish_reason":null}]}\n\n`,
+      
+      `data: {"id":"chatcmpl-qwen3-truncation-test","object":"chat.completion.chunk","created":1711357598,"model":"qwen/qwen3-235b",` +
+        `"system_fingerprint":"fp_qwen3_test","choices":[{"index":0,"delta":{"tool_calls":[{"index":0,"id":"call_qwen3_search_tool","type":"function","function":{"name":"search"}}]},"logprobs":null,"finish_reason":null}]}\n\n`,
+      
+      `data: {"id":"chatcmpl-qwen3-truncation-test","object":"chat.completion.chunk","created":1711357598,"model":"qwen/qwen3-235b",` +
+        `"system_fingerprint":"fp_qwen3_test","choices":[{"index":0,"delta":{"tool_calls":[{"index":0,"function":{"arguments":"{\\"query\\": \\"latest news\\", \\"c"}}]},"logprobs":null,"finish_reason":null}]}\n\n`,
+      
+      `data: {"id":"chatcmpl-qwen3-truncation-test","object":"chat.completion.chunk","created":1711357598,"model":"qwen/qwen3-235b",` +
+        `"system_fingerprint":"fp_qwen3_test","choices":[{"index":0,"delta":{"reasoning":"/tool_call>"},"logprobs":null,"finish_reason":"tool_calls"}]}\n\n`,
+      
+      `data: {"id":"chatcmpl-qwen3-truncation-test","object":"chat.completion.chunk","created":1711357598,"model":"qwen/qwen3-235b",` +
+        `"system_fingerprint":"fp_qwen3_test","choices":[],"usage":{"prompt_tokens":53,"completion_tokens":17,"total_tokens":70}}\n\n`,
+      
+      'data: [DONE]\n\n',
+    ];
+
+    const { stream } = await model.doStream({
+      inputFormat: 'prompt',
+      mode: {
+        type: 'regular',
+        tools: [
+          {
+            type: 'function',
+            name: 'search',
+            parameters: {
+              type: 'object',
+              properties: { 
+                query: { type: 'string' },
+                count: { type: 'integer' } 
+              },
+              required: ['query', 'count'],
+              additionalProperties: false,
+              $schema: 'http://json-schema.org/draft-07/schema#',
+            },
+          },
+        ],
+      },
+      prompt: TEST_PROMPT,
+    });
+
+    const streamOutput = await convertReadableStreamToArray(stream);
+    
+    const modelMetadata = streamOutput.find(
+      part => part.type === 'response-metadata' && 'modelId' in part
+    ) as { type: 'response-metadata'; modelId: string };
+    expect(modelMetadata.modelId).toBe('qwen/qwen3-235b');
+    
+    const toolCallDelta = streamOutput.find(
+      part => 
+        part.type === 'tool-call-delta' && 
+        'toolName' in part &&
+        part.toolName === 'search' && 
+        'argsTextDelta' in part &&
+        part.argsTextDelta.includes('{"query": "latest news", "c')
+    ) as { type: 'tool-call-delta'; toolName: string; argsTextDelta: string };
+    expect(toolCallDelta).toBeDefined();
+    
+    const reasoningPart = streamOutput.find(
+      part => 
+        part.type === 'reasoning' && 
+        'textDelta' in part &&
+        part.textDelta === '/tool_call>'
+    ) as { type: 'reasoning'; textDelta: string };
+    expect(reasoningPart).toBeDefined();
+    
+    const toolCall = streamOutput.find(
+      part => 
+        part.type === 'tool-call' && 
+        'toolName' in part &&
+        part.toolName === 'search'
+    ) as { type: 'tool-call'; toolName: string; args: string };
+    expect(toolCall).toBeDefined();
+    expect(toolCall.args).toBe('{}'); // Should be coerced to empty object
+    
+    const finishPart = streamOutput.find(
+      part => part.type === 'finish'
+    ) as { type: 'finish'; finishReason: string };
+    expect(finishPart.finishReason).toBe('tool-calls');
+  });
 });

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR description accurately describes the test implementation, including the specific truncation scenario, reasoning field verification, and empty object coercion behavior.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The code exactly matches the PR description: it creates mock chunks with truncated JSON, verifies the reasoning field, and confirms empty object coercion.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR message precisely describes the test implementation and all described behaviors are verified in the code.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
