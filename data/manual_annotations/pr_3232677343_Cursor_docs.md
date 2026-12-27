# PR Annotation: 3232677343

## 📊 PR Metadata

- **PR ID:** 3232677343
- **PR Number:** #142
- **Agent:** Cursor
- **Task Type:** Documentation
- **GitHub URL:** https://github.com/willccbb/verifiers/pull/142

## 📈 Code Change Statistics

- **Files Changed:** 8
  - Source files: 0
  - Test files: 0
  - Doc files: 8
  - Config files: 0
- **Lines:** +2844 / -2495 (total churn: 5339)
- **File types:** .md:8

---

## 📝 PR Title

```
Update library documentation for clarity and accuracy
```

## 📄 PR Description (Body)

```
Update documentation to reflect recent refactors, clarify intended usage, and emphasize environments as evaluation tools.
```

---

## 📁 Files Changed

docs/source/api_reference.md|docs/source/environments.md|docs/source/examples.md|docs/source/index.md|docs/source/overview.md|docs/source/parsers.md|docs/source/rubrics.md|docs/source/training.md

---

## 🔧 Code Patches (Full Diffs)

@@ -12,35 +12,46 @@ class Environment:
     
     def __init__(
         self,
-        dataset: List[Dict[str, Any]],
-        system_prompt: str = "",
-        parser: Parser = None,
-        rubric: Rubric = None,
-        client: Any = None,
-        message_type: str = "chat",
+        client: AsyncOpenAI | None = None,
+        model: str | None = None,
+        dataset: Dataset | None = None,
+        eval_dataset: Dataset | None = None,
+        system_prompt: str | None = None,
+        few_shot: List[ChatMessage] = [],
+        parser: Parser = Parser(),
+        rubric: Rubric = Rubric(),
+        sampling_args: SamplingArgs = {},
+        message_type: MessageType = "chat",
+        max_workers: int = 512,
         **kwargs
     ):
         """
         Args:
-            dataset: List of task dictionaries with 'prompt', 'answer', etc.
+            client: OpenAI-compatible client
+            model: Model name for generation
+            dataset: Training dataset with 'question' and 'answer' columns
+            eval_dataset: Evaluation dataset (optional)
             system_prompt: System message for the model
+            few_shot: Few-shot examples as chat messages
             parser: Parser for extracting structured output
             rubric: Rubric for evaluation
-            client: OpenAI-compatible client
+            sampling_args: Generation parameters
             message_type: "chat" or "completion"
+            max_workers: Maximum concurrent workers
             **kwargs: Additional attributes stored on the environment
         """
     
-    def rollout(
+    async def rollout(
         self,
-        client: Any,
+        client: AsyncOpenAI,
         model: str,
-        prompt: str,
-        answer: str,
-        temperature: float = 0.0,
-        max_tokens: int = 2048,
+        prompt: Messages,
+        answer: str = "",
+        task: str = "default",
+        info: Info = {},
+        sampling_args: SamplingArgs = {},
         **kwargs
-    ) -> Tuple[Union[str, List[Dict]], Dict]:
+    ) -> Tuple[Messages, State]:
         """Execute a single rollout.
         
         Returns:
@@ -50,81 +61,72 @@ class Environment:
     
     def generate(
         self,
-        model: str,
-        n_samples: int = 100,
-        temperature: float = 0.7,
-        system_prompt: str = None,
+        inputs: GenerateInputs | Dataset,
+        client: AsyncOpenAI | OpenAI,
+        model: str | None = None,
+        sampling_args: SamplingArgs = {},
+        score_rollouts: bool = True,
+        max_concurrent: int = -1,
         **kwargs
-    ) -> Tuple[List[str], List[Union[str, List]], List[Dict]]:
+    ) -> GenerateOutputs:
         """Generate multiple rollouts with rewards.
         
         Returns:
-            prompts: List of prompts
-            completions: List of completions
-            rewards: List of reward dictionaries
+            Dictionary with prompts, completions, states, and rewards
         """
     
-    async def generate_async(
+    def evaluate(
         self,
+        client: AsyncOpenAI | OpenAI,
         model: str,
-        n_samples: int = 100,
-        batch_size: int = 10,
-        **kwargs
-    ) -> Tuple[List[str], List[Union[str, List]], List[Dict]]:
-        """Async batch generation for efficiency."""
-```
-
-### SingleTurnEnv
-
-```python
-class SingleTurnEnv(Environment):
-    """Environment for single-turn interactions."""
-    
-    def format_prompt(
-        self,
-        prompt: str,
-        task: str = None,
-        **kwargs
-    ) -> str:
-        """Format prompt based on task type.
-        
-        Override this method for custom formatting.
-        """
-    
-    def rollout(
-        self,
-        client: Any,
-        model: str, 
-        prompt: str,
-        answer: str,
-        max_retries: int = 3,
+        sampling_args: SamplingArgs = {},
+        num_examples: int = -1,
+        rollouts_per_example: int = 1,
+        score_rollouts: bool = True,
+        max_concurrent: int = -1,
         **kwargs
-    ) -> Tuple[Union[str, List[Dict]], Dict]:
-        """Execute rollout with retry logic for parsing failures."""
+    ) -> GenerateOutputs:
+        """Evaluate model performance on the environment."""
 ```
 
 ### MultiTurnEnv
 
 ```python
 class MultiTurnEnv(Environment):
-    """Environment for multi-turn interactions."""
+    """Base class for multi-turn interactive environments."""
     
     def __init__(
         self,
-        dataset: List[Dict[str, Any]],
+        message_type: MessageType = 'chat',
         max_turns: int = 10,
         **kwargs
     ):
         """
-        Additional Args:
+        Args:
+            message_type: "chat" or "completion"
             max_turns: Maximum conversation turns
+            **kwargs: Additional arguments passed to Environment
+        """
+    
+    @abstractmethod
+    def is_completed(
+        self,
+        messages: Messages,
+        state: State,
+        **kwargs
+    ) -> bool:
+        """Check if interaction should end.
+        
+        Must be overridden by subclasses.
         """
     
+    @abstractmethod
     def env_response(
         self,
-        messages: List[Dict[str, str]],
-        state: Dict[str, Any]
-    ) -> Tuple[str, Dict[str, Any]]:
+        messages: Messages,
+        state: State,
+        **kwargs
+    ) -> Tuple[Message, State]:
         """Generate environment's response.
         
         Args:
@@ -138,26 +140,56 @@ class MultiTurnEnv(Environment):
         Must be overridden by subclasses.
         """
     
+    async def rollout(
+        self,
+        client: AsyncOpenAI,
+        model: str,
+        prompt: Messages,
+        answer: str = "",
+        task: str = "default",
+        info: Info = {},
+        sampling_args: SamplingArgs = {},
+        **kwargs
+    ) -> Tuple[Messages, State]:
+        """Generate a multi-turn rollout with the environment."""
+```
+
+### SingleTurnEnv
+
+```python
+class SingleTurnEnv(MultiTurnEnv):
+    """Environment for single-turn interactions (most common entry point)."""
+    
+    def __init__(
+        self,
+        message_type: MessageType = 'chat',
+        **kwargs
+    ):
+        """
+        Args:
+            message_type: "chat" or "completion"
+            **kwargs: Additional arguments passed to MultiTurnEnv
+        """
+    
     def is_completed(
         self,
-        messages: List[Dict[str, str]],
-        state: Dict[str, Any]
+        messages: Messages,
+        state: State,
+        **kwargs
     ) -> bool:
-        """Check if interaction should end.
-        
-        Must be overridden by subclasses.
-        """
+        """Single-turn environments complete after one response."""
+        if len(state['responses']) > 0:
+            return True
+        return False
     
-    def score_rollout(
+    def env_response(
         self,
-        messages: List[Dict[str, str]],
-        answer: str,
-        state: Dict[str, Any]
-    ) -> Dict[str, float]:
-        """Score a completed conversation.
-        
-        Override for custom scoring logic.
-        """
+        messages: Messages,
+        state: State,
+        **kwargs
+    ) -> Tuple[Message, State]:
+        """Never called in SingleTurnEnv - single turn only."""
+        return {'role': 'user', 'content': ""}, state
 ```
 
 ### ToolEnv
@@ -168,15 +200,15 @@ class ToolEnv(SingleTurnEnv):
     
     def __init__(
         self,
-        dataset: List[Dict[str, Any]],
         tools: List[Callable],
-        tool_format: str = "xml",  # or "json"
+        max_steps: int = 3,
         **kwargs
     ):
         """
-        Additional Args:
+        Args:
             tools: List of tool functions
-            tool_format: Format for tool calls
+            max_steps: Maximum tool execution steps
+            **kwargs: Additional arguments passed to SingleTurnEnv
         """
     
     def execute_tool(
@@ -197,71 +229,90 @@ class ToolEnv(SingleTurnEnv):
 
 ```python
 class Parser:
-    """Base parser class."""
-    
-    def parse(
-        self,
-        output: Union[str, List[Dict[str, str]]]
-    ) -> Any:
-        """Parse model output.
-        
-        Args:
-            output: String or message list
-            
-        Returns:
-            Parsed result (implementation-specific)
-        """
-    
-    def parse_answer(
-        self,
-        output: Union[str, List[Dict[str, str]]]
-    ) -> str:
-        """Extract answer from output.
-        
-        Default: returns full output as string
-        """
+    """Base parser class for extracting structured information from model outputs."""
+    
+    def __init__(self, **kwargs):
+        """Initialize parser with additional attributes."""
+        for key, value in kwargs.items():
+            setattr(self, key, value)
+    
+    def parse(self, text: str) -> Any:
+        """Parse text and return structured data. Default: return text as-is."""
+        return text
+    
+    def parse_answer(self, completion: Messages) -> str | None:
+        """Extract the final answer from a completion."""
+        if isinstance(completion, str):
+            return self.parse(completion)
+        else:
+            return self.parse(completion[-1]["content"])
+    
+    def get_format_reward_func(self) -> Callable:
+        """Return a reward function that checks format compliance."""
+        def format_reward_func(completion: List[Dict[str, str]], **kwargs) -> float:
+            return 1.0  # Default: always return 1.0
+        return format_reward_func
+    
+    def get_assistant_messages(self, completion: List[ChatMessage]) -> List[ChatMessage]:
+        """Helper function to extract assistant messages from a completion."""
+        return [msg for msg in completion if msg['role'] == 'assistant']
 ```
 
 ### XMLParser
 
 ```python
 class XMLParser(Parser):
-    """Parse XML-tagged fields from output."""
+    """Convenience parser for extracting structured fields from XML-tagged output."""
     
     def __init__(
         self,
         fields: List[Union[str, Tuple[str, ...]]],
-        strip: bool = True
+        answer_field: str = "answer"
     ):
         """
         Args:
-            fields: List of field names or tuples of alternatives
-                   e.g., ["reasoning", ("code", "answer")]
-            strip: Whether to strip whitespace from extracted content
+            fields: List of field names or tuples of alternative names
+            answer_field: Field name to use for answer extraction
         """
     
-    def parse(
-        self,
-        output: Union[str, List[Dict[str, str]]]
-    ) -> ParsedOutput:
-        """Parse XML fields into object with attributes.
-        
-        Returns:
-            Object with field names as attributes
-        """
+    def parse(self, text: str, strip: bool = True) -> Any:
+        """Parse XML and return object with field attributes."""
     
-    def get_format_reward_func(
+    def parse_answer(self, completion: Messages) -> str | None:
+        """Extract the last answer from a completion."""
+    
+    def get_format_str(self) -> str:
+        """Return a string describing the expected format."""
+    
+    def get_format_reward_func(self) -> Callable:
+        """Return a reward function that checks XML format compliance."""
+    
+    def format(self, **kwargs) -> str:
+        """Format keyword arguments into XML string."""
+```
+
+### ThinkParser
+
+```python
+class ThinkParser(Parser):
+    """Convenience parser for extracting content after </think> tags."""
+    
+    def __init__(
         self,
-        per_field_weight: float = None
-    ) -> Callable:
-        """Get reward function for format compliance.
-        
+        extract_fn: Callable[[str], str] = lambda x: x,
+        **kwargs
+    ):
+        """
         Args:
-            per_field_weight: Weight per field (default: 1/n_fields)
-            
-        Returns:
-            Reward function returning [0, 1]
+            extract_fn: Function to extract final answer from text after </think>
+            **kwargs: Additional arguments passed to Parser
         """
+    
+    def parse(self, text: str) -> str:
+        """Extract content after </think> tags and apply extract_fn."""
+    
+    def get_format_reward_func(self) -> Callable:
+        """Return a reward function that checks <think> tag format."""
 ```
 
 ## Rubrics
@@ -270,361 +321,220 @@ class XMLParser(Parser):
 
 ```python
 class Rubric:
-    """Base rubric for evaluation."""
+    """Base rubric class for combining multiple reward functions."""
     
     def __init__(
         self,
-        funcs: List[Callable] = None,
-        weights: List[float] = None,
-        parser: Parser = None,
+        funcs: List[RewardFunc] = [],
+        weights: List[float] = [],
+        parser: Parser = Parser(),
         **kwargs
     ):
         """
         Args:
             funcs: List of reward functions
-            weights: Weights for each function (default: all 1.0)
-            parser: Parser for structured output
-            **kwargs: Additional attributes
+            weights: Weights for each reward function
+            parser: Parser for extracting structured output
+            **kwargs: Additional attributes stored on the rubric
         """
     
-    def add_reward_func(
-        self,
-        func: Callable,
-        weight: float = 1.0
-    ):
-        """Add a reward function to the rubric."""
+    def get_reward_func_names(self) -> List[str]:
+        """Return names of all reward functions."""
+    
+    def get_reward_funcs(self) -> List[RewardFunc]:
+        """Return list of reward functions."""
+    
+    def get_reward_weights(self) -> List[float]:
+        """Return list of reward weights."""
     
-    def score_rollout_sync(
+    def add_reward_func(self, func: RewardFunc, weight: float = 1.0):
+        """Add a new reward function with weight."""
+    
+    async def call_reward_func(
         self,
-        prompt: str,
-        completion: Union[str, List[Dict]],
+        func: RewardFunc,
+        prompt: Union[str, List[ChatMessage]],
+        completion: Union[str, List[ChatMessage]],
         answer: str,
-        state: Dict[str, Any],
-        task: str = None
-    ) -> Dict[str, float]:
-        """Score a single rollout synchronously.
-        
-        Returns:
-            Dictionary with individual scores and 'reward' key
-        """
+        state: State,
+        task: str = "default",
+        info: Info = {},
+        **kwargs
+    ) -> float:
+        """Invoke a single reward function with appropriate arguments."""
     
     async def score_rollout(
         self,
-        prompt: str,
-        completion: Union[str, List[Dict]],
+        prompt: Union[str, List[ChatMessage]],
+        completion: Union[str, List[ChatMessage]],
         answer: str,
-        state: Dict[str, Any],
-        task: str = None
+        state: State,
+        task: str = "default",
+        info: Info = {},
+        **kwargs
     ) -> Dict[str, float]:
-        """Score a single rollout asynchronously."""
+        """Evaluate all reward functions for a single rollout."""
     
