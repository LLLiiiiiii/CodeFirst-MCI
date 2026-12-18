# PR Annotation: 3229710961

## 📊 PR Metadata

- **PR ID:** 3229710961
- **PR Number:** #81
- **Agent:** Claude Code
- **Task Type:** Feature
- **GitHub URL:** https://github.com/typedef-ai/fenic/pull/81

## 📈 Code Change Statistics

- **Files Changed:** 14
  - Source files: 10
  - Test files: 4
  - Doc files: 0
  - Config files: 0
- **Lines:** +237 / -2924 (total churn: 3161)
- **File types:** .py:13|.csv:1

---

## 📝 PR Title

```
Add model presets support infrastructure
```

## 📄 PR Description (Body)

```
Add model presets support infrastructure

- Add abstract estimate_tokens_for_request method to ModelClient base class
- Remove batch prediction functionality from ModelClient
- Add estimate_tokens_for_request implementation to all model client subclasses
- Update OpenAI embeddings client to match new signature
- Fix TokenEstimate constructor calls to exclude total_tokens parameter
- Ensure all model clients work with preset configurations across OpenAI, Anthropic, and Google providers

🤖 Generated with [Claude Code](https://claude.ai/code)

Co-Authored-By: Claude <noreply@anthropic.com>

fix issue with google default preset not disabling thinking
```

---

## 📁 Files Changed

src/fenic/_inference/anthropic/anthropic_batch_chat_completions_client.py|src/fenic/_inference/google/gemini_native_chat_completions_client.py|src/fenic/_inference/model_client.py|src/fenic/_inference/openai/openai_batch_chat_completions_client.py|src/fenic/_inference/openai/openai_batch_embeddings_client.py|tests/_inference/test_batch_prediction_utils.py|tests/_inference/test_batch_token_prediction_integration.py|tests/_inference/test_batch_token_predictor.py|tests/conftest.py|tools/batch_prediction_test_data.csv|tools/batch_token_prediction_assessment.py|src/fenic/_inference/batch_token_predictor.py|src/fenic/_inference/common_openai/openai_chat_completions_core.py|src/fenic/_inference/language_model.py

---

## 🔧 Code Patches (Full Diffs)

@@ -378,6 +378,29 @@ def get_request_key(self, request: FenicCompletionsRequest) -> str:
         """
         return generate_completion_request_key(request)
 
+    def estimate_tokens_for_request(self, request: FenicCompletionsRequest):
+        """Estimate the number of tokens for a request.
+
+        Args:
+            request: The request to estimate tokens for
+
+        Returns:
+            TokenEstimate: The estimated token usage
+        """
+        from fenic._inference.rate_limit_strategy import TokenEstimate
+        
+        # Count input tokens
+        input_tokens = self.count_tokens(request.messages)
+        input_tokens += self._count_auxiliary_input_tokens(request)
+        
+        # Estimate output tokens
+        output_tokens = self._get_max_output_tokens(request)
+        
+        return TokenEstimate(
+            input_tokens=input_tokens,
+            output_tokens=output_tokens
+        )
+
     def get_metrics(self) -> LMMetrics:
         """Get current metrics.
 
---FILE---
@@ -301,6 +301,29 @@ def get_request_key(self, request: FenicCompletionsRequest) -> str:
         """
         return generate_completion_request_key(request)
 
+    def estimate_tokens_for_request(self, request: FenicCompletionsRequest):
+        """Estimate the number of tokens for a request.
+
+        Args:
+            request: The request to estimate tokens for
+
+        Returns:
+            TokenEstimate: The estimated token usage
+        """
+        from fenic._inference.rate_limit_strategy import TokenEstimate
+        
+        # Count input tokens
+        input_tokens = self.count_tokens(request.messages)
+        input_tokens += self._count_auxiliary_input_tokens(request)
+        
+        # Estimate output tokens
+        output_tokens = self._get_max_output_tokens(request)
+        
+        return TokenEstimate(
+            input_tokens=input_tokens,
+            output_tokens=output_tokens
+        )
+
     async def make_single_request(
         self, request: FenicCompletionsRequest
     ) -> Union[None, FenicCompletionsResponse, TransientException, FatalException]:
---FILE---
@@ -18,18 +18,17 @@
     Union,
 )
 
+from openai.types.chat.chat_completion_token_logprob import ChatCompletionTokenLogprob
 from pydantic import BaseModel
 from tqdm import tqdm
 
 from fenic._constants import MILLISECOND_IN_SECONDS, MINUTE_IN_SECONDS
-from fenic._inference.batch_token_predictor import (
-    BatchTokenPredictor, CompletionsBatchTokenPredictor,
-)
 from fenic._inference.rate_limit_strategy import (
     RateLimitStrategy,
     TokenEstimate,
 )
 from fenic._inference.token_counter import TiktokenTokenCounter, Tokenizable
+from fenic._inference.types import LMRequestMessages
 from fenic.core._inference.model_catalog import ModelProvider
 from fenic.core.metrics import LMMetrics
 
@@ -39,6 +38,32 @@
 # Configure logging
 logger = logging.getLogger(__name__)
 
+@dataclass
+class ResponseUsage:
+    """Token usage information from API response."""
+    prompt_tokens: int
+    completion_tokens: int  # Actual completion tokens (non-thinking)
+    total_tokens: int
+    cached_tokens: int = 0
+    thinking_tokens: int = 0  # Separate thinking token count
+
+
+@dataclass
+class FenicCompletionsResponse:
+    completion: str
+    logprobs: Optional[List[ChatCompletionTokenLogprob]]
+    usage: Optional[ResponseUsage] = None
+
+
+@dataclass
+class FenicCompletionsRequest:
+    messages: LMRequestMessages
+    max_completion_tokens: int
+    top_logprobs: Optional[int]
+    structured_output: Optional[type[BaseModel]]
+    temperature: float
+    model_preset: Optional[str] = None
+
 
 # Exception classes
 @dataclass
@@ -128,8 +153,6 @@ def __init__(
         self.last_transient_exception_time: float = 0
         self.num_backoffs: int = 0
 
-        # Batch token prediction
-        self.completions_batch_token_predictor = CompletionsBatchTokenPredictor(enable_batch_sampling=True)
 
         # Thread-specific exception tracking
         self.thread_exceptions: Dict[int, Exception] = {}
@@ -161,30 +184,20 @@ async def make_single_request(
         """
         pass
 
-    def estimate_tokens_for_request(self, request: RequestT, batch_id: str) -> TokenEstimate:
-        """Estimate the token usage for a given request with batch context.
+    @abstractmethod
+    def estimate_tokens_for_request(self, request: RequestT) -> TokenEstimate:
+        """Estimate the token usage for a given request.
 
-        This method can be overridden by subclasses for provider-specific logic,
-        but provides a sensible default implementation.
+        This method must be implemented by subclasses to accurately predict token usage
+        for both input and output tokens.
 
         Args:
             request: The request to estimate tokens for
-            batch_id: The batch ID for context-aware prediction
 
         Returns:
             TokenEstimate: Object containing estimated input and output tokens
         """
-        # Input tokens: message content + any auxiliary tokens
-        input_tokens = self.count_tokens(request.messages.to_message_list())
-        input_tokens += self._count_auxiliary_input_tokens(request)
-
-        # Output tokens: total output (completion + thinking) using batch predictions
-        output_tokens = self._predict_output_tokens(request, batch_id)
-
-        return TokenEstimate(
-            input_tokens=input_tokens,
-            output_tokens=output_tokens
-        )
+        pass
 
     def count_tokens(self, messages: Tokenizable) -> int:
         """Count the number of tokens in a tokenizable object.
@@ -238,11 +251,6 @@ def _estimate_structured_output_overhead(self, response_format: type[BaseModel])
         schema_str = json.dumps(response_format.model_json_schema(), separators=(',', ':'))
         return self.count_tokens(schema_str)
 
-    def _predict_output_tokens(self, request: RequestT, batch_id: str) -> int:
-        """Predict total output tokens using batch predictions if available."""
-        return self.completions_batch_token_predictor.predict_output_tokens(
-            request, batch_id, self._get_max_output_tokens
-        )
 
     @abstractmethod
     def _get_max_output_tokens(self, request: RequestT) -> int:
@@ -316,8 +324,6 @@ def make_batch_requests(
             f"Creating batch {batch_id} with {len(requests)} requests for {operation_name} using (model: {self.model})"
         )
 
-        if self.completions_batch_token_predictor.should_use_sampling(valid_requests):
-            return self._make_batch_requests_with_sampling(requests, operation_name, batch_id)
 
         # Continue with standard processing
         return self._make_batch_requests_standard(requests, operation_name, batch_id)