-    def score_rollouts(
+    async def score_rollouts(
         self,
-        prompts: List[str],
-        completions: List[Union[str, List[Dict]]],
+        prompts: List[Union[str, List[ChatMessage]]],
+        completions: List[Union[str, List[ChatMessage]]],
         answers: List[str],
-        states: List[Dict[str, Any]],
-        tasks: List[str] = None
+        states: List[State],
+        tasks: List[str],
+        infos: List[Info] = [],
+        **kwargs
     ) -> Dict[str, List[float]]:
-        """Score multiple rollouts in batch."""
+        """Compute reward scores for a group of rollouts."""
 ```
 
-### ToolRubric
+### RubricGroup
 
 ```python
-class ToolRubric(Rubric):
-    """Rubric for evaluating tool usage."""
+class RubricGroup(Rubric):
+    """Class for aggregating multiple rubrics."""
     
-    def __init__(
-        self,
-        tools: List[Callable] = None,
-        weights: List[float] = None,
-        **kwargs
-    ):
+    def __init__(self, rubrics: List[Rubric], **kwargs):
         """
         Args:
-            tools: List of tool functions
-            weights: Custom weights (default: auto-generated)
-        
-        Automatically includes:
-        - correct_answer_reward_func
-        - tool_execution_reward_func
-        - format_reward_func
-        - Per-tool reward functions
+            rubrics: List of rubrics to combine
+            **kwargs: Additional arguments passed to Rubric
         """
     
-    def evaluate_code(
+    def get_reward_func_names(self) -> List[str]:
+        """Return names from all rubrics."""
+    
+    def get_reward_funcs(self) -> List[RewardFunc]:
+        """Return functions from all rubrics."""
+    
+    def get_reward_weights(self) -> List[float]:
+        """Return weights from all rubrics."""
+    
+    async def score_rollouts(
         self,
-        code: str,
-        test_cases: str
-    ) -> float:
-        """Evaluate code against test cases.
-        
-        Args:
-            code: Python code to evaluate
-            test_cases: JSON string with test cases
-            
-        Returns:
-            Proportion of tests passed [0, 1]
-        """
+        prompts: List[Messages],
+        completions: List[Messages],
+        answers: List[str],
+        states: List[State],
+        tasks: List[str],
+        infos: List[Info] = [],
+        **kwargs
+    ) -> Dict[str, List[float]]:
+        """Run all rubrics sequentially and return aggregated scores."""
 ```
 
-### RubricGroup
+### ToolRubric
 
 ```python
-class RubricGroup(Rubric):
-    """Combine multiple rubrics."""
+class ToolRubric(Rubric):
+    """Rubric for evaluating tool usage and execution."""
     
     def __init__(
         self,
-        rubrics: List[Rubric]
+        tools: List[Callable],
+        weights: List[float] = [0.5, 0.3, 0.2],
+        **kwargs
     ):
         """
         Args:
-            rubrics: List of rubrics to combine
-            
-        Note: Functions with same name are summed
+            tools: List of available tools
+            weights: Weights for [correct_answer, tool_execution, format]
+            **kwargs: Additional arguments passed to Rubric
         """
 ```
 
-## Reward Functions
-
-### Common Signatures
-
-```python
-# Minimal signature
-def reward_func(completion: Union[str, List[Dict]]) -> float:
-    """Reward based only on completion."""
-    
-# Common signature
-def reward_func(
-    completion: Union[str, List[Dict]],
-    answer: str,
-    **kwargs
-) -> float:
-    """Reward based on completion and answer."""
-    
-# Full signature
-def reward_func(
-    prompt: str,
-    completion: Union[str, List[Dict]],
-    answer: str,
-    state: Dict[str, Any],
-    task: str,
-    **kwargs
-) -> float:
-    """Reward with full context."""
-```
-
-### Built-in Reward Functions
-
-```python
-# From XMLParser
-format_reward = parser.get_format_reward_func()
-
-# From ToolRubric
-correct_answer_reward = rubric.correct_answer_reward_func
-tool_execution_reward = rubric.tool_execution_reward_func
-
-# Per-tool rewards (automatically generated)
-calculator_reward = rubric.calculator_reward_func
-calculator_count = rubric.calculator_count_reward_func
-calculator_attempt = rubric.calculator_attempt_reward_func
-```
-
-## Training
-
-### GRPOConfig
-
-```python
-@dataclass
-class GRPOConfig:
-    """Configuration for GRPO training."""
-    
-    # Training parameters
-    learning_rate: float = 1e-5
-    batch_size: int = 32
-    group_size: int = 4
-    num_epochs: int = 3
-    gradient_accumulation_steps: int = 1
-    
-    # Generation parameters
-    temperature: float = 0.7
-    max_new_tokens: int = 512
-    top_p: float = 0.9
-    
-    # GRPO specific
-    kl_coef: float = 0.1
-    gamma: float = 1.0
-    gae_lambda: float = 0.95
-    
-    # Optimization
-    warmup_ratio: float = 0.1
-    weight_decay: float = 0.01
-    adam_epsilon: float = 1e-8
-    
-    # Efficiency
-    fp16: bool = False
-    gradient_checkpointing: bool = False
-    
-    # Logging
-    logging_steps: int = 10
-    eval_steps: int = 100
-    save_steps: int = 500
-    output_dir: str = "./output"
-```
-
-### GRPOTrainer
+### JudgeRubric
 
 ```python
-class GRPOTrainer:
-    """Trainer for Group Relative Policy Optimization."""
+class JudgeRubric(Rubric):
+    """Rubric using LLM-based evaluation."""
     
     def __init__(
         self,
-        model: PreTrainedModel,
-        tokenizer: PreTrainedTokenizer,
-        env: Environment,
-        config: GRPOConfig,
-        dataset: Dict[str, List] = None,
-        eval_dataset: Dict[str, List] = None
+        judge_models: List[str],
+        client: AsyncOpenAI,
+        template: str,
+        parser: Parser = None,
+        **kwargs
     ):
         """
         Args:
-            model: HuggingFace model
-            tokenizer: HuggingFace tokenizer
-            env: Environment for generation/evaluation
-            config: Training configuration
-            dataset: Pre-generated training data (optional)
-            eval_dataset: Evaluation data (optional)
+            judge_models: List of model names for judging
+            client: OpenAI client for judge models
+            template: Prompt template for evaluation
+            parser: Parser for judge responses
+            **kwargs: Additional arguments passed to Rubric
         """
-    
-    def train(self):
-        """Run training loop."""
-    
-    def evaluate(self) -> Dict[str, float]:
-        """Evaluate on validation set."""
-    
-    def save_model(self, output_dir: str):
-        """Save trained model."""
 ```
 
-## Tools
-
-### Tool Function Format
+## Type Definitions
 
 ```python
-def tool_name(arg1: type1, arg2: type2 = default) -> str:
-    """One-line description of the tool.
-    
-    Detailed description of what the tool does.
-    
-    Args:
-        arg1: Description of arg1
-        arg2: Description of arg2 (optional)
-        
-    Returns:
-        String result of tool execution
-        
-    Examples:
-        tool_name("input1") -> "output1"
-        tool_name("input2", arg2=value) -> "output2"
-        
-    Notes:
-        - Additional usage notes
-        - Error handling behavior
-    """
-    try:
-        # Tool implementation
-        result = process(arg1, arg2)
-        return str(result)
-    except Exception as e:
-        return f"Error: {str(e)}"
-```
-
-### Built-in Tools
+# Core types
+Messages = Union[str, List[ChatMessage]]
+MessageType = Literal["chat", "completion"]
+State = Dict[str, Any]
+Info = Dict[str, Any]
+SamplingArgs = Dict[str, Any]
 
-```python
-# Calculator
-from verifiers.tools import calculator
-result = calculator("2 + 2 * 3")  # "8"
+# Function types
+RewardFunc = Callable[..., Union[float, List[float], Dict[str, float]]]
 
-# Python executor
-from verifiers.tools import python
-result = python("print('Hello'); x = 5; print(x * 2)")  # "Hello\n10"
+# Input/Output types
+GenerateInputs = List[Dict[str, Any]]
+GenerateOutputs = Dict[str, Any]
+ProcessedOutputs = Dict[str, Any]
 
-# Search (example interface)
-from verifiers.tools import search
-results = search("quantum computing", max_results=3)
+# Message types
+ChatMessage = Dict[str, str]
+Message = Union[str, ChatMessage]
 ```
 
-## Utilities
+## Common Patterns
 
-### Async Helpers
+### Creating a Custom Environment
 
 ```python
-from verifiers.utils import run_async_with_retry
-
-result = await run_async_with_retry(
-    async_func,
-    max_retries=3,
-    retry_delay=1.0,
-    *args,
-    **kwargs
-)
+class MyCustomEnv(vf.MultiTurnEnv):
+    def __init__(self, **kwargs):
+        super().__init__(**kwargs)
+        # Add custom initialization
+    
+    def is_completed(self, messages, state, **kwargs):
+        """Define completion criteria."""
+        return some_condition
+    
+    def env_response(self, messages, state, **kwargs):
+        """Define environment responses."""
+        return response_message, updated_state
 ```
 
-### Dataset Loading
+### Creating a Custom Parser
 
 ```python
-from verifiers.utils import load_dataset_from_hub
-
-dataset = load_dataset_from_hub(
-    "username/dataset-name",
-    split="train",
-    streaming=False
-)
+class MyCustomParser(vf.Parser):
+    def parse(self, text: str) -> Any:
+        """Parse text according to custom logic."""
+        # Your parsing logic here
+        return parsed_data
+    
+    def get_format_reward_func(self):
+        """Return format compliance reward function."""
+        def format_reward_func(completion, **kwargs):
+            # Your format checking logic here
+            return format_score
+        return format_reward_func
 ```
 
-### Tokenization
+### Creating a Custom Rubric
 
 ```python
-from verifiers.utils import get_token_length
-
-# Get token count for pricing estimates
-n_tokens = get_token_length(
-    text="Your text here",
-    model="gpt-4"
-)
-```
-
-## Type Definitions
-
-```python
-from typing import TypedDict, Union, List, Dict, Any, Callable, Optional
-
-# Dataset entry
-class DatasetEntry(TypedDict):
-    prompt: str
-    answer: str
-    task: Optional[str]
-    
-# Message format
-class Message(TypedDict):
-    role: str  # "system", "user", "assistant"
-    content: str
-    
-# Rollout state
-State = Dict[str, Any]
-
-# Completion format
-Completion = Union[str, List[Message]]
-
-# Reward function
-RewardFunc = Callable[..., float]
-
-# Tool function
-ToolFunc = Callable[..., str]
-```
-
-This API reference provides comprehensive documentation for all major components of the verifiers framework. For detailed examples and usage patterns, refer to the other documentation sections.
\ No newline at end of file
+class MyCustomRubric(vf.Rubric):
+    def __init__(self, **kwargs):
+        super().__init__(**kwargs)
+    
+    def custom_reward(self, completion, answer, **kwargs):
+        """Custom reward function."""
+        # Your evaluation logic here
+        return reward_score
+```
\ No newline at end of file
---FILE---
@@ -6,15 +6,81 @@ Environments are the orchestration layer of the verifiers framework. They manage
 
 ```
 Environment (base class)
-├── SingleTurnEnv     # One-shot Q&A tasks
+├── MultiTurnEnv      # Interactive conversations (base for most environments)
+│   └── SingleTurnEnv # One-shot Q&A tasks (most common entry point)
 ├── ToolEnv           # Tool-augmented reasoning  
 ├── SmolaToolEnv      # SmolaAgents integration
 ├── DoubleCheckEnv    # Multi-stage verification
 ├── TextArenaEnv      # Game environments
-├── ReasoningGymEnv   # Reasoning benchmarks
-└── MultiTurnEnv      # Interactive conversations
+└── ReasoningGymEnv   # Reasoning benchmarks
 ```
 
+## Getting Started: SingleTurnEnv
+
+**Most users should start with `SingleTurnEnv`** for one-shot question-answer tasks. It's the simplest and most common environment type:
+
+```python
+import verifiers as vf
+
+# Load a dataset
+dataset = vf.load_example_dataset("gsm8k", split="train")
+
+# Create a simple environment
+vf_env = vf.SingleTurnEnv(
+    dataset=dataset,
+    system_prompt="Solve the problem step by step.",
+    parser=vf.ThinkParser(),
+    rubric=vf.Rubric(funcs=[correct_answer_func])
+)
+
+# Evaluate the environment
+results = vf_env.evaluate(
+    client=openai_client,
+    model="gpt-4",
+    num_examples=10
+)
+```
+
+**SingleTurnEnv is perfect for:**
+- Math problems and reasoning tasks
+- Classification and categorization
+- Translation tasks
+- Any task with clear input-output structure
+
+## MultiTurnEnv: Interactive Conversations
+
+`MultiTurnEnv` is the base class for interactive environments where the model and environment can have multiple exchanges:
+
+```python
+import verifiers as vf
+
+class MyMultiTurnEnv(vf.MultiTurnEnv):
+    def is_completed(self, messages, state, **kwargs):
+        """Define when the conversation should end."""
+        # End after 5 exchanges
+        return len(state['responses']) >= 5
+    
+    def env_response(self, messages, state, **kwargs):
+        """Define how the environment responds to the model."""
+        # Simple echo response
+        last_message = messages[-1]['content']
+        return {"role": "user", "content": f"You said: {last_message}"}, state
+
+# Use the custom environment
+vf_env = MyMultiTurnEnv(
+    dataset=dataset,
+    system_prompt="Have a conversation with the user.",
+    parser=parser,
+    rubric=rubric
+)
+```
+
+**MultiTurnEnv is ideal for:**
+- Interactive conversations
+- Multi-step reasoning tasks
+- Tool-augmented workflows
+- Games and simulations
+
 ## Core Environment Features
 
 ### Dataset Management
@@ -198,162 +264,71 @@ vf_env = TextArenaEnv(
 **Use TextArenaEnv when:**
 - Training on game-based tasks
 - Need interactive environment feedback
-- Examples: Wordle, word games, strategy games
-
-## ReasoningGymEnv: Reasoning Benchmarks
-
-Integration with reasoning gym benchmarks:
-
-```python
-import verifiers as vf
-from verifiers.envs.reasoninggym_env import ReasoningGymEnv
-
-vf_env = ReasoningGymEnv(
-    gym="arc_1d",
-    num_samples=4000,
-    max_concurrent=128,
-    seed=1,
-)
-```
-
-**Use ReasoningGymEnv when:**
-- Training on established reasoning benchmarks
-- Need standardized evaluation metrics
-- Examples: ARC, logical reasoning tasks
 
-## MultiTurnEnv: Interactive Conversations
+## Custom Environments
 
-For tasks requiring back-and-forth interaction (less commonly used):
+For nontrivial tasks, you'll want to write your own environment by extending `MultiTurnEnv`:
 
 ```python
 import verifiers as vf
 
-class CustomMultiTurnEnv(vf.MultiTurnEnv):
-    def __init__(self, dataset, max_turns=10):
-        super().__init__(
-            dataset=dataset,
-            system_prompt="You are a helpful tutor...",
-            max_turns=max_turns
-        )
+class MyCustomEnv(vf.MultiTurnEnv):
+    def __init__(self, **kwargs):
+        super().__init__(**kwargs)
+        # Add custom initialization
     
-    def env_response(self, messages, state):
-        """Generate environment's response to user."""
-        # Custom logic for generating responses
-        return response_message, updated_state
+    def is_completed(self, messages, state, **kwargs):
+        """Define completion criteria."""
+        # Your logic here
+        return some_condition
     
-    def is_completed(self, messages, state):
-        """Check if interaction should end."""
-        return state.get("completed", False)
-```
-
-**Use MultiTurnEnv when:**
-- Task requires dialogue or negotiation
-- Environment needs to respond dynamically
-- Examples: Tutoring, debugging conversations
-
-## Training Setup
-
-All environments work with the same training pattern:
+    def env_response(self, messages, state, **kwargs):
+        """Define environment responses."""
+        # Your logic here
+        return response_message, updated_state
 
-```python
-# Load model and setup training
-model, tokenizer = vf.get_model_and_tokenizer("Qwen/Qwen2.5-1.5B-Instruct")
-args = vf.grpo_defaults(run_name="my-experiment")
-
-# Common configuration overrides
-args.per_device_train_batch_size = 8
-args.num_generations = 16
-args.max_steps = 500
-
-trainer = vf.GRPOTrainer(
-    model=model,
-    processing_class=tokenizer,
-    env=vf_env,
-    args=args,
+# Use your custom environment
+vf_env = MyCustomEnv(
+    dataset=dataset,
+    parser=parser,
+    rubric=rubric
 )
-trainer.train()
 ```
 
-## Environment Selection Guide
-
-Choose your environment type based on task requirements:
-
-| Environment | Use Case | Examples |
-|-------------|----------|----------|
-| **SingleTurnEnv** | Simple Q&A | Math problems, classification |
-| **ToolEnv** | Need external tools | Code execution, calculations |
-| **SmolaToolEnv** | Advanced tools | Complex scientific computation |
-| **DoubleCheckEnv** | Self-verification | Critical reasoning tasks |
-| **TextArenaEnv** | Games/simulations | Wordle, strategy games |
-| **ReasoningGymEnv** | Benchmarks | ARC, logical reasoning |
-| **MultiTurnEnv** | Multi-turn chat | Tutoring, dialogue |
+## Environment Evaluation
 
-## Advanced Configuration
-
-### Custom System Prompts
+Environments are powerful evaluation tools, not just for training:
 
 ```python
-system_prompt = """
-Think step-by-step inside <think>...</think> tags.
-Then give your final answer.
-
-Format requirements:
-- Show your reasoning clearly
-- Give a definitive answer
-- Be concise but complete
-"""
-
-vf_env = vf.SingleTurnEnv(
-    dataset=dataset,
-    system_prompt=system_prompt
+# Evaluate a model on the environment
+results = vf_env.evaluate(
+    client=openai_client,
+    model="gpt-4",
+    num_examples=100,
+    rollouts_per_example=3
 )
-```
-
-### Custom Parsers and Rubrics
 
-```python
-# Custom parser for structured output
-parser = vf.XMLParser(fields=["reasoning", "answer"])
-
-# Custom reward function
-def custom_reward(completion, answer, **kwargs):
-    parsed = parser.parse(completion)
-    # Your custom evaluation logic
-    return reward_score
-
-rubric = vf.Rubric(
-    funcs=[custom_reward, parser.get_format_reward_func()],
-    weights=[0.8, 0.2]
+# Generate training data
+results = vf_env.generate(
+    client=openai_client,
+    model="gpt-4",
+    n_samples=1000
 )
 
-vf_env = vf.SingleTurnEnv(
-    dataset=dataset,
-    parser=parser,
-    rubric=rubric
+# Process results for training
+processed = vf_env.process_env_results(
+    prompts=results['prompts'],
+    completions=results['completions'],
+    states=results['states'],
+    rewards=results['rewards'],
+    processing_class=tokenizer
 )
 ```
 
-### Multi-GPU Setup
-
-All environments support distributed training:
-
-```bash
-# Start vLLM inference server
-CUDA_VISIBLE_DEVICES=0,1,2,3 vf-vllm --model 'Qwen/Qwen2.5-7B-Instruct' \
-    --tensor-parallel-size 4 --max-model-len 8192
-
-# Run training on separate GPUs  
-CUDA_VISIBLE_DEVICES=4,5,6,7 accelerate launch --config-file configs/zero3.yaml \
-    --num-processes 4 your_training_script.py
-```
-
-## Best Practices
-
-1. **Start Simple**: Begin with SingleTurnEnv and add complexity as needed
-2. **Use Built-ins**: Leverage `vf.load_example_dataset()` and `vf.grpo_defaults()`
-3. **Test First**: Verify your environment works before large-scale training
-4. **Monitor Training**: Use appropriate eval datasets and logging
-5. **Scale Gradually**: Start with small models and datasets
+## Key Gotchas
 
-Each environment type is optimized for specific use cases. The framework handles the complexity of distributed training, async generation, and reward computation automatically.
-</rewritten_file>
\ No newline at end of file
+1. **Parser Integration**: Always include format rewards from your parser in the rubric
+2. **State Management**: MultiTurnEnv maintains conversation state - be careful about state mutations
+3. **Completion Criteria**: Define clear completion criteria in `is_completed()` to avoid infinite loops
+4. **Error Handling**: Environments should gracefully handle parsing failures and API errors
+5. **Dataset Format**: Ensure your dataset has the expected columns (`question`, `answer`) or pre-format with `prompt` column
\ No newline at end of file
---FILE---
@@ -1,27 +1,27 @@
 # Examples
 
-This guide walks through real-world examples from the verifiers codebase, showing how to use different environment types for various tasks.
+This section provides practical examples of how to use the verifiers framework, based on real-world usage patterns from the examples folder.
 
-## Math Problem Solving with SingleTurnEnv
+## Quick Start: GSM8K Math Problem Solving
 
-The simplest approach for Q&A tasks using GSM8K dataset:
+A simple example using `SingleTurnEnv` for math problem solving:
 
 ```python
 import verifiers as vf
-from verifiers.utils.data_utils import extract_boxed_answer
+from verifiers.utils.data_utils import load_example_dataset, extract_boxed_answer
 
 # Load dataset
-dataset = vf.load_example_dataset("gsm8k", split="train")
-eval_dataset = vf.load_example_dataset("gsm8k", split="test")
+dataset = vf.load_example_dataset("gsm8k", split="train") 
+eval_dataset = vf.load_example_dataset("gsm8k", split="test").select(range(100))
 
-# System prompt for math problems
+# Define system prompt
 system_prompt = """
 Think step-by-step inside <think>...</think> tags.
 
 Then, give your final numerical answer inside \\boxed{{...}}.
 """
 
-# Parser extracts content after </think> and looks for boxed answers
+# Setup parser and rubric
 parser = vf.ThinkParser(extract_fn=extract_boxed_answer)
 
 def correct_answer_reward_func(completion, answer, **kwargs):
@@ -33,6 +33,7 @@ rubric = vf.Rubric(funcs=[
     parser.get_format_reward_func()
 ], weights=[1.0, 0.2])
 
+# Create environment
 vf_env = vf.SingleTurnEnv(
     dataset=dataset,
     eval_dataset=eval_dataset,
@@ -41,33 +42,24 @@ vf_env = vf.SingleTurnEnv(
     rubric=rubric,
 )
 
-# Training setup
-model_name = "Qwen/Qwen2.5-1.5B-Instruct"
-model, tokenizer = vf.get_model_and_tokenizer(model_name)
-args = vf.grpo_defaults(run_name="gsm8k-example")
-args.per_device_train_batch_size = 12
-args.num_generations = 12
-args.max_steps = 100
-
-trainer = vf.GRPOTrainer(
-    model=model,
-    processing_class=tokenizer,
-    env=vf_env,
-    args=args,
-    peft_config=vf.lora_defaults()
+# Evaluate the environment
+results = vf_env.evaluate(
+    client=openai_client,
+    model="gpt-4",
+    num_examples=10
 )
-trainer.train()
+print(results)
 ```
 
-## Tool-Augmented Math with ToolEnv
+## Tool-Augmented Math with Python
 
-For complex math problems requiring code execution:
+Using `ToolEnv` for complex mathematical reasoning with Python execution:
 
 ```python
 import verifiers as vf
 from verifiers.tools import python
+from verifiers.utils import load_example_dataset
 
-# System prompt for tool usage
 TOOL_PROMPT = """
 Think step-by-step inside <think>...</think> tags in each message, then either call a tool inside <tool>...</tool> tags, or give your final answer inside <answer>...</answer> tags.
 
@@ -84,10 +76,24 @@ Example usage:
 {{"name": "python", "args": {{"code": "import sympy\nx = sympy.symbols('x')\nprint(sympy.solve(x**2 - 4, x))"}}}}
 </tool>
 
+After concluding your message with a tool call,
+you will then see the tool's output inside <result> tags as a new message. \
+You may call tools multiple times if needed. \
+Tool state does not persist between calls. \
+Always use tools to solve problems whenever possible, rather than using your own knowledge.
+
 The <answer>...</answer> tags should contain only your final answer as a numeric expression.
+
+Example:
+<think>
+Let's submit the answer.
+</think>
+<answer>
+\\frac{{1}}{{2}}
+</answer>
 """
 
-dataset = vf.load_example_dataset("math", split="train")
+dataset = load_example_dataset("math", split="train")
 
 vf_env = vf.ToolEnv(
     dataset=dataset,
@@ -97,256 +103,320 @@ vf_env = vf.ToolEnv(
     max_steps=3
 )
 
-# Training with tool environment
-model_name = "willcb/Qwen2.5-7B-Math-Python-SFT"
-model, tokenizer = vf.get_model_and_tokenizer(model_name)
-run_name = "math-grpo_" + model_name.split("/")[-1].lower()
-
-training_args = vf.grpo_defaults(run_name=run_name)
-training_args.num_iterations = 2
-training_args.per_device_train_batch_size = 8
-training_args.num_generations = 8
-
-trainer = vf.GRPOTrainer(
-    model=model,
-    processing_class=tokenizer,
-    env=vf_env,
-    args=training_args,
+# Generate training data
+results = vf_env.generate(
+    client=openai_client,
+    model="gpt-4",
+    n_samples=100
 )
-trainer.train()
 ```
 
-## SmolaAgents Integration with SmolaToolEnv
+## Interactive Wordle Game
 
-Using SmolaAgents for advanced tool integration:
+Using `TextArenaEnv` for game-based training:
 
 ```python
 import verifiers as vf
-from verifiers.envs.smola_tool_env import SmolaToolEnv
-from verifiers.prompts.system_prompts import MATH_SMOLA_PROMPT_TEMPLATE
-from verifiers.prompts.few_shots import CALCULATOR_SMOLA_FEW_SHOTS
-
-try:    
-    from smolagents.default_tools import PythonInterpreterTool
-    from verifiers.tools.smolagents import CalculatorTool
-except ImportError:
-    raise ImportError("Please install smolagents to use SmolAgents tools.")
-
-dataset = vf.load_example_dataset("math", "train", n=6000)
-eval_aime24 = vf.load_example_dataset("aime2024", n=30)
-eval_aime25 = vf.load_example_dataset("aime2025", n=30)
-
-# Use SmolaAgents' PythonInterpreterTool with custom calculator
-python_tool = PythonInterpreterTool(
-    authorized_imports=["math", "sympy", "numpy"]
-)
-calculator_tool = CalculatorTool()
+from verifiers.envs.textarena_env import TextArenaEnv
 
-vf_env = SmolaToolEnv(
-    dataset=dataset,
-    eval_dataset=eval_dataset,
-    system_prompt=MATH_SMOLA_PROMPT_TEMPLATE,
-    few_shot=CALCULATOR_SMOLA_FEW_SHOTS,
-    tools=[python_tool, calculator_tool],
-    max_steps=5
+# Create game environment
+vf_env = TextArenaEnv(
+    game="Wordle-v0",
+    num_train_examples=2000, 
+    num_eval_examples=20,
 )
 
-model_name = "Qwen/Qwen2.5-7B-Instruct"
-model, tokenizer = vf.get_model_and_tokenizer(model_name)
-run_name = "math-smola-grpo_" + model_name.split("/")[-1].lower()
-
-args = vf.grpo_defaults(run_name=run_name)
-trainer = vf.GRPOTrainer(
-    model=model,
-    processing_class=tokenizer,
-    env=vf_env,
-    args=args,
+# Evaluate model performance
+results = vf_env.evaluate(
+    client=openai_client,
+    model="gpt-4",
+    num_examples=10
 )
-trainer.train()
 ```
 
-## Game Environment with TextArenaEnv
+## Multi-Turn Wiki Search
 
-Training on interactive games like Wordle:
+A complex example using custom `MultiTurnEnv` for interactive search:
 
 ```python
 import verifiers as vf
-from verifiers.envs.textarena_env import TextArenaEnv
-
-# Setup for Wordle training
-size = '7B'
-model_name = f'willcb/Qwen2.5-{size}-Wordle-SFT'
-model, tokenizer = vf.get_model_and_tokenizer(model_name)
-
-vf_env = TextArenaEnv(
-    game="Wordle-v0",
-    num_samples=2000, 
-    num_eval_samples=20
+from verifiers.rubrics.judge_rubric import JudgeRubric
+
+# Custom environment for wiki search
+class WikiSearchEnv(vf.MultiTurnEnv):
+    def __init__(self, **kwargs):
+        super().__init__(**kwargs)
+        self.max_turns = 10
+        
+    def is_completed(self, messages, state, **kwargs):
+        """End after max turns or when answer is found."""
+        return len(state['responses']) >= self.max_turns or state.get('found_answer', False)
+    
+    def env_response(self, messages, state, **kwargs):
+        """Process tool calls and provide results."""
+        # Extract tool calls from last message
+        last_message = messages[-1]['content']
+        
+        # Parse tool calls and execute them
+        # This is a simplified version - see wiki_search.py for full implementation
+        if '<tool>' in last_message:
+            # Execute tool and return result
+            tool_result = self.execute_tool_call(last_message)
+            return {"role": "user", "content": f"<result>{tool_result}</result>"}, state
+        
+        return {"role": "user", "content": "Please use tools to find the answer."}, state
+
+# Create environment with judge rubric
+judge_rubric = JudgeRubric(
+    judge_models=["gpt-4"],
+    client=openai_client,
+    template="""Evaluate this response for accuracy and completeness.
+
+Question: {prompt}
+Answer: {completion}
+Expected: {answer}
+
+Score from 0-10:""",
+    parser=vf.XMLParser(["score", "feedback"])
 )
 
-run_name = f"wordle-grpo-{size}"
-training_args = vf.grpo_defaults(run_name=run_name)
-training_args.num_iterations = 1
-training_args.per_device_train_batch_size = 8
-training_args.num_generations = 16
-training_args.gradient_accumulation_steps = 6
-training_args.max_prompt_length = 1024
-training_args.max_completion_length = 3072
-training_args.max_steps = 100
-training_args.mask_env_responses = True
-
-trainer = vf.GRPOTrainer(
-    model=model,
-    processing_class=tokenizer,
-    env=vf_env,
-    args=training_args,
+vf_env = WikiSearchEnv(
+    dataset=dataset,
+    system_prompt=system_prompt,
+    parser=parser,
+    rubric=judge_rubric
 )
-trainer.train()
 ```
 
-## Reasoning Benchmarks with ReasoningGymEnv
+## Custom Parser Example
 
-Training on reasoning gym benchmarks like ARC:
+Creating a custom parser for specific output formats:
 
 ```python
 import verifiers as vf
-from verifiers.envs.reasoninggym_env import ReasoningGymEnv
+import re
+
+class CodeParser(vf.Parser):
+    """Parse code blocks from markdown responses."""
+    
+    def parse(self, text: str) -> str:
+        """Extract code from markdown code blocks."""
+        code_match = re.search(r'```(?:\w+)?\n(.*?)\n```', text, re.DOTALL)
+        return code_match.group(1) if code_match else text
+    
+    def get_format_reward_func(self):
+        """Reward function for proper code block formatting."""
+        def format_reward_func(completion, **kwargs):
+            if isinstance(completion, str):
+                return 1.0 if '```' in completion else 0.0
+            return 0.0
+        return format_reward_func
+
+# Use custom parser
+parser = CodeParser()
+
+def code_correctness_reward(completion, answer, **kwargs):
+    """Check if generated code produces correct output."""
+    code = parser.parse(completion)
+    if not code:
+        return 0.0
+    
+    try:
+        # Execute code and compare with expected output
+        exec_result = exec_code_safely(code)
+        return 1.0 if exec_result == answer else 0.0
+    except:
+        return 0.0
 
-size = '14B'
-model_name = f'willcb/Qwen3-{size}-Arc-1D-SFT'
-model, tokenizer = vf.get_model_and_tokenizer(model_name)
-
-vf_env = ReasoningGymEnv(
-    gym="arc_1d",
-    num_samples=4000,
-    max_concurrent=128,
-    seed=1,
-)
-
-run_name = f"arc_1d-grpo-{size}"
-training_args = vf.grpo_defaults(run_name=run_name)
-training_args.num_iterations = 1
-training_args.per_device_train_batch_size = 4
-training_args.num_generations = 16
-training_args.gradient_accumulation_steps = 8
-training_args.max_concurrent = 512
-training_args.max_prompt_length = 1024
-training_args.max_completion_length = 4096
-training_args.max_steps = 500
+rubric = vf.Rubric(funcs=[
+    code_correctness_reward,
+    parser.get_format_reward_func()
+], weights=[0.8, 0.2])
 
-trainer = vf.GRPOTrainer(
-    model=model,
-    processing_class=tokenizer,
-    env=vf_env,
-    args=training_args,
+vf_env = vf.SingleTurnEnv(
+    dataset=dataset,
+    parser=parser,
+    rubric=rubric
 )
-trainer.train()
 ```
 
-## Self-Verification with DoubleCheckEnv
+## Custom Rubric Example
 
-Multi-stage verification workflow:
+Creating a custom rubric for specific evaluation criteria:
 
 ```python
 import verifiers as vf
-from verifiers.envs.doublecheck_env import DoubleCheckEnv   
-
-SIMPLE_PROMPT = """\
-You are a helpful assistant. In each turn, think step-by-step inside <think>...</think> tags, then give your final answer inside <answer>...</answer> tags.
-"""
-
-model_name = "Qwen/Qwen2.5-1.5B-Instruct"
-dataset = vf.load_example_dataset("math", "train", n=1000)
 
-vf_env = DoubleCheckEnv(
-    dataset=dataset,
-    system_prompt=SIMPLE_PROMPT,
-    few_shot=[]
+class MathRubric(vf.Rubric):
+    """Custom rubric for mathematical reasoning tasks."""
+    
+    def __init__(self, **kwargs):
+        super().__init__(**kwargs)
+        
+    def correctness_reward(self, completion, answer, **kwargs):
+        """Check if the final answer is correct."""
+        parsed = self.parser.parse(completion)
+        return 1.0 if parsed.answer.strip() == answer.strip() else 0.0
+    
+    def reasoning_steps_reward(self, completion, **kwargs):
+        """Reward for showing step-by-step reasoning."""
+        parsed = self.parser.parse(completion)
+        steps = parsed.reasoning.count('\n') + 1
+        return min(steps / 5.0, 1.0)  # Up to 5 steps = full score
+    
+    def mathematical_accuracy_reward(self, completion, **kwargs):
+        """Check for mathematical errors in reasoning."""
+        parsed = self.parser.parse(completion)
+        reasoning = parsed.reasoning.lower()
+        
+        # Check for common math errors
+        errors = 0
+        if '2+2=5' in reasoning:
+            errors += 1
+        if 'divide by zero' in reasoning:
+            errors += 1
+            
+        return max(0.0, 1.0 - errors * 0.5)  # -0.5 per error
+    
+    def format_reward(self, completion, **kwargs):
+        """Reward for proper formatting."""
+        return self.parser.get_format_reward_func()(completion)
+
+# Use custom rubric
+math_rubric = MathRubric(
+    funcs=[
+        MathRubric.correctness_reward,
+        MathRubric.reasoning_steps_reward,
+        MathRubric.mathematical_accuracy_reward,
+        MathRubric.format_reward
+    ],
+    weights=[0.5, 0.2, 0.2, 0.1],
+    parser=vf.XMLParser(["reasoning", "answer"])
 )
 
-model, tokenizer = vf.get_model_and_tokenizer(model_name)
-args = vf.grpo_defaults(run_name="doublecheck-{}".format(model_name.split("/")[-1].lower()))
-
-trainer = vf.GRPOTrainer(
-    model=model,
-    processing_class=tokenizer,
-    env=vf_env,
-    args=args,
+vf_env = vf.SingleTurnEnv(
+    dataset=dataset,
+    parser=vf.XMLParser(["reasoning", "answer"]),
+    rubric=math_rubric
 )
-trainer.train()
 ```
 
-## Infrastructure Setup
+## Environment Evaluation
+
+Environments are powerful evaluation tools:
 
-### Multi-GPU Training
+```python
+# Evaluate model performance
+results = vf_env.evaluate(
+    client=openai_client,
+    model="gpt-4",
+    num_examples=100,
+    rollouts_per_example=3
+)
 
-All examples support multi-GPU training with these commands:
+print(f"Average reward: {sum(results['rewards']) / len(results['rewards'])}")
+print(f"Correct answers: {sum(1 for r in results['rewards'] if r > 0.8)}")
 
-```bash
-# Start vLLM inference server (4 GPUs)
-CUDA_VISIBLE_DEVICES=0,1,2,3 vf-vllm --model 'Qwen/Qwen2.5-7B-Instruct' \
-    --tensor-parallel-size 4 --max-model-len 8192 --dtype bfloat16 \
-    --gpu-memory-utilization 0.9 --enable-prefix-caching \
-    --host 0.0.0.0 --port 8000
+# Generate training data
+results = vf_env.generate(
+    client=openai_client,
+    model="gpt-4",
+    n_samples=1000
+)
 
-# Run training on separate GPUs
-CUDA_VISIBLE_DEVICES=4,5,6,7 accelerate launch --config-file configs/zero3.yaml \
-    --num-processes 4 your_training_script.py
+# Process for training
+processed = vf_env.process_env_results(
+    prompts=results['prompts'],
+    completions=results['completions'],
+    states=results['states'],
+    rewards=results['rewards'],
+    processing_class=tokenizer
+)
 ```
 
-### Common Training Arguments
+## Training Integration
 
-Most examples use these patterns:
+Using environments with training frameworks:
 
 ```python
-# Basic configuration
-args = vf.grpo_defaults(run_name="my-experiment")
-
-# Common overrides
-args.per_device_train_batch_size = 8
-args.num_generations = 16
-args.gradient_accumulation_steps = 4
-args.max_steps = 500
-args.max_prompt_length = 1024
-args.max_completion_length = 2048
-
-# For parameter-efficient training
+# Setup model and training
+model, tokenizer = vf.get_model_and_tokenizer("Qwen/Qwen2.5-1.5B-Instruct")
+training_args = vf.grpo_defaults(run_name="my-experiment")
+
+# Configure training
+training_args.per_device_train_batch_size = 8
+training_args.num_generations = 16
+training_args.max_steps = 500
+
+# Create trainer
 trainer = vf.GRPOTrainer(
     model=model,
     processing_class=tokenizer,
     env=vf_env,
-    args=args,
-    peft_config=vf.lora_defaults()  # Add LoRA
+    args=training_args,
 )
+
+# Train
+trainer.train()
 ```
 
 ## Key Patterns
 
-### Dataset Loading
-```python
-# Built-in datasets
-dataset = vf.load_example_dataset("gsm8k", split="train")
-dataset = vf.load_example_dataset("math", "train", n=6000)
+### 1. Start Simple
+Begin with `SingleTurnEnv` and basic parsers:
 
-# Custom datasets should have 'question' and 'answer' columns
+```python
+vf_env = vf.SingleTurnEnv(
+    dataset=dataset,
+    parser=vf.ThinkParser(),
+    rubric=vf.Rubric(funcs=[correct_answer_func])
+)
 ```
 
-### Model Loading
+### 2. Add Complexity Gradually
+Add custom parsers and rubrics as needed:
+
 ```python
-# Standard pattern
-model, tokenizer = vf.get_model_and_tokenizer(model_name)
+# Custom parser for specific format
+parser = CustomParser()
 
-# All examples use this instead of manual loading
+# Custom rubric for specific evaluation
+rubric = CustomRubric()
+
+vf_env = vf.SingleTurnEnv(
+    dataset=dataset,
+    parser=parser,
+    rubric=rubric
+)
 ```
 
-### Training Configuration
+### 3. Use MultiTurnEnv for Interactive Tasks
+For tasks requiring multiple exchanges:
+
 ```python
-# Always start with defaults
-args = vf.grpo_defaults(run_name="descriptive-name")
+class MyMultiTurnEnv(vf.MultiTurnEnv):
+    def is_completed(self, messages, state, **kwargs):
+        return some_completion_condition
+    
+    def env_response(self, messages, state, **kwargs):
+        return response, updated_state
+```
+
+### 4. Always Include Format Rewards
+Ensure your rubric includes format compliance:
 
-# Then customize as needed
-args.per_device_train_batch_size = 8
-args.num_generations = 16
+```python
+rubric = vf.Rubric(funcs=[
+    task_specific_reward,
+    parser.get_format_reward_func()  # Always include this
+], weights=[0.8, 0.2])
 ```
 
-These examples show the actual patterns used in production. Each environment type is designed for specific use cases, and the framework handles the complexity of distributed training, async generation, and reward computation automatically.
\ No newline at end of file
+## Best Practices
+
+1. **Test Environments First**: Verify your environment works before large-scale training
+2. **Use Built-in Datasets**: Start with `vf.load_example_dataset()` for common tasks
+3. **Monitor Performance**: Use appropriate eval datasets and logging
+4. **Scale Gradually**: Start with small models and datasets
+5. **Document Format**: Clearly specify expected output format in system prompts
+6. **Handle Errors**: Ensure parsers and rubrics handle malformed input gracefully
\ No newline at end of file
---FILE---
@@ -1,190 +1,180 @@
-# Verifiers
+# Verifiers Documentation
 
-**Note: These docs are mostly written by Claude 4 Opus. Many things are wrong. This is here as a starting point for me to work from, and they will be gradually improved over time.**
+Welcome to the Verifiers documentation! Verifiers is a flexible framework for reinforcement learning with large language models (LLMs). It provides a modular architecture for creating evaluation environments, parsing structured outputs, and training models using automated reward signals.
 
-Verifiers is a flexible framework for reinforcement learning with large language models. It provides modular components for creating evaluation environments, parsing structured outputs, and training models using automated reward signals.
-
-## What does it do?
-
-Verifiers enables you to:
-
-- **Build custom evaluation environments** for any task
-- **Define multi-criteria reward functions** for nuanced evaluation  
-- **Train models using GRPO** (Group Relative Policy Optimization)
-- **Parse structured outputs** reliably with built-in validation
-- **Integrate tools** to extend model capabilities
-
-The framework emphasizes modularity and composability, allowing you to start simple and progressively add complexity as needed.
+## Quick Start
 
-## Documentation
+Get started with Verifiers in minutes:
 
-```{toctree}
-:maxdepth: 2
-:caption: Getting Started:
+```python
+import verifiers as vf
 
-overview
-examples
-```
+# Load a dataset
+dataset = vf.load_example_dataset("gsm8k", split="train")
 
-```{toctree}
-:maxdepth: 2
-:caption: Core Components:
+# Create a simple environment
+vf_env = vf.SingleTurnEnv(
+    dataset=dataset,
+    system_prompt="Solve the problem step by step.",
+    parser=vf.ThinkParser(),
+    rubric=vf.Rubric(funcs=[correct_answer_func])
+)
 
-environments
-parsers
-rubrics
-tools
+# Evaluate the environment
+results = vf_env.evaluate(
+    client=openai_client,
+    model="gpt-4",
+    num_examples=10
+)
 ```
 
-```{toctree}
-:maxdepth: 2
-:caption: Training & Advanced:
+## Core Concepts
 
-training
-advanced
-```
+Verifiers is built around three fundamental primitives:
 
-```{toctree}
-:maxdepth: 2
-:caption: Reference:
+### 1. Environments
+Manage the complete interaction flow between models, datasets, and evaluation.
 
-api_reference
-testing
-development
-```
-
-## Quick Start
+- **SingleTurnEnv**: One-shot Q&A tasks (most common entry point)
+- **MultiTurnEnv**: Interactive conversations and multi-step reasoning
+- **ToolEnv**: Tasks requiring external tools
+- **Custom Environments**: Write your own by extending base classes
 
-### Installation
+### 2. Parsers
+Extract structured information from model outputs.
 
-```bash
-# Install using uv (recommended)
-uv add verifiers
+- **XMLParser**: Convenience parser for XML-tagged fields
+- **ThinkParser**: Convenience parser for step-by-step reasoning
+- **Custom Parsers**: Write your own for specific output formats
 
-# Or clone and install locally
-git clone https://github.com/your-org/verifiers
-cd verifiers
-uv sync
-```
+### 3. Rubrics
+Combine multiple reward functions to evaluate model outputs.
 
-### Basic Example
+- **Base Rubric**: Combine multiple reward functions with weights
+- **RubricGroup**: Aggregate multiple rubrics
+- **Custom Rubrics**: Write your own for task-specific evaluation
 
-Here's a simple example using ThinkParser (for step-by-step reasoning):
+## Documentation Sections
 
-```python
-import verifiers as vf
+### Getting Started
+- **[Overview](overview.md)**: Core concepts and architecture
+- **[Examples](examples.md)**: Practical examples from real usage
+- **[Environments](environments.md)**: Environment types and usage
 
-# Load dataset 
-dataset = vf.load_example_dataset("gsm8k", split="train")
+### Core Components
+- **[Parsers](parsers.md)**: Structured output extraction
+- **[Rubrics](rubrics.md)**: Multi-criteria evaluation
+- **[API Reference](api_reference.md)**: Complete API documentation
 
-system_prompt = """
-Think step-by-step inside <think>...</think> tags.
-Then give your final answer.
-"""
+### Advanced Topics
+- **[Tools](tools.md)**: Tool integration and usage
+- **[Testing](testing.md)**: Testing environments and components
+- **[Development](development.md)**: Contributing to the framework
 
-# ThinkParser extracts content after </think>
-parser = vf.ThinkParser()
+## Key Design Principles
 
-def correct_answer_reward_func(completion, answer, **kwargs):
-    response = parser.parse_answer(completion) or ''
-    return 1.0 if response.strip() == answer.strip() else 0.0
+### 1. Start Simple
+Most environments provide sensible defaults:
 
-rubric = vf.Rubric(funcs=[
-    correct_answer_reward_func,
-    parser.get_format_reward_func()
-], weights=[1.0, 0.2])
+```python
+# Simple - environment chooses defaults
+vf_env = vf.SingleTurnEnv(dataset=dataset)
 
+# Custom - specify your own components
 vf_env = vf.SingleTurnEnv(
     dataset=dataset,
-    system_prompt=system_prompt,
-    parser=parser,
-    rubric=rubric,
+    parser=vf.ThinkParser(),
+    rubric=custom_rubric
 )
-
-# Load model and train
-model, tokenizer = vf.get_model_and_tokenizer("Qwen/Qwen2.5-1.5B-Instruct")
-args = vf.grpo_defaults(run_name="example")
-trainer = vf.GRPOTrainer(model=model, processing_class=tokenizer, env=vf_env, args=args)
-trainer.train()
 ```
 
-### Alternative: Using XMLParser for structured output
+### 2. Multi-Criteria Evaluation
+Real-world tasks have multiple success criteria:
 
 ```python
-import verifiers as vf
+rubric = vf.Rubric(funcs=[
+    correct_answer_func,      # Is it right?
+    reasoning_clarity_func,   # Is it well-explained?
+    format_compliance_func    # Does it follow instructions?
+], weights=[0.7, 0.2, 0.1])
+```
 
-dataset = vf.load_example_dataset("gsm8k", split="train")
+### 3. Incremental Complexity
+Start with basic environments and add complexity as needed:
 
-system_prompt = """
-Format your response as:
-<reasoning>
-Your step-by-step solution
-</reasoning>
-<answer>
-Your final answer
-</answer>
-"""
+1. Begin with `SingleTurnEnv` for Q&A tasks
+2. Use `MultiTurnEnv` for interactive tasks
+3. Write custom parsers for specific output formats
+4. Write custom rubrics for task-specific evaluation
 
-# XMLParser extracts structured fields
-parser = vf.XMLParser(fields=["reasoning", "answer"])
+## Environment Types
 
-def correct_answer_reward_func(completion, answer, **kwargs):
-    parsed = parser.parse(completion)
-    return 1.0 if parsed.answer == answer else 0.0
+Different environment types are designed for different tasks:
 
-rubric = vf.Rubric(funcs=[
-    correct_answer_reward_func,
-    parser.get_format_reward_func()
-], weights=[1.0, 0.2])
+| Environment | Use Case | Examples |
+|-------------|----------|----------|
+| **SingleTurnEnv** | One-shot Q&A | Math problems, classification |
+| **MultiTurnEnv** | Interactive conversations | Multi-step reasoning, dialogue |
+| **ToolEnv** | Need external tools | Code execution, calculations |
+| **TextArenaEnv** | Games/simulations | Wordle, strategy games |
+| **Custom** | Specific requirements | Write your own |
 
-vf_env = vf.SingleTurnEnv(
-    dataset=dataset,
-    system_prompt=system_prompt,
-    parser=parser,
-    rubric=rubric,
+## Training and Evaluation
+
+Environments are not just for training - they're also powerful evaluation tools:
+
+```python
+# Evaluate a model
+results = vf_env.evaluate(
+    client=openai_client,
+    model="gpt-4",
+    num_examples=100
 )
 
-# Training setup is the same
-model, tokenizer = vf.get_model_and_tokenizer("Qwen/Qwen2.5-1.5B-Instruct")
-args = vf.grpo_defaults(run_name="example")
-trainer = vf.GRPOTrainer(model=model, processing_class=tokenizer, env=vf_env, args=args)
-trainer.train()
+# Generate training data
+results = vf_env.generate(
+    client=openai_client,
+    model="gpt-4",
+    n_samples=1000
+)
 ```
 
-## Key Concepts
+The framework supports various training approaches:
+- **GRPO Trainer**: Reinforcement learning with the environment
+- **Verifiers**: Async FSDP environment training
+- **Custom Training**: Use environments as reward functions in your own training loops
+
+## Examples
 
-### 1. **Environments** orchestrate the evaluation process
-- Handle dataset management and prompt formatting
-- Execute model interactions (rollouts)
-- Integrate parsers and rubrics for complete evaluation
+See the [Examples](examples.md) section for complete working examples:
 
-### 2. **Parsers** extract structured information
-- ThinkParser for step-by-step reasoning (extracts content after `</think>`)
-- XMLParser for structured output with multiple fields
-- Built-in format validation and rewards
+- **GSM8K Math**: Simple Q&A with step-by-step reasoning
+- **Tool-Augmented Math**: Complex math with Python execution
+- **Interactive Wordle**: Game-based training
+- **Multi-Turn Wiki Search**: Interactive search with tools
+- **Custom Parsers**: Writing parsers for specific formats
+- **Custom Rubrics**: Writing rubrics for specific evaluation
 
-### 3. **Rubrics** define evaluation criteria
-- Combine multiple reward functions with weights
-- Support task-specific and general evaluations
-- Enable sophisticated multi-aspect scoring
+## Best Practices
 
-### 4. **Tools** extend model capabilities
-- Simple Python functions with clear signatures
-- Automatic discovery and schema generation
-- Safe execution with error handling
+1. **Start Simple**: Begin with `SingleTurnEnv` and basic parsers
+2. **Add Complexity**: Gradually add custom parsers and rubrics
+3. **Include Format Rewards**: Always include `parser.get_format_reward_func()` in rubrics
+4. **Test Thoroughly**: Test environments before large-scale training
+5. **Document Format**: Clearly specify expected output format in system prompts
+6. **Handle Errors**: Ensure parsers and rubrics handle malformed input gracefully
 
-## Why Verifiers?
+## Getting Help
 
-- **Modular Design**: Mix and match components for your use case
-- **Production Ready**: Used for training state-of-the-art models
-- **Efficient**: Async operations and batch processing built-in
-- **Flexible**: Support for any OpenAI-compatible API
-- **Extensible**: Easy to add custom environments, parsers, and rubrics
+- **Examples**: Check the [Examples](examples.md) section for working code
+- **API Reference**: See [API Reference](api_reference.md) for complete documentation
+- **Issues**: Report bugs and request features on GitHub
+- **Discussions**: Ask questions and share ideas on GitHub Discussions
 
-## Learn More
+## Contributing
 
-- Start with the [Overview](overview.md) for core concepts
-- Walk through [Examples](examples.md) to see real implementations
-- Deep dive into [Environments](environments.md), [Parsers](parsers.md), and [Rubrics](rubrics.md)
-- Learn about [Training](training.md) models with GRPO
-- Explore [Advanced](advanced.md) patterns for complex use cases
\ No newline at end of file
+We welcome contributions! See the [Development](development.md) guide for:
+- Setting up the development environment
+- Running tests
+- Contributing code
+- Code style guidelines
---FILE---
@@ -6,7 +6,45 @@ Verifiers is a flexible framework for reinforcement learning with large language
 
 The framework is built around three fundamental primitives that work together:
 
-### 1. Parser: Structured Output Extraction
+### 1. Environment: Task Orchestration
+
+Environments manage the complete interaction flow between models, datasets, and evaluation. **Most users should start with `SingleTurnEnv` or `MultiTurnEnv`**:
+
+```python
+import verifiers as vf
+
+# SingleTurnEnv: One-shot Q&A tasks (most common)
+vf_env = vf.SingleTurnEnv(
+    dataset=dataset,
+    system_prompt="Solve the problem step by step.",
+    parser=parser,
+    rubric=rubric
+)
+
+# MultiTurnEnv: Interactive conversations
+class MyMultiTurnEnv(vf.MultiTurnEnv):
+    def is_completed(self, messages, state, **kwargs):
+        # Define when conversation should end
+        return len(state['responses']) >= 5
+    
+    def env_response(self, messages, state, **kwargs):
+        # Define environment's response logic
+        return {"role": "user", "content": "Continue..."}, state
+```
+
+**SingleTurnEnv** is perfect for:
+- Question-answer tasks
+- Classification problems  
+- Translation tasks
+- Any task with clear input-output structure
+
+**MultiTurnEnv** is ideal for:
+- Interactive conversations
+- Multi-step reasoning
+- Tool-augmented tasks
+- Games and simulations
+
+### 2. Parser: Structured Output Extraction
 
 Parsers extract structured information from model outputs. The base `Parser` class simply returns text as-is, but specialized parsers can extract specific formats.
 
@@ -19,7 +57,7 @@ parser = vf.Parser()
 # ThinkParser extracts content after </think> tags
 parser = vf.ThinkParser()
 
-# XMLParser extracts structured fields
+# XMLParser extracts structured fields (recommended for most use cases)
 parser = vf.XMLParser(fields=["reasoning", "answer"])
 ```
 
@@ -41,7 +79,9 @@ print(parsed.reasoning)  # "First, I calculate..."
 print(parsed.answer)     # "4"
 ```
 
-### 2. Rubric: Multi-Criteria Evaluation
+**For nontrivial environments, users will want to write their own parsers** to handle specific output formats and requirements.
+
+### 3. Rubric: Multi-Criteria Evaluation
 
 Rubrics combine multiple reward functions to evaluate model outputs. The base `Rubric` class takes a list of functions and weights.
 
@@ -75,50 +115,32 @@ rubric = vf.Rubric(
 )
 ```
 
-### 3. Environment: Task Orchestration
-
-Environments bring everything together, managing the interaction flow between models, parsers, and rubrics:
-
-```python
-import verifiers as vf
-
-dataset = vf.load_example_dataset("gsm8k", split="train")
-
-vf_env = vf.SingleTurnEnv(
-    dataset=dataset,
-    system_prompt="Solve the problem step by step.",
-    parser=parser,
-    rubric=rubric
-)
-
-# Generate training data
-model, tokenizer = vf.get_model_and_tokenizer("Qwen/Qwen2.5-1.5B-Instruct")
-args = vf.grpo_defaults(run_name="example")
-trainer = vf.GRPOTrainer(model=model, processing_class=tokenizer, env=vf_env, args=args)
-```
+**For nontrivial environments, users will want to write their own rubrics** to define task-specific evaluation criteria.
 
 ## Why This Architecture?
 
 ### Separation of Concerns
-- **Parsing** handles format and structure
-- **Evaluation** defines what makes a good response  
-- **Orchestration** manages the interaction flow
+- **Environments** handle task orchestration and interaction flow
+- **Parsers** handle format and structure extraction
+- **Rubrics** define what makes a good response  
 
 ### Composability
 Build complex behaviors from simple components:
 - Combine multiple reward functions in a rubric
-- Use built-in rubric types like `MathRubric`, `ToolRubric`
+- Use built-in parsers like `XMLParser`, `ThinkParser` for common cases
 - Choose from different environment types for different tasks
+- Write custom parsers and rubrics for specific needs
 
 ### Flexibility
 - Support for both chat and completion APIs
 - Synchronous and asynchronous execution
 - Works with any OpenAI-compatible API
+- Environments are also evaluations - not just for training
 
 ## Key Design Principles
 
 ### 1. Start Simple
-Many environments provide sensible defaults:
+Most environments provide sensible defaults:
 
 ```python
 # Simple - let environment choose defaults
@@ -147,9 +169,9 @@ rubric = vf.Rubric(funcs=[
 Start with basic environments and add complexity as needed:
 
 1. Begin with `SingleTurnEnv` for Q&A tasks
-2. Use `ToolEnv` when models need external tools
-3. Try `DoubleCheckEnv` for verification workflows
-4. Use `MultiTurnEnv` for interactive tasks
+2. Use `MultiTurnEnv` for interactive tasks
+3. Write custom parsers for specific output formats
+4. Write custom rubrics for task-specific evaluation
 
 ## Quick Start Example
 
@@ -181,27 +203,46 @@ vf_env = vf.SingleTurnEnv(
     rubric=rubric
 )
 
-# 4. Setup and run training
-model, tokenizer = vf.get_model_and_tokenizer("Qwen/Qwen2.5-1.5B-Instruct")
-args = vf.grpo_defaults(run_name="quick-start")
-trainer = vf.GRPOTrainer(model=model, processing_class=tokenizer, env=vf_env, args=args)
-trainer.train()
+# 4. Evaluate the environment
+results = vf_env.evaluate(
+    client=openai_client,
+    model="gpt-4",
+    num_examples=10
+)
+print(results)
 ```
 
 ## Environment Types
 
 Different environment types are designed for different tasks:
 
-- **SingleTurnEnv**: One-shot Q&A tasks
+- **SingleTurnEnv**: One-shot Q&A tasks (most common)
+- **MultiTurnEnv**: Interactive conversations and multi-step reasoning
 - **ToolEnv**: Tasks requiring external tools (calculators, code execution)
-- **DoubleCheckEnv**: Multi-stage verification workflows
 - **TextArenaEnv**: Game-based environments
-- **ReasoningGymEnv**: Integration with reasoning gym benchmarks
+- **Custom Environments**: Write your own by extending `Environment` or `MultiTurnEnv`
+
+## Training and Evaluation
+
+Environments are not just for training - they're also powerful evaluation tools:
+
+```python
+# Evaluate a model
+results = vf_env.evaluate(
+    client=openai_client,
+    model="gpt-4",
+    num_examples=100
+)
 
-## Next Steps
+# Generate training data
+results = vf_env.generate(
+    client=openai_client,
+    model="gpt-4",
+    n_samples=1000
+)
+```
 
-- [**Environments**](environments.md): Learn about different environment types
-- [**Parsers**](parsers.md): Master structured output parsing
-- [**Rubrics**](rubrics.md): Design sophisticated evaluation criteria
-- [**Examples**](examples.md): Walk through real-world implementations
-- [**Training**](training.md): Train models with GRPO
\ No newline at end of file
+The framework supports various training approaches:
+- **GRPO Trainer**: Reinforcement learning with the environment
+- **Verifiers**: Async FSDP environment training
+- **Custom Training**: Use environments as reward functions in your own training loops
\ No newline at end of file
---FILE---
@@ -1,28 +1,57 @@
 # Parsers
 
-Parsers extract structured information from model outputs. While the framework supports custom parsers, **we strongly recommend using XMLParser** for its reliability, built-in validation, and format rewards.
+Parsers extract structured information from model outputs. The framework provides convenience parsers for common use cases, but **for nontrivial environments, users will want to write their own parsers** to handle specific output formats and requirements.
 
 ## Parser Hierarchy
 
 ```
 Parser (base class)
-├── XMLParser      # Recommended: XML-tagged field extraction
+├── XMLParser      # Convenience: XML-tagged field extraction
+├── ThinkParser    # Convenience: Extract content after </think> tags
 └── SmolaParser    # Specialized for Smolagents tool format
 ```
 
-## Why XMLParser?
+## When to Use Built-in Parsers
 
-XMLParser provides several advantages over plain text parsing:
+The built-in parsers (`XMLParser`, `ThinkParser`) are designed for common use cases:
 
-1. **Unambiguous Structure**: Clear field boundaries with XML tags
-2. **Format Validation**: Built-in reward functions for compliance
-3. **Flexible Fields**: Support for optional and alternative field names
-4. **Error Recovery**: Graceful handling of malformed outputs
-5. **Multi-format Support**: Works with both strings and message lists
+- **XMLParser**: When you need structured output with multiple fields
+- **ThinkParser**: When you want step-by-step reasoning with a final answer
+- **Base Parser**: When you just need raw text extraction
 
-## Basic XMLParser Usage
+For more complex requirements, extend the base `Parser` class.
 
-### Simple Fields
+## Base Parser
+
+The base `Parser` class provides the foundation for all parsers:
+
+```python
+from verifiers.parsers import Parser
+
+class Parser:
+    """Base parser class for extracting structured information from model outputs."""
+    
+    def parse(self, text: str) -> Any:
+        """Parse text and return structured data. Default: return text as-is."""
+        return text
+    
+    def parse_answer(self, completion: Messages) -> str | None:
+        """Extract the final answer from a completion."""
+        if isinstance(completion, str):
+            return self.parse(completion)
+        else:
+            return self.parse(completion[-1]["content"])
+    
+    def get_format_reward_func(self) -> Callable:
+        """Return a reward function that checks format compliance."""
+        def format_reward_func(completion: List[Dict[str, str]], **kwargs) -> float:
+            return 1.0  # Default: always return 1.0
+        return format_reward_func
+```
+
+## XMLParser: Structured Field Extraction
+
+`XMLParser` is a convenience parser for extracting structured fields from XML-tagged output:
 
 ```python
 from verifiers.parsers import XMLParser
@@ -66,27 +95,7 @@ print(parsed1.reasoning)  # Works
 print(parsed2.reasoning)  # Also works
 ```
 
-### Optional Fields
-
-Handle fields that may not always be present:
-
-```python
-parser = XMLParser(fields=["reasoning", "answer", "confidence"])
-
-output = """
-<reasoning>Simple addition</reasoning>
-<answer>4</answer>
-"""
-
-parsed = parser.parse(output)
-print(parsed.reasoning)    # "Simple addition"
-print(parsed.answer)       # "4"
-print(parsed.confidence)   # "" (empty string for missing fields)
-```
-
-## Format Enforcement
-
-### Built-in Format Rewards
+### Format Enforcement
 
 XMLParser provides a format reward function to encourage proper formatting:
 
@@ -103,352 +112,149 @@ reward = format_func(good_output)  # 1.0
 # Missing fields get lower reward
 bad_output = "The answer is 42"
 reward = format_func(bad_output)  # 0.0
-
-# Partial format gets partial reward
-partial_output = "<answer>42</answer>"
-reward = format_func(partial_output)  # 0.5 (has answer but missing reasoning)
 ```
 
-### Integrating Format Rewards
+## ThinkParser: Step-by-Step Reasoning
 
-Always include format rewards in your rubric:
+`ThinkParser` is a convenience parser for extracting content after `</think>` tags:
 
 ```python
-from verifiers.rubrics import Rubric
-
-parser = XMLParser(fields=["reasoning", "answer"])
+from verifiers.parsers import ThinkParser
 
-rubric = Rubric(
-    funcs=[
-        correct_answer_func,           # Weight: 0.8
-        parser.get_format_reward_func()  # Weight: 0.2
-    ],
-    weights=[0.8, 0.2],  # Format is important but not primary
-    parser=parser
-)
-```
+parser = ThinkParser()
 
-## Advanced Parsing Features
+# Model output: "<think>Let me calculate...</think>The answer is 4"
+# parser.parse_answer(output) returns: "The answer is 4"
 
-### Parsing from Message Lists
+# With custom extraction function
+def extract_boxed_answer(text):
+    import re
+    match = re.search(r'\\boxed\{([^}]+)\}', text)
+    return match.group(1) if match else text
 
-XMLParser handles both strings and OpenAI message formats:
-
-```python
-# String input
-string_output = "<reasoning>...</reasoning><answer>42</answer>"
-parsed = parser.parse(string_output)
-
-# Message list input (from chat models)
-messages = [
-    {"role": "assistant", "content": "<reasoning>...</reasoning>"},
-    {"role": "assistant", "content": "<answer>42</answer>"}
-]
-parsed = parser.parse(messages)  # Automatically concatenates
-```
-
-### Answer Extraction
-
-Special method for common answer-only parsing:
-
-```python
-parser = XMLParser(fields=["answer"])
-
-# Works with various formats
-outputs = [
-    "<answer>42</answer>",
-    "The answer is <answer>42</answer>.",
-    "<reasoning>...</reasoning>\n<answer>42</answer>",
-    [{"role": "assistant", "content": "<answer>42</answer>"}]
-]
-
-for output in outputs:
-    answer = parser.parse_answer(output)
-    print(answer)  # Always "42"
+parser = ThinkParser(extract_fn=extract_boxed_answer)
+# Now extracts boxed answers: "The answer is 4" -> "4"
 ```
 
-### Raw String Access
+### Format Rewards
 
-Access unparsed content when needed:
+ThinkParser provides format rewards for proper `<think>` tag usage:
 
 ```python
-output = "<reasoning>Complex\nMulti-line\nReasoning</reasoning>"
-parsed = parser.parse(output)
+parser = ThinkParser()
+format_func = parser.get_format_reward_func()
 
-# Parsed attribute (cleaned up)
-print(parsed.reasoning)  # "Complex Multi-line Reasoning"
+# Proper format
+good_output = "<think>Reasoning here</think>Final answer"
+reward = format_func(good_output)  # 1.0
 
-# Raw extraction
-raw = parser._extract_tag_content(output, "reasoning")
-print(raw)  # "Complex\nMulti-line\nReasoning"
+# Missing think tags
+bad_output = "Just the answer"
+reward = format_func(bad_output)  # 0.0
 ```
 
 ## Custom Parser Implementation
 
-If you need custom parsing logic, extend the base Parser:
+For nontrivial environments, you'll want to write your own parser by extending the base `Parser` class:
 
 ```python
 from verifiers.parsers import Parser
 import json
+import re
 
 class JSONParser(Parser):
     """Parse JSON-formatted responses."""
     
-    def __init__(self, schema=None):
+    def __init__(self, required_fields=None):
         super().__init__()
-        self.schema = schema
+        self.required_fields = required_fields or []
     
-    def parse(self, output):
-        """Extract JSON from model output."""
-        # Handle message lists
-        if isinstance(output, list):
-            output = " ".join(msg["content"] for msg in output)
+    def parse(self, text: str) -> dict:
+        """Extract JSON from text and validate required fields."""
+        # Find JSON in the text
+        json_match = re.search(r'\{.*\}', text, re.DOTALL)
+        if not json_match:
+            return {}
         
-        # Find JSON block
         try:
-            # Handle markdown code blocks
-            if "```json" in output:
-                start = output.find("```json") + 7
-                end = output.find("```", start)
-                json_str = output[start:end].strip()
-            else:
-                # Try to parse the whole output
-                json_str = output
-            
-            # Parse JSON
-            data = json.loads(json_str)
+            parsed = json.loads(json_match.group())
             
-            # Validate against schema if provided
-            if self.schema:
-                self.validate_schema(data)
-            
-            # Return as object with attribute access
-            return type('ParsedJSON', (), data)()
-            
-        except Exception as e:
-            # Return empty object on failure
-            return type('ParsedJSON', (), {})()
+            # Validate required fields
+            for field in self.required_fields:
+                if field not in parsed:
+                    parsed[field] = None
+                    
+            return parsed
+        except json.JSONDecodeError:
+            return {}
     
     def get_format_reward_func(self):
-        """Reward valid JSON format."""
-        def json_format_reward(completion, **kwargs):
+        """Reward function for proper JSON formatting."""
+        def format_reward_func(completion, **kwargs):
             try:
-                parsed = self.parse(completion)
-                # Check if parsing succeeded
-                return 1.0 if hasattr(parsed, '__dict__') else 0.0
+                # Check if completion contains valid JSON
+                if isinstance(completion, str):
+                    json_match = re.search(r'\{.*\}', completion, re.DOTALL)
+                    if json_match:
+                        json.loads(json_match.group())
+                        return 1.0
+                return 0.0
             except:
                 return 0.0
-        
-        return json_format_reward
-```
-
-## Parser Design Patterns
-
-### 1. Hierarchical Parsing
-
-For complex nested structures:
+        return format_reward_func
 
-```python
-# Main parser for outer structure
-main_parser = XMLParser(fields=["analysis", "solution"])
-
-# Sub-parser for inner structure  
-step_parser = XMLParser(fields=["description", "calculation", "result"])
-
-def parse_solution(output):
-    # First level parsing
-    parsed = main_parser.parse(output)
-    
-    # Parse steps within solution
-    steps = []
-    for step_match in re.finditer(r'<step>.*?</step>', parsed.solution, re.DOTALL):
-        step_parsed = step_parser.parse(step_match.group())
-        steps.append(step_parsed)
+class CodeParser(Parser):
+    """Parse code blocks from markdown."""
     
-    return parsed, steps
-```
-
-### 2. Fallback Parsing
-
-Handle multiple possible formats:
-
-```python
-class FlexibleParser(Parser):
-    def __init__(self):
-        self.xml_parser = XMLParser(["answer"])
-        self.json_parser = JSONParser()
+    def parse(self, text: str) -> str:
+        """Extract code from markdown code blocks."""
+        code_match = re.search(r'```(?:\w+)?\n(.*?)\n```', text, re.DOTALL)
+        return code_match.group(1) if code_match else text
     
-    def parse(self, output):
-        # Try XML first
-        xml_result = self.xml_parser.parse(output)
-        if xml_result.answer:
-            return xml_result
-        
-        # Fallback to JSON
-        json_result = self.json_parser.parse(output)
-        if hasattr(json_result, 'answer'):
-            return json_result
-        
-        # Last resort: regex
-        match = re.search(r'answer[:\s]+(\S+)', output, re.I)
-        if match:
-            result = type('Parsed', (), {'answer': match.group(1)})()
-            return result
-        
-        # Return empty
-        return type('Parsed', (), {'answer': ''})()
-```
-
-### 3. Validation Parsing
-
-Add validation to parsing:
-
-```python
-class ValidatedXMLParser(XMLParser):
-    def __init__(self, fields, validators=None):
-        super().__init__(fields)
-        self.validators = validators or {}
-    
-    def parse(self, output):
-        parsed = super().parse(output)
-        
-        # Run validators
-        for field, validator in self.validators.items():
-            if hasattr(parsed, field):
-                value = getattr(parsed, field)
-                if not validator(value):
-                    # Replace with empty on validation failure
-                    setattr(parsed, field, "")
-        
-        return parsed
-
-# Usage
-parser = ValidatedXMLParser(
-    fields=["reasoning", "answer"],
-    validators={
-        "answer": lambda x: x.isdigit(),  # Answer must be numeric
-        "reasoning": lambda x: len(x) > 10  # Reasoning must be substantial
-    }
-)
+    def get_format_reward_func(self):
+        """Reward function for proper code block formatting."""
+        def format_reward_func(completion, **kwargs):
+            if isinstance(completion, str):
+                return 1.0 if '```' in completion else 0.0
+            return 0.0
+        return format_reward_func
 ```
 
-## System Prompt Integration
+## Parser Integration with Rubrics
 
-Always communicate format expectations clearly:
+Always include format rewards from your parser in the rubric:
 
 ```python
-SYSTEM_PROMPT = """You are a helpful assistant. Format ALL responses as:
-
-<reasoning>
-Explain your step-by-step thought process here.
-Show your work and justify your approach.
-</reasoning>
+from verifiers.rubrics import Rubric
 
-<answer>
-Your final answer here
-</answer>
+parser = XMLParser(fields=["reasoning", "answer"])
 
-This exact format is required. Do not include any text outside these tags."""
+def correct_answer(completion, answer, **kwargs):
+    parsed = parser.parse(completion)
+    return 1.0 if parsed.answer == answer else 0.0
 
-env = SingleTurnEnv(
-    parser=XMLParser(["reasoning", "answer"]),
-    system_prompt=SYSTEM_PROMPT
+rubric = Rubric(
+    funcs=[
+        correct_answer,                    # Task-specific correctness
+        parser.get_format_reward_func()    # Format compliance
+    ],
+    weights=[0.8, 0.2],  # Format is important but not primary
+    parser=parser
 )
 ```
 
-## Common Pitfalls and Solutions
-
-### 1. Whitespace Handling
-
-XMLParser strips whitespace by default:
-
-```python
-output = """
-<answer>
-    42
-</answer>
-"""
-parsed = parser.parse(output)
-print(repr(parsed.answer))  # "42" not "    42    "
-```
-
-### 2. Special Characters
-
-XML special characters are handled automatically:
-
-```python
-output = '<answer>x < 5 && y > 3</answer>'
-parsed = parser.parse(output)
-print(parsed.answer)  # "x < 5 && y > 3"
-```
-
-### 3. Multiple Tag Instances
-
-Parser returns first occurrence by default:
+## Key Gotchas
 
-```python
-output = """
-<answer>Wrong: 41</answer>
-Actually, let me recalculate...
-<answer>Correct: 42</answer>
-"""
-parsed = parser.parse(output)
-print(parsed.answer)  # "Wrong: 41" (first occurrence)
-```
+1. **Format Rewards**: Always include `parser.get_format_reward_func()` in your rubric
+2. **Error Handling**: Parsers should gracefully handle malformed input
+3. **Answer Extraction**: Use `parse_answer()` for final answer extraction, `parse()` for full parsing
+4. **Message Lists**: Parsers handle both strings and OpenAI message formats
+5. **Custom Parsers**: For complex requirements, extend the base `Parser` class rather than trying to force built-in parsers
 
 ## Best Practices
 
-### 1. Field Naming
-- Use clear, descriptive field names
-- Provide alternatives for common variations
-- Keep field names consistent across your project
-
-### 2. Format Rewards
-- Always include format rewards (10-20% weight typically)
-- Use higher weights during initial training
-- Reduce weight once models learn the format
-
-### 3. Error Handling
-- Always provide fallback values
-- Log parsing failures for debugging
-- Consider partial credit for partial formatting
-
-### 4. Documentation
-- Document expected format in system prompts
-- Provide examples in few-shot prompts
-- Keep format simple and consistent
-
-## Performance Considerations
-
-### Efficient Parsing
-
-```python
-# Compile regex patterns once
-parser = XMLParser(fields=["reasoning", "answer"])
-
-# Reuse parser instance across multiple parses
-for output in outputs:
-    parsed = parser.parse(output)  # Reuses compiled patterns
-```
-
-### Batch Processing
-
-```python
-# Parse multiple outputs efficiently
-outputs = ["<answer>1</answer>", "<answer>2</answer>", ...]
-parsed_results = [parser.parse(output) for output in outputs]
-
-# Extract specific fields in bulk
-answers = [parser.parse_answer(output) for output in outputs]
-```
-
-## Integration with Training
-
-Parsers play a crucial role in the training pipeline:
-
-1. **During Generation**: Parse outputs to extract answers
-2. **In Reward Calculation**: Validate format compliance
-3. **For Data Filtering**: Remove malformed examples
-4. **In Evaluation**: Ensure consistent answer extraction
-
-The XMLParser's reliability and built-in validation make it the ideal choice for production reinforcement learning pipelines.
\ No newline at end of file
+1. **Start Simple**: Use built-in parsers for common cases
+2. **Write Custom**: Create custom parsers for specific output formats
+3. **Include Format Rewards**: Always include format compliance in evaluation
+4. **Test Thoroughly**: Test parsers with various input formats
+5. **Document Format**: Clearly document expected output format in system prompts
\ No newline at end of file
---FILE---
@@ -122,6 +122,62 @@ print(scores)
 # {'correct_answer': [1.0, 1.0], 'has_reasoning': [0.0, 0.0], 'reward': [0.8, 0.8]}
 ```
 
+## Custom Rubric Implementation
+
+**For nontrivial environments, users will want to write their own rubrics** to define task-specific evaluation criteria:
+
+```python
+from verifiers.rubrics import Rubric
+import re
+
+class MathRubric(Rubric):
+    """Custom rubric for mathematical reasoning tasks."""
+    
+    def __init__(self, **kwargs):
+        super().__init__(**kwargs)
+        
+    def correctness_reward(self, completion, answer, **kwargs):
+        """Check if the final answer is correct."""
+        parsed = self.parser.parse(completion)
+        return 1.0 if parsed.answer.strip() == answer.strip() else 0.0
+    
+    def reasoning_steps_reward(self, completion, **kwargs):
+        """Reward for showing step-by-step reasoning."""
+        parsed = self.parser.parse(completion)
+        steps = parsed.reasoning.count('\n') + 1
+        return min(steps / 5.0, 1.0)  # Up to 5 steps = full score
+    
+    def mathematical_accuracy_reward(self, completion, **kwargs):
+        """Check for mathematical errors in reasoning."""
+        parsed = self.parser.parse(completion)
+        reasoning = parsed.reasoning.lower()
+        
+        # Check for common math errors
+        errors = 0
+        if '2+2=5' in reasoning:
+            errors += 1
+        if 'divide by zero' in reasoning:
+            errors += 1
+            
+        return max(0.0, 1.0 - errors * 0.5)  # -0.5 per error
+    
+    def format_reward(self, completion, **kwargs):
+        """Reward for proper formatting."""
+        return self.parser.get_format_reward_func()(completion)
+
+# Use the custom rubric
+math_rubric = MathRubric(
+    funcs=[
+        MathRubric.correctness_reward,
+        MathRubric.reasoning_steps_reward,
+        MathRubric.mathematical_accuracy_reward,
+        MathRubric.format_reward
+    ],
+    weights=[0.5, 0.2, 0.2, 0.1],
+    parser=XMLParser(["reasoning", "answer"])
+)
+```
+
 ## Specialized Rubrics
 
 ### ToolRubric: Evaluating Tool Use
@@ -198,254 +254,106 @@ combined = RubricGroup([content_rubric, format_rubric, style_rubric])
 scores = combined.score_rollouts(prompts, completions, answers, states)
 ```
 
-## Advanced Reward Functions
-
-### State-Aware Rewards
-
-Use environment state for context-dependent evaluation:
-
-```python
-def efficiency_reward(completion, state, **kwargs):
-    """Reward based on number of attempts."""
-    attempts = state.get('attempts', 1)
-    return max(0, 1.0 - (attempts - 1) * 0.2)  # -0.2 per extra attempt
-
-def improvement_reward(completion, state, **kwargs):
-    """Reward if better than previous attempt."""
-    current_score = evaluate_answer(completion)
-    previous_score = state.get('previous_score', 0)
-    return 1.0 if current_score > previous_score else 0.0
-```
-
-### Task-Specific Rewards
-
-Different evaluation for different task types:
-
-```python
-def task_aware_reward(completion, answer, task, **kwargs):
-    """Evaluate based on task type."""
-    parsed = parser.parse(completion)
-    
-    if task == "classification":
-        # Exact match for classification
-        return 1.0 if parsed.answer == answer else 0.0
-    
-    elif task == "generation":
-        # Similarity for generation tasks
-        return calculate_similarity(parsed.answer, answer)
-    
-    elif task == "math":
-        # Numerical comparison for math
-        try:
-            return float(eval(parsed.answer)) == float(eval(answer))
-        except:
-            return 0.0
-    
-    return 0.0
-```
-
-### Multi-Aspect Rewards
-
-Evaluate multiple aspects in one function:
-
-```python
-def comprehensive_math_reward(completion, answer, **kwargs):
-    """Evaluate math solutions holistically."""
-    parsed = parser.parse(completion)
-    scores = {}
-    
-    # Correctness
-    try:
-        is_correct = float(eval(parsed.answer)) == float(eval(answer))
-        scores['correct'] = 1.0 if is_correct else 0.0
-    except:
-        scores['correct'] = 0.0
-    
-    # Method quality
-    scores['shows_work'] = 1.0 if '=' in parsed.reasoning else 0.0
-    scores['step_count'] = min(parsed.reasoning.count('\n') / 3, 1.0)
-    
-    # Clarity
-    scores['clear_final'] = 1.0 if 'therefore' in parsed.reasoning.lower() else 0.5
-    
-    # Weighted combination
-    return (scores['correct'] * 0.6 + 
-            scores['shows_work'] * 0.2 +
-            scores['step_count'] * 0.1 +
-            scores['clear_final'] * 0.1)
-```
-
-## Async Evaluation
-
-For expensive operations like API calls:
-
-```python
-import asyncio
-
-class APIValidationRubric(Rubric):
-    async def validate_with_api(self, answer):
-        """Expensive API validation."""
-        async with aiohttp.ClientSession() as session:
-            async with session.post(url, json={'answer': answer}) as resp:
-                return await resp.json()
-    
-    async def api_validation_reward(self, completion, **kwargs):
-        """Async reward function."""
-        parsed = self.parser.parse(completion)
-        result = await self.validate_with_api(parsed.answer)
-        return result['score']
-
-# Use async scoring
-async def score_with_validation():
-    scores = await rubric.score_rollout(
-        prompt=prompt,
-        completion=completion,
-        answer=answer,
-        state={}
-    )
-    return scores
-```
-
-## Design Patterns
-
-### 1. Progressive Evaluation
+## Rubric Integration with Environments
 
-Start simple, add complexity:
+Rubrics work seamlessly with environments for both evaluation and training:
 
 ```python
-# Phase 1: Basic correctness
-basic_rubric = Rubric(
-    funcs=[correct_answer],
-    weights=[1.0]
-)
-
-# Phase 2: Add format requirements
-format_rubric = Rubric(
-    funcs=[correct_answer, format_check],
-    weights=[0.8, 0.2]
+# Create environment with custom rubric
+vf_env = vf.SingleTurnEnv(
+    dataset=dataset,
+    parser=parser,
+    rubric=custom_rubric
 )
 
-# Phase 3: Full evaluation
-full_rubric = Rubric(
-    funcs=[correct_answer, format_check, reasoning_quality, efficiency],
-    weights=[0.5, 0.1, 0.3, 0.1]
+# Evaluate model performance
+results = vf_env.evaluate(
+    client=openai_client,
+    model="gpt-4",
+    num_examples=100
 )
-```
-
-### 2. Modular Rewards
 
-Create reusable reward functions:
-
-```python
-# Generic reward functions
-def length_penalty(max_length=500):
-    def reward(completion, **kwargs):
-        return max(0, 1.0 - len(completion) / max_length)
-    return reward
-
-def keyword_bonus(keywords):
-    def reward(completion, **kwargs):
-        found = sum(1 for kw in keywords if kw in completion.lower())
-        return min(found / len(keywords), 1.0)
-    return reward
-
-# Compose into rubrics
-rubric = Rubric(
-    funcs=[
-        correct_answer,
-        length_penalty(max_length=300),
-        keyword_bonus(['because', 'therefore', 'thus'])
-    ],
-    weights=[0.7, 0.1, 0.2]
+# Generate training data with rewards
+results = vf_env.generate(
+    client=openai_client,
+    model="gpt-4",
+    n_samples=1000
 )
 ```
 
-### 3. Conditional Rubrics
+## Advanced Rubric Patterns
 
-Different evaluation based on conditions:
+### 1. Context-Aware Evaluation
 
 ```python
-class ConditionalRubric(Rubric):
-    def score_rollout_sync(self, prompt, completion, answer, state, **kwargs):
-        # Choose rubric based on task complexity
-        if self.is_complex_task(prompt):
-            return self.complex_rubric.score_rollout_sync(
-                prompt, completion, answer, state, **kwargs
-            )
-        else:
-            return self.simple_rubric.score_rollout_sync(
-                prompt, completion, answer, state, **kwargs
-            )
+def context_aware_reward(completion, prompt, state, **kwargs):
+    """Evaluate based on conversation context."""
+    # Check if this is a follow-up question
+    if "previous" in state:
+        # Require reference to previous answer
+        if state["previous"] not in completion:
+            return 0.5  # Partial credit
+    return 1.0
 ```
 
-## Performance Optimization
-
-### Caching Expensive Operations
+### 2. Multi-Stage Evaluation
 
 ```python
-from functools import lru_cache
-
-class CachedRubric(Rubric):
-    @lru_cache(maxsize=1000)
-    def expensive_parse(self, completion):
-        """Cache parsing results."""
-        return complex_parsing_logic(completion)
+class MultiStageRubric(Rubric):
+    """Rubric that evaluates different stages of reasoning."""
     
-    def cached_reward(self, completion, **kwargs):
-        parsed = self.expensive_parse(completion)
-        return evaluate(parsed)
-```
-
-### Batch Processing
-
-```python
-def batch_similarity_reward(completions, answers):
-    """Compute similarities in batch for efficiency."""
-    # Vectorize all at once
-    completion_vecs = vectorize_batch(completions)
-    answer_vecs = vectorize_batch(answers)
+    def planning_reward(self, completion, **kwargs):
+        """Evaluate planning phase."""
+        # Extract planning from completion
+        return evaluate_planning(completion)
     
-    # Compute similarities
-    similarities = cosine_similarity(completion_vecs, answer_vecs)
+    def execution_reward(self, completion, **kwargs):
+        """Evaluate execution phase."""
+        # Extract execution from completion
+        return evaluate_execution(completion)
     
-    return similarities.diagonal().tolist()
+    def verification_reward(self, completion, **kwargs):
+        """Evaluate verification phase."""
+        # Extract verification from completion
+        return evaluate_verification(completion)
 ```
 
-## Best Practices
-
-### 1. Weight Selection
-- Start with equal weights, tune based on data
-- Correctness typically gets 50-80% weight
-- Format/style usually 10-20%
-- Adjust based on task priorities
-
-### 2. Reward Function Design
-- Return values in [0, 1] range
-- Make functions deterministic when possible
-- Handle edge cases gracefully
-- Document expected inputs/outputs
+### 3. Adaptive Rewards
 
-### 3. Modular Construction
-- Build small, focused reward functions
-- Combine them into task-specific rubrics
-- Reuse common patterns across projects
-
-### 4. Testing Rewards
 ```python
-# Test reward functions independently
-def test_reasoning_reward():
-    assert reasoning_quality("<reasoning>Step 1\nStep 2</reasoning>") > 0.3
-    assert reasoning_quality("<reasoning>x</reasoning>") < 0.2
-    assert reasoning_quality("") == 0.0
+class AdaptiveRubric(Rubric):
+    """Rubric that adapts based on model performance."""
+    
+    def __init__(self, **kwargs):
+        super().__init__(**kwargs)
+        self.performance_history = []
+    
+    def adaptive_reward(self, completion, **kwargs):
+        """Adjust reward based on historical performance."""
+        base_reward = self.base_reward_func(completion, **kwargs)
+        
+        # Adjust based on recent performance
+        if len(self.performance_history) > 10:
+            avg_performance = sum(self.performance_history[-10:]) / 10
+            if avg_performance < 0.5:
+                # Increase reward for struggling models
+                return min(1.0, base_reward * 1.2)
+        
+        return base_reward
 ```
 
-## Integration with Training
+## Key Gotchas
 
-Rubrics directly influence model behavior through reinforcement learning:
+1. **Parser Integration**: Always include format rewards from your parser
+2. **Weight Balancing**: Ensure weights sum to reasonable values (typically 1.0)
+3. **Error Handling**: Reward functions should handle parsing failures gracefully
+4. **Performance**: Keep reward functions efficient for batch processing
+5. **Custom Rubrics**: For complex tasks, write custom rubrics rather than trying to force built-in ones
 
-1. **Initial Training**: High weight on format compliance
-2. **Mid Training**: Balance correctness and quality
-3. **Fine-tuning**: Emphasize nuanced aspects
-4. **Evaluation**: Comprehensive multi-aspect scoring
+## Best Practices
 
-The modular design allows you to evolve evaluation criteria as models improve, ensuring continuous advancement toward desired behavior.
\ No newline at end of file
+1. **Start Simple**: Begin with basic correctness and format rewards
+2. **Add Complexity**: Gradually add more sophisticated evaluation criteria
+3. **Test Thoroughly**: Test rubrics with various input types
+4. **Document Intent**: Clearly document what each reward function evaluates
+5. **Monitor Performance**: Track how different reward components affect training
\ No newline at end of file
---FILE---
@@ -1,10 +1,40 @@
-# Training
+# Training and Evaluation
 
-The verifiers framework integrates with Group Relative Policy Optimization (GRPO) to train language models using reward signals from your environments. Training is designed to be simple and scalable.
+The verifiers framework supports both evaluation and training workflows. Environments are powerful evaluation tools that can also be used for training models using reinforcement learning.
 
-## Quick Start
+## Environment Evaluation
 
-Here's the basic pattern used in all examples:
+Environments are not just for training - they're excellent evaluation tools:
+
+```python
+import verifiers as vf
+
+# Create environment
+dataset = vf.load_example_dataset("gsm8k", split="train")
+vf_env = vf.SingleTurnEnv(dataset=dataset)
+
+# Evaluate model performance
+results = vf_env.evaluate(
+    client=openai_client,
+    model="gpt-4",
+    num_examples=100,
+    rollouts_per_example=3
+)
+
+print(f"Average reward: {sum(results['rewards']) / len(results['rewards'])}")
+print(f"Correct answers: {sum(1 for r in results['rewards'] if r > 0.8)}")
+
+# Generate training data
+results = vf_env.generate(
+    client=openai_client,
+    model="gpt-4",
+    n_samples=1000
+)
+```
+
+## Training with GRPO
+
+For users who want to train models, the framework integrates with Group Relative Policy Optimization (GRPO). Here's the basic pattern:
 
 ```python
 import verifiers as vf
@@ -200,269 +230,123 @@ vf_env = vf.SingleTurnEnv(
     rubric=rubric,
 )
 
-model_name = "Qwen/Qwen2.5-1.5B-Instruct"
-model, tokenizer = vf.get_model_and_tokenizer(model_name)
-
-args = vf.grpo_defaults(run_name="gsm8k-grpo")
-args.per_device_train_batch_size = 12
-args.num_generations = 12
-args.max_steps = 100
-
-trainer = vf.GRPOTrainer(
-    model=model,
-    processing_class=tokenizer,
-    env=vf_env,
-    args=args,
-    peft_config=vf.lora_defaults()
-)
+# Train
+model, tokenizer = vf.get_model_and_tokenizer("Qwen/Qwen2.5-1.5B-Instruct")
+args = vf.grpo_defaults(run_name="gsm8k-training")
+trainer = vf.GRPOTrainer(model=model, processing_class=tokenizer, env=vf_env, args=args)
 trainer.train()
 ```
 
-### Tool Training
+### Tool-Augmented Training
 
 ```python
 import verifiers as vf
 from verifiers.tools import python
 
-TOOL_PROMPT = """
-Think step-by-step inside <think>...</think> tags, then either call a tool or give your final answer.
-
-Tools can be called with JSON:
-<tool>
-{{"name": "python", "args": {{"code": "print(2+2)"}}}}
-</tool>
-"""
-
-dataset = vf.load_example_dataset("math", split="train")
-
+# Create tool environment
 vf_env = vf.ToolEnv(
     dataset=dataset,
-    system_prompt=TOOL_PROMPT,
     tools=[python],
     max_steps=3
 )
 
-model_name = "willcb/Qwen2.5-7B-Math-Python-SFT"
-model, tokenizer = vf.get_model_and_tokenizer(model_name)
-
-args = vf.grpo_defaults(run_name="math-tool-grpo")
-args.num_iterations = 2
-args.per_device_train_batch_size = 8
-args.num_generations = 8
-
-trainer = vf.GRPOTrainer(
-    model=model,
-    processing_class=tokenizer,
-    env=vf_env,
-    args=args,
-)
+# Train with tools
+model, tokenizer = vf.get_model_and_tokenizer("Qwen/Qwen2.5-7B-Instruct")
+args = vf.grpo_defaults(run_name="tool-training")
+trainer = vf.GRPOTrainer(model=model, processing_class=tokenizer, env=vf_env, args=args)
 trainer.train()
 ```
 
-### Game Training
+## Alternative Training Approaches
 
-```python
-import verifiers as vf
-from verifiers.envs.textarena_env import TextArenaEnv
+### Using Environments as Reward Functions
 
-model_name = 'willcb/Qwen2.5-7B-Wordle-SFT'
-model, tokenizer = vf.get_model_and_tokenizer(model_name)
+You can use environments as reward functions in your own training loops:
 
-vf_env = TextArenaEnv(
-    game="Wordle-v0",
-    num_samples=2000, 
-    num_eval_samples=20
+```python
+# Generate training data with rewards
+results = vf_env.generate(
+    client=openai_client,
+    model="gpt-4",
+    n_samples=1000
 )
 
-args = vf.grpo_defaults(run_name="wordle-grpo")
-args.num_iterations = 1
-args.per_device_train_batch_size = 8
-args.num_generations = 16
-args.gradient_accumulation_steps = 6
-args.max_prompt_length = 1024
-args.max_completion_length = 3072
-args.max_steps = 100
-args.mask_env_responses = True
-
-trainer = vf.GRPOTrainer(
-    model=model,
-    processing_class=tokenizer,
-    env=vf_env,
-    args=args,
+# Process for training
+processed = vf_env.process_env_results(
+    prompts=results['prompts'],
+    completions=results['completions'],
+    states=results['states'],
+    rewards=results['rewards'],
+    processing_class=tokenizer
 )
-trainer.train()
-```
-
-## Advanced Configuration
 
-### Custom Training Arguments
-
-```python
-args = vf.grpo_defaults(run_name="my-experiment")
-
-# Scale up for larger experiments
-args.per_device_train_batch_size = 4
-args.num_generations = 32
-args.gradient_accumulation_steps = 8
-args.max_concurrent = 512
-args.max_steps = 1000
-
-# Memory optimization
-args.gradient_checkpointing = True
-args.bf16 = True
-
-# Learning schedule
-args.learning_rate = 1e-6
-args.lr_scheduler_type = "constant_with_warmup"
-args.warmup_steps = 10
-
-# Logging and saving
-args.logging_steps = 1
-args.save_strategy = "steps"
-args.save_steps = 100
-args.report_to = "wandb"
+# Use in your own training loop
+for batch in processed:
+    # Your custom training logic here
+    pass
 ```
 
-### Environment Masking
+### Verifiers for Async FSDP Training
 
-For interactive environments, mask environment responses:
+The framework also supports async FSDP environment training through the verifiers package:
 
 ```python
-args.mask_env_responses = True  # Don't train on environment responses
-args.mask_truncated_completions = True  # Ignore truncated outputs
+# This is supported by prime-rl for async FSDP environment training
+# See the verifiers package for more details
 ```
 
-### Concurrent Generation
+## Best Practices
 
-```python
-args.max_concurrent = 512  # Parallel rollouts
-args.async_generation_timeout = 300.0  # Timeout for generation
-```
-
-## Training Scripts
-
-### Complete Training Script
+### 1. Start with Evaluation
+Before training, thoroughly evaluate your environment:
 
 ```python
-import verifiers as vf
-
-def main():
-    # Load dataset and create environment
-    dataset = vf.load_example_dataset("gsm8k", split="train")
-    vf_env = vf.SingleTurnEnv(dataset=dataset)
-    
-    # Load model
-    model, tokenizer = vf.get_model_and_tokenizer("Qwen/Qwen2.5-1.5B-Instruct")
-    
-    # Configure training
-    args = vf.grpo_defaults(run_name="my-experiment")
-    args.max_steps = 100
-    
-    # Create and run trainer
-    trainer = vf.GRPOTrainer(
-        model=model,
-        processing_class=tokenizer,
-        env=vf_env,
-        args=args,
-    )
-    trainer.train()
-
-if __name__ == "__main__":
-    main()
+# Test environment with a few examples
+results = vf_env.evaluate(
+    client=openai_client,
+    model="gpt-4",
+    num_examples=10
+)
+print(f"Average reward: {sum(results['rewards']) / len(results['rewards'])}")
 ```
 
-### Multi-GPU Script
-
-Save as `train.py`:
+### 2. Use Appropriate Model Sizes
+Start with smaller models for experimentation:
 
 ```python
-import verifiers as vf
-
-def main():
-    dataset = vf.load_example_dataset("math", "train", n=6000)
-    vf_env = vf.ToolEnv(dataset=dataset, tools=[vf.tools.python])
-    
-    model, tokenizer = vf.get_model_and_tokenizer("Qwen/Qwen2.5-7B-Instruct")
-    args = vf.grpo_defaults(run_name="multi-gpu-experiment")
-    
-    trainer = vf.GRPOTrainer(
-        model=model,
-        processing_class=tokenizer,
-        env=vf_env,
-        args=args,
-    )
-    trainer.train()
-
-if __name__ == "__main__":
-    main()
-```
+# Start small
+model, tokenizer = vf.get_model_and_tokenizer("Qwen/Qwen2.5-1.5B-Instruct")
 
-Run with:
-```bash
-accelerate launch --config-file configs/zero3.yaml --num-processes 4 train.py
+# Scale up when ready
+model, tokenizer = vf.get_model_and_tokenizer("Qwen/Qwen2.5-7B-Instruct")
 ```
 
-## Monitoring Training
-
-### Weights & Biases Integration
+### 3. Monitor Training
+Use evaluation datasets and logging:
 
 ```python
 args = vf.grpo_defaults(run_name="my-experiment")
-args.report_to = "wandb"
-args.log_completions = True  # Log sample completions
-
-# Will automatically log:
-# - Training loss
-# - Reward statistics
-# - Sample completions
-# - Model metrics
+args.eval_strategy = "steps"
+args.eval_steps = 100
+args.save_strategy = "steps"
+args.save_steps = 500
 ```
 
-### Manual Evaluation
+### 4. Handle Infrastructure
+For large-scale training, use proper infrastructure:
 
-```python
-# During training, evaluate on test set
-eval_results = trainer.env.evaluate(
-    client=trainer.oai_client,
-    model=trainer._get_model_name(),
-    sampling_args=trainer._get_sampling_args(),
-    num_samples=100
-)
-print(f"Eval reward: {eval_results['reward']}")
+```bash
+# Use vLLM for efficient generation
+vf-vllm --model 'Qwen/Qwen2.5-7B-Instruct' --tensor-parallel-size 4
+
+# Use DeepSpeed for efficient training
+accelerate launch --config-file configs/zero3.yaml training_script.py
 ```
 
-## Troubleshooting
-
-### Common Issues
-
-1. **CUDA Out of Memory**
-   ```python
-   args.per_device_train_batch_size = 2  # Reduce batch size
-   args.gradient_checkpointing = True     # Enable checkpointing
-   args.bf16 = True                       # Use half precision
-   ```
-
-2. **Slow Training**
-   ```python
-   args.max_concurrent = 256              # Increase concurrency
-   args.gradient_accumulation_steps = 8   # Larger effective batch
-   ```
-
-3. **vLLM Connection Issues**
-   ```bash
-   # Check vLLM server is running
-   curl http://localhost:8000/health
-   
-   # Check GPU usage
-   nvidia-smi
-   ```
-
-### Performance Tips
-
-1. **Use appropriate batch sizes**: Start small and scale up
-2. **Enable async generation**: Set `max_concurrent` appropriately
-3. **Use LoRA for large models**: Add `peft_config=vf.lora_defaults()`
-4. **Monitor GPU utilization**: Ensure GPUs are fully used
-5. **Use bf16**: Enable mixed precision training
-
-The training framework is designed to scale from single GPU experiments to large multi-GPU production runs. All examples follow the same basic patterns, making it easy to reproduce and extend the training setups.
\ No newline at end of file
+## Key Gotchas
+
+1. **Environment Testing**: Always test your environment before training
+2. **Reward Scaling**: Ensure rewards are in reasonable ranges (typically 0-1)
+3. **Format Rewards**: Always include format compliance in your rubric
+4. **Infrastructure**: Use appropriate infrastructure for your model size
+5. **Evaluation**: Regular evaluation helps catch training issues early
\ No newline at end of file
---FILE---
@@ -1,540 +1,730 @@
 # API Reference
 
-Complete API documentation for the verifiers framework.
+This document provides detailed API documentation for the core verifiers components.
 
 ## Environments
 
-### Base Environment
+### SingleTurnEnv
+
+**Most users should start with `SingleTurnEnv`** for one-shot question-answer tasks.
 
 ```python
-class Environment:
-    """Base class for all environments."""
+class SingleTurnEnv(MultiTurnEnv):
+    """Single-turn environment for Q&A tasks."""
     
     def __init__(
         self,
-        client: AsyncOpenAI | None = None,
-        model: str | None = None,
-        dataset: Dataset | None = None,
-        eval_dataset: Dataset | None = None,
+        dataset: Dataset,
         system_prompt: str | None = None,
-        few_shot: List[ChatMessage] = [],
-        parser: Parser = Parser(),
-        rubric: Rubric = Rubric(),
-        sampling_args: SamplingArgs = {},
-        message_type: MessageType = "chat",
-        max_workers: int = 512,
+        few_shot: List[Dict[str, str]] | None = None,
+        parser: Parser | None = None,
+        rubric: Rubric | None = None,
+        message_type: str = "chat",  # "chat" or "completion"
+        sampling_args: Dict[str, Any] | None = None,
         **kwargs
     ):
         """
         Args:
-            client: OpenAI-compatible client
-            model: Model name for generation
-            dataset: Training dataset with 'question' and 'answer' columns
-            eval_dataset: Evaluation dataset (optional)
-            system_prompt: System message for the model
-            few_shot: Few-shot examples as chat messages
+            dataset: Dataset with 'question' and 'answer' columns or 'info' dict
+            system_prompt: System prompt for the model
+            few_shot: Few-shot examples as message lists
             parser: Parser for extracting structured output
             rubric: Rubric for evaluation
-            sampling_args: Generation parameters
-            message_type: "chat" or "completion"
-            max_workers: Maximum concurrent workers
-            **kwargs: Additional attributes stored on the environment
-        """
-    
-    async def rollout(
-        self,
-        client: AsyncOpenAI,
-        model: str,
-        prompt: Messages,
-        answer: str = "",
-        task: str = "default",
-        info: Info = {},
-        sampling_args: SamplingArgs = {},
-        **kwargs
-    ) -> Tuple[Messages, State]:
-        """Execute a single rollout.
-        
-        Returns:
-            completion: Model's response
-            state: Rollout state dictionary
-        """
-    
-    def generate(
-        self,
-        inputs: GenerateInputs | Dataset,
-        client: AsyncOpenAI | OpenAI,
-        model: str | None = None,
-        sampling_args: SamplingArgs = {},
-        score_rollouts: bool = True,
-        max_concurrent: int = -1,
-        **kwargs
-    ) -> GenerateOutputs:
-        """Generate multiple rollouts with rewards.
-        
-        Returns:
-            Dictionary with prompts, completions, states, and rewards
+            message_type: "chat" (recommended) or "completion" format
+            sampling_args: vLLM-specific arguments for fine-grained control
         """
-    
-    def evaluate(
-        self,
-        client: AsyncOpenAI | OpenAI,
-        model: str,
-        sampling_args: SamplingArgs = {},
-        num_examples: int = -1,
-        rollouts_per_example: int = 1,
-        score_rollouts: bool = True,
-        max_concurrent: int = -1,
-        **kwargs
-    ) -> GenerateOutputs:
-        """Evaluate model performance on the environment."""
+```
+
+**Dataset Format**: Datasets should have either `answer` (str) or `info` (dict) columns:
+
+```python
+from datasets import Dataset
+from typing import List, Dict, Any
+
+# Option 1: Simple format with answer column
+dataset: Dataset = Dataset.from_list([
+    {"question": "What is 2+2?", "answer": "4"},
+    {"question": "What is 3*5?", "answer": "15"},
+])
+
+# Option 2: Complex format with info dict
+dataset: Dataset = Dataset.from_list([
+    {
+        "question": "Solve this math problem: 2+2", 
+        "info": {
+            "answer": "4",
+            "difficulty": "easy",
+            "category": "arithmetic"
+        }
+    }
+])
+```
+
+**Message Types**: The framework supports two formats:
+
+```python
+# Chat format (recommended for most cases)
+message_type = "chat"
+# Input: List[Dict[str, str]] with "role" and "content" keys
+# Example: [{"role": "user", "content": "What is 2+2?"}]
+# Supports: system prompts, few-shot examples, multi-turn conversations
+
+# Completion format (for legacy models)
+message_type = "completion"  
+# Input: str (raw text)
+# Example: "What is 2+2?"
+# Limited: no system prompts, no few-shot examples
+```
+
+**Sampling Arguments**: Pass vLLM-specific arguments for fine-grained control:
+
+```python
+from typing import Dict, Any
+
+sampling_args: Dict[str, Any] = {
+    "temperature": 0.7,
+    "top_p": 0.9,
+    "max_tokens": 2048,
+    "extra_body": {
+        "skip_special_tokens": False,  # vLLM flag
+        "spaces_between_special_tokens": False,  # vLLM flag
+        "logprobs": True,  # Get token-level logprobs
+        "top_logprobs": 5,  # Top-k logprobs per token
+    }
+}
 ```
 
 ### MultiTurnEnv
 
+Base class for interactive environments:
+
 ```python
 class MultiTurnEnv(Environment):
     """Base class for multi-turn interactive environments."""
     
     def __init__(
         self,
-        message_type: MessageType = 'chat',
-        max_turns: int = 10,
+        dataset: Dataset,
+        system_prompt: str | None = None,
+        few_shot: List[Dict[str, str]] | None = None,
+        parser: Parser | None = None,
+        rubric: Rubric | None = None,
+        message_type: str = "chat",  # "chat" or "completion"
+        sampling_args: Dict[str, Any] | None = None,
         **kwargs
     ):
         """
         Args:
-            message_type: "chat" or "completion"
-            max_turns: Maximum conversation turns
-            **kwargs: Additional arguments passed to Environment
+            dataset: Dataset with 'question' and 'answer' columns or 'info' dict
+            system_prompt: System prompt for the model
+            few_shot: Few-shot examples as message lists
+            parser: Parser for extracting structured output
+            rubric: Rubric for evaluation
+            message_type: "chat" (recommended) or "completion" format
+            sampling_args: vLLM-specific arguments for fine-grained control
         """
     
-    @abstractmethod
     def is_completed(
-        self,
-        messages: Messages,
-        state: State,
+        self, 
+        messages: List[Dict[str, str]], 
+        state: Dict[str, Any], 
         **kwargs
     ) -> bool:
-        """Check if interaction should end.
+        """
+        Define when the conversation should end.
         
-        Must be overridden by subclasses.
+        Args:
+            messages: List of conversation messages
+            state: Environment state dictionary
+            **kwargs: Additional arguments
+            
+        Returns:
+            True if conversation should end, False otherwise
         """
+        raise NotImplementedError
     
-    @abstractmethod
     def env_response(
-        self,
-        messages: Messages,
-        state: State,
+        self, 
+        messages: List[Dict[str, str]], 
+        state: Dict[str, Any], 
         **kwargs
-    ) -> Tuple[Message, State]:
-        """Generate environment's response.
+    ) -> tuple[Dict[str, str], Dict[str, Any]]:
+        """
+        Define how the environment responds to the model.
         
         Args:
-            messages: Conversation history
-            state: Current environment state
+            messages: List of conversation messages
+            state: Environment state dictionary
+            **kwargs: Additional arguments
             
         Returns:
-            response: Environment's response
-            state: Updated state
-            
-        Must be overridden by subclasses.
+            Tuple of (response_message, updated_state)
         """
-    
-    async def rollout(
-        self,
-        client: AsyncOpenAI,
-        model: str,
-        prompt: Messages,
-        answer: str = "",
-        task: str = "default",
-        info: Info = {},
-        sampling_args: SamplingArgs = {},
-        **kwargs
-    ) -> Tuple[Messages, State]:
-        """Generate a multi-turn rollout with the environment."""
+        raise NotImplementedError
 ```
 
-### SingleTurnEnv
+**State Object**: The `state` object contains rollout information and accumulates LLM responses:
 
 ```python
-class SingleTurnEnv(MultiTurnEnv):
-    """Environment for single-turn interactions (most common entry point)."""
-    
-    def __init__(
-        self,
-        message_type: MessageType = 'chat',
-        **kwargs
-    ):
-        """
-        Args:
-            message_type: "chat" or "completion"
-            **kwargs: Additional arguments passed to MultiTurnEnv
-        """
-    
-    def is_completed(
-        self,
-        messages: Messages,
-        state: State,
-        **kwargs
-    ) -> bool:
-        """Single-turn environments complete after one response."""
-        if len(state['responses']) > 0:
-            return True
-        return False
-    
-    def env_response(
-        self,
-        messages: Messages,
-        state: State,
-        **kwargs
-    ) -> Tuple[Message, State]:
-        """Never called in SingleTurnEnv - single turn only."""
-        return {'role': 'user', 'content': ""}, state
+from typing import Dict, Any, List
+
+# State structure
+state: Dict[str, Any] = {
+    "prompt": List[Dict[str, str]],  # Original prompt
+    "completion": List[Dict[str, str]],  # Model's response
+    "answer": str,  # Ground truth answer
+    "task": str,  # Task identifier
+    "info": Dict[str, Any],  # Additional metadata
+    "responses": List[Any],  # Full LLM response objects with token_ids, logprobs, etc.
+}
 ```
 
+The `state["responses"]` list accumulates the complete LLM response objects, which can include:
+- `token_ids`: List of token IDs
+- `logprobs`: Token-level log probabilities  
+- `finish_reason`: Why generation stopped
+- `usage`: Token usage statistics
+
 ### ToolEnv
 
+Environment for tool-augmented reasoning:
+
 ```python
-class ToolEnv(SingleTurnEnv):
-    """Environment with tool support."""
+class ToolEnv(MultiTurnEnv):
+    """Environment for tool-augmented reasoning tasks."""
     
     def __init__(
         self,
-        tools: List[Callable],
+        dataset: Dataset,
+        system_prompt: str | None = None,
+        few_shot: List[Dict[str, str]] | None = None,
+        tools: List[Callable] | None = None,
         max_steps: int = 3,
+        message_type: str = "chat",  # "chat" or "completion"
+        sampling_args: Dict[str, Any] | None = None,
         **kwargs
     ):
         """
         Args:
-            tools: List of tool functions
-            max_steps: Maximum tool execution steps
-            **kwargs: Additional arguments passed to SingleTurnEnv
-        """
-    
-    def execute_tool(
-        self,
-        tool_name: str,
-        arguments: Dict[str, Any]
-    ) -> str:
-        """Execute a tool with given arguments.
-        
-        Returns:
-            Tool execution result as string
+            dataset: Dataset with 'question' and 'answer' columns or 'info' dict
+            system_prompt: System prompt for the model
+            few_shot: Few-shot examples as message lists
+            tools: List of available tools (callable functions)
+            max_steps: Maximum number of tool use steps
+            message_type: "chat" (recommended) or "completion" format
+            sampling_args: vLLM-specific arguments for fine-grained control
         """
 ```
 
 ## Parsers
 
-### Base Parser
+### Parser
+
+Base parser class:
 
 ```python
 class Parser:
     """Base parser class for extracting structured information from model outputs."""
     
-    def __init__(self, **kwargs):
-        """Initialize parser with additional attributes."""
-        for key, value in kwargs.items():
-            setattr(self, key, value)
-    
     def parse(self, text: str) -> Any:
-        """Parse text and return structured data. Default: return text as-is."""
+        """
+        Parse text and return structured data.
+        
+        Args:
+            text: Raw text to parse
+            
+        Returns:
+            Parsed structured data (default: returns text as-is)
+        """
         return text
     
-    def parse_answer(self, completion: Messages) -> str | None:
-        """Extract the final answer from a completion."""
+    def parse_answer(
+        self, 
+        completion: Union[str, List[Dict[str, str]]]
+    ) -> str | None:
+        """
+        Extract the final answer from a completion.
+        
+        Args:
+            completion: Either a string (completion format) or list of messages (chat format)
+            
+        Returns:
+            Extracted answer string or None if not found
+        """
         if isinstance(completion, str):
             return self.parse(completion)
         else:
+            # For chat format, parse the last message's content
             return self.parse(completion[-1]["content"])
     
     def get_format_reward_func(self) -> Callable:
-        """Return a reward function that checks format compliance."""
+        """
+        Return a reward function that checks format compliance.
+        
+        Returns:
+            Function that returns float reward for format compliance
+        """
         def format_reward_func(completion: List[Dict[str, str]], **kwargs) -> float:
             return 1.0  # Default: always return 1.0
         return format_reward_func
     
-    def get_assistant_messages(self, completion: List[ChatMessage]) -> List[ChatMessage]:
-        """Helper function to extract assistant messages from a completion."""
+    def get_assistant_messages(self, completion: List[Dict[str, str]]) -> List[Dict[str, str]]:
+        """
+        Helper function to extract assistant messages from a completion.
+        
+        Args:
+            completion: List of conversation messages
+            
+        Returns:
+            List of assistant messages only
+        """
         return [msg for msg in completion if msg['role'] == 'assistant']
 ```
 
 ### XMLParser
 
+Convenience parser for XML-tagged field extraction:
+
 ```python
 class XMLParser(Parser):
-    """Convenience parser for extracting structured fields from XML-tagged output."""
+    """Parser for extracting structured fields from XML-tagged output."""
     
     def __init__(
-        self,
-        fields: List[Union[str, Tuple[str, ...]]],
-        answer_field: str = "answer"
+        self, 
+        fields: List[str | Tuple[str, ...]] | None = None
     ):
         """
         Args:
             fields: List of field names or tuples of alternative names
-            answer_field: Field name to use for answer extraction
+                   Example: ["reasoning", "answer"] or [("reasoning", "thinking"), "answer"]
         """
     
-    def parse(self, text: str, strip: bool = True) -> Any:
-        """Parse XML and return object with field attributes."""
-    
-    def parse_answer(self, completion: Messages) -> str | None:
-        """Extract the last answer from a completion."""
-    
-    def get_format_str(self) -> str:
-        """Return a string describing the expected format."""
-    
-    def get_format_reward_func(self) -> Callable:
-        """Return a reward function that checks XML format compliance."""
-    
-    def format(self, **kwargs) -> str:
-        """Format keyword arguments into XML string."""
+    def parse(self, text: str) -> Any:
+        """
+        Parse XML-tagged text and extract fields.
+        
+        Args:
+            text: XML-tagged text
+            
+        Returns:
+            Object with extracted fields as attributes
+        """
 ```
 
 ### ThinkParser
 
+Convenience parser for step-by-step reasoning:
+
 ```python
 class ThinkParser(Parser):
-    """Convenience parser for extracting content after </think> tags."""
+    """Parser for extracting content after </think> tags."""
     
-    def __init__(
-        self,
-        extract_fn: Callable[[str], str] = lambda x: x,
-        **kwargs
-    ):
+    def __init__(self, extract_fn: Callable[[str], str] | None = None):
         """
         Args:
-            extract_fn: Function to extract final answer from text after </think>
-            **kwargs: Additional arguments passed to Parser
+            extract_fn: Optional function to extract final answer from text
+                       Example: extract boxed answers with r'\\boxed\{([^}]+)\}'
         """
     
     def parse(self, text: str) -> str:
-        """Extract content after </think> tags and apply extract_fn."""
-    
-    def get_format_reward_func(self) -> Callable:
-        """Return a reward function that checks <think> tag format."""
+        """
+        Extract content after </think> tags.
+        
+        Args:
+            text: Text containing <think>...</think> tags
+            
+        Returns:
+            Content after </think> tags
+        """
 ```
 
 ## Rubrics
 
-### Base Rubric
+### Rubric
+
+Base rubric class for combining multiple reward functions:
 
 ```python
 class Rubric:
     """Base rubric class for combining multiple reward functions."""
     
     def __init__(
         self,
-        funcs: List[RewardFunc] = [],
-        weights: List[float] = [],
-        parser: Parser = Parser(),
-        **kwargs
+        funcs: List[Callable] | None = None,
+        weights: List[float] | None = None,
+        parser: Parser | None = None
     ):
         """
         Args:
             funcs: List of reward functions
-            weights: Weights for each reward function
+            weights: List of weights for each function (should sum to reasonable value)
             parser: Parser for extracting structured output
-            **kwargs: Additional attributes stored on the rubric
         """
     
-    def get_reward_func_names(self) -> List[str]:
-        """Return names of all reward functions."""
-    
-    def get_reward_funcs(self) -> List[RewardFunc]:
-        """Return list of reward functions."""
-    
-    def get_reward_weights(self) -> List[float]:
-        """Return list of reward weights."""
-    
-    def add_reward_func(self, func: RewardFunc, weight: float = 1.0):
-        """Add a new reward function with weight."""
-    
-    async def call_reward_func(
-        self,
-        func: RewardFunc,
-        prompt: Union[str, List[ChatMessage]],
-        completion: Union[str, List[ChatMessage]],
-        answer: str,
-        state: State,
-        task: str = "default",
-        info: Info = {},
-        **kwargs
-    ) -> float:
-        """Invoke a single reward function with appropriate arguments."""
-    
-    async def score_rollout(
+    def score_rollout_sync(
         self,
-        prompt: Union[str, List[ChatMessage]],
-        completion: Union[str, List[ChatMessage]],
+        prompt: Union[str, List[Dict[str, str]]],
+        completion: Union[str, List[Dict[str, str]]],
         answer: str,
-        state: State,
-        task: str = "default",
-        info: Info = {},
+        state: Dict[str, Any] | None = None,
+        task: str | None = None,
         **kwargs
     ) -> Dict[str, float]:
-        """Evaluate all reward functions for a single rollout."""
-    
-    async def score_rollouts(
-        self,
-        prompts: List[Union[str, List[ChatMessage]]],
-        completions: List[Union[str, List[ChatMessage]]],
-        answers: List[str],
-        states: List[State],
-        tasks: List[str],
-        infos: List[Info] = [],
-        **kwargs
-    ) -> Dict[str, List[float]]:
-        """Compute reward scores for a group of rollouts."""
-```
-
-### RubricGroup
-
-```python
-class RubricGroup(Rubric):
-    """Class for aggregating multiple rubrics."""
-    
-    def __init__(self, rubrics: List[Rubric], **kwargs):
         """
+        Score a single rollout synchronously.
+        
         Args:
-            rubrics: List of rubrics to combine
-            **kwargs: Additional arguments passed to Rubric
+            prompt: Input prompt (string or messages)
+            completion: Model response (string or messages)
+            answer: Ground truth answer
+            state: Environment state dictionary
+            task: Task type identifier
+            **kwargs: Additional arguments
+            
+        Returns:
+            Dictionary with individual scores and weighted reward
         """
     
-    def get_reward_func_names(self) -> List[str]:
-        """Return names from all rubrics."""
-    
-    def get_reward_funcs(self) -> List[RewardFunc]:
-        """Return functions from all rubrics."""
-    
-    def get_reward_weights(self) -> List[float]:
-        """Return weights from all rubrics."""
-    
-    async def score_rollouts(
+    def score_rollouts(
         self,
-        prompts: List[Messages],
-        completions: List[Messages],
+        prompts: List[Union[str, List[Dict[str, str]]]],
+        completions: List[Union[str, List[Dict[str, str]]]],
         answers: List[str],
-        states: List[State],
-        tasks: List[str],
-        infos: List[Info] = [],
+        states: List[Dict[str, Any]] | None = None,
+        tasks: List[str] | None = None,
         **kwargs
     ) -> Dict[str, List[float]]:
-        """Run all rubrics sequentially and return aggregated scores."""
+        """
+        Score multiple rollouts efficiently.
+        
+        Args:
+            prompts: List of input prompts
+            completions: List of model responses
+            answers: List of ground truth answers
+            states: List of environment state dictionaries
+            tasks: List of task type identifiers
+            **kwargs: Additional arguments
+            
+        Returns:
+            Dictionary with lists of individual scores and weighted rewards
+        """
 ```
 
 ### ToolRubric
 
+Rubric for evaluating tool usage:
+
 ```python
 class ToolRubric(Rubric):
-    """Rubric for evaluating tool usage and execution."""
+    """Rubric for evaluating tool-augmented reasoning."""
     
     def __init__(
         self,
         tools: List[Callable],
-        weights: List[float] = [0.5, 0.3, 0.2],
-        **kwargs
+        weights: List[float] | None = None,
+        parser: Parser | None = None
     ):
         """
         Args:
             tools: List of available tools
             weights: Weights for [correct_answer, tool_execution, format]
-            **kwargs: Additional arguments passed to Rubric
+            parser: Parser for extracting structured output
         """
 ```
 
+**Tool-specific rewards**:
+- `{tool}_reward`: 1.0 if tool used successfully, 0.0 otherwise
+- `{tool}_count`: Number of successful tool uses
+- `{tool}_attempt`: Number of tool use attempts
+
 ### JudgeRubric
 
+LLM-based evaluation rubric:
+
 ```python
 class JudgeRubric(Rubric):
-    """Rubric using LLM-based evaluation."""
+    """Rubric using another LLM to evaluate responses."""
     
     def __init__(
         self,
         judge_models: List[str],
-        client: AsyncOpenAI,
+        client: Any,
         template: str,
-        parser: Parser = None,
+        parser: Parser | None = None,
         **kwargs
     ):
         """
         Args:
-            judge_models: List of model names for judging
-            client: OpenAI client for judge models
+            judge_models: List of model names to use as judges
+            client: OpenAI-compatible client
             template: Prompt template for evaluation
-            parser: Parser for judge responses
-            **kwargs: Additional arguments passed to Rubric
+            parser: Parser for extracting judge scores
         """
 ```
 
-## Type Definitions
+### RubricGroup
+
+Combines multiple rubrics:
 
 ```python
-# Core types
-Messages = Union[str, List[ChatMessage]]
-MessageType = Literal["chat", "completion"]
-State = Dict[str, Any]
-Info = Dict[str, Any]
-SamplingArgs = Dict[str, Any]
-
-# Function types
-RewardFunc = Callable[..., Union[float, List[float], Dict[str, float]]]
-
-# Input/Output types
-GenerateInputs = List[Dict[str, Any]]
-GenerateOutputs = Dict[str, Any]
-ProcessedOutputs = Dict[str, Any]
-
-# Message types
-ChatMessage = Dict[str, str]
-Message = Union[str, ChatMessage]
+class RubricGroup:
+    """Combines multiple rubrics for comprehensive evaluation."""
+    
+    def __init__(self, rubrics: List[Rubric]):
+        """
+        Args:
+            rubrics: List of rubrics to combine
+        """
+    
+    def score_rollouts(
+        self,
+        prompts: List[Union[str, List[Dict[str, str]]]],
+        completions: List[Union[str, List[Dict[str, str]]]],
+        answers: List[str],
+        states: List[Dict[str, Any]] | None = None,
+        tasks: List[str] | None = None,
+        **kwargs
+    ) -> Dict[str, List[float]]:
+        """
+        Score using all rubrics and aggregate results.
+        
+        Returns:
+            Dictionary with aggregated scores from all rubrics
+        """
 ```
 
-## Common Patterns
+## Environment Methods
 
-### Creating a Custom Environment
+### evaluate()
+
+Evaluate a model on the environment:
 
 ```python
-class MyCustomEnv(vf.MultiTurnEnv):
-    def __init__(self, **kwargs):
-        super().__init__(**kwargs)
-        # Add custom initialization
-    
-    def is_completed(self, messages, state, **kwargs):
-        """Define completion criteria."""
-        return some_condition
-    
-    def env_response(self, messages, state, **kwargs):
-        """Define environment responses."""
-        return response_message, updated_state
+def evaluate(
+    self,
+    client: Any,
+    model: str,
+    num_examples: int | None = None,
+    rollouts_per_example: int = 1,
+    sampling_args: Dict[str, Any] | None = None,
+    **kwargs
+) -> Dict[str, Any]:
+    """
+    Evaluate a model on the environment.
+    
+    Args:
+        client: OpenAI-compatible client
+        model: Model name to evaluate
+        num_examples: Number of examples to evaluate (None = all)
+        rollouts_per_example: Number of rollouts per example
+        sampling_args: vLLM-specific arguments for fine-grained control
+        **kwargs: Additional arguments
+        
+    Returns:
+        Dictionary with evaluation results including:
+        - prompts: List of prompts used
+        - completions: List of model responses
+        - states: List of environment states
+        - rewards: List of reward scores
+        - metrics: Aggregated performance metrics
+    """
 ```
 
-### Creating a Custom Parser
+### generate()
+
+Generate training data with rewards:
 
 ```python
-class MyCustomParser(vf.Parser):
-    def parse(self, text: str) -> Any:
-        """Parse text according to custom logic."""
-        # Your parsing logic here
-        return parsed_data
-    
-    def get_format_reward_func(self):
-        """Return format compliance reward function."""
-        def format_reward_func(completion, **kwargs):
-            # Your format checking logic here
-            return format_score
-        return format_reward_func
+def generate(
+    self,
+    client: Any,
+    model: str,
+    n_samples: int,
+    sampling_args: Dict[str, Any] | None = None,
+    **kwargs
+) -> Dict[str, Any]:
+    """
+    Generate training data with rewards.
+    
+    Args:
+        client: OpenAI-compatible client
+        model: Model name to generate with
+        n_samples: Number of samples to generate
+        sampling_args: vLLM-specific arguments for fine-grained control
+        **kwargs: Additional arguments
+        
+    Returns:
+        Dictionary with generated data including:
+        - prompts: List of prompts
+        - completions: List of model responses
+        - states: List of environment states
+        - rewards: List of reward scores
+    """
 ```
 
-### Creating a Custom Rubric
+### process_env_results()
+
+Process results for training:
 
 ```python
-class MyCustomRubric(vf.Rubric):
-    def __init__(self, **kwargs):
-        super().__init__(**kwargs)
-    
-    def custom_reward(self, completion, answer, **kwargs):
-        """Custom reward function."""
-        # Your evaluation logic here
-        return reward_score
+def process_env_results(
+    self,
+    prompts: List[Union[str, List[Dict[str, str]]]],
+    completions: List[Union[str, List[Dict[str, str]]]],
+    states: List[Dict[str, Any]],
+    rewards: List[float],
+    processing_class: Any | None = None,
+    **kwargs
+) -> Any:
+    """
+    Process environment results for training.
+    
+    Args:
+        prompts: List of prompts
+        completions: List of model responses
+        states: List of environment states
+        rewards: List of reward scores
+        processing_class: Tokenizer or processing class
+        **kwargs: Additional arguments
+        
+    Returns:
+        Processed data ready for training
+    """
+```
+
+## Key Type Definitions
+
+```python
+from typing import Union, List, Dict, Any, Callable
+
+# Message formats
+Messages = List[Dict[str, str]]  # Chat format
+Completion = Union[str, Messages]  # Either format
+
+# Dataset formats
+DatasetRow = Dict[str, Union[str, Dict[str, Any]]]  # question + answer/info
+
+# State object
+State = Dict[str, Any]  # Environment state dictionary
+
+# Reward function signature
+RewardFunc = Callable[..., float]  # Returns float reward
+
+# Parser signature
+ParserFunc = Callable[[str], Any]  # Parses text to structured data
+
+# Sampling arguments
+SamplingArgs = Dict[str, Any]  # vLLM-specific arguments
+```
+
+## Message Format Examples
+
+### Chat Format (Recommended)
+
+```python
+from typing import List, Dict
+
+# Single message
+messages: List[Dict[str, str]] = [
+    {"role": "user", "content": "What is 2+2?"}
+]
+
+# Multi-turn conversation
+messages: List[Dict[str, str]] = [
+    {"role": "system", "content": "You are a helpful assistant."},
+    {"role": "user", "content": "What is 2+2?"},
+    {"role": "assistant", "content": "Let me think about this..."},
+    {"role": "user", "content": "Can you be more specific?"}
+]
+
+# Few-shot examples
+few_shot: List[Dict[str, str]] = [
+    {"role": "user", "content": "What is 1+1?"},
+    {"role": "assistant", "content": "1+1=2"},
+    {"role": "user", "content": "What is 2+2?"},
+    {"role": "assistant", "content": "2+2=4"}
+]
+```
+
+### Completion Format (Legacy)
+
+```python
+# Simple text completion
+completion: str = "The answer is 4."
+
+# With structured output
+completion: str = """
+<reasoning>
+To solve 2+2, I need to add two and two together.
+Two plus two equals four.
+</reasoning>
+<answer>
+4
+</answer>
+"""
+```
+
+## State Object Details
+
+The state object accumulates information throughout the rollout:
+
+```python
+from typing import Dict, Any, List
+
+# Initial state
+state: Dict[str, Any] = {
+    "prompt": [],  # Will be populated with original prompt
+    "completion": [],  # Will be populated with model response
+    "answer": "",  # Ground truth answer
+    "task": "",  # Task identifier
+    "info": {},  # Additional metadata from dataset
+    "responses": [],  # Will accumulate LLM response objects
+}
+
+# After first turn
+state: Dict[str, Any] = {
+    "prompt": [{"role": "user", "content": "What is 2+2?"}],
+    "completion": [{"role": "assistant", "content": "Let me think..."}],
+    "answer": "4",
+    "task": "math",
+    "info": {"difficulty": "easy"},
+    "responses": [response_object],  # Full LLM response with token_ids, logprobs, etc.
+}
+```
+
+## Sampling Arguments Reference
+
+Common vLLM-specific arguments:
+
+```python
+from typing import Dict, Any
+
+# Basic sampling
+sampling_args: Dict[str, Any] = {
+    "temperature": 0.7,
+    "top_p": 0.9,
+    "max_tokens": 2048,
+    "stop": ["</answer>", "\n\n"],
+}
+
+# With token-level information
+sampling_args: Dict[str, Any] = {
+    "temperature": 0.7,
+    "max_tokens": 2048,
+    "extra_body": {
+        "logprobs": True,  # Get token-level logprobs
+        "top_logprobs": 5,  # Top-k logprobs per token
+        "skip_special_tokens": False,  # vLLM flag
+        "spaces_between_special_tokens": False,  # vLLM flag
+    }
+}
+
+# Advanced vLLM features
+sampling_args: Dict[str, Any] = {
+    "extra_body": {
+        "use_beam_search": True,  # Use beam search
+        "best_of": 5,  # Number of candidates
+        "ignore_eos": True,  # Don't stop at EOS token
+    }
+}
 ```
\ No newline at end of file
---FILE---
@@ -21,16 +21,19 @@ Environment (base class)
 
 ```python
 import verifiers as vf
+from typing import List, Dict, Any, Union
+from datasets import Dataset
 
 # Load a dataset
-dataset = vf.load_example_dataset("gsm8k", split="train")
+dataset: Dataset = vf.load_example_dataset("gsm8k", split="train")
 
 # Create a simple environment
 vf_env = vf.SingleTurnEnv(
     dataset=dataset,
     system_prompt="Solve the problem step by step.",
-    parser=vf.ThinkParser(),
-    rubric=vf.Rubric(funcs=[correct_answer_func])
+    parser=parser,
+    rubric=rubric,
+    message_type="chat"  # Recommended: use "chat" for most cases
 )
 
 # Evaluate the environment
@@ -53,14 +56,16 @@ results = vf_env.evaluate(
 
 ```python
 import verifiers as vf
+from typing import List, Dict, Any, Union
 
 class MyMultiTurnEnv(vf.MultiTurnEnv):
-    def is_completed(self, messages, state, **kwargs):
+    def is_completed(self, messages: List[Dict[str, str]], state: Dict[str, Any], **kwargs) -> bool:
         """Define when the conversation should end."""
         # End after 5 exchanges
+        # state["responses"] contains full LLM response objects with token_ids, logprobs, etc.
         return len(state['responses']) >= 5
     
-    def env_response(self, messages, state, **kwargs):
+    def env_response(self, messages: List[Dict[str, str]], state: Dict[str, Any], **kwargs) -> tuple[Dict[str, str], Dict[str, Any]]:
         """Define how the environment responds to the model."""
         # Simple echo response
         last_message = messages[-1]['content']
@@ -71,7 +76,8 @@ vf_env = MyMultiTurnEnv(
     dataset=dataset,
     system_prompt="Have a conversation with the user.",
     parser=parser,
-    rubric=rubric
+    rubric=rubric,
+    message_type="chat"  # Recommended format
 )
 ```
 
@@ -85,19 +91,66 @@ vf_env = MyMultiTurnEnv(
 
 ### Dataset Management
 
-Every environment handles datasets uniformly:
+Every environment handles datasets uniformly. Datasets should have either `answer` (str) or `info` (dict) columns:
 
 ```python
 import verifiers as vf
+from datasets import Dataset
+from typing import List, Dict, Any
 
 # Built-in datasets
-dataset = vf.load_example_dataset("gsm8k", split="train")
-dataset = vf.load_example_dataset("math", "train", n=6000)
+dataset: Dataset = vf.load_example_dataset("gsm8k", split="train")
+dataset: Dataset = vf.load_example_dataset("math", "train", n=6000)
+
+# Custom datasets - Option 1: Simple format with answer column
+dataset = Dataset.from_list([
+    {"question": "What is 2+2?", "answer": "4"},
+    {"question": "What is 3*5?", "answer": "15"},
+])
+
+# Custom datasets - Option 2: Complex format with info dict
+dataset = Dataset.from_list([
+    {
+        "question": "Solve this math problem: 2+2", 
+        "info": {
+            "answer": "4",
+            "difficulty": "easy",
+            "category": "arithmetic"
+        }
+    },
+    {
+        "question": "What is the capital of France?",
+        "info": {
+            "answer": "Paris",
+            "difficulty": "easy", 
+            "category": "geography"
+        }
+    }
+])
 
-# Custom datasets should have 'question' and 'answer' columns
 # Environments automatically format prompts based on dataset structure
 ```
 
+### Message Types: Chat vs Completion
+
+The framework supports two message formats:
+
+```python
+# Chat format (recommended for most cases)
+message_type = "chat"
+# Input: List[Dict[str, str]] with "role" and "content" keys
+# Example: [{"role": "user", "content": "What is 2+2?"}]
+# Supports: system prompts, few-shot examples, multi-turn conversations
+
+# Completion format (for legacy models)
+message_type = "completion"  
+# Input: str (raw text)
+# Example: "What is 2+2?"
+# Limited: no system prompts, no few-shot examples
+```
+
+**Recommendation: Use "chat" format in the vast majority of cases** as it's more flexible and supports system prompts and few-shot examples.
+
 ### Automatic Setup
 
 Environments often provide sensible defaults:
@@ -111,7 +164,8 @@ vf_env = vf.SingleTurnEnv(
     dataset=dataset,
     system_prompt="Custom instructions...",
     parser=vf.ThinkParser(),
-    rubric=custom_rubric
+    rubric=custom_rubric,
+    message_type="chat"  # Explicitly set recommended format
 )
 ```
 
@@ -121,8 +175,9 @@ Perfect for tasks with a single question-answer exchange:
 
 ```python
 import verifiers as vf
+from typing import Union, List, Dict
 
-dataset = vf.load_example_dataset("gsm8k", split="train")
+dataset: Dataset = vf.load_example_dataset("gsm8k", split="train")
 
 system_prompt = """
 Think step-by-step inside <think>...</think> tags.
@@ -131,7 +186,7 @@ Then give your final answer.
 
 parser = vf.ThinkParser()
 
-def correct_answer_reward_func(completion, answer, **kwargs):
+def correct_answer_reward_func(completion: Union[str, List[Dict[str, str]]], answer: str, **kwargs) -> float:
     response = parser.parse_answer(completion) or ''
     return 1.0 if response.strip() == answer.strip() else 0.0
 
@@ -145,6 +200,7 @@ vf_env = vf.SingleTurnEnv(
     system_prompt=system_prompt,
     parser=parser,
     rubric=rubric,
+    message_type="chat"  # Recommended format
 )
 ```
 
@@ -160,6 +216,7 @@ Enable models to use external tools for complex reasoning:
 ```python
 import verifiers as vf
 from verifiers.tools import python
+from typing import List, Callable
 
 TOOL_PROMPT = """
 Think step-by-step inside <think>...</think> tags, then either call a tool inside <tool>...</tool> tags, or give your final answer inside <answer>...</answer> tags.
@@ -170,13 +227,14 @@ You have access to tools to help solve problems. Tools can be called with JSON:
 </tool>
 """
 
-dataset = vf.load_example_dataset("math", split="train")
+dataset: Dataset = vf.load_example_dataset("math", split="train")
 
 vf_env = vf.ToolEnv(
     dataset=dataset,
     system_prompt=TOOL_PROMPT,
-    tools=[python],
-    max_steps=3
+    tools=[python],  # List[Callable]
+    max_steps=3,
+    message_type="chat"  # Recommended format
 )
 ```
 
@@ -192,26 +250,28 @@ Advanced tool integration using SmolaAgents:
 ```python
 import verifiers as vf
 from verifiers.envs.smola_tool_env import SmolaToolEnv
+from typing import List, Callable
 
 try:    
     from smolagents.default_tools import PythonInterpreterTool
     from verifiers.tools.smolagents import CalculatorTool
 except ImportError:
     raise ImportError("Please install smolagents")
 
-dataset = vf.load_example_dataset("math", "train", n=6000)
+dataset: Dataset = vf.load_example_dataset("math", "train", n=6000)
 
-python_tool = PythonInterpreterTool(
+python_tool: PythonInterpreterTool = PythonInterpreterTool(
     authorized_imports=["math", "sympy", "numpy"]
 )
-calculator_tool = CalculatorTool()
+calculator_tool: CalculatorTool = CalculatorTool()
 
 vf_env = SmolaToolEnv(
     dataset=dataset,
     system_prompt=MATH_SMOLA_PROMPT_TEMPLATE,
     few_shot=CALCULATOR_SMOLA_FEW_SHOTS,
-    tools=[python_tool, calculator_tool],
-    max_steps=5
+    tools=[python_tool, calculator_tool],  # List[Callable]
+    max_steps=5,
+    message_type="chat"  # Recommended format
 )
 ```
 
@@ -232,12 +292,13 @@ SIMPLE_PROMPT = """
 You are a helpful assistant. Think step-by-step inside <think>...</think> tags, then give your final answer inside <answer>...</answer> tags.
 """
 
-dataset = vf.load_example_dataset("math", "train", n=1000)
+dataset: Dataset = vf.load_example_dataset("math", "train", n=1000)
 
 vf_env = DoubleCheckEnv(
     dataset=dataset,
     system_prompt=SIMPLE_PROMPT,
-    few_shot=[]
+    few_shot=[],
+    message_type="chat"  # Recommended format
 )
 ```
 
@@ -256,8 +317,9 @@ from verifiers.envs.textarena_env import TextArenaEnv
 
 vf_env = TextArenaEnv(
     game="Wordle-v0",
-    num_samples=2000, 
-    num_eval_samples=20
+    num_train_examples=2000, 
+    num_eval_examples=20,
+    message_type="chat"  # Recommended format
 )
 ```
 
@@ -271,18 +333,20 @@ For nontrivial tasks, you'll want to write your own environment by extending `Mu
 
 ```python
 import verifiers as vf
+from typing import List, Dict, Any, Union
 
 class MyCustomEnv(vf.MultiTurnEnv):
     def __init__(self, **kwargs):
         super().__init__(**kwargs)
         # Add custom initialization
     
-    def is_completed(self, messages, state, **kwargs):
+    def is_completed(self, messages: List[Dict[str, str]], state: Dict[str, Any], **kwargs) -> bool:
         """Define completion criteria."""
         # Your logic here
+        # state["responses"] contains full LLM response objects
         return some_condition
     
-    def env_response(self, messages, state, **kwargs):
+    def env_response(self, messages: List[Dict[str, str]], state: Dict[str, Any], **kwargs) -> tuple[Dict[str, str], Dict[str, Any]]:
         """Define environment responses."""
         # Your logic here
         return response_message, updated_state
@@ -291,7 +355,8 @@ class MyCustomEnv(vf.MultiTurnEnv):
 vf_env = MyCustomEnv(
     dataset=dataset,
     parser=parser,
-    rubric=rubric
+    rubric=rubric,
+    message_type="chat"  # Recommended format
 )
 ```
 
@@ -300,16 +365,18 @@ vf_env = MyCustomEnv(
 Environments are powerful evaluation tools, not just for training:
 
 ```python
+from typing import Dict, Any
+
 # Evaluate a model on the environment
-results = vf_env.evaluate(
+results: Dict[str, Any] = vf_env.evaluate(
     client=openai_client,
     model="gpt-4",
     num_examples=100,
     rollouts_per_example=3
 )
 
 # Generate training data
-results = vf_env.generate(
+results: Dict[str, Any] = vf_env.generate(
     client=openai_client,
     model="gpt-4",
     n_samples=1000
@@ -325,10 +392,74 @@ processed = vf_env.process_env_results(
 )
 ```
 
+## State Object Details
+
+The `state` object contains rollout information and accumulates LLM responses:
+
+```python
+from typing import Dict, Any, List
+
+# State structure
+state: Dict[str, Any] = {
+    "prompt": List[Dict[str, str]],  # Original prompt
+    "completion": List[Dict[str, str]],  # Model's response
+    "answer": str,  # Ground truth answer
+    "task": str,  # Task identifier
+    "info": Dict[str, Any],  # Additional metadata
+    "responses": List[Any],  # Full LLM response objects with token_ids, logprobs, etc.
+}
+```
+
+The `state["responses"]` list accumulates the complete LLM response objects, which can include:
+- `token_ids`: List of token IDs
+- `logprobs`: Token-level log probabilities  
+- `finish_reason`: Why generation stopped
+- `usage`: Token usage statistics
+
+This allows access to fine-grained information in environment and reward functions.
+
+## Sampling Arguments
+
+Pass vLLM-specific arguments through the `sampling_args` dict:
+
+```python
+from typing import Dict, Any
+
+# vLLM-specific sampling arguments
+sampling_args: Dict[str, Any] = {
+    "temperature": 0.7,
+    "top_p": 0.9,
+    "max_tokens": 2048,
+    "extra_body": {
+        "skip_special_tokens": False,  # vLLM flag
+        "spaces_between_special_tokens": False,  # vLLM flag
+        "logprobs": True,  # Get token-level logprobs
+        "top_logprobs": 5,  # Top-k logprobs per token
+    }
+}
+
+# Use in environment
+vf_env = vf.SingleTurnEnv(
+    dataset=dataset,
+    sampling_args=sampling_args
+)
+
+# Or pass during evaluation
+results = vf_env.evaluate(
+    client=openai_client,
+    model="gpt-4",
+    sampling_args=sampling_args
+)
+```
+
+This allows access to fine-grained information like token IDs and logprobs in environment and reward functions.
+
 ## Key Gotchas
 
 1. **Parser Integration**: Always include format rewards from your parser in the rubric
 2. **State Management**: MultiTurnEnv maintains conversation state - be careful about state mutations
 3. **Completion Criteria**: Define clear completion criteria in `is_completed()` to avoid infinite loops
 4. **Error Handling**: Environments should gracefully handle parsing failures and API errors
-5. **Dataset Format**: Ensure your dataset has the expected columns (`question`, `answer`) or pre-format with `prompt` column
\ No newline at end of file
+5. **Dataset Format**: Ensure your dataset has the expected columns (`question`, `answer`) or pre-format with `prompt` column
+6. **Message Type**: Use "chat" format in the vast majority of cases for better flexibility
+7. **Type Hints**: Use proper type hints for better code clarity and IDE support
\ No newline at end of file
---FILE---
@@ -1,331 +1,444 @@
 # Examples
 
-This section provides practical examples of how to use the verifiers framework, based on real-world usage patterns from the examples folder.
+The examples folder contains working implementations that demonstrate how to use the verifiers framework. These examples serve as the **ground truth for usage patterns** and show both evaluation and training workflows.
 
-## Quick Start: GSM8K Math Problem Solving
+## Quick Start: Basic Evaluation
 
-A simple example using `SingleTurnEnv` for math problem solving:
+**Most users should start here** - a simple evaluation of a model on a math reasoning task:
 
 ```python
 import verifiers as vf
-from verifiers.utils.data_utils import load_example_dataset, extract_boxed_answer
+from typing import Dict, Any, Union, List
+from datasets import Dataset
+from openai import OpenAI
 
-# Load dataset
-dataset = vf.load_example_dataset("gsm8k", split="train") 
-eval_dataset = vf.load_example_dataset("gsm8k", split="test").select(range(100))
+# 1. Load dataset
+dataset: Dataset = vf.load_example_dataset("gsm8k", split="train")
 
-# Define system prompt
-system_prompt = """
-Think step-by-step inside <think>...</think> tags.
+# 2. Setup parser and rubric
+parser = vf.ThinkParser()
 
-Then, give your final numerical answer inside \\boxed{{...}}.
-"""
-
-# Setup parser and rubric
-parser = vf.ThinkParser(extract_fn=extract_boxed_answer)
-
-def correct_answer_reward_func(completion, answer, **kwargs):
+def correct_answer(completion: Union[str, List[Dict[str, str]]], answer: str, **kwargs) -> float:
     response = parser.parse_answer(completion) or ''
-    return 1.0 if response == answer else 0.0
+    return 1.0 if response.strip() == answer.strip() else 0.0
 
-rubric = vf.Rubric(funcs=[
-    correct_answer_reward_func,
-    parser.get_format_reward_func()
-], weights=[1.0, 0.2])
+rubric = vf.Rubric(
+    funcs=[correct_answer, parser.get_format_reward_func()],
+    weights=[0.8, 0.2]
+)
 
-# Create environment
+# 3. Create environment
 vf_env = vf.SingleTurnEnv(
     dataset=dataset,
-    eval_dataset=eval_dataset,
-    system_prompt=system_prompt,
+    system_prompt="Think step-by-step inside <think>...</think> tags, then give your answer.",
     parser=parser,
     rubric=rubric,
+    message_type="chat"  # Recommended: use "chat" for most cases
 )
 
-# Evaluate the environment
-results = vf_env.evaluate(
-    client=openai_client,
+# 4. Evaluate the environment
+client = OpenAI()
+results: Dict[str, Any] = vf_env.evaluate(
+    client=client,
     model="gpt-4",
     num_examples=10
 )
-print(results)
-```
 
-## Tool-Augmented Math with Python
+print(f"Average reward: {results['metrics']['reward_mean']}")
+print(f"Correctness: {results['metrics']['correct_answer_mean']}")
+```
 
-Using `ToolEnv` for complex mathematical reasoning with Python execution:
+## Dataset Format Examples
 
-```python
-import verifiers as vf
-from verifiers.tools import python
-from verifiers.utils import load_example_dataset
+The framework supports two dataset formats:
 
-TOOL_PROMPT = """
-Think step-by-step inside <think>...</think> tags in each message, then either call a tool inside <tool>...</tool> tags, or give your final answer inside <answer>...</answer> tags.
+### Simple Format (answer column)
 
-You have access to the following tools to help solve problems:
+```python
+from datasets import Dataset
+from typing import List, Dict
+
+# Option 1: Simple format with answer column
+dataset: Dataset = Dataset.from_list([
+    {"question": "What is 2+2?", "answer": "4"},
+    {"question": "What is 3*5?", "answer": "15"},
+    {"question": "What is 10-7?", "answer": "3"},
+])
+```
 
-{tool_descriptions}
+### Complex Format (info dict)
 
-Tools can be called by writing a JSON command inside <tool> tags with:
-- "name": the name of the tool to use
-- "args": the arguments for the tool
+```python
+from datasets import Dataset
+from typing import List, Dict, Any
+
+# Option 2: Complex format with info dict
+dataset: Dataset = Dataset.from_list([
+    {
+        "question": "Solve this math problem: 2+2", 
+        "info": {
+            "answer": "4",
+            "difficulty": "easy",
+            "category": "arithmetic",
+            "explanation": "Basic addition"
+        }
+    },
+    {
+        "question": "What is the capital of France?",
+        "info": {
+            "answer": "Paris",
+            "difficulty": "easy", 
+            "category": "geography",
+            "explanation": "Capital city of France"
+        }
+    }
+])
+```
 
-Example usage:
-<tool>
-{{"name": "python", "args": {{"code": "import sympy\nx = sympy.symbols('x')\nprint(sympy.solve(x**2 - 4, x))"}}}}
-</tool>
+## Message Type Examples
 
-After concluding your message with a tool call,
-you will then see the tool's output inside <result> tags as a new message. \
-You may call tools multiple times if needed. \
-Tool state does not persist between calls. \
-Always use tools to solve problems whenever possible, rather than using your own knowledge.
+### Chat Format (Recommended)
 
-The <answer>...</answer> tags should contain only your final answer as a numeric expression.
+```python
+from typing import List, Dict
 
-Example:
-<think>
-Let's submit the answer.
-</think>
-<answer>
-\\frac{{1}}{{2}}
-</answer>
-"""
+# Chat format supports system prompts and few-shot examples
+system_prompt: str = "You are a helpful math tutor. Think step-by-step."
 
-dataset = load_example_dataset("math", split="train")
+few_shot: List[Dict[str, str]] = [
+    {"role": "user", "content": "What is 1+1?"},
+    {"role": "assistant", "content": "<think>1+1=2</think>The answer is 2."},
+    {"role": "user", "content": "What is 2+2?"},
+    {"role": "assistant", "content": "<think>2+2=4</think>The answer is 4."},
+]
 
-vf_env = vf.ToolEnv(
+vf_env = vf.SingleTurnEnv(
     dataset=dataset,
-    system_prompt=TOOL_PROMPT,
-    few_shot=[],
-    tools=[python],
-    max_steps=3
-)
-
-# Generate training data
-results = vf_env.generate(
-    client=openai_client,
-    model="gpt-4",
-    n_samples=100
+    system_prompt=system_prompt,
+    few_shot=few_shot,
+    message_type="chat"  # Recommended format
 )
 ```
 
-## Interactive Wordle Game
-
-Using `TextArenaEnv` for game-based training:
+### Completion Format (Legacy)
 
 ```python
-import verifiers as vf
-from verifiers.envs.textarena_env import TextArenaEnv
-
-# Create game environment
-vf_env = TextArenaEnv(
-    game="Wordle-v0",
-    num_train_examples=2000, 
-    num_eval_examples=20,
-)
-
-# Evaluate model performance
-results = vf_env.evaluate(
-    client=openai_client,
-    model="gpt-4",
-    num_examples=10
+# Completion format is simpler but more limited
+vf_env = vf.SingleTurnEnv(
+    dataset=dataset,
+    message_type="completion"  # Legacy format
 )
 ```
 
-## Multi-Turn Wiki Search
+## Advanced Evaluation with Custom Components
 
-A complex example using custom `MultiTurnEnv` for interactive search:
+### Custom Parser
 
 ```python
-import verifiers as vf
-from verifiers.rubrics.judge_rubric import JudgeRubric
+from verifiers.parsers import Parser
+from typing import Any, Dict
+import re
 
-# Custom environment for wiki search
-class WikiSearchEnv(vf.MultiTurnEnv):
-    def __init__(self, **kwargs):
-        super().__init__(**kwargs)
-        self.max_turns = 10
-        
-    def is_completed(self, messages, state, **kwargs):
-        """End after max turns or when answer is found."""
-        return len(state['responses']) >= self.max_turns or state.get('found_answer', False)
+class MathParser(Parser):
+    """Custom parser for mathematical reasoning."""
     
-    def env_response(self, messages, state, **kwargs):
-        """Process tool calls and provide results."""
-        # Extract tool calls from last message
-        last_message = messages[-1]['content']
+    def parse(self, text: str) -> Dict[str, Any]:
+        """Extract reasoning and answer from math response."""
+        # Extract reasoning between <think> tags
+        reasoning_match = re.search(r'<think>(.*?)</think>', text, re.DOTALL)
+        reasoning = reasoning_match.group(1).strip() if reasoning_match else ""
+        
+        # Extract final answer
+        answer_match = re.search(r'The answer is (\d+)', text)
+        answer = answer_match.group(1) if answer_match else ""
         
-        # Parse tool calls and execute them
-        # This is a simplified version - see wiki_search.py for full implementation
-        if '<tool>' in last_message:
-            # Execute tool and return result
-            tool_result = self.execute_tool_call(last_message)
-            return {"role": "user", "content": f"<result>{tool_result}</result>"}, state
+        return {
+            "reasoning": reasoning,
+            "answer": answer,
+            "has_reasoning": len(reasoning) > 0,
+            "has_answer": len(answer) > 0
+        }
+    
+    def get_format_reward_func(self):
+        """Reward function for proper formatting."""
+        def format_reward(completion: Union[str, List[Dict[str, str]]], **kwargs) -> float:
+            if isinstance(completion, str):
+                text = completion
+            else:
+                text = completion[-1]["content"]
+            
+            # Check for required elements
+            has_think = "<think>" in text and "</think>" in text
+            has_answer = "The answer is" in text
+            
+            return 1.0 if (has_think and has_answer) else 0.0
         
-        return {"role": "user", "content": "Please use tools to find the answer."}, state
+        return format_reward
 
-# Create environment with judge rubric
-judge_rubric = JudgeRubric(
-    judge_models=["gpt-4"],
-    client=openai_client,
-    template="""Evaluate this response for accuracy and completeness.
+# Use custom parser
+parser = MathParser()
+```
 
-Question: {prompt}
-Answer: {completion}
-Expected: {answer}
+### Custom Rubric
 
-Score from 0-10:""",
-    parser=vf.XMLParser(["score", "feedback"])
-)
+```python
+from verifiers.rubrics import Rubric
+from typing import Union, List, Dict
+
+def correctness_reward(completion: Union[str, List[Dict[str, str]]], answer: str, **kwargs) -> float:
+    """Check if the answer is correct."""
+    parsed = parser.parse(completion)
+    return 1.0 if parsed["answer"] == answer else 0.0
+
+def reasoning_quality_reward(completion: Union[str, List[Dict[str, str]]], **kwargs) -> float:
+    """Evaluate reasoning quality."""
+    parsed = parser.parse(completion)
+    reasoning = parsed["reasoning"]
+    
+    # Reward for step-by-step reasoning
+    steps = reasoning.count('\n') + 1
+    return min(steps / 5.0, 1.0)  # Up to 5 steps = full score
+
+def mathematical_accuracy_reward(completion: Union[str, List[Dict[str, str]]], **kwargs) -> float:
+    """Check for mathematical errors in reasoning."""
+    parsed = parser.parse(completion)
+    reasoning = parsed["reasoning"].lower()
+    
+    # Check for common math errors
+    errors = 0
+    if '2+2=5' in reasoning:
+        errors += 1
+    if 'divide by zero' in reasoning:
+        errors += 1
+    
+    return max(0.0, 1.0 - errors * 0.5)  # -0.5 per error
 
-vf_env = WikiSearchEnv(
-    dataset=dataset,
-    system_prompt=system_prompt,
-    parser=parser,
-    rubric=judge_rubric
+# Create comprehensive rubric
+rubric = Rubric(
+    funcs=[
+        correctness_reward,
+        reasoning_quality_reward,
+        mathematical_accuracy_reward,
+        parser.get_format_reward_func()
+    ],
+    weights=[0.5, 0.2, 0.2, 0.1]
 )
 ```
 
-## Custom Parser Example
+## Tool-Augmented Reasoning
 
-Creating a custom parser for specific output formats:
+### Basic Tool Environment
 
 ```python
-import verifiers as vf
-import re
+from verifiers.tools import calculator
+from typing import List, Callable
 
-class CodeParser(vf.Parser):
-    """Parse code blocks from markdown responses."""
-    
-    def parse(self, text: str) -> str:
-        """Extract code from markdown code blocks."""
-        code_match = re.search(r'```(?:\w+)?\n(.*?)\n```', text, re.DOTALL)
-        return code_match.group(1) if code_match else text
-    
-    def get_format_reward_func(self):
-        """Reward function for proper code block formatting."""
-        def format_reward_func(completion, **kwargs):
-            if isinstance(completion, str):
-                return 1.0 if '```' in completion else 0.0
-            return 0.0
-        return format_reward_func
+# Create tool environment
+vf_env = vf.ToolEnv(
+    dataset=dataset,
+    system_prompt="""
+    Think step-by-step inside <think>...</think> tags.
+    If you need to calculate, use the calculator tool inside <tool>...</tool> tags.
+    Then give your final answer inside <answer>...</answer> tags.
+    """,
+    tools=[calculator],  # List[Callable]
+    max_steps=3,
+    message_type="chat"  # Recommended format
+)
 
-# Use custom parser
-parser = CodeParser()
+# Evaluate with tools
+results: Dict[str, Any] = vf_env.evaluate(
+    client=client,
+    model="gpt-4",
+    num_examples=10
+)
+```
 
-def code_correctness_reward(completion, answer, **kwargs):
-    """Check if generated code produces correct output."""
-    code = parser.parse(completion)
-    if not code:
-        return 0.0
-    
-    try:
-        # Execute code and compare with expected output
-        exec_result = exec_code_safely(code)
-        return 1.0 if exec_result == answer else 0.0
-    except:
-        return 0.0
-
-rubric = vf.Rubric(funcs=[
-    code_correctness_reward,
-    parser.get_format_reward_func()
-], weights=[0.8, 0.2])
+### Advanced Tool Environment with Smolagents
 
-vf_env = vf.SingleTurnEnv(
+```python
+from verifiers.envs.smola_tool_env import SmolaToolEnv
+from typing import List, Callable
+
+try:    
+    from smolagents.default_tools import PythonInterpreterTool
+    from verifiers.tools.smolagents import CalculatorTool
+except ImportError:
+    raise ImportError("Please install smolagents")
+
+# Setup tools
+python_tool: PythonInterpreterTool = PythonInterpreterTool(
+    authorized_imports=["math", "sympy", "numpy"]
+)
+calculator_tool: CalculatorTool = CalculatorTool()
+
+# Create advanced tool environment
+vf_env = SmolaToolEnv(
     dataset=dataset,
-    parser=parser,
-    rubric=rubric
+    system_prompt=MATH_SMOLA_PROMPT_TEMPLATE,
+    few_shot=CALCULATOR_SMOLA_FEW_SHOTS,
+    tools=[python_tool, calculator_tool],  # List[Callable]
+    max_steps=5,
+    message_type="chat"  # Recommended format
 )
 ```
 
-## Custom Rubric Example
+## Multi-Turn Conversations
 
-Creating a custom rubric for specific evaluation criteria:
+### Custom Multi-Turn Environment
 
 ```python
-import verifiers as vf
+from verifiers import MultiTurnEnv
+from typing import List, Dict, Any
 
-class MathRubric(vf.Rubric):
-    """Custom rubric for mathematical reasoning tasks."""
+class MathTutorEnv(MultiTurnEnv):
+    """Interactive math tutoring environment."""
     
-    def __init__(self, **kwargs):
-        super().__init__(**kwargs)
+    def is_completed(
+        self, 
+        messages: List[Dict[str, str]], 
+        state: Dict[str, Any], 
+        **kwargs
+    ) -> bool:
+        """End when student gets correct answer or gives up."""
+        # Check if student got the answer right
+        if state.get("correct_answer_given"):
+            return True
+        
+        # End after 5 exchanges
+        if len(state.get("responses", [])) >= 5:
+            return True
         
-    def correctness_reward(self, completion, answer, **kwargs):
-        """Check if the final answer is correct."""
-        parsed = self.parser.parse(completion)
-        return 1.0 if parsed.answer.strip() == answer.strip() else 0.0
+        return False
     
-    def reasoning_steps_reward(self, completion, **kwargs):
-        """Reward for showing step-by-step reasoning."""
-        parsed = self.parser.parse(completion)
-        steps = parsed.reasoning.count('\n') + 1
-        return min(steps / 5.0, 1.0)  # Up to 5 steps = full score
+    def env_response(
+        self, 
+        messages: List[Dict[str, str]], 
+        state: Dict[str, Any], 
+        **kwargs
+    ) -> tuple[Dict[str, str], Dict[str, Any]]:
+        """Provide tutoring feedback."""
+        last_message = messages[-1]["content"]
+        correct_answer = state["answer"]
+        
+        # Check if student got it right
+        if correct_answer in last_message:
+            state["correct_answer_given"] = True
+            return {"role": "user", "content": "Great job! You got it right!"}, state
+        
+        # Provide hints
+        hints = [
+            "Try breaking it down step by step.",
+            "What operation do you need to perform?",
+            "Think about what the question is asking for.",
+            "You're close! Double-check your calculation.",
+            "Let me help you with a hint..."
+        ]
+        
+        hint_index = len(state.get("responses", [])) - 1
+        hint = hints[min(hint_index, len(hints) - 1)]
+        
+        return {"role": "user", "content": hint}, state
+
+# Use the custom environment
+vf_env = MathTutorEnv(
+    dataset=dataset,
+    system_prompt="You are a helpful math tutor. Guide the student step by step.",
+    message_type="chat"  # Recommended format
+)
+```
+
+## State and Token Information
+
+### Accessing Token-Level Data
+
+```python
+from typing import Dict, Any, List, Union
+
+def token_aware_reward(
+    completion: Union[str, List[Dict[str, str]]], 
+    state: Dict[str, Any], 
+    **kwargs
+) -> float:
+    """Reward function that uses token-level information."""
     
-    def mathematical_accuracy_reward(self, completion, **kwargs):
-        """Check for mathematical errors in reasoning."""
-        parsed = self.parser.parse(completion)
-        reasoning = parsed.reasoning.lower()
+    # Access token information from state
+    if state.get("responses"):
+        last_response = state["responses"][-1]
         
-        # Check for common math errors
-        errors = 0
-        if '2+2=5' in reasoning:
-            errors += 1
-        if 'divide by zero' in reasoning:
-            errors += 1
+        # Check if we have token-level data
+        if hasattr(last_response, 'choices') and last_response.choices:
+            choice = last_response.choices[0]
             
-        return max(0.0, 1.0 - errors * 0.5)  # -0.5 per error
+            # Access logprobs if available
+            if hasattr(choice, 'logprobs') and choice.logprobs:
+                logprobs = choice.logprobs.content
+                token_ids = choice.logprobs.token_ids
+                
+                # Calculate average log probability
+                if logprobs:
+                    avg_logprob = sum(logprob.logprob for logprob in logprobs) / len(logprobs)
+                    return max(0.0, min(1.0, (avg_logprob + 5.0) / 5.0))  # Normalize to [0,1]
     
-    def format_reward(self, completion, **kwargs):
-        """Reward for proper formatting."""
-        return self.parser.get_format_reward_func()(completion)
+    # Fallback to basic reward
+    return 1.0 if "correct" in str(completion).lower() else 0.0
 
-# Use custom rubric
-math_rubric = MathRubric(
-    funcs=[
-        MathRubric.correctness_reward,
-        MathRubric.reasoning_steps_reward,
-        MathRubric.mathematical_accuracy_reward,
-        MathRubric.format_reward
-    ],
-    weights=[0.5, 0.2, 0.2, 0.1],
-    parser=vf.XMLParser(["reasoning", "answer"])
+# Use in rubric
+rubric = Rubric(
+    funcs=[correctness_reward, token_aware_reward],
+    weights=[0.8, 0.2]
 )
+```
+
+### Sampling Arguments for Fine-Grained Control
 
+```python
+from typing import Dict, Any
+
+# vLLM-specific sampling arguments
+sampling_args: Dict[str, Any] = {
+    "temperature": 0.7,
+    "top_p": 0.9,
+    "max_tokens": 2048,
+    "extra_body": {
+        "skip_special_tokens": False,  # vLLM flag
+        "spaces_between_special_tokens": False,  # vLLM flag
+        "logprobs": True,  # Get token-level logprobs
+        "top_logprobs": 5,  # Top-k logprobs per token
+    }
+}
+
+# Use in environment
 vf_env = vf.SingleTurnEnv(
     dataset=dataset,
-    parser=vf.XMLParser(["reasoning", "answer"]),
-    rubric=math_rubric
+    sampling_args=sampling_args
 )
-```
 
-## Environment Evaluation
-
-Environments are powerful evaluation tools:
-
-```python
-# Evaluate model performance
+# Or pass during evaluation
 results = vf_env.evaluate(
-    client=openai_client,
+    client=client,
     model="gpt-4",
-    num_examples=100,
-    rollouts_per_example=3
+    sampling_args=sampling_args
 )
+```
+
+## Training Workflows
 
-print(f"Average reward: {sum(results['rewards']) / len(results['rewards'])}")
-print(f"Correct answers: {sum(1 for r in results['rewards'] if r > 0.8)}")
+### Generate Training Data
+
+```python
+from typing import Dict, Any
 
-# Generate training data
-results = vf_env.generate(
-    client=openai_client,
+# Generate training data with rewards
+results: Dict[str, Any] = vf_env.generate(
+    client=client,
     model="gpt-4",
-    n_samples=1000
+    n_samples=1000,
+    sampling_args=sampling_args
 )
 
 # Process for training
-processed = vf_env.process_env_results(
+processed_data = vf_env.process_env_results(
     prompts=results['prompts'],
     completions=results['completions'],
     states=results['states'],
@@ -334,89 +447,119 @@ processed = vf_env.process_env_results(
 )
 ```
 
-## Training Integration
-
-Using environments with training frameworks:
+### Custom Training Loop
 
 ```python
-# Setup model and training
-model, tokenizer = vf.get_model_and_tokenizer("Qwen/Qwen2.5-1.5B-Instruct")
-training_args = vf.grpo_defaults(run_name="my-experiment")
-
-# Configure training
-training_args.per_device_train_batch_size = 8
-training_args.num_generations = 16
-training_args.max_steps = 500
-
-# Create trainer
-trainer = vf.GRPOTrainer(
-    model=model,
-    processing_class=tokenizer,
-    env=vf_env,
-    args=training_args,
-)
-
-# Train
-trainer.train()
+from typing import List, Dict, Any
+import torch
+
+# Custom training with environment rewards
+def train_with_environment(
+    model: torch.nn.Module,
+    vf_env: vf.SingleTurnEnv,
+    client: Any,
+    num_epochs: int = 10
+):
+    """Train model using environment rewards."""
+    
+    for epoch in range(num_epochs):
+        # Generate training data
+        results: Dict[str, Any] = vf_env.generate(
+            client=client,
+            model="gpt-4",
+            n_samples=100
+        )
+        
+        # Process data
+        processed_data = vf_env.process_env_results(
+            prompts=results['prompts'],
+            completions=results['completions'],
+            states=results['states'],
+            rewards=results['rewards']
+        )
+        
+        # Train model (your training logic here)
+        # ...
+        
+        # Evaluate progress
+        eval_results = vf_env.evaluate(
+            client=client,
+            model="gpt-4",
+            num_examples=50
+        )
+        
+        print(f"Epoch {epoch}: Reward = {eval_results['metrics']['reward_mean']}")
 ```
 
-## Key Patterns
+## Complete Working Example
 
-### 1. Start Simple
-Begin with `SingleTurnEnv` and basic parsers:
+Here's a complete example that demonstrates all the key concepts:
 
 ```python
-vf_env = vf.SingleTurnEnv(
-    dataset=dataset,
-    parser=vf.ThinkParser(),
-    rubric=vf.Rubric(funcs=[correct_answer_func])
-)
-```
+import verifiers as vf
+from typing import Dict, Any, Union, List
+from datasets import Dataset
+from openai import OpenAI
+
+# 1. Load and prepare dataset
+dataset: Dataset = vf.load_example_dataset("gsm8k", split="train")
+
+# 2. Create custom parser
+class MathParser(vf.Parser):
+    def parse(self, text: str) -> Dict[str, Any]:
+        import re
+        reasoning_match = re.search(r'<think>(.*?)</think>', text, re.DOTALL)
+        answer_match = re.search(r'The answer is (\d+)', text)
+        
+        return {
+            "reasoning": reasoning_match.group(1).strip() if reasoning_match else "",
+            "answer": answer_match.group(1) if answer_match else "",
+        }
 
-### 2. Add Complexity Gradually
-Add custom parsers and rubrics as needed:
+# 3. Create custom rubric
+parser = MathParser()
 
-```python
-# Custom parser for specific format
-parser = CustomParser()
+def correctness_reward(completion: Union[str, List[Dict[str, str]]], answer: str, **kwargs) -> float:
+    parsed = parser.parse(completion)
+    return 1.0 if parsed["answer"] == answer else 0.0
+
+def reasoning_reward(completion: Union[str, List[Dict[str, str]]], **kwargs) -> float:
+    parsed = parser.parse(completion)
+    return 1.0 if len(parsed["reasoning"]) > 20 else 0.0
 
-# Custom rubric for specific evaluation
-rubric = CustomRubric()
+rubric = vf.Rubric(
+    funcs=[correctness_reward, reasoning_reward],
+    weights=[0.8, 0.2]
+)
 
+# 4. Create environment
 vf_env = vf.SingleTurnEnv(
     dataset=dataset,
+    system_prompt="Think step-by-step inside <think>...</think> tags, then give your answer.",
     parser=parser,
-    rubric=rubric
+    rubric=rubric,
+    message_type="chat"  # Recommended format
 )
-```
 
-### 3. Use MultiTurnEnv for Interactive Tasks
-For tasks requiring multiple exchanges:
+# 5. Evaluate
+client = OpenAI()
+results: Dict[str, Any] = vf_env.evaluate(
+    client=client,
+    model="gpt-4",
+    num_examples=10
+)
 
-```python
-class MyMultiTurnEnv(vf.MultiTurnEnv):
-    def is_completed(self, messages, state, **kwargs):
-        return some_completion_condition
-    
-    def env_response(self, messages, state, **kwargs):
-        return response, updated_state
+print(f"Results: {results['metrics']}")
 ```
 
-### 4. Always Include Format Rewards
-Ensure your rubric includes format compliance:
-
-```python
-rubric = vf.Rubric(funcs=[
-    task_specific_reward,
-    parser.get_format_reward_func()  # Always include this
-], weights=[0.8, 0.2])
-```
+## Key Takeaways
 
-## Best Practices
+1. **Start with SingleTurnEnv**: Most users should begin with `SingleTurnEnv` for Q&A tasks
+2. **Use Chat Format**: Use `message_type="chat"` for better flexibility and features
+3. **Write Custom Components**: For nontrivial tasks, write custom parsers and rubrics
+4. **Include Format Rewards**: Always include `parser.get_format_reward_func()` in rubrics
+5. **Access Token Information**: Use `state["responses"]` to access token-level data when available
+6. **Use Sampling Args**: Pass vLLM-specific arguments through `sampling_args` for fine-grained control
+7. **Type Hints**: Use proper type hints for better code clarity and IDE support
 
-1. **Test Environments First**: Verify your environment works before large-scale training
-2. **Use Built-in Datasets**: Start with `vf.load_example_dataset()` for common tasks
-3. **Monitor Performance**: Use appropriate eval datasets and logging
-4. **Scale Gradually**: Start with small models and datasets
-5. **Document Format**: Clearly specify expected output format in system prompts
-6. **Handle Errors**: Ensure parsers and rubrics handle malformed input gracefully
\ No newline at end of file
+The examples folder contains many more working implementations that demonstrate these patterns in practice.
\ No newline at end of file
---FILE---
@@ -12,22 +12,26 @@ Environments manage the complete interaction flow between models, datasets, and
 
 ```python
 import verifiers as vf
+from typing import List, Dict, Any
+from datasets import Dataset
 
 # SingleTurnEnv: One-shot Q&A tasks (most common)
 vf_env = vf.SingleTurnEnv(
-    dataset=dataset,
+    dataset=dataset,  # Dataset with 'question' and 'answer' columns
     system_prompt="Solve the problem step by step.",
     parser=parser,
-    rubric=rubric
+    rubric=rubric,
+    message_type="chat"  # Recommended: use "chat" for most cases
 )
 
 # MultiTurnEnv: Interactive conversations
 class MyMultiTurnEnv(vf.MultiTurnEnv):
-    def is_completed(self, messages, state, **kwargs):
+    def is_completed(self, messages: List[Dict[str, str]], state: Dict[str, Any], **kwargs) -> bool:
         # Define when conversation should end
+        # state["responses"] contains full LLM response objects with token_ids, logprobs, etc.
         return len(state['responses']) >= 5
     
-    def env_response(self, messages, state, **kwargs):
+    def env_response(self, messages: List[Dict[str, str]], state: Dict[str, Any], **kwargs) -> tuple[Dict[str, str], Dict[str, Any]]:
         # Define environment's response logic
         return {"role": "user", "content": "Continue..."}, state
 ```
@@ -50,6 +54,7 @@ Parsers extract structured information from model outputs. The base `Parser` cla
 
 ```python
 import verifiers as vf
+from typing import Any, List, Dict
 
 # Base parser (returns text as-is)
 parser = vf.Parser()
@@ -87,9 +92,10 @@ Rubrics combine multiple reward functions to evaluate model outputs. The base `R
 
 ```python
 import verifiers as vf
+from typing import List, Dict, Union, Callable
 
 # Basic rubric with one reward function
-def correct_answer(completion, answer, **kwargs):
+def correct_answer(completion: Union[str, List[Dict[str, str]]], answer: str, **kwargs) -> float:
     response = parser.parse_answer(completion) or ''
     return 1.0 if response.strip() == answer.strip() else 0.0
 
@@ -101,11 +107,11 @@ rubric = vf.Rubric(
 
 **Multi-criteria evaluation** combines different aspects:
 ```python
-def correctness_reward(completion, answer, **kwargs):
+def correctness_reward(completion: Union[str, List[Dict[str, str]]], answer: str, **kwargs) -> float:
     response = parser.parse_answer(completion) or ''
     return 1.0 if response.strip() == answer.strip() else 0.0
 
-def format_reward(completion, **kwargs):
+def format_reward(completion: Union[str, List[Dict[str, str]]], **kwargs) -> float:
     # Check if response follows expected format
     return parser.get_format_reward_func()(completion)
 
@@ -117,6 +123,121 @@ rubric = vf.Rubric(
 
 **For nontrivial environments, users will want to write their own rubrics** to define task-specific evaluation criteria.
 
+## Data Types and Formats
+
+### Dataset Format
+
+Datasets should have either `answer` (str) or `info` (dict) columns:
+
+```python
+from datasets import Dataset
+from typing import List, Dict, Any
+
+# Option 1: Simple format with answer column
+dataset = Dataset.from_list([
+    {"question": "What is 2+2?", "answer": "4"},
+    {"question": "What is 3*5?", "answer": "15"},
+])
+
+# Option 2: Complex format with info dict
+dataset = Dataset.from_list([
+    {
+        "question": "Solve this math problem: 2+2", 
+        "info": {
+            "answer": "4",
+            "difficulty": "easy",
+            "category": "arithmetic"
+        }
+    },
+    {
+        "question": "What is the capital of France?",
+        "info": {
+            "answer": "Paris",
+            "difficulty": "easy", 
+            "category": "geography"
+        }
+    }
+])
+```
+
+### Message Types: Chat vs Completion
+
+The framework supports two message formats:
+
+```python
+# Chat format (recommended for most cases)
+message_type = "chat"
+# Input: List[Dict[str, str]] with "role" and "content" keys
+# Example: [{"role": "user", "content": "What is 2+2?"}]
+
+# Completion format (for legacy models)
+message_type = "completion"  
+# Input: str (raw text)
+# Example: "What is 2+2?"
+```
+
+**Recommendation: Use "chat" format in the vast majority of cases** as it's more flexible and supports system prompts and few-shot examples.
+
+### State Object
+
+The `state` object contains rollout information and accumulates LLM responses:
+
+```python
+from typing import Dict, Any, List
+
+# State structure
+state: Dict[str, Any] = {
+    "prompt": List[Dict[str, str]],  # Original prompt
+    "completion": List[Dict[str, str]],  # Model's response
+    "answer": str,  # Ground truth answer
+    "task": str,  # Task identifier
+    "info": Dict[str, Any],  # Additional metadata
+    "responses": List[Any],  # Full LLM response objects with token_ids, logprobs, etc.
+}
+```
+
+The `state["responses"]` list accumulates the complete LLM response objects, which can include:
+- `token_ids`: List of token IDs
+- `logprobs`: Token-level log probabilities  
+- `finish_reason`: Why generation stopped
+- `usage`: Token usage statistics
+
+### Sampling Arguments
+
+Pass vLLM-specific arguments through the `sampling_args` dict:
+
+```python
+from typing import Dict, Any
+
+# vLLM-specific sampling arguments
+sampling_args: Dict[str, Any] = {
+    "temperature": 0.7,
+    "top_p": 0.9,
+    "max_tokens": 2048,
+    "extra_body": {
+        "skip_special_tokens": False,  # vLLM flag
+        "spaces_between_special_tokens": False,  # vLLM flag
+        "logprobs": True,  # Get token-level logprobs
+        "top_logprobs": 5,  # Top-k logprobs per token
+    }
+}
+
+# Use in environment
+vf_env = vf.SingleTurnEnv(
+    dataset=dataset,
+    sampling_args=sampling_args
+)
+
+# Or pass during evaluation
+results = vf_env.evaluate(
+    client=openai_client,
+    model="gpt-4",
+    sampling_args=sampling_args
+)
+```
+
+This allows access to fine-grained information like token IDs and logprobs in environment and reward functions.
+
 ## Why This Architecture?
 
 ### Separation of Concerns
@@ -143,10 +264,10 @@ Build complex behaviors from simple components:
 Most environments provide sensible defaults:
 
 ```python
-# Simple - let environment choose defaults
+# Simple - environment chooses defaults
 vf_env = vf.SingleTurnEnv(dataset=dataset)
 
-# Custom - specify your own parser and rubric
+# Custom - specify your own components
 vf_env = vf.SingleTurnEnv(
     dataset=dataset,
     parser=vf.ThinkParser(),
@@ -179,14 +300,16 @@ Here's a complete working example:
 
 ```python
 import verifiers as vf
+from typing import Union, List, Dict
+from datasets import Dataset
 
 # 1. Load dataset
-dataset = vf.load_example_dataset("gsm8k", split="train")
+dataset: Dataset = vf.load_example_dataset("gsm8k", split="train")
 
 # 2. Setup parser and rubric
 parser = vf.ThinkParser()
 
-def correct_answer(completion, answer, **kwargs):
+def correct_answer(completion: Union[str, List[Dict[str, str]]], answer: str, **kwargs) -> float:
     response = parser.parse_answer(completion) or ''
     return 1.0 if response.strip() == answer.strip() else 0.0
 
@@ -200,7 +323,8 @@ vf_env = vf.SingleTurnEnv(
     dataset=dataset,
     system_prompt="Think step-by-step inside <think>...</think> tags, then give your answer.",
     parser=parser,
-    rubric=rubric
+    rubric=rubric,
+    message_type="chat"  # Recommended format
 )
 
 # 4. Evaluate the environment
---FILE---
@@ -27,6 +27,7 @@ The base `Parser` class provides the foundation for all parsers:
 
 ```python
 from verifiers.parsers import Parser
+from typing import Any, List, Dict, Callable, Union
 
 class Parser:
     """Base parser class for extracting structured information from model outputs."""
@@ -35,18 +36,30 @@ class Parser:
         """Parse text and return structured data. Default: return text as-is."""
         return text
     
-    def parse_answer(self, completion: Messages) -> str | None:
-        """Extract the final answer from a completion."""
+    def parse_answer(self, completion: Union[str, List[Dict[str, str]]]) -> str | None:
+        """Extract the final answer from a completion.
+        
+        Args:
+            completion: Either a string (completion format) or list of messages (chat format)
+            
+        Returns:
+            Extracted answer string or None if not found
+        """
         if isinstance(completion, str):
             return self.parse(completion)
         else:
+            # For chat format, parse the last message's content
             return self.parse(completion[-1]["content"])
     
     def get_format_reward_func(self) -> Callable:
         """Return a reward function that checks format compliance."""
         def format_reward_func(completion: List[Dict[str, str]], **kwargs) -> float:
             return 1.0  # Default: always return 1.0
         return format_reward_func
+    
+    def get_assistant_messages(self, completion: List[Dict[str, str]]) -> List[Dict[str, str]]:
+        """Helper function to extract assistant messages from a completion."""
+        return [msg for msg in completion if msg['role'] == 'assistant']
 ```
 
 ## XMLParser: Structured Field Extraction
@@ -55,12 +68,13 @@ class Parser:
 
 ```python
 from verifiers.parsers import XMLParser
+from typing import List, Union, Tuple
 
 # Define expected fields
 parser = XMLParser(fields=["reasoning", "answer"])
 
 # Parse model output
-output = """
+output: str = """
 <reasoning>
 To solve 2+2, I need to add two and two together.
 Two plus two equals four.
@@ -80,12 +94,14 @@ print(parsed.answer)     # "4"
 Support multiple names for the same field:
 
 ```python
+from typing import Union, Tuple
+
 # Accept either "reasoning" or "thinking" tags
 parser = XMLParser(fields=[("reasoning", "thinking"), "answer"])
 
 # Both formats work
-output1 = "<thinking>...</thinking><answer>42</answer>"
-output2 = "<reasoning>...</reasoning><answer>42</answer>"
+output1: str = "<thinking>...</thinking><answer>42</answer>"
+output2: str = "<reasoning>...</reasoning><answer>42</answer>"
 
 parsed1 = parser.parse(output1)
 parsed2 = parser.parse(output2)
@@ -103,15 +119,15 @@ XMLParser provides a format reward function to encourage proper formatting:
 parser = XMLParser(fields=["reasoning", "answer"])
 
 # Get the format reward function
-format_func = parser.get_format_reward_func()
+format_func: Callable = parser.get_format_reward_func()
 
 # Well-formatted output gets high reward
-good_output = "<reasoning>Step by step...</reasoning><answer>42</answer>"
-reward = format_func(good_output)  # 1.0
+good_output: str = "<reasoning>Step by step...</reasoning><answer>42</answer>"
+reward: float = format_func(good_output)  # 1.0
 
 # Missing fields get lower reward
-bad_output = "The answer is 42"
-reward = format_func(bad_output)  # 0.0
+bad_output: str = "The answer is 42"
+reward: float = format_func(bad_output)  # 0.0
 ```
 
 ## ThinkParser: Step-by-Step Reasoning
@@ -120,14 +136,15 @@ reward = format_func(bad_output)  # 0.0
 
 ```python
 from verifiers.parsers import ThinkParser
+from typing import Callable
 
 parser = ThinkParser()
 
 # Model output: "<think>Let me calculate...</think>The answer is 4"
 # parser.parse_answer(output) returns: "The answer is 4"
 
 # With custom extraction function
-def extract_boxed_answer(text):
+def extract_boxed_answer(text: str) -> str:
     import re
     match = re.search(r'\\boxed\{([^}]+)\}', text)
     return match.group(1) if match else text
@@ -142,15 +159,15 @@ ThinkParser provides format rewards for proper `<think>` tag usage:
 
 ```python
 parser = ThinkParser()
-format_func = parser.get_format_reward_func()
+format_func: Callable = parser.get_format_reward_func()
 
 # Proper format
-good_output = "<think>Reasoning here</think>Final answer"
-reward = format_func(good_output)  # 1.0
+good_output: str = "<think>Reasoning here</think>Final answer"
+reward: float = format_func(good_output)  # 1.0
 
 # Missing think tags
-bad_output = "Just the answer"
-reward = format_func(bad_output)  # 0.0
+bad_output: str = "Just the answer"
+reward: float = format_func(bad_output)  # 0.0
 ```
 
 ## Custom Parser Implementation
@@ -159,25 +176,26 @@ For nontrivial environments, you'll want to write your own parser by extending t
 
 ```python
 from verifiers.parsers import Parser
+from typing import Any, Dict, List, Union
 import json
 import re
 
 class JSONParser(Parser):
     """Parse JSON-formatted responses."""
     
-    def __init__(self, required_fields=None):
+    def __init__(self, required_fields: List[str] | None = None):
         super().__init__()
         self.required_fields = required_fields or []
     
-    def parse(self, text: str) -> dict:
+    def parse(self, text: str) -> Dict[str, Any]:
         """Extract JSON from text and validate required fields."""
         # Find JSON in the text
         json_match = re.search(r'\{.*\}', text, re.DOTALL)
         if not json_match:
             return {}
         
         try:
-            parsed = json.loads(json_match.group())
+            parsed: Dict[str, Any] = json.loads(json_match.group())
             
             # Validate required fields
             for field in self.required_fields:
@@ -188,9 +206,9 @@ class JSONParser(Parser):
         except json.JSONDecodeError:
             return {}
     
-    def get_format_reward_func(self):
+    def get_format_reward_func(self) -> Callable:
         """Reward function for proper JSON formatting."""
-        def format_reward_func(completion, **kwargs):
+        def format_reward_func(completion: Union[str, List[Dict[str, str]]], **kwargs) -> float:
             try:
                 # Check if completion contains valid JSON
                 if isinstance(completion, str):
@@ -211,25 +229,44 @@ class CodeParser(Parser):
         code_match = re.search(r'```(?:\w+)?\n(.*?)\n```', text, re.DOTALL)
         return code_match.group(1) if code_match else text
     
-    def get_format_reward_func(self):
+    def get_format_reward_func(self) -> Callable:
         """Reward function for proper code block formatting."""
-        def format_reward_func(completion, **kwargs):
+        def format_reward_func(completion: Union[str, List[Dict[str, str]]], **kwargs) -> float:
             if isinstance(completion, str):
                 return 1.0 if '```' in completion else 0.0
             return 0.0
         return format_reward_func
 ```
 
+## Message Format Handling
+
+Parsers handle both chat and completion formats:
+
+```python
+from typing import Union, List, Dict
+
+# Completion format (string)
+completion_str: str = "<answer>42</answer>"
+parsed = parser.parse(completion_str)
+
+# Chat format (list of messages)
+completion_messages: List[Dict[str, str]] = [
+    {"role": "assistant", "content": "<answer>42</answer>"}
+]
+parsed = parser.parse_answer(completion_messages)  # Uses last message's content
+```
+
 ## Parser Integration with Rubrics
 
 Always include format rewards from your parser in the rubric:
 
 ```python
 from verifiers.rubrics import Rubric
+from typing import Union, List, Dict
 
 parser = XMLParser(fields=["reasoning", "answer"])
 
-def correct_answer(completion, answer, **kwargs):
+def correct_answer(completion: Union[str, List[Dict[str, str]]], answer: str, **kwargs) -> float:
     parsed = parser.parse(completion)
     return 1.0 if parsed.answer == answer else 0.0
 
@@ -243,18 +280,79 @@ rubric = Rubric(
 )
 ```
 
+## Advanced Parsing Patterns
+
+### Accessing Token Information
+
+When using vLLM with `logprobs=True`, you can access token-level information:
+
+```python
+from typing import Dict, Any, List
+
+class TokenAwareParser(Parser):
+    """Parser that can access token-level information from state."""
+    
+    def parse_with_tokens(self, text: str, state: Dict[str, Any]) -> Dict[str, Any]:
+        """Parse text and include token information if available."""
+        parsed = self.parse(text)
+        
+        # Access token information from state
+        if state.get("responses"):
+            last_response = state["responses"][-1]
+            if hasattr(last_response, 'choices') and last_response.choices:
+                choice = last_response.choices[0]
+                if hasattr(choice, 'logprobs'):
+                    parsed["token_logprobs"] = choice.logprobs.content
+                    parsed["token_ids"] = choice.logprobs.token_ids
+        
+        return parsed
+```
+
+### Handling Different Input Types
+
+```python
+from typing import Union, List, Dict, Any
+
+class FlexibleParser(Parser):
+    """Parser that handles various input formats."""
+    
+    def parse(self, input_data: Union[str, List[Dict[str, str]]]) -> Any:
+        """Parse different input types."""
+        if isinstance(input_data, str):
+            return self.parse_string(input_data)
+        elif isinstance(input_data, list):
+            return self.parse_messages(input_data)
+        else:
+            raise ValueError(f"Unsupported input type: {type(input_data)}")
+    
+    def parse_string(self, text: str) -> Any:
+        """Parse string input."""
+        # String parsing logic
+        return parsed_result
+    
+    def parse_messages(self, messages: List[Dict[str, str]]) -> Any:
+        """Parse message list input."""
+        # Extract content from messages
+        content = " ".join(msg["content"] for msg in messages if msg["role"] == "assistant")
+        return self.parse_string(content)
+```
+
 ## Key Gotchas
 
 1. **Format Rewards**: Always include `parser.get_format_reward_func()` in your rubric
 2. **Error Handling**: Parsers should gracefully handle malformed input
 3. **Answer Extraction**: Use `parse_answer()` for final answer extraction, `parse()` for full parsing
 4. **Message Lists**: Parsers handle both strings and OpenAI message formats
 5. **Custom Parsers**: For complex requirements, extend the base `Parser` class rather than trying to force built-in parsers
+6. **Type Hints**: Use proper type hints for better code clarity and IDE support
+7. **Input Validation**: Always validate input types before parsing
 
 ## Best Practices
 
 1. **Start Simple**: Use built-in parsers for common cases
 2. **Write Custom**: Create custom parsers for specific output formats
 3. **Include Format Rewards**: Always include format compliance in evaluation
 4. **Test Thoroughly**: Test parsers with various input formats
-5. **Document Format**: Clearly document expected output format in system prompts
\ No newline at end of file
+5. **Document Format**: Clearly document expected output format in system prompts
+6. **Handle Errors**: Gracefully handle parsing failures and malformed input
+7. **Use Type Hints**: Include proper type hints for better code clarity
\ No newline at end of file
---FILE---
@@ -20,12 +20,14 @@ Rubric (base class)
 A reward function evaluates one aspect of model output:
 
 ```python
-def correctness_reward(completion, answer, **kwargs):
+from typing import Union, List, Dict, Any, Optional
+
+def correctness_reward(completion: Union[str, List[Dict[str, str]]], answer: str, **kwargs) -> float:
     """Check if the answer matches expected."""
     parsed = parser.parse(completion)
     return 1.0 if parsed.answer == answer else 0.0
 
-def reasoning_quality(completion, **kwargs):
+def reasoning_quality(completion: Union[str, List[Dict[str, str]]], **kwargs) -> float:
     """Evaluate reasoning clarity and depth."""
     parsed = parser.parse(completion)
     steps = parsed.reasoning.count('\n') + 1
@@ -35,22 +37,30 @@ def reasoning_quality(completion, **kwargs):
 ### Function Signatures
 
 Reward functions can accept any subset of these parameters:
-- `prompt`: The input prompt
-- `completion`: Model's response (string or messages)
-- `answer`: Ground truth answer
-- `state`: Environment state dictionary
-- `task`: Task type identifier
+- `prompt`: Union[str, List[Dict[str, str]]] - The input prompt
+- `completion`: Union[str, List[Dict[str, str]]] - Model's response (string or messages)
+- `answer`: str - Ground truth answer
+- `state`: Dict[str, Any] - Environment state dictionary
+- `task`: str - Task type identifier
 - `**kwargs`: Additional parameters
 
 The framework inspects function signatures and passes only requested parameters:
 
 ```python
+from typing import Union, List, Dict, Any
+
 # Minimal signature
-def simple_check(completion):
+def simple_check(completion: Union[str, List[Dict[str, str]]]) -> float:
     return 1.0 if "sorry" not in completion.lower() else 0.0
 
 # Full signature  
-def complex_check(prompt, completion, answer, state, task):
+def complex_check(
+    prompt: Union[str, List[Dict[str, str]]], 
+    completion: Union[str, List[Dict[str, str]]], 
+    answer: str, 
+    state: Dict[str, Any], 
+    task: str
+) -> float:
     # Access all available information
     return evaluate_with_context(prompt, completion, answer, state, task)
 ```
@@ -60,9 +70,11 @@ def complex_check(prompt, completion, answer, state, task):
 Rubrics combine multiple rewards with weights:
 
 ```python
+from typing import List, Callable
+
 rubric = Rubric(
-    funcs=[correctness, reasoning_quality, format_check],
-    weights=[0.7, 0.2, 0.1]  # Correctness is most important
+    funcs=[correctness, reasoning_quality, format_check],  # List[Callable]
+    weights=[0.7, 0.2, 0.1]  # List[float] - Correctness is most important
 )
 
 # Final reward = 0.7 * correctness + 0.2 * reasoning + 0.1 * format
@@ -75,14 +87,15 @@ rubric = Rubric(
 ```python
 from verifiers.rubrics import Rubric
 from verifiers.parsers import XMLParser
+from typing import Union, List, Dict
 
 parser = XMLParser(["reasoning", "answer"])
 
-def correct_answer(completion, answer, **kwargs):
+def correct_answer(completion: Union[str, List[Dict[str, str]]], answer: str, **kwargs) -> float:
     parsed = parser.parse(completion)
     return 1.0 if parsed.answer.strip() == answer.strip() else 0.0
 
-def has_reasoning(completion, **kwargs):
+def has_reasoning(completion: Union[str, List[Dict[str, str]]], **kwargs) -> float:
     parsed = parser.parse(completion)
     return 1.0 if len(parsed.reasoning) > 20 else 0.0
 
@@ -96,8 +109,10 @@ rubric = Rubric(
 ### Scoring Single Outputs
 
 ```python
+from typing import Dict
+
 # Synchronous scoring
-score_dict = rubric.score_rollout_sync(
+score_dict: Dict[str, float] = rubric.score_rollout_sync(
     prompt="What is 2+2?",
     completion="<reasoning>2+2=4</reasoning><answer>4</answer>",
     answer="4",
@@ -111,13 +126,15 @@ print(score_dict)
 ### Batch Scoring
 
 ```python
+from typing import List, Dict
+
 # Score multiple outputs efficiently
-prompts = ["What is 2+2?", "What is 3+3?"]
-completions = ["<answer>4</answer>", "<answer>6</answer>"]
-answers = ["4", "6"]
-states = [{}, {}]
+prompts: List[str] = ["What is 2+2?", "What is 3+3?"]
+completions: List[str] = ["<answer>4</answer>", "<answer>6</answer>"]
+answers: List[str] = ["4", "6"]
+states: List[Dict[str, Any]] = [{}, {}]
 
-scores = rubric.score_rollouts(prompts, completions, answers, states)
+scores: Dict[str, List[float]] = rubric.score_rollouts(prompts, completions, answers, states)
 print(scores)
 # {'correct_answer': [1.0, 1.0], 'has_reasoning': [0.0, 0.0], 'reward': [0.8, 0.8]}
 ```
@@ -128,6 +145,7 @@ print(scores)
 
 ```python
 from verifiers.rubrics import Rubric
+from typing import Union, List, Dict, Any
 import re
 
 class MathRubric(Rubric):
@@ -136,18 +154,18 @@ class MathRubric(Rubric):
     def __init__(self, **kwargs):
         super().__init__(**kwargs)
         
-    def correctness_reward(self, completion, answer, **kwargs):
+    def correctness_reward(self, completion: Union[str, List[Dict[str, str]]], answer: str, **kwargs) -> float:
         """Check if the final answer is correct."""
         parsed = self.parser.parse(completion)
         return 1.0 if parsed.answer.strip() == answer.strip() else 0.0
     
-    def reasoning_steps_reward(self, completion, **kwargs):
+    def reasoning_steps_reward(self, completion: Union[str, List[Dict[str, str]]], **kwargs) -> float:
         """Reward for showing step-by-step reasoning."""
         parsed = self.parser.parse(completion)
         steps = parsed.reasoning.count('\n') + 1
         return min(steps / 5.0, 1.0)  # Up to 5 steps = full score
     
-    def mathematical_accuracy_reward(self, completion, **kwargs):
+    def mathematical_accuracy_reward(self, completion: Union[str, List[Dict[str, str]]], **kwargs) -> float:
         """Check for mathematical errors in reasoning."""
         parsed = self.parser.parse(completion)
         reasoning = parsed.reasoning.lower()
@@ -161,7 +179,7 @@ class MathRubric(Rubric):
             
         return max(0.0, 1.0 - errors * 0.5)  # -0.5 per error
     
-    def format_reward(self, completion, **kwargs):
+    def format_reward(self, completion: Union[str, List[Dict[str, str]]], **kwargs) -> float:
         """Reward for proper formatting."""
         return self.parser.get_format_reward_func()(completion)
 
@@ -178,6 +196,42 @@ math_rubric = MathRubric(
 )
 ```
 
+## Accessing State Information
+
+Reward functions can access detailed state information, including token-level data:
+
+```python
+from typing import Dict, Any, List, Union
+
+def token_aware_reward(
+    completion: Union[str, List[Dict[str, str]]], 
+    state: Dict[str, Any], 
+    **kwargs
+) -> float:
+    """Reward function that uses token-level information."""
+    
+    # Access token information from state
+    if state.get("responses"):
+        last_response = state["responses"][-1]
+        
+        # Check if we have token-level data
+        if hasattr(last_response, 'choices') and last_response.choices:
+            choice = last_response.choices[0]
+            
+            # Access logprobs if available
+            if hasattr(choice, 'logprobs') and choice.logprobs:
+                logprobs = choice.logprobs.content
+                token_ids = choice.logprobs.token_ids
+                
+                # Calculate average log probability
+                if logprobs:
+                    avg_logprob = sum(logprob.logprob for logprob in logprobs) / len(logprobs)
+                    return max(0.0, min(1.0, (avg_logprob + 5.0) / 5.0))  # Normalize to [0,1]
+    
+    # Fallback to basic reward
+    return 1.0 if "correct" in completion.lower() else 0.0
+```
+
 ## Specialized Rubrics
 
 ### ToolRubric: Evaluating Tool Use
@@ -187,10 +241,11 @@ ToolRubric evaluates both correctness and proper tool usage:
 ```python
 from verifiers.rubrics import ToolRubric
 from verifiers.tools import calculator
+from typing import List, Callable
 
 tool_rubric = ToolRubric(
-    tools=[calculator],
-    weights=[0.5, 0.3, 0.2]  # correct_answer, tool_execution, format
+    tools=[calculator],  # List[Callable]
+    weights=[0.5, 0.3, 0.2]  # List[float] - correct_answer, tool_execution, format
 )
 
 # Automatically includes:
@@ -211,9 +266,11 @@ Use another LLM to evaluate responses:
 
 ```python
 from verifiers.rubrics import JudgeRubric
+from verifiers.parsers import XMLParser
+from typing import List
 
 judge_rubric = JudgeRubric(
-    judge_models=["gpt-4"],
+    judge_models=["gpt-4"],  # List[str]
     client=openai_client,
     template="""Evaluate this response for clarity and correctness.
 
@@ -231,6 +288,8 @@ Score from 0-10:""",
 Aggregate multiple rubrics for comprehensive evaluation:
 
 ```python
+from typing import List
+
 # Create specialized rubrics
 format_rubric = Rubric(
     funcs=[parser.get_format_reward_func()],
@@ -248,17 +307,19 @@ style_rubric = Rubric(
 )
 
 # Combine them
-combined = RubricGroup([content_rubric, format_rubric, style_rubric])
+combined = RubricGroup([content_rubric, format_rubric, style_rubric])  # List[Rubric]
 
 # Scores are aggregated across all rubrics
-scores = combined.score_rollouts(prompts, completions, answers, states)
+scores: Dict[str, List[float]] = combined.score_rollouts(prompts, completions, answers, states)
 ```
 
 ## Rubric Integration with Environments
 
 Rubrics work seamlessly with environments for both evaluation and training:
 
 ```python
+from typing import Dict, Any
+
 # Create environment with custom rubric
 vf_env = vf.SingleTurnEnv(
     dataset=dataset,
@@ -267,14 +328,14 @@ vf_env = vf.SingleTurnEnv(
 )
 
 # Evaluate model performance
-results = vf_env.evaluate(
+results: Dict[str, Any] = vf_env.evaluate(
     client=openai_client,
     model="gpt-4",
     num_examples=100
 )
 
 # Generate training data with rewards
-results = vf_env.generate(
+results: Dict[str, Any] = vf_env.generate(
     client=openai_client,
     model="gpt-4",
     n_samples=1000
@@ -286,7 +347,14 @@ results = vf_env.generate(
 ### 1. Context-Aware Evaluation
 
 ```python
-def context_aware_reward(completion, prompt, state, **kwargs):
+from typing import Dict, Any, Union, List
+
+def context_aware_reward(
+    completion: Union[str, List[Dict[str, str]]], 
+    prompt: Union[str, List[Dict[str, str]]], 
+    state: Dict[str, Any], 
+    **kwargs
+) -> float:
     """Evaluate based on conversation context."""
     # Check if this is a follow-up question
     if "previous" in state:
@@ -299,20 +367,22 @@ def context_aware_reward(completion, prompt, state, **kwargs):
 ### 2. Multi-Stage Evaluation
 
 ```python
+from typing import Union, List, Dict
+
 class MultiStageRubric(Rubric):
     """Rubric that evaluates different stages of reasoning."""
     
-    def planning_reward(self, completion, **kwargs):
+    def planning_reward(self, completion: Union[str, List[Dict[str, str]]], **kwargs) -> float:
         """Evaluate planning phase."""
         # Extract planning from completion
         return evaluate_planning(completion)
     
-    def execution_reward(self, completion, **kwargs):
+    def execution_reward(self, completion: Union[str, List[Dict[str, str]]], **kwargs) -> float:
         """Evaluate execution phase."""
         # Extract execution from completion
         return evaluate_execution(completion)
     
-    def verification_reward(self, completion, **kwargs):
+    def verification_reward(self, completion: Union[str, List[Dict[str, str]]], **kwargs) -> float:
         """Evaluate verification phase."""
         # Extract verification from completion
         return evaluate_verification(completion)
@@ -321,14 +391,16 @@ class MultiStageRubric(Rubric):
 ### 3. Adaptive Rewards
 
 ```python
+from typing import List, Union, Dict
+
 class AdaptiveRubric(Rubric):
     """Rubric that adapts based on model performance."""
     
     def __init__(self, **kwargs):
         super().__init__(**kwargs)
-        self.performance_history = []
+        self.performance_history: List[float] = []
     
-    def adaptive_reward(self, completion, **kwargs):
+    def adaptive_reward(self, completion: Union[str, List[Dict[str, str]]], **kwargs) -> float:
         """Adjust reward based on historical performance."""
         base_reward = self.base_reward_func(completion, **kwargs)
         
@@ -342,18 +414,41 @@ class AdaptiveRubric(Rubric):
         return base_reward
 ```
 
+## Message Format Handling
+
+Rubrics handle both chat and completion formats:
+
+```python
+from typing import Union, List, Dict
+
+def format_agnostic_reward(completion: Union[str, List[Dict[str, str]]], **kwargs) -> float:
+    """Reward function that works with both formats."""
+    
+    if isinstance(completion, str):
+        # Completion format - direct string
+        return evaluate_string(completion)
+    else:
+        # Chat format - extract content from messages
+        content = " ".join(msg["content"] for msg in completion if msg["role"] == "assistant")
+        return evaluate_string(content)
+```
+
 ## Key Gotchas
 
 1. **Parser Integration**: Always include format rewards from your parser
 2. **Weight Balancing**: Ensure weights sum to reasonable values (typically 1.0)
 3. **Error Handling**: Reward functions should handle parsing failures gracefully
 4. **Performance**: Keep reward functions efficient for batch processing
 5. **Custom Rubrics**: For complex tasks, write custom rubrics rather than trying to force built-in ones
+6. **Type Hints**: Use proper type hints for better code clarity and IDE support
+7. **State Access**: Use state information carefully - it accumulates across the entire rollout
 
 ## Best Practices
 
 1. **Start Simple**: Begin with basic correctness and format rewards
 2. **Add Complexity**: Gradually add more sophisticated evaluation criteria
 3. **Test Thoroughly**: Test rubrics with various input types
 4. **Document Intent**: Clearly document what each reward function evaluates
-5. **Monitor Performance**: Track how different reward components affect training
\ No newline at end of file
+5. **Monitor Performance**: Track how different reward components affect training
+6. **Use Type Hints**: Include proper type hints for better code clarity
+7. **Handle Errors**: Gracefully handle parsing failures and malformed input
\ No newline at end of file
---FILE---
@@ -67,13 +67,13 @@ dataset: Dataset = Dataset.from_list([
 message_type = "chat"
 # Input: List[Dict[str, str]] with "role" and "content" keys
 # Example: [{"role": "user", "content": "What is 2+2?"}]
-# Supports: system prompts, few-shot examples, multi-turn conversations
+# Supports: system prompts, multi-turn conversations
 
 # Completion format (for legacy models)
 message_type = "completion"  
 # Input: str (raw text)
 # Example: "What is 2+2?"
-# Limited: no system prompts, no few-shot examples
+# Limited: no system prompts
 ```
 
 **Sampling Arguments**: Pass vLLM-specific arguments for fine-grained control:
@@ -117,7 +117,7 @@ class MultiTurnEnv(Environment):
         Args:
             dataset: Dataset with 'question' and 'answer' columns or 'info' dict
             system_prompt: System prompt for the model
-            few_shot: Few-shot examples as message lists
+            few_shot: Optional few-shot examples (not recommended)
             parser: Parser for extracting structured output
             rubric: Rubric for evaluation
             message_type: "chat" (recommended) or "completion" format
@@ -208,7 +208,7 @@ class ToolEnv(MultiTurnEnv):
         Args:
             dataset: Dataset with 'question' and 'answer' columns or 'info' dict
             system_prompt: System prompt for the model
-            few_shot: Few-shot examples as message lists
+            few_shot: Optional few-shot examples (not recommended)
             tools: List of available tools (callable functions)
             max_steps: Maximum number of tool use steps
             message_type: "chat" (recommended) or "completion" format
@@ -637,13 +637,7 @@ messages: List[Dict[str, str]] = [
     {"role": "user", "content": "Can you be more specific?"}
 ]
 
-# Few-shot examples
-few_shot: List[Dict[str, str]] = [
-    {"role": "user", "content": "What is 1+1?"},
-    {"role": "assistant", "content": "1+1=2"},
-    {"role": "user", "content": "What is 2+2?"},
-    {"role": "assistant", "content": "2+2=4"}
-]
+
 ```
 
 ### Completion Format (Legacy)
---FILE---
@@ -140,16 +140,16 @@ The framework supports two message formats:
 message_type = "chat"
 # Input: List[Dict[str, str]] with "role" and "content" keys
 # Example: [{"role": "user", "content": "What is 2+2?"}]
-# Supports: system prompts, few-shot examples, multi-turn conversations
+# Supports: system prompts, multi-turn conversations
 
 # Completion format (for legacy models)
 message_type = "completion"  
 # Input: str (raw text)
 # Example: "What is 2+2?"
-# Limited: no system prompts, no few-shot examples
+# Limited: no system prompts
 ```
 
-**Recommendation: Use "chat" format in the vast majority of cases** as it's more flexible and supports system prompts and few-shot examples.
+**Recommendation: Use "chat" format in the vast majority of cases** as it's more flexible and supports system prompts.
 
 ### Automatic Setup
 
@@ -268,7 +268,7 @@ calculator_tool: CalculatorTool = CalculatorTool()
 vf_env = SmolaToolEnv(
     dataset=dataset,
     system_prompt=MATH_SMOLA_PROMPT_TEMPLATE,
-    few_shot=CALCULATOR_SMOLA_FEW_SHOTS,
+
     tools=[python_tool, calculator_tool],  # List[Callable]
     max_steps=5,
     message_type="chat"  # Recommended format
@@ -297,7 +297,7 @@ dataset: Dataset = vf.load_example_dataset("math", "train", n=1000)
 vf_env = DoubleCheckEnv(
     dataset=dataset,
     system_prompt=SIMPLE_PROMPT,
-    few_shot=[],
+
     message_type="chat"  # Recommended format
 )
 ```
---FILE---
@@ -44,8 +44,7 @@ results: Dict[str, Any] = vf_env.evaluate(
     num_examples=10
 )
 
-print(f"Average reward: {results['metrics']['reward_mean']}")
-print(f"Correctness: {results['metrics']['correct_answer_mean']}")
+print(f"Results: {results}")
 ```
 
 ## Dataset Format Examples
@@ -102,20 +101,12 @@ dataset: Dataset = Dataset.from_list([
 ```python
 from typing import List, Dict
 
-# Chat format supports system prompts and few-shot examples
+# Chat format supports system prompts
 system_prompt: str = "You are a helpful math tutor. Think step-by-step."
 
-few_shot: List[Dict[str, str]] = [
-    {"role": "user", "content": "What is 1+1?"},
-    {"role": "assistant", "content": "<think>1+1=2</think>The answer is 2."},
-    {"role": "user", "content": "What is 2+2?"},
-    {"role": "assistant", "content": "<think>2+2=4</think>The answer is 4."},
-]
-
 vf_env = vf.SingleTurnEnv(
     dataset=dataset,
     system_prompt=system_prompt,
-    few_shot=few_shot,
     message_type="chat"  # Recommended format
 )
 ```
@@ -276,7 +267,6 @@ calculator_tool: CalculatorTool = CalculatorTool()
 vf_env = SmolaToolEnv(
     dataset=dataset,
     system_prompt=MATH_SMOLA_PROMPT_TEMPLATE,
-    few_shot=CALCULATOR_SMOLA_FEW_SHOTS,
     tools=[python_tool, calculator_tool],  # List[Callable]
     max_steps=5,
     message_type="chat"  # Recommended format
@@ -488,7 +478,7 @@ def train_with_environment(
             num_examples=50
         )
         
-        print(f"Epoch {epoch}: Reward = {eval_results['metrics']['reward_mean']}")
+        print(f"Epoch {epoch}: Results = {eval_results}")
 ```
 
 ## Complete Working Example
@@ -549,7 +539,7 @@ results: Dict[str, Any] = vf_env.evaluate(
     num_examples=10
 )
 
-print(f"Results: {results['metrics']}")
+print(f"Results: {results}")
 ```
 
 ## Key Takeaways
---FILE---
@@ -176,7 +176,7 @@ message_type = "completion"
 # Example: "What is 2+2?"
 ```
 
-**Recommendation: Use "chat" format in the vast majority of cases** as it's more flexible and supports system prompts and few-shot examples.
+**Recommendation: Use "chat" format in the vast majority of cases** as it's more flexible and supports system prompts.
 
 ### State Object
 
@@ -333,7 +333,7 @@ results = vf_env.evaluate(
     model="gpt-4",
     num_examples=10
 )
-print(results)
+print(f"Results: {results}")
 ```
 
 ## Environment Types

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Documentation updates consistently explain the new environment, parser, and rubric APIs in line with the stated clarity and accuracy goals.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** All touched files are markdown docs that refine examples and concepts around environments and evaluation, matching the described documentation refresh.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** The changes are purely documentation and they directly clarify and update usage to reflect recent refactors and evaluation framing as described in the PR.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