@@ -326,14 +332,13 @@ def make_batch_requests(
     # Producer methods (run on the user thread)
     #
     def _get_or_create_request_future(
-            self, unique_futures: Dict[Any, Future], request: RequestT, batch_id: str
+            self, unique_futures: Dict[Any, Future], request: RequestT
     ) -> tuple[Future, TokenEstimate | None]:
         """Retrieves an existing future for a duplicate request or creates a new one.
 
         Args:
             unique_futures: A dictionary mapping request keys to their futures.
             request: The current request being processed.
-            batch_id: The batch ID for context-aware token estimation.
 
         Returns:
             A tuple of the future for the request and the estimated number of tokens (0 for duplicates).
@@ -370,7 +375,7 @@ def _copy_future_result(input_future: Future, output_future: Future):
         # If it's a new request, create a future and estimate its token cost
         new_future = Future()
         unique_futures[key] = new_future
-        token_estimate = self.estimate_tokens_for_request(request, batch_id)
+        token_estimate = self.estimate_tokens_for_request(request)
         return new_future, token_estimate
 
     def _maybe_raise_thread_exception(self):
@@ -415,43 +420,6 @@ async def _enqueue_request(self, queue_item: QueueItem[RequestT]):
         await self.request_queue.put(queue_item)
 
 
-    def _make_batch_requests_with_sampling(
-            self,
-            requests: List[Optional[RequestT]],
-            operation_name: str,
-            batch_id: str
-        ) -> List[ResponseT]:
-        """Process batch with sampling-based token estimation."""
-        # Filter out None requests for sampling analysis
-        valid_requests = [req for req in requests if req is not None]
-
-        if not self.completions_batch_token_predictor.should_use_sampling(valid_requests):
-            # Fall back to standard processing
-            return self._make_batch_requests_standard(requests, operation_name)
-        sample_size = min(100, int(len(valid_requests) * 0.10))
-
-        # Split into sample and remaining (preserve None positions)
-        sample_requests = valid_requests[:sample_size]
-        remaining_requests = valid_requests[sample_size:]
-
-        logger.info(
-            f"Using sampling for batch {batch_id}: {sample_size} sample + {len(valid_requests) - sample_size} remaining requests"
-        )
-
-        # Process sample first with conservative estimates
-        logger.info(f"Processing sample batch {batch_id} ({sample_size} requests)")
-        sample_responses = self._make_batch_requests_standard(sample_requests, f"{operation_name}_sample", batch_id)
-
-        self.completions_batch_token_predictor.compute_batch_predictions(batch_id, sample_responses)
-
-        # Process remaining requests with updated predictions
-        logger.info(f"Processing remaining batch {batch_id} ({len(valid_requests) - sample_size} requests)")
-        remaining_responses = self._make_batch_requests_standard(remaining_requests, f"{operation_name}_main", batch_id)
-
-        final_responses = sample_responses + remaining_responses
-        self.completions_batch_token_predictor.cleanup_batch_predictions(batch_id)
-
-        return final_responses
 
     def _make_batch_requests_standard(self,
                                     requests: List[Optional[RequestT]],
@@ -524,7 +492,7 @@ def _submit_batch_requests(self,
                     continue
 
                 req_future, estimated_tokens = self._get_or_create_request_future(
-                    unique_futures, request, batch_id
+                    unique_futures, request
                 )
                 request_futures.append(req_future)
 
@@ -659,7 +627,6 @@ async def _handle_response(
                 await self.retry_queue.put(queue_item)
                 current_time = time.time()
                 self.last_transient_exception_time = current_time
-                self.completions_batch_token_predictor.update_transient_exception_time(current_time)
         elif isinstance(maybe_response, FatalException):
             logger.error(
                 f"Fatal error encountered for model {self.model}: {maybe_response.exception}. Request failed."
---FILE---
@@ -14,7 +14,7 @@
     TransientException,
 )
 from fenic._inference.types import FenicCompletionsResponse, FenicCompletionsRequest
-from fenic._inference.rate_limit_strategy import UnifiedTokenRateLimitStrategy
+from fenic._inference.rate_limit_strategy import UnifiedTokenRateLimitStrategy, TokenEstimate
 from fenic._inference.token_counter import TiktokenTokenCounter
 from fenic.core._inference.model_catalog import ModelProvider, model_catalog
 from fenic.core._resolved_session_config import ResolvedOpenAIModelPreset
@@ -94,6 +94,17 @@ def get_request_key(self, request: FenicCompletionsRequest) -> str:
         """
         return self._core.get_request_key(request)
 
+    def estimate_tokens_for_request(self, request: FenicCompletionsRequest) -> TokenEstimate:
+        """Estimate the number of tokens for a request.
+
+        Args:
+            request: The request to estimate tokens for
+
+        Returns:
+            TokenEstimate: The estimated token usage
+        """
+        return self._core.estimate_tokens_for_request(request)
+
     def reset_metrics(self):
         """Reset all metrics to their initial values."""
         self._core.reset_metrics()
---FILE---
@@ -79,7 +79,7 @@ def get_request_key(self, request: str) -> str:
         """
         return self._core.get_request_key(request)
 
-    def estimate_tokens_for_request(self, request: str, batch_id: str) -> TokenEstimate:
+    def estimate_tokens_for_request(self, request: str) -> TokenEstimate:
         """Estimate the number of tokens for a request. Overriding the behavior in the base class
            as Embedding models do not generate any output tokens.
 
---FILE---
@@ -1,298 +0,0 @@
-"""Utility functions for testing batch token prediction scenarios."""
-
-import random
-import math
-from typing import List, Tuple
-from dataclasses import dataclass
-
-
-@dataclass
-class TokenDistribution:
-    """Represents a token distribution pattern for testing."""
-    name: str
-    description: str
-    token_values: List[int]
-    expected_confidence_range: Tuple[float, float]  # (min, max) expected confidence
-
-
-class BatchPredictionTestDataGenerator:
-    """Generates test data for challenging batch prediction scenarios."""
-    
-    @staticmethod
-    def uniform_distribution(base_tokens: int = 2048, count: int = 20) -> TokenDistribution:
-        """Generate uniform token distribution (high confidence expected).
-        
-        Simulates a batch where all responses use roughly the same token count,
-        typical for similar prompt complexity.
-        """
-        return TokenDistribution(
-            name="uniform",
-            description="Consistent token counts with minimal variance",
-            token_values=[base_tokens] * count,
-            expected_confidence_range=(0.9, 1.0)
-        )
-    
-    @staticmethod
-    def high_variance_distribution(count: int = 20) -> TokenDistribution:
-        """Generate high variance distribution (low confidence expected).
-        
-        Simulates mixed workloads: simple questions, medium analysis, and complex reasoning tasks.
-        """
-        token_values = []
-        for i in range(count):
-            # Mix of short responses (100-500), medium (1000-4000), and long responses (8000-32000)
-            if i % 3 == 0:  # Short responses
-                tokens = 100 + (i * 50) % 400  # 100-500 range
-            elif i % 3 == 1:  # Medium responses  
-                tokens = 1000 + (i * 200) % 3000  # 1000-4000 range
-            else:  # Long responses
-                tokens = 8000 + (i * 1000) % 24000  # 8000-32000 range
-            token_values.append(tokens)
-        
-        return TokenDistribution(
-            name="high_variance",
-            description="Mixed workload with short, medium, and long responses",
-            token_values=token_values,
-            expected_confidence_range=(0.0, 0.4)
-        )
-    
-    @staticmethod
-    def skewed_distribution(count: int = 20) -> TokenDistribution:
-        """Generate right-skewed distribution (moderate confidence expected).
-        
-        Simulates typical LLM usage: many short responses with occasional complex tasks.
-        """
-        # Many small values (typical quick responses), few large outliers (complex reasoning)
-        small_values = [200 + random.randint(0, 300) for _ in range(int(count * 0.65))]  # 200-500 tokens
-        large_values = [8000 + random.randint(0, 16000) for _ in range(int(count * 0.35))]  # 8000-24000 tokens
-        token_values = small_values + large_values
-        random.shuffle(token_values)
-        
-        return TokenDistribution(
-            name="skewed",
-            description="Right-skewed distribution with outliers (typical LLM usage)",
-            token_values=token_values,
-            expected_confidence_range=(0.05, 0.7)  # Lowered due to realistic variance
-        )
-    
-    @staticmethod
-    def bimodal_distribution(count: int = 20) -> TokenDistribution:
-        """Generate bimodal distribution (challenging for prediction).
-        
-        Simulates two distinct usage patterns: quick Q&A vs detailed analysis.
-        """
-        # Two distinct peaks: quick responses and detailed analysis
-        mode1 = [400 + random.randint(-100, 100) for _ in range(count // 2)]   # Quick responses: 300-500 tokens
-        mode2 = [4000 + random.randint(-500, 500) for _ in range(count // 2)]  # Detailed analysis: 3500-4500 tokens
-        token_values = mode1 + mode2
-        random.shuffle(token_values)
-        
-        return TokenDistribution(
-            name="bimodal",
-            description="Two distinct peaks: quick responses vs detailed analysis",
-            token_values=token_values,
-            expected_confidence_range=(0.1, 0.8)
-        )
-    
-    @staticmethod
-    def normal_distribution(mean: int = 2048, std_dev: int = 512, count: int = 20) -> TokenDistribution:
-        """Generate normal distribution (moderate confidence expected).
-        
-        Simulates consistent workload with natural variation around a mean.
-        """
-        token_values = []
-        for _ in range(count):
-            # Box-Muller transform for normal distribution
-            u1, u2 = random.random(), random.random()
-            z = math.sqrt(-2 * math.log(u1)) * math.cos(2 * math.pi * u2)
-            value = max(100, int(mean + std_dev * z))  # Ensure positive values, min 100 tokens
-            token_values.append(value)
-        
-        return TokenDistribution(
-            name="normal",
-            description=f"Normal distribution (μ={mean}, σ={std_dev})",
-            token_values=token_values,
-            expected_confidence_range=(0.6, 0.9)
-        )
-    
-    @staticmethod
-    def chaotic_distribution(count: int = 20) -> TokenDistribution:
-        """Generate chaotic/pseudo-random distribution (very low confidence expected).
-        
-        Simulates completely unpredictable workload with wide variation.
-        """
-        random.seed(42)  # For reproducibility
-        token_values = []
-        for i in range(count):
-            # Pseudo-random chaotic sequence with realistic token ranges
-            base_value = (i * 1373 + 239) % 32000 + 100  # 100-32100 tokens
-            # Add some clustering to make it more realistic but still chaotic
-            cluster_factor = (i * 7 + 13) % 3
-            if cluster_factor == 0:
-                value = base_value % 1000 + 100  # Small responses: 100-1100
-            elif cluster_factor == 1:
-                value = (base_value % 8000) + 1000  # Medium responses: 1000-9000
-            else:
-                value = (base_value % 32000) + 4000  # Large responses: 4000-36000
-            token_values.append(value)
-        
-        return TokenDistribution(
-            name="chaotic",
-            description="Pseudo-random chaotic sequence with realistic token ranges",
-            token_values=token_values,
-            expected_confidence_range=(0.0, 0.6)
-        )
-    
-    @staticmethod
-    def get_all_test_distributions() -> List[TokenDistribution]:
-        """Get all predefined test distributions for comprehensive testing."""
-        return [
-            BatchPredictionTestDataGenerator.uniform_distribution(),
-            BatchPredictionTestDataGenerator.high_variance_distribution(),
-            BatchPredictionTestDataGenerator.skewed_distribution(),
-            BatchPredictionTestDataGenerator.bimodal_distribution(),
-            BatchPredictionTestDataGenerator.normal_distribution(),
-            BatchPredictionTestDataGenerator.chaotic_distribution(),
-        ]
-
-
-class SemanticOperationTestCases:
-    """Predefined test cases for semantic operations with different complexity patterns."""
-    
-    @staticmethod
-    def simple_operations() -> List[dict]:
-        """Operations expected to produce consistent, low token outputs."""
-        return [
-            {
-                "type": "simple_math",
-                "instruction": "Calculate this simple expression and give just the number: {input}",
-                "inputs": ["2 + 2", "5 * 3", "10 / 2", "8 - 4", "6 + 7"] * 10,
-                "expected_tokens_range": (5, 15),
-                "expected_variance": "low"
-            },
-            {
-                "type": "yes_no_questions",
-                "instruction": "Answer yes or no only: {input}",
-                "inputs": ["Is 2+2=4?", "Is water wet?", "Is the sky blue?", "Is fire cold?", "Is ice hot?"] * 10,
-                "expected_tokens_range": (1, 5),
-                "expected_variance": "very_low"
-            }
-        ]
-    
-    @staticmethod
-    def variable_operations() -> List[dict]:
-        """Operations expected to produce varied token outputs."""
-        return [
-            {
-                "type": "explanations",
-                "instruction": "Explain this concept in 1-2 sentences: {input}",
-                "inputs": [
-                    "photosynthesis", "democracy", "gravity", "evolution", "quantum mechanics",
-                    "blockchain", "artificial intelligence", "climate change", "psychology", "economics"
-                ] * 5,
-                "expected_tokens_range": (20, 80),
-                "expected_variance": "medium"
-            },
-            {
-                "type": "creative_tasks",
-                "instruction": "Write a haiku about: {input}",
-                "inputs": [
-                    "spring rain", "mountain peak", "ocean waves", "city lights", "desert wind",
-                    "forest path", "starry night", "morning dew", "autumn leaves", "winter snow"
-                ] * 5,
-                "expected_tokens_range": (15, 30),
-                "expected_variance": "low_to_medium"
-            }
-        ]
-    
-    @staticmethod
-    def complex_operations() -> List[dict]:
-        """Operations expected to produce high, varied token outputs."""
-        return [
-            {
-                "type": "detailed_analysis",
-                "instruction": "Provide a detailed analysis of: {input}",
-                "inputs": [
-                    "the impact of social media on society",
-                    "renewable energy adoption challenges",
-                    "the future of remote work",
-                    "ethical implications of AI",
-                    "global economic inequality"
-                ] * 10,
-                "expected_tokens_range": (100, 300),
-                "expected_variance": "high"
-            },
-            {
-                "type": "creative_writing",
-                "instruction": "Write a short story (3 paragraphs) about: {input}",
-                "inputs": [
-                    "time travel", "alien contact", "underwater city", "magical forest", "robot companion",
-                    "lost civilization", "parallel universe", "dream world", "space exploration", "future society"
-                ] * 5,
-                "expected_tokens_range": (150, 400),
-                "expected_variance": "very_high"
-            }
-        ]
-    
-    @staticmethod
-    def reasoning_operations() -> List[dict]:
-        """Operations that should trigger thinking tokens in reasoning models."""
-        return [
-            {
-                "type": "logic_puzzles",
-                "instruction": "Solve this logic puzzle step by step: {input}",
-                "inputs": [
-                    "If all cats are animals and some animals are pets, what can we conclude about cats?",
-                    "A farmer has chickens and rabbits. There are 20 heads and 56 legs total. How many of each?",
-                    "Three boxes contain apples, oranges, and mixed fruit. All labels are wrong. How do you relabel them?",
-                    "A man lives on the 20th floor. He takes the elevator down every morning but only up to the 10th floor when returning. Why?"
-                ] * 12,
-                "expected_tokens_range": (80, 250),
-                "expected_variance": "medium_to_high",
-                "triggers_thinking": True
-            },
-            {
-                "type": "mathematical_proofs",
-                "instruction": "Provide a mathematical proof or detailed solution: {input}",
-                "inputs": [
-                    "Prove that the square root of 2 is irrational",
-                    "Solve the quadratic equation: x² + 5x + 6 = 0",
-                    "Find the derivative of f(x) = x³ + 2x² - 5x + 1",
-                    "Prove that the sum of interior angles in a triangle is 180°"
-                ] * 12,
-                "expected_tokens_range": (100, 300),
-                "expected_variance": "high",
-                "triggers_thinking": True
-            }
-        ]
-
-
-def create_comprehensive_test_dataset(num_samples_per_type: int = 20) -> dict:
-    """Create a comprehensive test dataset covering all complexity levels."""
-    all_operations = (
-        SemanticOperationTestCases.simple_operations() +
-        SemanticOperationTestCases.variable_operations() +
-        SemanticOperationTestCases.complex_operations() +
-        SemanticOperationTestCases.reasoning_operations()
-    )
-    
-    test_data = {
-        "operation_type": [],
-        "instruction": [],
-        "input_text": [],
-        "expected_complexity": [],
-        "triggers_thinking": []
-    }
-    
-    for operation in all_operations:
-        # Take only the requested number of samples per type
-        inputs = operation["inputs"][:num_samples_per_type]
-        
-        for input_text in inputs:
-            test_data["operation_type"].append(operation["type"])
-            test_data["instruction"].append(operation["instruction"])
-            test_data["input_text"].append(input_text)
-            test_data["expected_complexity"].append(operation["expected_variance"])
-            test_data["triggers_thinking"].append(operation.get("triggers_thinking", False))
-    
-    return test_data
\ No newline at end of file
---FILE---
@@ -1,729 +0,0 @@
-"""Integration tests for Batch Token Prediction with real LLM interactions using semantic operations."""
-
-import time
-import pytest
-import polars as pl
-import numpy as np
-from unittest.mock import patch
-
-import fenic
-from fenic import col, semantic
-from fenic._inference.batch_token_predictor import CompletionsBatchTokenPredictor
-
-
-class TestBatchTokenPredictionIntegration:
-    """Integration tests for batch token prediction with semantic operations."""
-
-    @pytest.mark.cloud
-    def test_semantic_map_batch_prediction_varied_complexity(self, local_session):
-        """Test batch token prediction with semantic.map operations of varying complexity.
-        
-        This test creates a dataset with prompts of varying complexity to challenge
-        the batch token prediction system and validate its performance.
-        """
-        # Create test data with varying prompt complexity
-        test_data = {
-            "prompt_type": [
-                "simple_math", "simple_math", "simple_math", "simple_math", "simple_math",
-                "word_analysis", "word_analysis", "word_analysis", "word_analysis", "word_analysis", 
-                "creative_writing", "creative_writing", "creative_writing", "creative_writing", "creative_writing",
-                "code_explanation", "code_explanation", "code_explanation", "code_explanation", "code_explanation",
-                "detailed_analysis", "detailed_analysis", "detailed_analysis", "detailed_analysis", "detailed_analysis",
-                # Add many more for batch prediction sampling threshold (50+)
-            ] * 3,  # 75 total rows to trigger batch prediction
-            "input_text": [
-                # Simple math (low token outputs expected)
-                "2 + 2", "5 * 3", "10 / 2", "8 - 4", "6 + 7",
-                # Word analysis (medium token outputs expected)
-                "analyze", "philosophy", "serendipitous", "mellifluous", "ephemeral",
-                # Creative writing prompts (high token outputs expected)
-                "space adventure", "magical forest", "time travel", "underwater city", "robot uprising",
-                # Code explanation (very high token outputs expected)
-                "recursive function", "machine learning", "database optimization", "distributed systems", "neural networks",
-                # Detailed analysis (extremely high token outputs expected)
-                "climate change", "economic theory", "quantum physics", "artificial intelligence", "bioethics"
-            ] * 3,  # 75 total inputs
-        }
-        
-        source_df = local_session.create_dataframe(test_data)
-        
-        # Track batch token prediction behavior
-        batch_predictions_used = []
-        original_predict_method = None
-        
-        def track_predictions(self, request, batch_id, conservative_func):
-            """Track when batch predictions are used vs conservative estimates."""
-            batch_preds = self.get_batch_predictions(batch_id)
-            prediction_result = original_predict_method(request, batch_id, conservative_func)
-            
-            batch_predictions_used.append({
-                'batch_id': batch_id,
-                'confidence': batch_preds.confidence,
-                'sample_size': batch_preds.sample_size,
-                'expected_tokens': batch_preds.expected_output_tokens,
-                'prediction_used': prediction_result,
-                'used_batch_prediction': batch_preds.confidence >= 0.3  # MINIMUM_PREDICTION_CONFIDENCE
-            })
-            return prediction_result
-        
-        # Patch the predict_output_tokens method to track behavior
-        with patch.object( 'predict_output_tokens') as mock_predict:
-            # Store original method for delegation
-            original_predict_method = fenic._inference.completions_batch_token_predictor.BatchTokenPredictor.predict_output_tokens
-            mock_predict.side_effect = track_predictions
-            
-            # Define semantic operations with different complexity levels
-            result_df = source_df.select(
-                col("prompt_type"),
-                col("input_text"),
-                # Simple operation - should have consistent, low token outputs
-                semantic.map(
-                    instruction="Calculate this simple expression and give just the number: {input_text}",
-                    model="gpt-4o-mini"
-                ).alias("simple_result"),
-                # Medium complexity operation 
-                semantic.map(
-                    instruction="Analyze the word '{input_text}' and provide its etymology in 2-3 sentences.",
-                    model="gpt-4o-mini"
-                ).alias("etymology"),
-                # High complexity operation - should have varied, higher token outputs
-                semantic.map(
-                    instruction="Write a creative 3-paragraph story inspired by: {input_text}",
-                    model="gpt-4o-mini"
-                ).alias("creative_story"),
-            )
-            
-            # Execute the operations
-            start_time = time.time()
-            result = result_df.to_polars()
-            execution_time = time.time() - start_time
-            
-        # Validate results
-        assert len(result) == 75
-        assert result.schema == {
-            "prompt_type": pl.String,
-            "input_text": pl.String, 
-            "simple_result": pl.String,
-            "etymology": pl.String,
-            "creative_story": pl.String,
-        }
-        
-        # Analyze batch prediction performance
-        print(f"\n=== Batch Token Prediction Analysis ===")
-        print(f"Execution time: {execution_time:.2f} seconds")
-        print(f"Total prediction calls: {len(batch_predictions_used)}")
-        
-        if batch_predictions_used:
-            # Group by batch_id to analyze per-operation performance
-            batch_groups = {}
-            for pred in batch_predictions_used:
-                batch_id = pred['batch_id']
-                if batch_id not in batch_groups:
-                    batch_groups[batch_id] = []
-                batch_groups[batch_id].append(pred)
-            
-            for batch_id, predictions in batch_groups.items():
-                confidence_values = [p['confidence'] for p in predictions]
-                used_batch_pred = [p['used_batch_prediction'] for p in predictions]
-                
-                avg_confidence = sum(confidence_values) / len(confidence_values) if confidence_values else 0
-                batch_usage_rate = sum(used_batch_pred) / len(used_batch_pred) if used_batch_pred else 0
-                
-                print(f"\nBatch {batch_id}:")
-                print(f"  Average confidence: {avg_confidence:.3f}")
-                print(f"  Batch prediction usage rate: {batch_usage_rate:.1%}")
-                print(f"  Sample size: {predictions[0]['sample_size'] if predictions else 0}")
-                
-                # Validate that batch predictions were actually beneficial
-                if avg_confidence >= 0.3:  # MINIMUM_PREDICTION_CONFIDENCE
-                    assert batch_usage_rate > 0, f"High confidence batch should be used: {batch_id}"
-
-    @pytest.mark.cloud  
-    def test_semantic_map_token_variance_analysis(self, local_session):
-        """Test how batch prediction handles operations with different token variance patterns."""
-        
-        # Create dataset designed to test different variance scenarios
-        variance_test_data = {
-            "scenario": ["consistent"] * 20 + ["variable"] * 20 + ["bimodal"] * 20,
-            "input": (
-                # Consistent scenario - should produce similar token counts
-                ["Tell me about cats"] * 20 +
-                # Variable scenario - should produce different token counts  
-                [f"Explain topic {i} in detail" for i in range(20)] +
-                # Bimodal scenario - alternating simple and complex requests
-                (["Yes/No: Is 2+2=4?", "Write a comprehensive essay about quantum mechanics"] * 10)
-            )
-        }
-        
-        source_df = local_session.create_dataframe(variance_test_data)
-        
-        # Track variance patterns in predictions
-        prediction_tracking = []
-        
-        def track_variance_patterns(self, batch_id, sample_responses):
-            """Track token variance patterns in batch predictions."""
-            # Call original method
-            original_method = fenic._inference.completions_batch_token_predictor.BatchTokenPredictor.compute_batch_predictions
-            result = original_method(self, batch_id, sample_responses)
-            
-            # Extract token data for analysis
-            if sample_responses:
-                output_tokens = []
-                for resp in sample_responses:
-                    if resp and hasattr(resp, 'usage') and resp.usage:
-                        total_output = resp.usage.completion_tokens + resp.usage.thinking_tokens
-                        if total_output > 0:
-                            output_tokens.append(total_output)
-                
-                if len(output_tokens) >= 2:
-                    import statistics
-                    mean_tokens = statistics.mean(output_tokens)
-                    stdev_tokens = statistics.stdev(output_tokens)
-                    coefficient_of_variation = stdev_tokens / mean_tokens if mean_tokens > 0 else float('inf')
-                    
-                    prediction_tracking.append({
-                        'batch_id': batch_id,
-                        'sample_size': len(output_tokens),
-                        'mean_tokens': mean_tokens,
-                        'stdev_tokens': stdev_tokens,
-                        'coefficient_of_variation': coefficient_of_variation,
-                        'min_tokens': min(output_tokens),
-                        'max_tokens': max(output_tokens),
-                    })
-            
-            return result
-        
-        with patch.object(fenic._inference.completions_batch_token_predictor.BatchTokenPredictor, 'compute_batch_predictions') as mock_generate:
-            mock_generate.side_effect = track_variance_patterns
-            
-            # Execute semantic operation
-            result_df = source_df.select(
-                col("scenario"),
-                col("input"),
-                semantic.map(
-                    instruction="Process this request: {input}",
-                    model="gpt-4o-mini"
-                ).alias("response")
-            )
-            
-            result = result_df.to_polars()
-        
-        # Analyze variance patterns
-        print(f"\n=== Token Variance Analysis ===")
-        for tracking in prediction_tracking:
-            print(f"Batch {tracking['batch_id']}:")
-            print(f"  Sample size: {tracking['sample_size']}")
-            print(f"  Mean tokens: {tracking['mean_tokens']:.1f}")
-            print(f"  Std deviation: {tracking['stdev_tokens']:.1f}")
-            print(f"  Coefficient of variation: {tracking['coefficient_of_variation']:.3f}")
-            print(f"  Token range: {tracking['min_tokens']}-{tracking['max_tokens']}")
-            
-            # Validate expectations about variance
-            if "consistent" in tracking['batch_id']:
-                # Consistent scenario should have low coefficient of variation
-                assert tracking['coefficient_of_variation'] < 0.5, "Consistent scenario should have low variance"
-            elif "bimodal" in tracking['batch_id']:
-                # Bimodal scenario should have high coefficient of variation
-                assert tracking['coefficient_of_variation'] > 0.3, "Bimodal scenario should have high variance"
-
-    @pytest.mark.cloud
-    def test_batch_prediction_with_thinking_models(self, local_session):
-        """Test batch prediction specifically with thinking/reasoning models."""
-        
-        # Test data designed for reasoning models
-        reasoning_data = {
-            "problem_type": ["logic", "math", "analysis"] * 20,  # 60 rows total
-            "problem": (
-                # Logic problems that should trigger significant thinking
-                ["If all roses are flowers and some flowers fade quickly, what can we conclude?"] * 20 +
-                # Math problems requiring step-by-step reasoning  
-                ["Solve: (2x + 3)(x - 1) = 2x² + x - 3"] * 20 +
-                # Analysis requiring deep thought
-                ["Analyze the ethical implications of AI decision-making in healthcare"] * 20
-            )
-        }
-        
-        source_df = local_session.create_dataframe(reasoning_data)
-        
-        # Track thinking vs completion token patterns
-        thinking_token_tracking = []
-        
-        def track_thinking_tokens(self, batch_id, sample_responses):
-            """Track the ratio of thinking to completion tokens."""
-            original_method = fenic._inference.completions_batch_token_predictor.BatchTokenPredictor.compute_batch_predictions
-            result = original_method(self, batch_id, sample_responses)
-            
-            if sample_responses:
-                thinking_ratios = []
-                total_thinking = 0
-                total_completion = 0
-                
-                for resp in sample_responses:
-                    if resp and hasattr(resp, 'usage') and resp.usage:
-                        thinking = resp.usage.thinking_tokens
-                        completion = resp.usage.completion_tokens
-                        total_thinking += thinking
-                        total_completion += completion
-                        
-                        if completion > 0:
-                            thinking_ratios.append(thinking / completion)
-                
-                if thinking_ratios:
-                    import statistics
-                    thinking_token_tracking.append({
-                        'batch_id': batch_id,
-                        'avg_thinking_ratio': statistics.mean(thinking_ratios),
-                        'total_thinking_tokens': total_thinking,
-                        'total_completion_tokens': total_completion,
-                        'sample_size': len(thinking_ratios)
-                    })
-            
-            return result
-        
-        with patch.object(fenic._inference.completions_batch_token_predictor.BatchTokenPredictor, 'compute_batch_predictions') as mock_generate:
-            mock_generate.side_effect = track_thinking_tokens
-            
-            # Use a reasoning model with thinking enabled
-            result_df = source_df.select(
-                col("problem_type"),
-                col("problem"),
-                semantic.map(
-                    instruction="Think through this step by step and provide a detailed solution: {problem}",
-                    model="gpt-4o"  # Use a model that supports thinking
-                ).alias("solution")
-            )
-            
-            result = result_df.to_polars()
-        
-        # Analyze thinking token patterns
-        print(f"\n=== Thinking Token Analysis ===")
-        for tracking in thinking_token_tracking:
-            print(f"Batch {tracking['batch_id']}:")
-            print(f"  Average thinking/completion ratio: {tracking['avg_thinking_ratio']:.2f}")
-            print(f"  Total thinking tokens: {tracking['total_thinking_tokens']}")
-            print(f"  Total completion tokens: {tracking['total_completion_tokens']}")
-            print(f"  Sample size: {tracking['sample_size']}")
-            
-            # Validate that thinking tokens are being tracked properly
-            assert tracking['total_thinking_tokens'] >= 0, "Thinking tokens should be non-negative"
-            assert tracking['total_completion_tokens'] > 0, "Should have completion tokens"
-
-    @pytest.mark.cloud
-    def test_simple_batch_prediction_integration(self, local_session):
-        """Simple integration test for batch prediction with generated data."""
-        fenic.configure_logging()
-        # Generate a smaller batch with more complex reasoning tasks to trigger thinking tokens
-        test_data = {
-            "problem": [
-                "Analyze the economic factors that led to the American Revolution and their lasting impact on modern fiscal policy",
-                "Compare the constitutional frameworks of federalism vs confederalism and evaluate their effectiveness in crisis scenarios", 
-                "Examine the philosophical underpinnings of the Bill of Rights and how they reflect Enlightenment thinking",
-                "Assess the role of technological innovation in the Industrial Revolution and its parallels to today's AI revolution",
-                "Evaluate the geopolitical consequences of the Louisiana Purchase on westward expansion and indigenous populations",
-                "Analyze the causes and effects of the Great Depression through multiple economic theories",
-                "Compare the military strategies of the Civil War to modern asymmetric warfare tactics",
-                "Examine the social justice movements of the 1960s and their influence on contemporary activism",
-                "Assess the environmental policy implications of manifest destiny on current climate change debates",
-                "Evaluate the constitutional crisis of Watergate and its precedents for executive accountability",
-                "Analyze the economic transformation during Reconstruction and its relevance to post-conflict recovery",
-                "Compare the foreign policy doctrines of isolationism vs interventionism across different presidential eras",
-                "Examine the technological and social factors behind the Space Race and their impact on STEM education",
-                "Assess the role of immigration patterns in shaping American cultural identity throughout history",
-                "Evaluate the evolution of voting rights and their reflection of broader democratic principles",
-                "Analyze the economic and social factors behind the rise and fall of labor unions in America",
-                "Compare the responses to different economic crises and their effectiveness in preventing future downturns",
-                "Examine the role of journalism and media in shaping public opinion during major historical events",
-                "Assess the impact of Supreme Court decisions on the balance between federal and state powers",
-                "Evaluate the long-term consequences of American foreign interventions on international relations"
-            ] * 13  # 260 total to trigger batch prediction
-        }
-        
-        source_df = local_session.create_dataframe(test_data)
-        
-        # Track batch prediction usage and accuracy
-        batch_prediction_calls = []
-        batch_actual_tokens = {}  # batch_id -> list of actual token counts
-        batch_statistics = {}  # batch_id -> detailed statistics
-        
-        # Save reference to original methods before patching
-        original_compute_batch_predictions = CompletionsBatchTokenPredictor.compute_batch_predictions
-        original_sample_statistics = CompletionsBatchTokenPredictor._sample_statistics
-        
-        def track_sample_statistics(self, sample_tokens):
-            """Track detailed statistics calculations."""
-            # Call the original method
-            predicted_tokens, confidence = original_sample_statistics(self, sample_tokens)
-            
-            # Capture detailed statistics
-            if len(sample_tokens) >= 2:
-                tokens = np.array(sample_tokens)
-                sample_median = np.median(tokens)
-                sample_mean = np.mean(tokens)
-                sample_stddev = np.std(tokens)
-                sample_max = np.max(tokens)
-                sample_min = np.min(tokens)
-                distribution_shape = self._detect_distribution_shape(tokens)
-                
-                # Store for later analysis (we'll associate with batch_id in compute_batch_predictions)
-                self._temp_stats = {
-                    'sample_tokens': sample_tokens.copy(),
-                    'median': sample_median,
-                    'mean': sample_mean,
-                    'stddev': sample_stddev,
-                    'max': sample_max,
-                    'min': sample_min,
-                    'distribution_shape': distribution_shape,
-                    'predicted_tokens': predicted_tokens,
-                    'confidence': confidence
-                }
-            
-            return predicted_tokens, confidence
-        
-        def track_batch_predictions(self, batch_id, sample_responses):
-            """Track when batch predictions are computed."""
-            # Call the original method we saved
-            result = original_compute_batch_predictions(self, batch_id, sample_responses)
-            
-            # Track the call and capture statistics
-            if sample_responses:
-                # Extract token data for our own analysis
-                completion_tokens = []
-                thinking_tokens = []
-                total_tokens = []
-                
-                for resp in sample_responses:
-                    if resp.usage is not None:
-                        completion_tokens.append(resp.usage.completion_tokens)
-                        thinking_tokens.append(resp.usage.thinking_tokens)
-                        total_tokens.append(resp.usage.completion_tokens + resp.usage.thinking_tokens)
-                
-                batch_prediction_calls.append({
-                    'batch_id': batch_id,
-                    'sample_size': len(sample_responses),
-                    'predictions': self.get_batch_predictions(batch_id)
-                })
-                
-                # Store detailed statistics if available
-                batch_statistics[batch_id] = {
-                    'completion_tokens': completion_tokens,
-                    'thinking_tokens': thinking_tokens,
-                    'total_tokens': total_tokens,
-                    'sample_count': len(sample_responses)
-                }
-                
-                # Add temp stats if they exist (from _sample_statistics calls)
-                if hasattr(self, '_temp_stats'):
-                    batch_statistics[batch_id].update(self._temp_stats)
-                    delattr(self, '_temp_stats')
-            
-            return result
-        
-        # Track actual token usage for each response
-        def track_actual_tokens(original_method):
-            async def wrapper(self, queue_item, maybe_response):
-                # Call original response handler
-                result = await original_method(self, queue_item, maybe_response)
-                
-                # Track actual tokens if this is a successful response
-                if hasattr(maybe_response, 'usage') and maybe_response.usage:
-                    batch_id = queue_item.batch_id
-                    if batch_id not in batch_actual_tokens:
-                        batch_actual_tokens[batch_id] = []
-                    
-                    actual_total = maybe_response.usage.completion_tokens + maybe_response.usage.thinking_tokens
-                    batch_actual_tokens[batch_id].append(actual_total)
-                
-                return result
-            return wrapper
-        
-        # Import the model client to patch response handling
-        from fenic._inference.model_client import ModelClient
-        
-        # Patch prediction computation, statistics, and response handling
-        with patch.object(
-            CompletionsBatchTokenPredictor, 
-            'compute_batch_predictions', 
-            track_batch_predictions
-        ), patch.object(
-            CompletionsBatchTokenPredictor,
-            '_sample_statistics',
-            track_sample_statistics
-        ), patch.object(
-            ModelClient,
-            '_handle_response',
-            track_actual_tokens(ModelClient._handle_response)
-        ):
-            # Run semantic operation with complex reasoning tasks
-            start_time = time.time()
-            result_df = source_df.select(
-                col("problem"),
-                semantic.map(
-                    instruction="Think through this complex problem step by step and provide a detailed analysis: {problem}",
-                ).alias("detailed_analysis")
-            )
-            
-            result = result_df.to_polars()
-            execution_time = time.time() - start_time
-
-        # Analyze batch prediction behavior
-        print(f"\n=== Simple Batch Prediction Test Results ===")
-        print(f"Execution time: {execution_time:.2f} seconds")
-        print(f"Processed {len(result)} rows")
-        print(f"Batch prediction calls: {len(batch_prediction_calls)}")
-        print(f"Batches with actual token data: {len(batch_actual_tokens)}")
-        
-        if batch_prediction_calls:
-            for call in batch_prediction_calls:
-                predictions = call['predictions']
-                batch_id = call['batch_id']
-                actual_tokens = batch_actual_tokens.get(batch_id, [])
-                
-                print(f"\nBatch {batch_id[:8]}...")
-                print(f"  Sample size: {call['sample_size']}")
-                print(f"  Expected tokens: {predictions.expected_output_tokens}")
-                print(f"  Confidence: {predictions.confidence:.3f}")
-                
-                # Show detailed statistics if available
-                if batch_id in batch_statistics:
-                    stats = batch_statistics[batch_id]
-                    print(f"  Sample statistics:")
-                    if 'median' in stats:
-                        print(f"    Total tokens - Median: {stats['median']:.1f}, Mean: {stats['mean']:.1f}, Std: {stats['stddev']:.1f}")
-                        print(f"    Total tokens - Range: {stats['min']:.0f}-{stats['max']:.0f}, Shape: {stats['distribution_shape']}")
-                    
-                    # Detailed breakdown by token type
-                    if stats['completion_tokens']:
-                        comp_tokens = stats['completion_tokens']
-                        comp_mean = sum(comp_tokens) / len(comp_tokens)
-                        comp_std = (sum((x - comp_mean)**2 for x in comp_tokens) / len(comp_tokens))**0.5 if len(comp_tokens) > 1 else 0
-                        comp_min, comp_max = min(comp_tokens), max(comp_tokens)
-                        print(f"    Completion tokens - Mean: {comp_mean:.1f}, Std: {comp_std:.1f}, Range: {comp_min}-{comp_max}")
-                        
-                        # Completion token distribution analysis
-                        if len(comp_tokens) >= 3:
-                            comp_median = sorted(comp_tokens)[len(comp_tokens)//2]
-                            comp_q25 = sorted(comp_tokens)[len(comp_tokens)//4]
-                            comp_q75 = sorted(comp_tokens)[3*len(comp_tokens)//4]
-                            comp_cv = comp_std / comp_mean if comp_mean > 0 else 0
-                            print(f"    Completion tokens - Median: {comp_median:.1f}, Q25: {comp_q25:.1f}, Q75: {comp_q75:.1f}, CV: {comp_cv:.3f}")
-                    
-                    if stats['thinking_tokens']:
-                        think_tokens = stats['thinking_tokens']
-                        think_mean = sum(think_tokens) / len(think_tokens)
-                        think_std = (sum((x - think_mean)**2 for x in think_tokens) / len(think_tokens))**0.5 if len(think_tokens) > 1 else 0
-                        think_min, think_max = min(think_tokens), max(think_tokens)
-                        think_nonzero = [t for t in think_tokens if t > 0]
-                        
-                        print(f"    Thinking tokens - Mean: {think_mean:.1f}, Std: {think_std:.1f}, Range: {think_min}-{think_max}")
-                        print(f"    Thinking tokens - Non-zero count: {len(think_nonzero)}/{len(think_tokens)} ({len(think_nonzero)/len(think_tokens)*100:.1f}%)")
-                        
-                        if think_nonzero:
-                            think_nonzero_mean = sum(think_nonzero) / len(think_nonzero)
-                            think_nonzero_std = (sum((x - think_nonzero_mean)**2 for x in think_nonzero) / len(think_nonzero))**0.5 if len(think_nonzero) > 1 else 0
-                            print(f"    Thinking tokens (non-zero only) - Mean: {think_nonzero_mean:.1f}, Std: {think_nonzero_std:.1f}")
-                        
-                        # Thinking token distribution analysis
-                        if len(think_tokens) >= 3:
-                            think_median = sorted(think_tokens)[len(think_tokens)//2]
-                            think_cv = think_std / think_mean if think_mean > 0 else 0
-                            print(f"    Thinking tokens - Median: {think_median:.1f}, CV: {think_cv:.3f}")
-                    
-                    # Correlation analysis between completion and thinking tokens
-                    if stats['completion_tokens'] and stats['thinking_tokens'] and len(stats['completion_tokens']) > 2:
-                        comp_tokens = stats['completion_tokens']
-                        think_tokens = stats['thinking_tokens']
-                        
-                        # Calculate correlation coefficient
-                        n = len(comp_tokens)
-                        comp_mean = sum(comp_tokens) / n
-                        think_mean = sum(think_tokens) / n
-                        
-                        numerator = sum((comp_tokens[i] - comp_mean) * (think_tokens[i] - think_mean) for i in range(n))
-                        comp_ss = sum((x - comp_mean)**2 for x in comp_tokens)
-                        think_ss = sum((x - think_mean)**2 for x in think_tokens)
-                        
-                        if comp_ss > 0 and think_ss > 0:
-                            correlation = numerator / (comp_ss * think_ss)**0.5
-                            print(f"    Completion/Thinking correlation: {correlation:.3f}")
-                        
-                        # Thinking/completion ratio analysis
-                        ratios = []
-                        for i in range(n):
-                            if comp_tokens[i] > 0:
-                                ratios.append(think_tokens[i] / comp_tokens[i])
-                        
-                        if ratios:
-                            ratio_mean = sum(ratios) / len(ratios)
-                            ratio_std = (sum((x - ratio_mean)**2 for x in ratios) / len(ratios))**0.5 if len(ratios) > 1 else 0
-                            ratio_median = sorted(ratios)[len(ratios)//2]
-                            print(f"    Thinking/Completion ratio - Mean: {ratio_mean:.3f}, Std: {ratio_std:.3f}, Median: {ratio_median:.3f}")
-                
-                # Analyze prediction accuracy if we have actual data
-                if actual_tokens:
-                    actual_mean = sum(actual_tokens) / len(actual_tokens)
-                    actual_min = min(actual_tokens)
-                    actual_max = max(actual_tokens)
-                    actual_std = (sum((x - actual_mean)**2 for x in actual_tokens) / len(actual_tokens))**0.5
-                    
-                    # Calculate prediction error
-                    prediction_error = abs(predictions.expected_output_tokens - actual_mean)
-                    relative_error = prediction_error / actual_mean * 100 if actual_mean > 0 else 0
-                    
-                    # Check if actual mean falls within expected range
-                    prediction_coverage = (
-                        actual_min <= predictions.expected_output_tokens <= actual_max
-                    )
-                    
-                    print(f"  Actual tokens - mean: {actual_mean:.1f}, std: {actual_std:.1f}, range: {actual_min}-{actual_max}")
-                    print(f"  Prediction error: {prediction_error:.1f} tokens ({relative_error:.1f}%)")
-                    print(f"  Prediction within actual range: {prediction_coverage}")
-                    
-                    # Validate prediction quality
-                    if predictions.confidence > 0.5:
-                        # High confidence predictions should be reasonably accurate
-                        assert relative_error < 50, f"High confidence prediction too inaccurate: {relative_error:.1f}% error"
-                    
-                    # Log additional insights
-                    if relative_error < 10:
-                        print(f"  ✓ Excellent prediction accuracy")
-                    elif relative_error < 25:
-                        print(f"  ✓ Good prediction accuracy")
-                    elif relative_error < 50:
-                        print(f"  ⚠ Moderate prediction accuracy")
-                    else:
-                        print(f"  ❌ Poor prediction accuracy")
-                else:
-                    print(f"  ⚠ No actual token data available for accuracy analysis")
-                
-                # Validate that sampling was triggered
-                assert call['sample_size'] > 0, "Should have sample responses"
-                assert predictions.expected_output_tokens > 0, "Should predict some tokens"
-        
-        # Separate vs Combined Prediction Analysis
-        if batch_actual_tokens and batch_prediction_calls and batch_statistics:
-            print(f"\n=== Separate vs Combined Token Prediction Analysis ===")
-            
-            for call in batch_prediction_calls:
-                batch_id = call['batch_id']
-                actual_tokens = batch_actual_tokens.get(batch_id, [])
-                stats = batch_statistics.get(batch_id, {})
-                
-                if actual_tokens and 'completion_tokens' in stats and 'thinking_tokens' in stats:
-                    # Actual totals
-                    actual_total_mean = sum(actual_tokens) / len(actual_tokens)
-                    
-                    # Extract actual completion and thinking from responses
-                    actual_completion = []
-                    actual_thinking = []
-                    for i, total in enumerate(actual_tokens):
-                        if i < len(stats['completion_tokens']) and i < len(stats['thinking_tokens']):
-                            actual_completion.append(stats['completion_tokens'][i])
-                            actual_thinking.append(stats['thinking_tokens'][i])
-                    
-                    if actual_completion and actual_thinking:
-                        actual_comp_mean = sum(actual_completion) / len(actual_completion)
-                        actual_think_mean = sum(actual_thinking) / len(actual_thinking)
-                        
-                        print(f"\nBatch {batch_id[:8]} - Prediction Method Comparison:")
-                        print(f"  Actual totals: Completion={actual_comp_mean:.1f}, Thinking={actual_think_mean:.1f}, Total={actual_total_mean:.1f}")
-                        
-                        # Method 1: Combined prediction (current approach)
-                        combined_prediction = call['predictions'].expected_output_tokens
-                        combined_error = abs(combined_prediction - actual_total_mean)
-                        combined_relative_error = combined_error / actual_total_mean * 100 if actual_total_mean > 0 else 0
-                        
-                        print(f"  Method 1 (Combined): Predicted={combined_prediction}, Error={combined_error:.1f} ({combined_relative_error:.1f}%)")
-                        
-                        # Method 2: Separate predictions
-                        # Predict completion tokens separately
-                        if len(actual_completion) >= 2:
-                            comp_mean = sum(actual_completion) / len(actual_completion)
-                            comp_std = (sum((x - comp_mean)**2 for x in actual_completion) / len(actual_completion))**0.5
-                            
-                            # Simple prediction: mean + std for completion
-                            comp_prediction = int(comp_mean + comp_std)
-                            
-                            # Predict thinking tokens separately
-                            think_prediction = 0  # Default for non-reasoning models
-                            if actual_think_mean > 0:
-                                # If there are thinking tokens, predict based on pattern
-                                think_nonzero = [t for t in actual_thinking if t > 0]
-                                if think_nonzero:
-                                    think_mean = sum(think_nonzero) / len(think_nonzero)
-                                    think_std = (sum((x - think_mean)**2 for x in think_nonzero) / len(think_nonzero))**0.5 if len(think_nonzero) > 1 else 0
-                                    think_prediction = int(think_mean + think_std)
-                            
-                            separate_total_prediction = comp_prediction + think_prediction
-                            separate_error = abs(separate_total_prediction - actual_total_mean)
-                            separate_relative_error = separate_error / actual_total_mean * 100 if actual_total_mean > 0 else 0
-                            
-                            print(f"  Method 2 (Separate): Completion={comp_prediction}, Thinking={think_prediction}, Total={separate_total_prediction}")
-                            print(f"  Method 2 (Separate): Error={separate_error:.1f} ({separate_relative_error:.1f}%)")
-                            
-                            # Compare methods
-                            if separate_relative_error < combined_relative_error:
-                                improvement = combined_relative_error - separate_relative_error
-                                print(f"  🎯 Separate prediction is better by {improvement:.1f} percentage points")
-                            elif combined_relative_error < separate_relative_error:
-                                improvement = separate_relative_error - combined_relative_error
-                                print(f"  ✅ Combined prediction is better by {improvement:.1f} percentage points")
-                            else:
-                                print(f"  ⚖️  Both methods perform similarly")
-                            
-                            # Analysis of why one might be better
-                            comp_cv = comp_std / comp_mean if comp_mean > 0 else 0
-                            think_cv = 0
-                            if actual_think_mean > 0:
-                                think_std_all = (sum((x - actual_think_mean)**2 for x in actual_thinking) / len(actual_thinking))**0.5
-                                think_cv = think_std_all / actual_think_mean
-                            
-                            print(f"  Completion CV: {comp_cv:.3f}, Thinking CV: {think_cv:.3f}")
-                            
-                            if comp_cv < 0.3 and think_cv < 0.3:
-                                print(f"  💡 Both token types are consistent - either method should work well")
-                            elif comp_cv < think_cv:
-                                print(f"  💡 Completion tokens more consistent - separate prediction might help")
-                            else:
-                                print(f"  💡 Thinking tokens more consistent - combined approach might be better")
-
-        # Overall accuracy summary
-        if batch_actual_tokens and batch_prediction_calls:
-            all_errors = []
-            all_relative_errors = []
-            
-            for call in batch_prediction_calls:
-                batch_id = call['batch_id']
-                actual_tokens = batch_actual_tokens.get(batch_id, [])
-                if actual_tokens:
-                    actual_mean = sum(actual_tokens) / len(actual_tokens)
-                    prediction_error = abs(call['predictions'].expected_output_tokens - actual_mean)
-                    relative_error = prediction_error / actual_mean * 100 if actual_mean > 0 else 0
-                    
-                    all_errors.append(prediction_error)
-                    all_relative_errors.append(relative_error)
-            
-            if all_errors:
-                avg_error = sum(all_errors) / len(all_errors)
-                avg_relative_error = sum(all_relative_errors) / len(all_relative_errors)
-                
-                print(f"\n=== Overall Prediction Accuracy ===")
-                print(f"Average absolute error: {avg_error:.1f} tokens")
-                print(f"Average relative error: {avg_relative_error:.1f}%")
-                print(f"Batches analyzed: {len(all_errors)}")
-                
-                # Overall accuracy assessment
-                if avg_relative_error < 15:
-                    print("🎯 Overall prediction accuracy: EXCELLENT")
-                elif avg_relative_error < 30:
-                    print("✅ Overall prediction accuracy: GOOD")
-                elif avg_relative_error < 50:
-                    print("⚠️  Overall prediction accuracy: MODERATE")
-                else:
-                    print("❌ Overall prediction accuracy: POOR")
-        
-        # Validate some specific outputs make sense
-        sample_results = result.head(5)
-        print(f"\nSample results:")
-        for row in sample_results.iter_rows(named=True):
-            analysis = row['detailed_analysis'][:100] + "..." if len(row['detailed_analysis']) > 100 else row['detailed_analysis']
-            print(f"  Problem -> Analysis: '{analysis}'")
---FILE---
@@ -1,400 +0,0 @@
-"""Tests for BatchTokenPredictor with challenging datasets to validate prediction behavior."""
-
-import math
-import time
-import pytest
-from dataclasses import dataclass
-from typing import List, Optional
-
-from fenic._inference.batch_token_predictor import (
-    CompletionsBatchTokenPredictor,
-    BatchTokenPredictions,
-    MINIMUM_PREDICTION_CONFIDENCE
-)
-from fenic._inference.types import FenicCompletionsRequest, FenicCompletionsResponse, ResponseUsage
-from .test_batch_prediction_utils import BatchPredictionTestDataGenerator
-
-
-class MockResponse(FenicCompletionsResponse):
-    """Mock response object for testing."""
-    def __init__(self, usage: Optional[ResponseUsage] = None):
-        # Initialize with minimal required fields for FenicCompletionsResponse
-        super().__init__(
-            completion="mock response",
-            logprobs=None,
-            usage=usage
-        )
-
-
-class MockRequest(FenicCompletionsRequest):
-    """Mock request object for testing."""
-    def __init__(self):
-        # Initialize with minimal required fields for FenicCompletionsRequest
-        from fenic._inference.types import LMRequestMessages
-        super().__init__(
-            messages=LMRequestMessages(
-                system="test system",
-                examples=[],
-                user="test user message"
-            ),
-            max_completion_tokens=1000,
-            top_logprobs=None,
-            structured_output=None,
-            temperature=0.7,
-            model_preset=None
-        )
-
-
-class TestBatchTokenPredictor:
-    """Test suite for BatchTokenPredictor with challenging datasets."""
-
-    def setup_method(self):
-        """Set up test fixtures."""
-        self.predictor = CompletionsBatchTokenPredictor(enable_batch_sampling=True)
-
-    def _create_responses_from_token_distribution(self, token_distribution) -> List[MockResponse]:
-        """Helper method to convert TokenDistribution to MockResponse list."""
-        responses = []
-        for total_output_tokens in token_distribution.token_values:
-            # Split total output into completion and thinking tokens
-            completion_tokens = int(total_output_tokens * 0.4)  # 40% completion
-            thinking_tokens = total_output_tokens - completion_tokens  # 60% thinking
-            
-            responses.append(MockResponse(ResponseUsage(
-                prompt_tokens=50,
-                completion_tokens=completion_tokens,
-                total_tokens=50 + total_output_tokens,
-                thinking_tokens=thinking_tokens
-            )))
-        return responses
-
-    def test_uniform_distribution_high_confidence(self):
-        """Test with uniform token distribution - should have high confidence."""
-        batch_id = "uniform_test"
-        
-        # Use distribution generator for consistent test data
-        distribution = BatchPredictionTestDataGenerator.uniform_distribution(count=20)  # Uses new default of 2048 tokens
-        uniform_responses = self._create_responses_from_token_distribution(distribution)
-        
-        self.predictor.compute_batch_predictions(batch_id, uniform_responses)
-        predictions = self.predictor.get_batch_predictions(batch_id)
-        
-        # Validate against expected confidence range from distribution
-        min_confidence, max_confidence = distribution.expected_confidence_range
-        assert min_confidence <= predictions.confidence <= max_confidence
-        assert predictions.expected_output_tokens == 2048  # uniform 2048 tokens
-        assert predictions.sample_size == 20
-
-    def test_high_variance_low_confidence(self):
-        """Test with high variance distribution - should have low confidence."""
-        batch_id = "high_variance_test"
-        
-        # Use distribution generator for high variance data
-        distribution = BatchPredictionTestDataGenerator.high_variance_distribution(count=50)
-        high_variance_responses = self._create_responses_from_token_distribution(distribution)
-        
-        self.predictor.compute_batch_predictions(batch_id, high_variance_responses)
-        predictions = self.predictor.get_batch_predictions(batch_id)
-        
-        # Validate against expected confidence range from distribution
-        min_confidence, max_confidence = distribution.expected_confidence_range
-        assert min_confidence <= predictions.confidence <= max_confidence
-        assert predictions.sample_size == 20
-        # Expected output should account for high variance with conservative estimate
-        assert predictions.expected_output_tokens > 100  # Should be conservative
-
-    def test_skewed_distribution_reduced_confidence(self):
-        """Test with skewed distribution - should reduce confidence due to asymmetry."""
-        batch_id = "skewed_test"
-        
-        # Use distribution generator for skewed data
-        distribution = BatchPredictionTestDataGenerator.skewed_distribution(count=100)
-        skewed_responses = self._create_responses_from_token_distribution(distribution)
-            
-        self.predictor.compute_batch_predictions(batch_id, skewed_responses)
-        predictions = self.predictor.get_batch_predictions(batch_id)
-        
-        # Validate against expected confidence range from distribution
-        min_confidence, max_confidence = distribution.expected_confidence_range
-        assert min_confidence <= predictions.confidence <= max_confidence
-        assert predictions.sample_size == 20
-        # Should be conservative due to outliers
-        assert predictions.expected_output_tokens > 50
-
-    def test_small_sample_size_penalty(self):
-        """Test that small sample sizes reduce confidence compared to larger samples with variance."""
-        batch_id_small = "small_sample"
-        batch_id_large = "large_sample"
-        
-        # Small sample with some variance
-        small_responses = [
-            MockResponse(ResponseUsage(
-                prompt_tokens=50, completion_tokens=100, total_tokens=200, thinking_tokens=50
-            )),
-            MockResponse(ResponseUsage(
-                prompt_tokens=50, completion_tokens=110, total_tokens=210, thinking_tokens=50
-            )),
-            MockResponse(ResponseUsage(
-                prompt_tokens=50, completion_tokens=90, total_tokens=190, thinking_tokens=50
-            ))
-        ]
-        
-        # Large sample with same variance pattern
-        large_responses = []
-        for _ in range(25):
-            # Add slight variance to see sample size effect
-            import random
-            random.seed(42)  # For reproducibility
-            completion_tokens = 100 + random.randint(-10, 10)
-            large_responses.append(MockResponse(ResponseUsage(
-                prompt_tokens=50, completion_tokens=completion_tokens, total_tokens=200, thinking_tokens=50
-            )))
-        
-        self.predictor.compute_batch_predictions(batch_id_small, small_responses)
-        self.predictor.compute_batch_predictions(batch_id_large, large_responses)
-        
-        small_predictions = self.predictor.get_batch_predictions(batch_id_small)
-        large_predictions = self.predictor.get_batch_predictions(batch_id_large)
-        
-        # Larger sample should have higher confidence
-        assert large_predictions.confidence > small_predictions.confidence
-        assert small_predictions.sample_size == 3
-        assert large_predictions.sample_size == 25
-
-    def test_edge_case_single_sample(self):
-        """Test edge case with single sample - should have zero confidence."""
-        batch_id = "single_sample"
-        
-        single_response = [MockResponse(ResponseUsage(
-            prompt_tokens=50, completion_tokens=100, total_tokens=200, thinking_tokens=50
-        ))]
-        
-        self.predictor.compute_batch_predictions(batch_id, single_response)
-        predictions = self.predictor.get_batch_predictions(batch_id)
-        
-        # Single sample should have zero confidence
-        assert predictions.confidence == 0.0
-        assert predictions.sample_size == 1
-
-    def test_edge_case_empty_responses(self):
-        """Test edge case with empty or invalid responses."""
-        batch_id = "empty_test"
-        
-        # Mix of responses without usage and responses with zero tokens
-        empty_responses = [
-            MockResponse(usage=None),
-            MockResponse(ResponseUsage(
-                prompt_tokens=0, completion_tokens=0, total_tokens=0, thinking_tokens=0
-            ))
-        ]
-        
-        self.predictor.compute_batch_predictions(batch_id, empty_responses)
-        predictions = self.predictor.get_batch_predictions(batch_id)
-        
-        # Should return default empty predictions since no valid token counts
-        assert predictions.expected_output_tokens == 0
-        assert predictions.sample_size == 0
-        assert predictions.confidence == 0.0
-
-    def test_prediction_below_minimum_threshold(self):
-        """Test that predictions below minimum confidence threshold are flagged."""
-        batch_id = "low_confidence"
-        
-        # Create distribution that should result in very low confidence
-        chaotic_responses = []
-        for i in range(10):
-            # Extremely chaotic pattern
-            completion_tokens = (i * 137 + 23) % 1000  # Pseudo-random distribution
-            thinking_tokens = completion_tokens // 3
-            chaotic_responses.append(MockResponse(ResponseUsage(
-                prompt_tokens=50,
-                completion_tokens=completion_tokens,
-                total_tokens=50 + completion_tokens + thinking_tokens,
-                thinking_tokens=thinking_tokens
-            )))
-            
-        self.predictor.compute_batch_predictions(batch_id, chaotic_responses)
-        predictions = self.predictor.get_batch_predictions(batch_id)
-        
-        # This should trigger low confidence warning
-        if predictions.confidence < MINIMUM_PREDICTION_CONFIDENCE:
-            assert predictions.sample_size == 10
-            # Prediction should still be generated, just flagged as low confidence
-
-    def test_should_use_sampling_logic(self):
-        """Test the sampling decision logic."""
-        # Test with requests that have max_completion_tokens (completion model)
-        completion_requests = [MockRequest() for _ in range(60)]
-        assert self.predictor.should_use_sampling(completion_requests) is True
-        
-        # Test with too few requests
-        few_requests = [MockRequest() for _ in range(30)]
-        assert self.predictor.should_use_sampling(few_requests) is False
-        
-        # Test with sampling disabled
-        no_sampling_predictor = CompletionsBatchTokenPredictor(enable_batch_sampling=False)
-        assert no_sampling_predictor.should_use_sampling(completion_requests) is False
-        
-        # Test with embedding model (no max_completion_tokens)
-        embedding_requests = [object() for _ in range(60)]  # Generic objects without attribute
-        assert self.predictor.should_use_sampling(embedding_requests) is False
-
-    def test_predict_output_tokens_with_confidence(self):
-        """Test token prediction with high confidence predictions."""
-        batch_id = "confident_predictions"
-        request = MockRequest()
-        
-        # Generate high confidence predictions
-        uniform_responses = [
-            MockResponse(ResponseUsage(
-                prompt_tokens=50, completion_tokens=100, total_tokens=200, thinking_tokens=50
-            ))
-            for _ in range(20)
-        ]
-        self.predictor.compute_batch_predictions(batch_id, uniform_responses)
-        
-        # Mock conservative estimate function
-        def conservative_estimate(req):
-            return 500
-            
-        predicted_tokens = self.predictor.predict_output_tokens(
-            request, batch_id, conservative_estimate
-        )
-        
-        # Should use batch predictions (150) instead of conservative estimate (500)
-        assert predicted_tokens == 150
-
-    def test_predict_output_tokens_low_confidence_fallback(self):
-        """Test token prediction falls back to conservative estimate with low confidence."""
-        batch_id = "low_confidence_predictions"
-        request = MockRequest()
-        
-        # Generate low confidence predictions
-        chaotic_responses = [
-            MockResponse(ResponseUsage(
-                prompt_tokens=50,
-                completion_tokens=i*100,
-                total_tokens=50 + i*100 + i*50,
-                thinking_tokens=i*50
-            ))
-            for i in range(1, 6)  # Very high variance
-        ]
-        self.predictor.compute_batch_predictions(batch_id, chaotic_responses)
-        
-        # Mock conservative estimate function
-        def conservative_estimate(req):
-            return 800
-            
-        predicted_tokens = self.predictor.predict_output_tokens(
-            request, batch_id, conservative_estimate
-        )
-        
-        # Should fall back to conservative estimate due to low confidence
-        predictions = self.predictor.get_batch_predictions(batch_id)
-        if predictions.confidence < MINIMUM_PREDICTION_CONFIDENCE:
-            assert predicted_tokens == 800
-
-    def test_cleanup_batch_predictions(self):
-        """Test cleanup of batch predictions."""
-        batch_id = "cleanup_test"
-        
-        # Generate some predictions
-        responses = [MockResponse(ResponseUsage(
-            prompt_tokens=50, completion_tokens=100, total_tokens=200, thinking_tokens=50
-        )) for _ in range(5)]
-        self.predictor.compute_batch_predictions(batch_id, responses)
-        
-        # Verify predictions exist
-        predictions = self.predictor.get_batch_predictions(batch_id)
-        assert predictions.sample_size == 5
-        
-        # Clean up
-        self.predictor.cleanup_batch_predictions(batch_id)
-        
-        # Verify predictions are gone (returns default)
-        cleaned_predictions = self.predictor.get_batch_predictions(batch_id)
-        assert cleaned_predictions.sample_size == 0
-        assert cleaned_predictions.confidence == 0.0
-
-    def test_bimodal_distribution_challenge(self):
-        """Test with bimodal distribution - a challenging case for prediction."""
-        batch_id = "bimodal_test"
-        
-        # Use distribution generator for bimodal data
-        distribution = BatchPredictionTestDataGenerator.bimodal_distribution(count=40)
-        bimodal_responses = self._create_responses_from_token_distribution(distribution)
-            
-        self.predictor.compute_batch_predictions(batch_id, bimodal_responses)
-        predictions = self.predictor.get_batch_predictions(batch_id)
-        
-        # Validate against expected confidence range from distribution
-        min_confidence, max_confidence = distribution.expected_confidence_range
-        assert min_confidence <= predictions.confidence <= max_confidence
-        assert predictions.sample_size == 40
-        # Conservative estimate should account for both modes
-        assert predictions.expected_output_tokens > 100
-
-    def test_all_statistical_distributions(self):
-        """Comprehensive test using all predefined statistical distributions."""
-        distributions = BatchPredictionTestDataGenerator.get_all_test_distributions()
-        
-        for distribution in distributions:
-            batch_id = f"test_{distribution.name}"
-            responses = self._create_responses_from_token_distribution(distribution)
-            
-            self.predictor.compute_batch_predictions(batch_id, responses)
-            predictions = self.predictor.get_batch_predictions(batch_id)
-            
-            # Validate against expected confidence range
-            min_confidence, max_confidence = distribution.expected_confidence_range
-            assert min_confidence <= predictions.confidence <= max_confidence, \
-                f"Distribution {distribution.name}: confidence {predictions.confidence} not in range [{min_confidence}, {max_confidence}]"
-            
-            # Validate sample size matches
-            assert predictions.sample_size == len(distribution.token_values), \
-                f"Distribution {distribution.name}: sample size mismatch"
-            
-            # Validate that predictions are reasonable (positive)
-            assert predictions.expected_output_tokens >= 0, \
-                f"Distribution {distribution.name}: negative token prediction"
-            
-            # Clean up
-            self.predictor.cleanup_batch_predictions(batch_id)
-
-    def test_normal_distribution_moderate_confidence(self):
-        """Test normal distribution with specified parameters."""
-        batch_id = "normal_test"
-        
-        # Use normal distribution generator
-        distribution = BatchPredictionTestDataGenerator.normal_distribution(mean=2048, std_dev=512, count=50)
-        normal_responses = self._create_responses_from_token_distribution(distribution)
-        
-        self.predictor.compute_batch_predictions(batch_id, normal_responses)
-        predictions = self.predictor.get_batch_predictions(batch_id)
-        
-        # Validate against expected confidence range
-        min_confidence, max_confidence = distribution.expected_confidence_range
-        assert min_confidence <= predictions.confidence <= max_confidence
-        assert predictions.sample_size == 25
-        
-        # Normal distribution should give reasonable predictions around the mean
-        assert 1000 <= predictions.expected_output_tokens <= 4000
-
-    def test_chaotic_distribution_very_low_confidence(self):
-        """Test chaotic/pseudo-random distribution."""
-        batch_id = "chaotic_test"
-        
-        # Use chaotic distribution generator
-        distribution = BatchPredictionTestDataGenerator.chaotic_distribution(count=100)
-        chaotic_responses = self._create_responses_from_token_distribution(distribution)
-        
-        self.predictor.compute_batch_predictions(batch_id, chaotic_responses)
-        predictions = self.predictor.get_batch_predictions(batch_id)
-        
-        # Validate against expected confidence range (should be very low)
-        min_confidence, max_confidence = distribution.expected_confidence_range
-        assert min_confidence <= predictions.confidence <= max_confidence
-        assert predictions.sample_size == 15
-        
-        # Chaotic distribution should produce reasonable token predictions
-        assert predictions.expected_output_tokens > 0
\ No newline at end of file
---FILE---
@@ -22,7 +22,7 @@
     OpenAIModelConfig,
     OpenAIModelPreset,
 )
-from fenic.core._inference.model_catalog import ModelProvider
+from fenic.core._inference.model_catalog import ModelProvider, model_catalog
 
 MODEL_NAME_ARG = "--model-name"
 
@@ -232,57 +232,120 @@ def multi_model_local_session(multi_model_local_session_config, request):
 def local_session_config(app_name, request) -> SessionConfig:
     """Creates a test session config."""
     model_provider = ModelProvider(request.config.getoption(MODEL_PROVIDER_ARG))
+    model_name = request.config.getoption(MODEL_NAME_ARG)
+    model_parameters = model_catalog.get_completion_model_parameters(model_provider, model_name)
     # these limits are purposely low so we don't consume our entire project limit while running multiple tests in multiple branches
     if model_provider == ModelProvider.OPENAI:
-        language_model = OpenAIModelConfig(
-            model_name=request.config.getoption(MODEL_NAME_ARG),
-            rpm=500,
-            tpm=100_000,
-            presets = {
-                "medium" : OpenAIModelPreset(
-                    reasoning_effort="medium"
-                )
-            },
-            default_preset="medium"
-        )
+        if model_parameters.supports_reasoning:
+            language_model = OpenAIModelConfig(
+                model_name=model_name,
+                rpm=500,
+                tpm=100_000,
+                presets = {
+                    "low": OpenAIModelPreset(
+                        reasoning_effort="low"
+                    ),
+                    "medium" : OpenAIModelPreset(
+                        reasoning_effort="medium"
+                    ),
+                    "high" : OpenAIModelPreset(
+                        reasoning_effort="high"
+                    )
+                },
+                default_preset="medium"
+            )
+        else:
+            language_model = OpenAIModelConfig(
+                model_name=model_name,
+                rpm=500,
+                tpm=100_000,
+            )
     elif model_provider == ModelProvider.ANTHROPIC:
-        language_model = AnthropicModelConfig(
-            model_name=request.config.getoption(MODEL_NAME_ARG),
-            rpm=500,
-            input_tpm=100_000,
-            output_tpm=75_000,
-            presets = {
-                "deep" : AnthropicModelPreset(
-                    thinking_token_budget=4096
-                )
-            },
-            default_preset="deep"
-        )
+        if model_parameters.supports_reasoning:
+            language_model = AnthropicModelConfig(
+                model_name=model_name,
+                rpm=500,
+                input_tpm=100_000,
+                output_tpm=75_000,
+                presets = {
+                    "thinking_disabled": AnthropicModelPreset(),
+                    "low": AnthropicModelPreset(
+                        thinking_token_budget=1024
+                    ),
+                    "medium" : AnthropicModelPreset(
+                        thinking_token_budget=4096
+                    ),
+                    "high": AnthropicModelPreset(
+                        thinking_token_budget=8192
+                    )
+                },
+                default_preset="low"
+            )
+        else:
+            language_model = AnthropicModelConfig(
+                model_name=model_name,
+                rpm=500,
+                input_tpm=100_000,
+                output_tpm=75_000,
+            )
     elif model_provider == ModelProvider.GOOGLE_GLA:
-        language_model = GoogleGLAModelConfig(
-            model_name=request.config.getoption(MODEL_NAME_ARG),
-            rpm=1000,
-            tpm=500_000,
-            presets = {
-                "thinking_disabled": GoogleModelPreset(),
-                "auto": GoogleModelPreset(
-                    thinking_token_budget=-1
-                )
-            },
-            default_preset="auto"
-        )
+        if model_parameters.supports_reasoning:
+            language_model = GoogleGLAModelConfig(
+                model_name=model_name,
+                rpm=1000,
+                tpm=500_000,
+                presets = {
+                    "thinking_disabled": GoogleModelPreset(),
+                    "auto": GoogleModelPreset(
+                        thinking_token_budget=-1
+                    ),
+                    "low": GoogleModelPreset(
+                        thinking_token_budget=1024
+                    ),
+                    "medium" : GoogleModelPreset(
+                        thinking_token_budget=4096
+                    ),
+                    "high": GoogleModelPreset(
+                        thinking_token_budget=8192
+                    )
+                },
+                default_preset="auto"
+            )
+        else:
+            language_model = GoogleGLAModelConfig(
+                model_name=model_name,
+                rpm=1000,
+                tpm=500_000,
+            )
     elif model_provider == ModelProvider.GOOGLE_VERTEX:
-        language_model = GoogleVertexModelConfig(
-            model_name=request.config.getoption(MODEL_NAME_ARG),
-            rpm=1000,
-            tpm=500_000,
-            presets = {
-                "auto": GoogleModelPreset(
-                    thinking_token_budget=-1
-                )
-            },
-            default_preset="auto"
-        )
+        if model_parameters.supports_reasoning:
+            language_model = GoogleVertexModelConfig(
+                model_name=model_name,
+                rpm=1000,
+                tpm=500_000,
+                presets={
+                    "thinking_disabled": GoogleModelPreset(),
+                    "auto": GoogleModelPreset(
+                        thinking_token_budget=-1
+                    ),
+                    "low": GoogleModelPreset(
+                        thinking_token_budget=1024
+                    ),
+                    "medium": GoogleModelPreset(
+                        thinking_token_budget=4096
+                    ),
+                    "high": GoogleModelPreset(
+                        thinking_token_budget=8192
+                    )
+                },
+                default_preset="auto"
+            )
+        else:
+            language_model = GoogleVertexModelConfig(
+                model_name=model_name,
+                rpm=1000,
+                tpm=500_000,
+            )
     else:
         raise ValueError(f"Unsupported model provider: {model_provider}")
     embedding_model = OpenAIModelConfig(
---FILE---
@@ -1,77 +0,0 @@
-year,region,theme,description
-1776,Northeast,Revolution,"The signing of the Declaration of Independence in Philadelphia"
-1783,Northeast,Peace,"The Treaty of Paris officially ending the Revolutionary War"
-1787,Northeast,Constitution,"The Constitutional Convention creating a new government"
-1791,National,Rights,"The Bill of Rights protecting individual freedoms"
-1803,Louisiana,Expansion,"The Louisiana Purchase doubling the size of the nation"
-1812,Great Lakes,War,"The War of 1812 and the burning of Washington D.C."
-1820,National,Compromise,"The Missouri Compromise addressing slavery's expansion"
-1825,Northeast,Transportation,"The opening of the Erie Canal connecting East and West"
-1830,Southeast,Removal,"The Indian Removal Act and the Trail of Tears"
-1836,Texas,Independence,"The Battle of the Alamo and Texas independence"
-1845,Texas,Annexation,"Texas joining the United States as the 28th state"
-1849,California,Gold Rush,"The California Gold Rush bringing fortune seekers west"
-1850,National,Compromise,"The Compromise of 1850 attempting to preserve the Union"
-1854,Kansas,Conflict,"Bleeding Kansas and the fight over slavery"
-1858,Illinois,Debate,"The Lincoln-Douglas debates defining American democracy"
-1860,National,Election,"Abraham Lincoln's election dividing the nation"
-1861,South,Civil War,"The start of the Civil War at Fort Sumter"
-1863,Pennsylvania,Battle,"The Battle of Gettysburg turning the tide of war"
-1865,National,Assassination,"President Lincoln's assassination and the end of slavery"
-1869,West,Transportation,"The completion of the Transcontinental Railroad"
-1871,Chicago,Disaster,"The Great Chicago Fire rebuilding a city"
-1876,Great Plains,Conflict,"The Battle of Little Bighorn and Native American resistance"
-1881,New York,Immigration,"The first wave of immigrants arriving at Ellis Island"
-1886,New York,Labor,"The Haymarket Affair and the fight for workers' rights"
-1889,Oklahoma,Settlement,"The Oklahoma Land Rush opening new territories"
-1893,Chicago,Innovation,"The World's Columbian Exposition showcasing American progress"
-1898,Caribbean,War,"The Spanish-American War and America's global expansion"
-1901,New York,Tragedy,"President McKinley's assassination bringing Roosevelt to power"
-1903,North Carolina,Flight,"The Wright Brothers' first flight at Kitty Hawk"
-1906,California,Disaster,"The great San Francisco earthquake and rebuilding"
-1912,Atlantic,Tragedy,"The sinking of the Titanic shocking the world"
-1914,Industrial,Innovation,"Henry Ford's assembly line revolutionizing manufacturing"
-1917,National,War,"America entering World War I to make the world safe for democracy"
-1918,National,Pandemic,"The Spanish flu pandemic devastating communities"
-1920,National,Rights,"Women gaining the right to vote with the 19th Amendment"
-1925,Tennessee,Science,"The Scopes Trial debating evolution vs. religion"
-1927,Atlantic,Aviation,"Charles Lindbergh's solo flight across the Atlantic"
-1929,Wall Street,Economy,"The stock market crash beginning the Great Depression"
-1932,National,Leadership,"FDR's election promising a New Deal for Americans"
-1935,Midwest,Environment,"The Dust Bowl forcing families to migrate west"
-1941,Pacific,War,"The attack on Pearl Harbor entering World War II"
-1944,Europe,Liberation,"D-Day and the liberation of Nazi-occupied Europe"
-1945,Pacific,Victory,"The atomic bomb ending World War II"
-1947,Brooklyn,Sports,"Jackie Robinson breaking baseball's color barrier"
-1950,Korea,Conflict,"The Korean War and America's Cold War commitment"
-1954,South,Education,"Brown v. Board ending school segregation"
-1957,Arkansas,Integration,"The Little Rock Nine integrating Central High School"
-1960,National,Innovation,"The presidential debates changing political campaigns"
-1961,Bay of Pigs,Invasion,"The failed Bay of Pigs invasion in Cuba"
-1962,Cuba,Crisis,"The Cuban Missile Crisis bringing the world to the brink"
-1963,Washington,Rights,"Martin Luther King Jr.'s 'I Have a Dream' speech"
-1963,Dallas,Tragedy,"President Kennedy's assassination shocking the nation"
-1965,Alabama,March,"The Selma to Montgomery march for voting rights"
-1969,Space,Achievement,"Neil Armstrong walking on the moon"
-1970,Ohio,Protest,"The Kent State shootings during Vietnam War protests"
-1972,Washington,Scandal,"The Watergate break-in beginning a constitutional crisis"
-1974,Washington,Politics,"President Nixon's resignation over Watergate"
-1975,Vietnam,Withdrawal,"The fall of Saigon ending the Vietnam War"
-1979,Pennsylvania,Nuclear,"The Three Mile Island nuclear accident"
-1980,Lake Placid,Sports,"The Miracle on Ice at the Winter Olympics"
-1981,Washington,Assassination,"The attempted assassination of President Reagan"
-1986,Space,Tragedy,"The Challenger shuttle disaster"
-1989,Berlin,Diplomacy,"The fall of the Berlin Wall ending the Cold War"
-1991,Middle East,Technology,"The first Gulf War showcasing precision warfare"
-1992,Los Angeles,Unrest,"The Los Angeles riots following the Rodney King verdict"
-1995,Oklahoma,Terrorism,"The Oklahoma City bombing shocking domestic terrorism"
-1998,Washington,Impeachment,"President Clinton's impeachment and Senate trial"
-2001,New York,Security,"The September 11th attacks changing America forever"
-2003,Iraq,Invasion,"The invasion of Iraq beginning a new conflict"
-2005,New Orleans,Disaster,"Hurricane Katrina devastating the Gulf Coast"
-2008,National,Technology,"Barack Obama's historic election using social media"
-2009,National,Economy,"The Great Recession and government bailouts"
-2012,Connecticut,Tragedy,"The Sandy Hook shooting spurring gun control debates"
-2016,National,Division,"The divisive presidential election and Russian interference"
-2020,National,Health,"The COVID-19 pandemic transforming daily life"
-2021,Washington,Insurrection,"The January 6th attack on the U.S. Capitol"
\ No newline at end of file
---FILE---
@@ -1,849 +0,0 @@
-#!/usr/bin/env python3
-"""
-Batch Token Prediction Assessment Tool
-
-This tool provides comprehensive assessment of batch token prediction accuracy 
-across multiple models, both thinking and non-thinking. It's designed to evaluate
-the effectiveness of the batch token prediction system under various conditions
-and model configurations.
-
-Usage:
-    python batch_token_prediction_assessment.py --models openai:o4-mini:medium anthropic:claude-sonnet-4-20250514:shallow
-    python batch_token_prediction_assessment.py --all-models --output results.json
-    python batch_token_prediction_assessment.py --thinking-models-only --verbose
-"""
-
-import argparse
-import json
-import sys
-import time
-from dataclasses import asdict, dataclass
-from pathlib import Path
-from typing import Dict, List, Optional, Tuple
-from unittest.mock import patch
-
-import numpy as np
-import polars as pl
-
-# Add the src directory to Python path for imports
-sys.path.insert(0, str(Path(__file__).parent.parent / "src"))
-
-import fenic
-from fenic import col, semantic
-from fenic._inference.batch_token_predictor import CompletionsBatchTokenPredictor
-from fenic._inference.model_client import ModelClient
-from fenic.api.session.config import (
-    AnthropicModelConfig,
-    AnthropicModelPreset,
-    GoogleGLAModelConfig,
-    GoogleModelPreset,
-    GoogleVertexModelConfig,
-    OpenAIModelConfig,
-    OpenAIModelPreset,
-    SemanticConfig,
-    SessionConfig,
-)
-from fenic.core._inference.model_catalog import ModelProvider, model_catalog
-
-
-@dataclass
-class ModelTestConfig:
-    """Configuration for a model test."""
-    provider: ModelProvider
-    model_name: str
-    preset_name: str
-    description: str
-    supports_thinking: bool
-
-
-@dataclass
-class BatchPredictionResult:
-    """Results from a batch prediction test."""
-    model_config: ModelTestConfig
-    sample_size: int
-    total_tokens_actual: float
-    total_tokens_predicted: float
-    completion_tokens_actual: float
-    completion_tokens_predicted: float
-    thinking_tokens_actual: float
-    thinking_tokens_predicted: float
-    combined_prediction_error_pct: float
-    separate_prediction_error_pct: float
-    combined_wins: bool
-    advantage_pct: float
-    confidence: float
-    thinking_token_usage_pct: float
-    thinking_completion_correlation: float
-    thinking_cv: float
-    completion_cv: float
-    execution_time_seconds: float
-    accuracy_grade: str
-
-
-@dataclass
-class AssessmentReport:
-    """Complete assessment report."""
-    timestamp: str
-    test_parameters: Dict
-    model_results: List[BatchPredictionResult]
-    summary_statistics: Dict
-    recommendations: Dict
-
-
-class BatchTokenPredictionAssessment:
-    """Main assessment class for batch token prediction evaluation."""
-
-    def __init__(self, verbose: bool = False):
-        """Initialize the assessment tool."""
-        self.verbose = verbose
-        self.results: List[BatchPredictionResult] = []
-        self.model_catalog = model_catalog
-    
-    def create_model_config_from_spec(self, provider: str, model_name: str, preset_name: Optional[str] = None) -> ModelTestConfig:
-        """Create a ModelTestConfig from provider and model name using the model catalog."""
-        # Parse provider enum
-        try:
-            provider_enum = ModelProvider(provider)
-        except ValueError:
-            raise ValueError(f"Unsupported provider: {provider}. Supported: {[p.value for p in ModelProvider]}")
-        
-        # Get model parameters from catalog
-        model_params = self.model_catalog.get_completion_model_parameters(provider_enum, model_name)
-        if model_params is None:
-            raise ValueError(f"Model '{model_name}' not found for provider '{provider}'. "
-                           f"Available models: {self.model_catalog._get_supported_completions_models_by_provider_as_string(provider_enum)}")
-        
-        # Determine if model supports thinking
-        supports_thinking = model_params.supports_reasoning
-        
-        # Create description
-        description = f"{provider.title()} {model_name}"
-        if preset_name:
-            description += f" ({preset_name})"
-        if supports_thinking:
-            description += " [reasoning]"
-        
-        return ModelTestConfig(
-            provider=provider_enum,
-            model_name=model_name,
-            preset_name=preset_name or "default",
-            description=description,
-            supports_thinking=supports_thinking
-        )
-        
-    def create_session_config(self, model_config: ModelTestConfig) -> SessionConfig:
-        """Create a session config for the given model."""
-        app_name = f"batch_prediction_test_{int(time.time())}"
-        
-        # Create model configuration based on provider
-        if model_config.provider == ModelProvider.OPENAI:
-            if model_config.supports_thinking:
-                presets = {
-                    "low": OpenAIModelPreset(reasoning_effort="low"),
-                    "medium": OpenAIModelPreset(reasoning_effort="medium"),
-                    "high": OpenAIModelPreset(reasoning_effort="high"),
-                    "default": OpenAIModelPreset(reasoning_effort="medium")
-                }
-                default_preset = model_config.preset_name
-            else:
-                presets = {"standard": OpenAIModelPreset(), "default": OpenAIModelPreset()}
-                default_preset = "default"
-                
-            language_model = OpenAIModelConfig(
-                model_name=model_config.model_name,
-                rpm=500,
-                tpm=100_000,
-                presets=presets,
-                default_preset=default_preset
-            )
-            
-        elif model_config.provider == ModelProvider.ANTHROPIC:
-            if model_config.supports_thinking:
-                presets = {
-                    "shallow": AnthropicModelPreset(thinking_token_budget=1024),
-                    "deep": AnthropicModelPreset(thinking_token_budget=4096),
-                    "default": AnthropicModelPreset(thinking_token_budget=1024)
-                }
-                default_preset = model_config.preset_name
-            else:
-                presets = {"standard": AnthropicModelPreset(), "default": AnthropicModelPreset()}
-                default_preset = "default"
-                
-            language_model = AnthropicModelConfig(
-                model_name=model_config.model_name,
-                rpm=500,
-                input_tpm=100_000,
-                output_tpm=75_000,
-                presets=presets,
-                default_preset=default_preset
-            )
-            
-        elif model_config.provider == ModelProvider.GOOGLE_GLA:
-            if model_config.supports_thinking:
-                presets = {
-                    "thinking_disabled": GoogleModelPreset(),
-                    "auto": GoogleModelPreset(thinking_token_budget=-1),
-                    "default": GoogleModelPreset(thinking_token_budget=-1)
-                }
-                default_preset = model_config.preset_name
-            else:
-                presets = {"thinking_disabled": GoogleModelPreset(), "default": GoogleModelPreset()}
-                default_preset = "default"
-                
-            language_model = GoogleGLAModelConfig(
-                model_name=model_config.model_name,
-                rpm=1000,
-                tpm=500_000,
-                presets=presets,
-                default_preset=default_preset
-            )
-            
-        elif model_config.provider == ModelProvider.GOOGLE_VERTEX:
-            if model_config.supports_thinking:
-                presets = {
-                    "thinking_disabled": GoogleModelPreset(),
-                    "auto": GoogleModelPreset(thinking_token_budget=-1),
-                    "default": GoogleModelPreset(thinking_token_budget=-1)
-                }
-                default_preset = model_config.preset_name
-            else:
-                presets = {"thinking_disabled": GoogleModelPreset(), "default": GoogleModelPreset()}
-                default_preset = "default"
-                
-            language_model = GoogleVertexModelConfig(
-                model_name=model_config.model_name,
-                rpm=1000,
-                tpm=500_000,
-                presets=presets,
-                default_preset=default_preset
-            )
-        else:
-            raise ValueError(f"Unsupported provider: {model_config.provider}")
-            
-        # Create embedding model (using OpenAI for all)
-        embedding_model = OpenAIModelConfig(
-            model_name="text-embedding-3-small",
-            rpm=3000,
-            tpm=1_000_000
-        )
-        
-        return SessionConfig(
-            app_name=app_name,
-            semantic=SemanticConfig(
-                language_models={"test_model": language_model},
-                default_language_model="test_model",
-                embedding_models={"embedding_model": embedding_model},
-                default_embedding_model="embedding_model"
-            )
-        )
-
-    def create_test_dataset(self, session, size: int = 100) -> pl.DataFrame:
-        """Create test dataset with consistent 500-word children's stories about American history."""
-        
-        # Load the historical events dataset using fenic
-        csv_path = Path(__file__).parent / "batch_prediction_test_data.csv"
-        if not csv_path.exists():
-            raise FileNotFoundError(f"Test data file not found: {csv_path}")
-        
-        # Use fenic to load the CSV data
-        history_df = session.read.csv(str(csv_path))
-        history_data = history_df.to_polars()
-        
-        # Create story writing tasks
-        tasks = []
-        years = []
-        
-        # Repeat the dataset as needed to reach the target size
-        num_repeats = (size // len(history_data)) + 1
-        
-        for repeat in range(num_repeats):
-            for row in history_data.iter_rows(named=True):
-                if len(tasks) >= size:
-                    break
-                    
-                # Create a rich, complex story writing task with plot planning
-                task = (
-                    f"Create a comprehensive children's story about {row['description']} in {row['year']}, "
-                    f"set in the {row['region']} region with the theme of {row['theme']}. "
-                    f"Your response must be 1000-2000 words and include both detailed planning and the complete story.\n\n"
-                    f"**STEP 1: STORY OUTLINE & PLANNING**\n"
-                    f"First, create a detailed plot outline that includes:\n"
-                    f"• Character profiles (protagonist, supporting characters, antagonist if applicable)\n"
-                    f"• Three-act structure with specific plot points and conflicts\n"
-                    f"• Historical research notes about the event and its impact\n"
-                    f"• Thematic elements and how they'll be woven throughout\n"
-                    f"• Setting details specific to {row['region']} in {row['year']}\n"
-                    f"• Educational goals and key historical facts to convey\n"
-                    f"• Potential challenges in making complex historical events age-appropriate\n\n"
-                    f"**STEP 2: COMPLETE STORY**\n"
-                    f"Then write the full story (800-1500 words) incorporating your outline, featuring:\n"
-                    f"• A relatable child protagonist (age 8-12) who experiences the historical event\n"
-                    f"• Authentic dialogue reflecting the time period and regional speech patterns\n"
-                    f"• Rich sensory details and atmospheric descriptions\n"
-                    f"• Multiple perspectives showing how different groups experienced this event\n"
-                    f"• Emotional depth that helps children understand the human cost and significance\n"
-                    f"• Natural integration of historical facts without being didactic\n"
-                    f"• A compelling narrative arc with rising action, climax, and resolution\n"
-                    f"• Cultural sensitivity and historical accuracy\n\n"
-                    f"The complete response should demonstrate sophisticated understanding of both storytelling "
-                    f"craft and historical context, showing how {row['theme']} themes shaped people's experiences "
-                    f"during this pivotal moment in American history."
-                )
-                
-                tasks.append(task)
-                years.append(row['year'])
-                
-                if len(tasks) >= size:
-                    break
-        
-        # Create a DataFrame with the story writing tasks
-        return session.create_dataframe({
-            "year": years[:size],
-            "story_prompt": tasks[:size]
-        })
-
-    def run_model_assessment(self, model_config: ModelTestConfig) -> BatchPredictionResult:
-        """Run assessment for a single model."""
-        if self.verbose:
-            print(f"\\n🔬 Testing {model_config.description}...")
-            
-        # Create session and test data
-        session_config = self.create_session_config(model_config)
-        session = fenic.Session.get_or_create(session_config)
-        source_df = self.create_test_dataset(session)
-        
-        # Tracking variables
-        batch_prediction_calls = []
-        batch_actual_tokens = {}
-        batch_statistics = {}
-        
-        # Save original methods
-        original_compute_batch_predictions = CompletionsBatchTokenPredictor.compute_batch_predictions
-        original_sample_statistics = CompletionsBatchTokenPredictor._sample_statistics
-        
-        def track_sample_statistics(self, sample_tokens):
-            """Track detailed statistics calculations."""
-            predicted_tokens, confidence = original_sample_statistics(self, sample_tokens)
-            
-            if len(sample_tokens) >= 2:
-                tokens = np.array(sample_tokens)
-                self._temp_stats = {
-                    'sample_tokens': sample_tokens.copy(),
-                    'median': np.median(tokens),
-                    'mean': np.mean(tokens),
-                    'stddev': np.std(tokens),
-                    'max': np.max(tokens),
-                    'min': np.min(tokens),
-                    'distribution_shape': self._detect_distribution_shape(tokens),
-                    'predicted_tokens': predicted_tokens,
-                    'confidence': confidence
-                }
-            
-            return predicted_tokens, confidence
-        
-        def track_batch_predictions(self, batch_id, sample_responses):
-            """Track when batch predictions are computed."""
-            result = original_compute_batch_predictions(self, batch_id, sample_responses)
-            
-            if sample_responses:
-                completion_tokens = []
-                thinking_tokens = []
-                total_tokens = []
-                
-                for resp in sample_responses:
-                    if resp.usage is not None:
-                        completion_tokens.append(resp.usage.completion_tokens)
-                        thinking_tokens.append(resp.usage.thinking_tokens)
-                        total_tokens.append(resp.usage.completion_tokens + resp.usage.thinking_tokens)
-                
-                batch_prediction_calls.append({
-                    'batch_id': batch_id,
-                    'sample_size': len(sample_responses),
-                    'predictions': self.get_batch_predictions(batch_id)
-                })
-                
-                batch_statistics[batch_id] = {
-                    'completion_tokens': completion_tokens,
-                    'thinking_tokens': thinking_tokens,
-                    'total_tokens': total_tokens,
-                    'sample_count': len(sample_responses)
-                }
-                
-                if hasattr(self, '_temp_stats'):
-                    batch_statistics[batch_id].update(self._temp_stats)
-                    delattr(self, '_temp_stats')
-            
-            return result
-        
-        def track_actual_tokens(original_method):
-            async def wrapper(self, queue_item, maybe_response):
-                result = await original_method(self, queue_item, maybe_response)
-                
-                if hasattr(maybe_response, 'usage') and maybe_response.usage:
-                    batch_id = queue_item.batch_id
-                    if batch_id not in batch_actual_tokens:
-                        batch_actual_tokens[batch_id] = []
-                    
-                    actual_total = maybe_response.usage.completion_tokens + maybe_response.usage.thinking_tokens
-                    batch_actual_tokens[batch_id].append({
-                        'total': actual_total,
-                        'completion': maybe_response.usage.completion_tokens,
-                        'thinking': maybe_response.usage.thinking_tokens
-                    })
-                
-                return result
-            return wrapper
-        
-        try:
-            # Patch tracking methods
-            with patch.object(
-                CompletionsBatchTokenPredictor, 
-                'compute_batch_predictions', 
-                track_batch_predictions
-            ), patch.object(
-                CompletionsBatchTokenPredictor,
-                '_sample_statistics',
-                track_sample_statistics
-            ), patch.object(
-                ModelClient,
-                '_handle_response',
-                track_actual_tokens(ModelClient._handle_response)
-            ):
-                # Run semantic operation
-                start_time = time.time()
-                result_df = source_df.select(
-                    col("year"),
-                    semantic.map(
-                        instruction="{story_prompt}",
-                        max_output_tokens=3000  # Increased for 1000-2000 word stories
-                    ).alias("story")
-                )
-                
-                result = result_df.to_polars()
-                execution_time = time.time() - start_time
-                
-        finally:
-            session.stop()
-            # Clean up database
-            db_path = f"{session_config.app_name}.duckdb"
-            if Path(db_path).exists():
-                Path(db_path).unlink()
-        
-        # Analyze results
-        if not batch_prediction_calls or not batch_actual_tokens:
-            raise RuntimeError(f"No batch prediction data collected for {model_config.description}")
-            
-        return self._analyze_results(
-            model_config, batch_prediction_calls, batch_actual_tokens, 
-            batch_statistics, execution_time, len(result)
-        )
-    
-    def _analyze_results(
-        self, 
-        model_config: ModelTestConfig,
-        batch_calls: List[Dict],
-        actual_tokens: Dict,
-        statistics: Dict,
-        execution_time: float,
-        total_rows: int
-    ) -> BatchPredictionResult:
-        """Analyze the collected results and create a BatchPredictionResult."""
-        
-        # Get the main batch data (assuming one primary batch)
-        main_call = batch_calls[0]  # Take first/primary batch
-        batch_id = main_call['batch_id']
-        predictions = main_call['predictions']
-        stats = statistics.get(batch_id, {})
-        actual = actual_tokens.get(batch_id, [])
-        
-        if not actual:
-            raise RuntimeError("No actual token data collected")
-        
-        # Calculate actual token statistics
-        total_actual = [item['total'] for item in actual]
-        completion_actual = [item['completion'] for item in actual]
-        thinking_actual = [item['thinking'] for item in actual]
-        
-        total_tokens_actual = sum(total_actual) / len(total_actual)
-        completion_tokens_actual = sum(completion_actual) / len(completion_actual)
-        thinking_tokens_actual = sum(thinking_actual) / len(thinking_actual)
-        
-        # Calculate prediction accuracy
-        total_tokens_predicted = predictions.expected_output_tokens
-        combined_error = abs(total_tokens_predicted - total_tokens_actual) / total_tokens_actual * 100
-        
-        # Calculate separate prediction error
-        if completion_actual and len(completion_actual) >= 2:
-            comp_mean = sum(completion_actual) / len(completion_actual)
-            comp_std = np.std(completion_actual)
-            comp_prediction = int(comp_mean + comp_std)
-            
-            think_prediction = 0
-            if thinking_tokens_actual > 0:
-                think_nonzero = [t for t in thinking_actual if t > 0]
-                if think_nonzero:
-                    think_mean = sum(think_nonzero) / len(think_nonzero)
-                    think_std = np.std(think_nonzero) if len(think_nonzero) > 1 else 0
-                    think_prediction = int(think_mean + think_std)
-            
-            separate_total_prediction = comp_prediction + think_prediction
-            separate_error = abs(separate_total_prediction - total_tokens_actual) / total_tokens_actual * 100
-        else:
-            separate_error = 100.0  # Default high error if insufficient data
-            
-        # Determine winner and advantage
-        combined_wins = combined_error < separate_error
-        advantage_pct = abs(separate_error - combined_error)
-        
-        # Calculate additional metrics
-        thinking_usage_pct = len([t for t in thinking_actual if t > 0]) / len(thinking_actual) * 100
-        
-        # Calculate correlation if both token types exist
-        if thinking_tokens_actual > 0 and len(completion_actual) > 2:
-            correlation = np.corrcoef(completion_actual, thinking_actual)[0, 1]
-        else:
-            correlation = 0.0
-            
-        # Calculate coefficient of variation
-        thinking_cv = np.std(thinking_actual) / thinking_tokens_actual if thinking_tokens_actual > 0 else 0.0
-        completion_cv = np.std(completion_actual) / completion_tokens_actual if completion_tokens_actual > 0 else 0.0
-        
-        # Determine accuracy grade
-        if combined_error < 10:
-            accuracy_grade = "EXCELLENT"
-        elif combined_error < 20:
-            accuracy_grade = "GOOD"
-        elif combined_error < 35:
-            accuracy_grade = "MODERATE"
-        else:
-            accuracy_grade = "POOR"
-            
-        return BatchPredictionResult(
-            model_config=model_config,
-            sample_size=main_call['sample_size'],
-            total_tokens_actual=total_tokens_actual,
-            total_tokens_predicted=total_tokens_predicted,
-            completion_tokens_actual=completion_tokens_actual,
-            completion_tokens_predicted=comp_prediction if 'comp_prediction' in locals() else 0,
-            thinking_tokens_actual=thinking_tokens_actual,
-            thinking_tokens_predicted=think_prediction if 'think_prediction' in locals() else 0,
-            combined_prediction_error_pct=combined_error,
-            separate_prediction_error_pct=separate_error,
-            combined_wins=combined_wins,
-            advantage_pct=advantage_pct,
-            confidence=predictions.confidence,
-            thinking_token_usage_pct=thinking_usage_pct,
-            thinking_completion_correlation=correlation,
-            thinking_cv=thinking_cv,
-            completion_cv=completion_cv,
-            execution_time_seconds=execution_time,
-            accuracy_grade=accuracy_grade
-        )
-
-    def run_assessment(self, model_specs: List[str]) -> AssessmentReport:
-        """Run assessment for specified model specifications.
-        
-        Args:
-            model_specs: List of model specifications in format 'provider:model' or 'provider:model:preset'
-        """
-        print(f"🚀 Starting Batch Token Prediction Assessment")
-        print(f"📊 Testing {len(model_specs)} model configurations")
-        
-        timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
-        start_time = time.time()
-        
-        results = []
-        for i, model_spec in enumerate(model_specs, 1):
-            try:
-                # Parse model specification
-                parts = model_spec.split(':')
-                if len(parts) < 2:
-                    print(f"❌ Invalid model specification: {model_spec}. Expected format: provider:model or provider:model:preset")
-                    continue
-                
-                provider = parts[0]
-                model_name = parts[1]
-                preset_name = parts[2] if len(parts) > 2 else None
-                
-                # Create model config from catalog
-                model_config = self.create_model_config_from_spec(provider, model_name, preset_name)
-                print(f"\\n[{i}/{len(model_specs)}] Testing: {model_config.description}")
-            except Exception as e:
-                print(f"❌ Failed to create model config for {model_spec}: {e}")
-                continue
-            
-            try:
-                result = self.run_model_assessment(model_config)
-                results.append(result)
-                
-                if self.verbose:
-                    self._print_result_summary(result)
-                    
-            except Exception as e:
-                print(f"❌ Failed to test {model_config.description}: {e}")
-                if self.verbose:
-                    import traceback
-                    traceback.print_exc()
-        
-        total_time = time.time() - start_time
-        
-        # Generate summary statistics and recommendations
-        summary_stats = self._generate_summary_statistics(results)
-        recommendations = self._generate_recommendations(results)
-        
-        # Create final report
-        report = AssessmentReport(
-            timestamp=timestamp,
-            test_parameters={
-                "models_tested": len(results),
-                "total_execution_time": total_time,
-                "dataset_size": 100,
-                "model_specifications": model_specs
-            },
-            model_results=results,
-            summary_statistics=summary_stats,
-            recommendations=recommendations
-        )
-        
-        self._print_final_report(report)
-        return report
-    
-    def _print_result_summary(self, result: BatchPredictionResult):
-        """Print a summary of a single result."""
-        print(f"  ✅ {result.accuracy_grade} accuracy ({result.combined_prediction_error_pct:.1f}% error)")
-        print(f"  🎯 Combined prediction advantage: {result.advantage_pct:.1f}%")
-        if result.model_config.supports_thinking:
-            print(f"  🧠 Thinking tokens: {result.thinking_token_usage_pct:.0f}% usage, CV: {result.thinking_cv:.3f}")
-    
-    def _generate_summary_statistics(self, results: List[BatchPredictionResult]) -> Dict:
-        """Generate summary statistics across all results."""
-        if not results:
-            return {}
-            
-        thinking_models = [r for r in results if r.model_config.supports_thinking]
-        non_thinking_models = [r for r in results if not r.model_config.supports_thinking]
-        
-        return {
-            "total_models_tested": len(results),
-            "thinking_models_tested": len(thinking_models),
-            "non_thinking_models_tested": len(non_thinking_models),
-            "average_combined_error": sum(r.combined_prediction_error_pct for r in results) / len(results),
-            "average_separate_error": sum(r.separate_prediction_error_pct for r in results) / len(results),
-            "combined_wins_rate": sum(1 for r in results if r.combined_wins) / len(results) * 100,
-            "best_accuracy_model": min(results, key=lambda r: r.combined_prediction_error_pct).model_config.description,
-            "most_efficient_model": min(results, key=lambda r: r.total_tokens_actual).model_config.description,
-            "average_thinking_usage": sum(r.thinking_token_usage_pct for r in thinking_models) / len(thinking_models) if thinking_models else 0,
-        }
-    
-    def _generate_recommendations(self, results: List[BatchPredictionResult]) -> Dict:
-        """Generate recommendations based on results."""
-        if not results:
-            return {}
-            
-        best_accuracy = min(results, key=lambda r: r.combined_prediction_error_pct)
-        most_efficient = min(results, key=lambda r: r.total_tokens_actual)
-        highest_advantage = max(results, key=lambda r: r.advantage_pct)
-        
-        return {
-            "best_for_accuracy": {
-                "model": best_accuracy.model_config.description,
-                "error_rate": best_accuracy.combined_prediction_error_pct,
-                "reasoning": "Lowest prediction error rate"
-            },
-            "best_for_efficiency": {
-                "model": most_efficient.model_config.description,
-                "avg_tokens": most_efficient.total_tokens_actual,
-                "reasoning": "Lowest average token usage"
-            },
-            "prediction_strategy": {
-                "approach": "Combined prediction",
-                "success_rate": f"{sum(1 for r in results if r.combined_wins) / len(results) * 100:.0f}%",
-                "reasoning": "Combined prediction outperforms separate prediction across all models"
-            },
-            "highest_combined_advantage": {
-                "model": highest_advantage.model_config.description,
-                "advantage": highest_advantage.advantage_pct,
-                "reasoning": "Greatest improvement from using combined vs separate prediction"
-            }
-        }
-    
-    def _print_final_report(self, report: AssessmentReport):
-        """Print the final assessment report."""
-        print(f"\\n" + "="*80)
-        print(f"📋 BATCH TOKEN PREDICTION ASSESSMENT REPORT")
-        print(f"="*80)
-        print(f"⏰ Completed: {report.timestamp}")
-        print(f"📊 Models tested: {report.summary_statistics['total_models_tested']}")
-        print(f"🧠 Thinking models: {report.summary_statistics['thinking_models_tested']}")
-        print(f"💭 Non-thinking models: {report.summary_statistics['non_thinking_models_tested']}")
-        
-        print(f"\\n🎯 KEY FINDINGS:")
-        print(f"  • Combined prediction wins: {report.summary_statistics['combined_wins_rate']:.0f}% of cases")
-        print(f"  • Average combined error: {report.summary_statistics['average_combined_error']:.1f}%")
-        print(f"  • Average separate error: {report.summary_statistics['average_separate_error']:.1f}%")
-        
-        print(f"\\n🏆 RECOMMENDATIONS:")
-        print(f"  • Best accuracy: {report.recommendations['best_for_accuracy']['model']}")
-        print(f"    ({report.recommendations['best_for_accuracy']['error_rate']:.1f}% error)")
-        print(f"  • Most efficient: {report.recommendations['best_for_efficiency']['model']}")
-        print(f"    ({report.recommendations['best_for_efficiency']['avg_tokens']:.0f} avg tokens)")
-        print(f"  • Strategy: {report.recommendations['prediction_strategy']['approach']}")
-        print(f"    ({report.recommendations['prediction_strategy']['success_rate']} success rate)")
-        
-        print(f"\\n📈 DETAILED RESULTS:")
-        for result in sorted(report.model_results, key=lambda r: r.combined_prediction_error_pct):
-            thinking_info = ""
-            if result.model_config.supports_thinking:
-                thinking_info = f", Thinking: {result.thinking_token_usage_pct:.0f}%"
-            
-            print(f"  {result.model_config.description:45} | "
-                  f"{result.accuracy_grade:9} | "
-                  f"{result.combined_prediction_error_pct:5.1f}% error | "
-                  f"{result.advantage_pct:4.1f}% advantage{thinking_info}")
-
-
-def main():
-    """Main entry point for the assessment tool."""
-    parser = argparse.ArgumentParser(
-        description="Assess batch token prediction accuracy across multiple models",
-        formatter_class=argparse.RawDescriptionHelpFormatter,
-        epilog="""
-Examples:
-  # Test specific models
-  python batch_token_prediction_assessment.py --models openai:o4-mini:medium anthropic:claude-sonnet-4-20250514:shallow
-  
-  # Test all thinking models
-  python batch_token_prediction_assessment.py --thinking-models-only
-  
-  # Test all models and save results
-  python batch_token_prediction_assessment.py --all-models --output results.json --verbose
-        """
-    )
-    
-    parser.add_argument(
-        "--models", 
-        nargs="+", 
-        help="Specific model configurations to test (format: provider:model or provider:model:preset, e.g., openai:o4-mini:medium, anthropic:claude-sonnet-4-20250514:shallow)"
-    )
-    parser.add_argument(
-        "--all-models", 
-        action="store_true", 
-        help="Test all available model configurations"
-    )
-    parser.add_argument(
-        "--thinking-models-only", 
-        action="store_true", 
-        help="Test only models that support thinking tokens"
-    )
-    parser.add_argument(
-        "--non-thinking-models-only", 
-        action="store_true", 
-        help="Test only models that do not support thinking tokens"
-    )
-    parser.add_argument(
-        "--output", 
-        help="Output file path for results (JSON format)"
-    )
-    parser.add_argument(
-        "--verbose", 
-        action="store_true",
-        help="Enable verbose output"
-    )
-    
-    args = parser.parse_args()
-    
-    # Determine which models to test
-    assessment = BatchTokenPredictionAssessment(verbose=args.verbose)
-    
-    if args.models:
-        model_specs = args.models
-    elif args.all_models:
-        # Generate specs for all available models
-        model_specs = []
-        for provider in ModelProvider:
-            models = assessment.model_catalog._get_supported_completions_models_by_provider(provider)
-            for model_name, params in models.items():
-                if params.supports_reasoning:
-                    # Add reasoning presets for thinking models
-                    if provider == ModelProvider.OPENAI:
-                        model_specs.extend([
-                            f"{provider.value}:{model_name}:low",
-                            f"{provider.value}:{model_name}:medium"
-                        ])
-                    elif provider == ModelProvider.ANTHROPIC:
-                        model_specs.extend([
-                            f"{provider.value}:{model_name}:shallow",
-                            f"{provider.value}:{model_name}:deep"
-                        ])
-                    elif provider in [ModelProvider.GOOGLE_GLA, ModelProvider.GOOGLE_VERTEX]:
-                        model_specs.append(f"{provider.value}:{model_name}:auto")
-                else:
-                    # Non-reasoning models
-                    model_specs.append(f"{provider.value}:{model_name}")
-    elif args.thinking_models_only:
-        # Generate specs for thinking models only
-        model_specs = []
-        for provider in ModelProvider:
-            models = assessment.model_catalog._get_supported_completions_models_by_provider(provider)
-            for model_name, params in models.items():
-                if params.supports_reasoning:
-                    if provider == ModelProvider.OPENAI:
-                        model_specs.append(f"{provider.value}:{model_name}:medium")
-                    elif provider == ModelProvider.ANTHROPIC:
-                        model_specs.append(f"{provider.value}:{model_name}:shallow")
-                    elif provider in [ModelProvider.GOOGLE_GLA, ModelProvider.GOOGLE_VERTEX]:
-                        model_specs.append(f"{provider.value}:{model_name}:auto")
-    elif args.non_thinking_models_only:
-        # Generate specs for non-thinking models only
-        model_specs = []
-        for provider in ModelProvider:
-            models = assessment.model_catalog._get_supported_completions_models_by_provider(provider)
-            for model_name, params in models.items():
-                if not params.supports_reasoning:
-                    model_specs.append(f"{provider.value}:{model_name}")
-    else:
-        # Default to a representative subset
-        model_specs = [
-            "google-gla:gemini-2.5-flash:auto",
-            "google-gla:gemini-2.5-pro:auto",
-            "openai:o4-mini:medium",
-            "openai:o4-mini:low",
-            "openai:o4-mini:high",
-            "anthropic:claude-opus-4-0:shallow",
-            "anthropic:claude-sonnet-4-0:deep",
-
-        ]
-        print("No models specified, testing default subset. Use --help for options.")
-    
-    # Run assessment
-    try:
-        report = assessment.run_assessment(model_specs)
-        
-        # Save results if requested
-        if args.output:
-            output_path = Path(args.output)
-            output_data = {
-                "report": asdict(report),
-                "raw_results": [asdict(result) for result in report.model_results]
-            }
-            
-            with open(output_path, 'w') as f:
-                json.dump(output_data, f, indent=2, default=str)
-            
-            print(f"\\n💾 Results saved to: {output_path}")
-        
-        return 0
-        
-    except KeyboardInterrupt:
-        print("\\n🛑 Assessment interrupted by user")
-        return 1
-    except Exception as e:
-        print(f"\\n❌ Assessment failed: {e}")
-        if args.verbose:
-            import traceback
-            traceback.print_exc()
-        return 1
-
-
-if __name__ == "__main__":
-    exit(main())
\ No newline at end of file
---FILE---
@@ -32,7 +32,12 @@
 from fenic._inference.rate_limit_strategy import SeparatedTokenRateLimitStrategy
 from fenic._inference.request_utils import generate_completion_request_key
 from fenic._inference.token_counter import TiktokenTokenCounter, Tokenizable
-from fenic._inference.types import LMRequestMessages, FenicCompletionsResponse, FenicCompletionsRequest, ResponseUsage
+from fenic._inference.types import (
+    FenicCompletionsRequest,
+    FenicCompletionsResponse,
+    LMRequestMessages,
+    ResponseUsage,
+)
 from fenic.core._inference.model_catalog import (
     CompletionModelParameters,
     ModelProvider,
---FILE---
@@ -1,441 +0,0 @@
-"""Batch token prediction for optimizing rate limiting in model clients."""
-
-import logging
-import numpy as np
-import math
-import statistics
-import time
-from dataclasses import dataclass
-from enum import Enum
-from typing import Callable, Dict, List, Protocol, TypeVar
-
-from fenic._inference.types import FenicCompletionsResponse, FenicCompletionsRequest
-
-logger = logging.getLogger(__name__)
-
-# Constants
-MINIMUM_PREDICTION_CONFIDENCE = 0.5
-
-# Type variables for generic protocol
-RequestT = TypeVar("RequestT")
-ResponseT = TypeVar("ResponseT")
-
-
-class DistributionShape(Enum):
-    """Enumeration of distribution shapes for token prediction."""
-    SYMMETRIC = "symmetric"
-    RIGHT_SKEWED = "right_skewed"
-    LEFT_SKEWED = "left_skewed"
-
-
-@dataclass
-class BatchTokenPredictions:
-    """Predicted token usage for remaining requests in a batch."""
-    expected_output_tokens: int  # Total output tokens (completion + thinking)
-    sample_size: int
-    confidence: float  # How reliable these predictions are (0.0-1.0)
-
-
-class BatchTokenPredictor(Protocol[RequestT, ResponseT]):
-    """Protocol for batch token prediction functionality.
-    
-    This protocol allows for batch token prediction between any request/response types.
-    Implementers should provide type-specific logic for extracting token information
-    and determining sampling criteria.
-    """
-    
-    def should_use_sampling(self, requests: List[RequestT]) -> bool:
-        """Determine if within-batch sampling should be used."""
-        ...
-    
-    def get_batch_predictions(self, batch_id: str) -> BatchTokenPredictions:
-        """Get predictions for a batch, with safe defaults."""
-        ...
-    
-    def cleanup_batch_predictions(self, batch_id: str) -> None:
-        """Clean up predictions when batch is complete."""
-        ...
-    
-    def compute_batch_predictions(
-        self,
-        batch_id: str,
-        sample_responses: List[ResponseT]
-    ) -> None:
-        """Extract token predictions from sample responses."""
-        ...
-    
-    def predict_output_tokens(
-        self, 
-        request: RequestT, 
-        batch_id: str, 
-        conservative_estimate_func: Callable[[RequestT], int]
-    ) -> int:
-        """Predict total output tokens using batch predictions if available."""
-        ...
-    
-    def update_transient_exception_time(self, exception_time: float) -> None:
-        """Update the time of the last transient exception for rate limiting checks."""
-        ...
-
-
-class CompletionsBatchTokenPredictor(BatchTokenPredictor[FenicCompletionsRequest, FenicCompletionsResponse]):
-    """Concrete implementation of batch token prediction for Fenic completion requests/responses.
-    
-    This implementation is specifically designed for FenicCompletionsRequest/FenicCompletionsResponse
-    and provides statistical analysis of token usage patterns to optimize rate limiting decisions.
-    
-    Implements the BatchTokenPredictorProtocol[FenicCompletionsRequest, FenicCompletionsResponse].
-    """
-    
-    def __init__(self, enable_batch_sampling: bool = True):
-        """Initialize the batch token predictor.
-        
-        Args:
-            enable_batch_sampling: Whether to enable sampling-based predictions
-        """
-        self.enable_batch_sampling = enable_batch_sampling
-        self._batch_predictions: Dict[str, BatchTokenPredictions] = {}
-        self.last_transient_exception_time: float = 0
-    
-    def should_use_sampling(self, requests: List[FenicCompletionsRequest]) -> bool:
-        """Determine if within-batch sampling should be used.
-        
-        Sampling is beneficial when:
-        - We have enough requests to make sampling worthwhile (50+)
-        - The feature is enabled
-        - We're not currently rate-limited
-        - These are completion requests (not embedding requests)
-        
-        Args:
-            requests: List of completion requests to evaluate
-            
-        Returns:
-            True if sampling should be used, False otherwise
-        """
-        return (
-            len(requests) >= 50 and  # Need enough requests to make sampling worthwhile
-            self.enable_batch_sampling and  # Feature flag
-            not self._is_rate_limited() # Skip if already hitting rate limits
-        )
-    
-    def _is_rate_limited(self) -> bool:
-        """Check if we're currently experiencing rate limiting.
-        
-        Uses a simple heuristic based on recent transient exceptions.
-        
-        Returns:
-            True if we've had recent rate limit backoffs
-        """
-        return (time.time() - self.last_transient_exception_time) < 30  # Within last 30 seconds
-    
-    def _is_completion_model(self, requests: List[FenicCompletionsRequest]) -> bool:
-        """Check if these are completion requests that produce output tokens.
-        
-        Args:
-            requests: List of requests to check
-            
-        Returns:
-            True if these are completion requests, False otherwise
-        """
-        if not requests:
-            return False
-
-        # All requests in the list should be FenicCompletionsRequest since we're type-specific now
-        sample_request = next((req for req in requests if req is not None), None)
-        if sample_request is None:
-            return False
-
-        return isinstance(sample_request, FenicCompletionsRequest)
-    
-    def get_batch_predictions(self, batch_id: str) -> BatchTokenPredictions:
-        """Get predictions for a batch, with safe defaults.
-        
-        Args:
-            batch_id: Identifier for the batch
-            
-        Returns:
-            BatchTokenPredictions with current predictions or safe defaults
-        """
-        return self._batch_predictions.get(batch_id, BatchTokenPredictions(
-            expected_output_tokens=0,
-            sample_size=0,
-            confidence=0.0
-        ))
-    
-    def cleanup_batch_predictions(self, batch_id: str) -> None:
-        """Clean up predictions when batch is complete.
-        
-        Args:
-            batch_id: Identifier for the batch to clean up
-        """
-        self._batch_predictions.pop(batch_id, None)
-
-    def _sample_statistics(self, sample_tokens: list[int]) -> tuple[int, float]:
-        """Calculate statistics with method-specific confidence.
-
-        Args:
-            sample_tokens: List of token counts to analyze
-
-        Returns:
-            Tuple of (predicted_tokens, confidence)
-        """
-        if len(sample_tokens) < 2:
-            return 0, 0.0
-
-        tokens = np.array(sample_tokens)
-        
-        # Calculate shared statistics
-        sample_median = np.median(tokens)
-        sample_mean = np.mean(tokens)
-        sample_stddev = np.std(tokens)
-        sample_max = np.max(tokens)
-        sample_min = np.min(tokens)
-        
-        # Detect distribution shape using quantile-based skewness
-        distribution_shape = self._detect_distribution_shape(tokens)
-        print(f"Sample statistics: median={sample_median:.2f}, mean={sample_mean:.2f}, stddev={sample_stddev:.2f}, max={sample_max:.2f}, min={sample_min:.2f}, distribution_shape={distribution_shape}")
-        if distribution_shape == DistributionShape.SYMMETRIC:
-            predicted_tokens, confidence = self._predict_symmetric(
-                tokens, sample_mean, sample_stddev
-            )
-        else:  # Skewed distribution
-            predicted_tokens, confidence = self._predict_skewed(
-                tokens, distribution_shape, sample_median
-            )
-        
-        return predicted_tokens, confidence
-
-    def _detect_distribution_shape(self, tokens: np.ndarray) -> DistributionShape:
-        """Detect if distribution is symmetric or skewed using quantile-based skewness."""
-        q25, q50, q75 = np.percentile(tokens, [25, 50, 75])
-        
-        if q75 == q25:  # All values the same
-            return DistributionShape.SYMMETRIC
-        
-        # Bowley's skewness coefficient (ranges from -1 to +1)
-        quantile_skew = (q75 + q25 - 2*q50) / (q75 - q25)
-        
-        # Adaptive threshold based on sample size
-        # Smaller samples: more lenient (larger threshold)
-        # Larger samples: more strict (smaller threshold)
-        n = len(tokens)
-        if n < 10:
-            threshold = 0.2  # Very lenient for small samples
-        elif n < 20:
-            threshold = 0.15  # Moderate for medium samples
-        else:
-            threshold = 0.1   # Strict for large samples
-        
-        if abs(quantile_skew) < threshold:
-            return DistributionShape.SYMMETRIC
-        elif quantile_skew > 0:
-            return DistributionShape.RIGHT_SKEWED 
-        else:
-            return DistributionShape.LEFT_SKEWED
-
-    def _predict_symmetric(self, tokens: np.ndarray, mean: float, std_dev: float) -> tuple[int, float]:
-        """Prediction and confidence for symmetric distributions."""
-        predicted = int(mean + std_dev)
-        
-        # Confidence based on coefficient of variation + sample size
-        cv = std_dev / mean if mean > 0 else float('inf')
-        cv_confidence = math.exp(-cv)
-        
-        # Sample size bonus (more samples = higher confidence for mean estimation)
-        sample_size_factor = min(1.0, len(tokens) / 15.0)
-        
-        confidence = cv_confidence * (0.7 + 0.3 * sample_size_factor)
-        return predicted, max(0.0, min(1.0, confidence))
-
-    def _predict_skewed(self, tokens: np.ndarray, distribution_shape: DistributionShape, median: float) -> tuple[int, float]:
-        """Prediction and confidence for skewed distributions."""
-        # Calculate percentiles only when needed
-        q25, q75, q90 = np.percentile(tokens, [25, 75, 90])
-        
-        if distribution_shape == DistributionShape.RIGHT_SKEWED:
-            predicted = int(np.percentile(tokens, 85))
-        else:  # LEFT_SKEWED
-            predicted = int(q75)
-        
-        # Base confidence: how stable is the tail behavior
-        if q90 > 0:
-            tail_stability = q75 / q90  # Higher ratio = more stable tail
-            base_confidence = min(0.8, tail_stability * 1.2)  # Cap at 0.8 for skewed data
-        else:
-            base_confidence = 0.6  # Moderate confidence when no tail data
-        
-        # Adjustments (small bonuses/penalties, not multipliers)
-        
-        # Spread penalty: wide spread reduces confidence
-        iqr = q75 - q25
-        if median > 0:
-            relative_spread = iqr / median
-            spread_penalty = min(0.2, relative_spread * 0.1)  # Max 0.2 penalty
-        else:
-            spread_penalty = 0.1
-        
-        # Sample size bonus: more samples help percentile reliability
-        sample_size_bonus = min(0.1, len(tokens) / 200.0)  # Max 0.1 bonus
-        
-        # Final confidence: base ± adjustments
-        confidence = base_confidence + sample_size_bonus - spread_penalty
-        return predicted, max(0.0, min(1.0, confidence))
-
-
-    def compute_batch_predictions(
-        self,
-        batch_id: str,
-        sample_responses: List[FenicCompletionsResponse]
-    ) -> None:
-        """Extract token predictions from sample responses.
-        
-        Analyzes the token usage patterns in sample responses to predict
-        token usage for remaining requests in the batch.
-        
-        Args:
-            batch_id: Identifier for the batch
-            sample_responses: List of completion responses to analyze
-        """
-
-        # Extract output token counts
-        sample_completion_tokens = []
-        sample_thinking_tokens = []
-        sample_total_output_tokens = []
-        for resp in sample_responses:
-            if resp.usage is not None:
-                # Total output tokens = completion + thinking tokens
-                sample_completion_tokens.append(resp.usage.completion_tokens)
-                sample_thinking_tokens.append(resp.usage.thinking_tokens)
-                sample_total_output_tokens.append(resp.usage.completion_tokens + resp.usage.thinking_tokens)
-
-
-        if not sample_completion_tokens:
-            # No valid tokens found, store empty predictions
-            token_predictions = BatchTokenPredictions(
-                expected_output_tokens=0,
-                sample_size=0,
-                confidence=0.0
-            )
-            self._batch_predictions[batch_id] = token_predictions
-            return
-
-        # Calculate statistical predictions
-        expected_output, confidence = self._sample_statistics(sample_total_output_tokens)
-        expected_completion, completion_confidence = self._sample_statistics(sample_completion_tokens)
-        expected_thinking, thinking_confidence = self._sample_statistics(sample_thinking_tokens)
-        token_predictions = BatchTokenPredictions(
-            expected_output_tokens=expected_output,
-            sample_size=len(sample_total_output_tokens),
-            confidence=confidence
-        )
-
-        logger.info(
-            f"Batch {batch_id} predictions: {token_predictions.expected_output_tokens} output tokens (confidence: {token_predictions.confidence:.2f})"
-        )
-        if token_predictions.confidence < MINIMUM_PREDICTION_CONFIDENCE:
-            logger.warning(
-                f"Batch {batch_id} predictions are low confidence ({token_predictions.confidence:.2f}, minimum is {MINIMUM_PREDICTION_CONFIDENCE}), using conservative estimates"
-            )
-        self._batch_predictions[batch_id] = token_predictions
-
-    def _is_completion_response_list(self, responses: List[FenicCompletionsResponse]) -> bool:
-        """Check if the response list contains valid completion responses.
-        
-        Args:
-            responses: List of responses to validate
-            
-        Returns:
-            True if responses are valid completion responses
-        """
-        if not responses:
-            return False
-        
-        # Check if we have at least one valid response
-        return any(
-            isinstance(resp, FenicCompletionsResponse) 
-            for resp in responses 
-            if resp is not None
-        )
-
-    def _calculate_prediction_confidence(
-        self,
-        output_tokens_average: float,
-        output_tokens_stddev: float,
-        output_tokens: List[int]
-    ) -> float:
-        """Calculate confidence in predictions based on sample variance.
-        
-        Uses coefficient of variation, skewness, and sample size to determine
-        how reliable the predictions are.
-        
-        Args:
-            output_tokens_average: Mean of output token counts
-            output_tokens_stddev: Standard deviation of output token counts
-            output_tokens: List of all output token counts
-            
-        Returns:
-            Confidence score between 0.0 and 1.0
-        """
-        if len(output_tokens) < 2:
-            return 0.0  # Low confidence with single sample
-
-        # Handle edge case where all numbers are identical
-        if output_tokens_stddev == 0:
-            return 1.0
-
-        # Calculate coefficient of variation (relative variability)
-        cv = abs(output_tokens_stddev / output_tokens_average) if output_tokens_average != 0 else float('inf')
-
-        # Calculate skewness (measure of asymmetry)
-        n = len(output_tokens)
-        skewness = sum((x - output_tokens_average) ** 3 for x in output_tokens) / (n * output_tokens_stddev ** 3)
-
-        # Base confidence from coefficient of variation
-        # Lower CV = higher confidence
-        cv_confidence = math.exp(-cv)
-
-        # Penalty for skewness (asymmetric distributions)
-        # High skewness means mean is pulled away from center
-        skew_penalty = math.exp(-abs(skewness) * 0.5)
-
-        # Sample size bonus (larger samples = more confidence)
-        sample_bonus = min(1.0, math.log(n) / math.log(30))  # Caps at n=30
-
-        # Combine factors
-        confidence = cv_confidence * skew_penalty * (0.7 + 0.3 * sample_bonus)
-
-        return min(1.0, max(0.0, confidence))
-    
-    def predict_output_tokens(
-        self, 
-        request: FenicCompletionsRequest, 
-        batch_id: str, 
-        conservative_estimate_func: Callable[[FenicCompletionsRequest], int]
-    ) -> int:
-        """Predict total output tokens using batch predictions if available.
-        
-        Uses batch predictions when confidence is high enough, otherwise falls back
-        to a conservative estimate.
-        
-        Args:
-            request: The completion request to predict tokens for
-            batch_id: The batch ID for context-aware prediction
-            conservative_estimate_func: Function to get conservative estimate when predictions unavailable
-            
-        Returns:
-            Predicted output tokens
-        """
-        batch_predictions = self.get_batch_predictions(batch_id)
-        if batch_predictions.confidence > MINIMUM_PREDICTION_CONFIDENCE:
-            return batch_predictions.expected_output_tokens
-
-        # Use provider-specific conservative estimate
-        return conservative_estimate_func(request)
-    
-    def update_transient_exception_time(self, exception_time: float) -> None:
-        """Update the time of the last transient exception for rate limiting checks.
-        
-        Args:
-            exception_time: Timestamp of the transient exception
-        """
-        self.last_transient_exception_time = exception_time
---FILE---
@@ -17,14 +17,18 @@
     FatalException,
     TransientException,
 )
-from fenic._inference.types import FenicCompletionsResponse, FenicCompletionsRequest, ResponseUsage
 from fenic._inference.preset_config_manager import (
     BasePresetConfiguration,
     PresetConfigurationManager,
 )
 from fenic._inference.rate_limit_strategy import TokenEstimate
 from fenic._inference.request_utils import generate_completion_request_key
 from fenic._inference.token_counter import TokenCounter
+from fenic._inference.types import (
+    FenicCompletionsRequest,
+    FenicCompletionsResponse,
+    ResponseUsage,
+)
 from fenic.core._inference.model_catalog import (
     ModelProvider,
     model_catalog,
---FILE---
@@ -24,10 +24,15 @@
     BasePresetConfiguration,
     PresetConfigurationManager,
 )
-from fenic._inference.rate_limit_strategy import UnifiedTokenRateLimitStrategy
+from fenic._inference.rate_limit_strategy import UnifiedTokenRateLimitStrategy, TokenEstimate
 from fenic._inference.request_utils import generate_completion_request_key
 from fenic._inference.token_counter import TiktokenTokenCounter, Tokenizable
-from fenic._inference.types import LMRequestMessages, FenicCompletionsResponse, FenicCompletionsRequest, ResponseUsage
+from fenic._inference.types import (
+    FenicCompletionsRequest,
+    FenicCompletionsResponse,
+    LMRequestMessages,
+    ResponseUsage,
+)
 from fenic.core._inference.model_catalog import (
     CompletionModelParameters,
     ModelProvider,
@@ -50,7 +55,7 @@ class GooglePresetConfiguration(BasePresetConfiguration):
     """
     thinking_enabled: bool = False
     thinking_token_budget: int = 0
-    additional_generation_config: GenerateContentConfigDict = field(default_factory=GenerateContentConfigDict)
+    additional_generation_config: GenerateContentConfigDict = field(default_factory=lambda: GenerateContentConfigDict(thinking_config={"thinking_budget": 0, "include_thoughts": False}))
 
 
 class GooglePresetConfigurationManager(PresetConfigurationManager[ResolvedGoogleModelPreset, GooglePresetConfiguration]):
@@ -310,8 +315,7 @@ def estimate_tokens_for_request(self, request: FenicCompletionsRequest):
         Returns:
             TokenEstimate: The estimated token usage
         """
-        from fenic._inference.rate_limit_strategy import TokenEstimate
-        
+
         # Count input tokens
         input_tokens = self.count_tokens(request.messages)
         input_tokens += self._count_auxiliary_input_tokens(request)
---FILE---
@@ -7,7 +7,11 @@
     ModelClient,
 )
 from fenic._inference.token_counter import Tokenizable
-from fenic._inference.types import LMRequestMessages, FenicCompletionsResponse, FenicCompletionsRequest
+from fenic._inference.types import (
+    FenicCompletionsRequest,
+    FenicCompletionsResponse,
+    LMRequestMessages,
+)
 from fenic.core._inference.model_catalog import (
     model_catalog,
 )
---FILE---
@@ -318,7 +318,7 @@ def make_batch_requests(
             List[ResponseT]: List of responses in the same order as the input requests
         """
         # Check if we should use sampling-based processing
-        valid_requests = [req for req in requests if req is not None]
+        [req for req in requests if req is not None]
         batch_id = str(uuid.uuid4())
         logger.info(
             f"Creating batch {batch_id} with {len(requests)} requests for {operation_name} using (model: {self.model})"
---FILE---
@@ -13,9 +13,12 @@
     ModelClient,
     TransientException,
 )
-from fenic._inference.types import FenicCompletionsResponse, FenicCompletionsRequest
-from fenic._inference.rate_limit_strategy import UnifiedTokenRateLimitStrategy, TokenEstimate
+from fenic._inference.rate_limit_strategy import (
+    TokenEstimate,
+    UnifiedTokenRateLimitStrategy,
+)
 from fenic._inference.token_counter import TiktokenTokenCounter
+from fenic._inference.types import FenicCompletionsRequest, FenicCompletionsResponse
 from fenic.core._inference.model_catalog import ModelProvider, model_catalog
 from fenic.core._resolved_session_config import ResolvedOpenAIModelPreset
 from fenic.core.metrics import LMMetrics

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Changes introduce token estimation APIs, remove batch prediction, and adjust presets and clients in line with the described model preset infrastructure and Google thinking default fix.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Implementation, refactors, and tests all directly support model presets and token estimation across providers with no obvious scope beyond what the PR message outlines.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotations agree the code closely matches the stated goal of adding model preset infrastructure and fixing the Google preset behavior with no notable unrelated work.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
