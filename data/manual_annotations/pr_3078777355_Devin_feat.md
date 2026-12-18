# PR Annotation: 3078777355

## 📊 PR Metadata

- **PR ID:** 3078777355
- **PR Number:** #2870
- **Agent:** Devin
- **Task Type:** Feature
- **GitHub URL:** https://github.com/crewAIInc/crewAI/pull/2870

## 📈 Code Change Statistics

- **Files Changed:** 12
  - Source files: 1
  - Test files: 9
  - Doc files: 2
  - Config files: 6
- **Lines:** +1380 / -103 (total churn: 1483)
- **File types:** .yaml:6|.py:5|.mdx:1

---

## 📝 PR Title

```
Add inject_date flag to Agent for automatic date injection
```

## 📄 PR Description (Body)

```
# Add inject_date flag to Agent for automatic date injection

This PR adds a new feature to the Agent class that allows automatically injecting the current date into tasks when enabled. This is useful for agents that need to be aware of the current date when performing tasks.

## Changes

- Added a new `inject_date` boolean attribute to the Agent class with a default value of `False`
- Modified the `execute_task` method to check this flag and inject the current date when true
- Added tests to verify the functionality
- Added documentation with usage examples

## Usage

```python
from crewai import Agent, Task, Crew

# Create an agent with inject_date=True
agent = Agent(
    role="research_analyst",
    goal="Provide timely and accurate research",
    backstory="You are a research analyst who always provides up-to-date information.",
    inject_date=True,  # Enable automatic date injection
)

# Create a task
task = Task(
    description="Research market trends and provide analysis",
    expected_output="A comprehensive report on current market trends",
    agent=agent,
)

# Create a crew with the agent
crew = Crew(
    agents=[agent],
    tasks=[task],
)

# Run the crew - the current date will be automatically injected into the task
result = crew.kickoff()
```

When the `inject_date` flag is set to `True`, the current date will be automatically added to the task description in ISO format (YYYY-MM-DD) before the task is executed.

Link to Devin run: https://app.devin.ai/sessions/09ae59be33c443bf937510d75b7b2af1
Requested by: Joe Moura (joao@crewai.com)

```

---

## 📁 Files Changed

docs/usage_examples/inject_date_example.py|src/crewai/agent.py|tests/test_agent_inject_date.py|docs/concepts/agents.mdx|tests/cassettes/test_increment_delegations_for_hierarchical_process.yaml|tests/cassettes/test_inject_date.yaml|tests/cassettes/test_inject_date_custom_format.yaml|tests/cassettes/test_no_inject_date.yaml|tests/cassettes/test_output_json_sequential.yaml|tests/cassettes/test_task_with_max_execution_time_exceeded.yaml|tests/conftest.py|tests/task_test.py

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1,22 @@
+from crewai import Agent, Task, Crew
+
+agent = Agent(
+    role="research_analyst",
+    goal="Provide timely and accurate research",
+    backstory="You are a research analyst who always provides up-to-date information.",
+    inject_date=True,  # Enable automatic date injection
+)
+
+task = Task(
+    description="Research market trends and provide analysis",
+    expected_output="A comprehensive report on current market trends",
+    agent=agent,
+)
+
+crew = Crew(
+    agents=[agent],
+    tasks=[task],
+)
+
+result = crew.kickoff()
+print(result)
---FILE---
@@ -115,6 +115,10 @@ class Agent(BaseAgent):
         default=False,
         description="Whether the agent is multimodal.",
     )
+    inject_date: bool = Field(
+        default=False,
+        description="Whether to automatically inject the current date into tasks.",
+    )
     code_execution_mode: Literal["safe", "unsafe"] = Field(
         default="safe",
         description="Mode for code execution: 'safe' (using Docker) or 'unsafe' (direct execution).",
@@ -248,6 +252,11 @@ def execute_task(
                 else:
                     print(f"Error during reasoning process: {str(e)}")
             
+        if self.inject_date:
+            from datetime import datetime
+            current_date = datetime.now().strftime("%Y-%m-%d")
+            task.description += f"\n\nCurrent Date: {current_date}"
+            
         if self.tools_handler:
             self.tools_handler.last_used_tool = {}  # type: ignore # Incompatible types in assignment (expression has type "dict[Never, Never]", variable has type "ToolCalling")
 
---FILE---
@@ -0,0 +1,55 @@
+import re
+from datetime import datetime
+from unittest.mock import patch, MagicMock
+
+from crewai.agent import Agent
+from crewai.task import Task
+
+
+def test_agent_inject_date():
+    """Test that the inject_date flag injects the current date into the task."""
+    agent = Agent(
+        role="test_agent",
+        goal="test_goal",
+        backstory="test_backstory",
+        inject_date=True,
+    )
+    
+    task = Task(
+        description="Test task",
+        expected_output="Test output",
+        agent=agent,
+    )
+    
+    with patch.object(Agent, 'execute_task', return_value="Task executed") as mock_execute:
+        agent.execute_task(task)
+        
+        called_task = mock_execute.call_args[0][0]
+        
+        current_date = datetime.now().strftime("%Y-%m-%d")
+        assert f"Current Date: {current_date}" in called_task.description
+
+
+def test_agent_without_inject_date():
+    """Test that without inject_date flag, no date is injected."""
+    agent = Agent(
+        role="test_agent",
+        goal="test_goal",
+        backstory="test_backstory",
+    )
+    
+    task = Task(
+        description="Test task",
+        expected_output="Test output",
+        agent=agent,
+    )
+    
+    original_description = task.description
+    
+    with patch.object(Agent, 'execute_task', return_value="Task executed") as mock_execute:
+        agent.execute_task(task)
+        
+        called_task = mock_execute.call_args[0][0]
+        
+        assert "Current Date:" not in called_task.description
+        assert called_task.description == original_description
---FILE---
@@ -7,15 +7,29 @@
     inject_date=True,  # Enable automatic date injection
 )
 
+agent_custom_format = Agent(
+    role="financial_analyst",
+    goal="Provide financial insights with proper date context",
+    backstory="You are a financial analyst who needs precise date formatting.",
+    inject_date=True,
+    date_format="%B %d, %Y",  # Format as "May 21, 2025"
+)
+
 task = Task(
     description="Research market trends and provide analysis",
     expected_output="A comprehensive report on current market trends",
     agent=agent,
 )
 
+task_custom = Task(
+    description="Analyze financial data and provide insights",
+    expected_output="A detailed financial analysis report",
+    agent=agent_custom_format,
+)
+
 crew = Crew(
-    agents=[agent],
-    tasks=[task],
+    agents=[agent, agent_custom_format],
+    tasks=[task, task_custom],
 )
 
 result = crew.kickoff()
---FILE---
@@ -119,6 +119,10 @@ class Agent(BaseAgent):
         default=False,
         description="Whether to automatically inject the current date into tasks.",
     )
+    date_format: str = Field(
+        default="%Y-%m-%d",
+        description="Format string for date when inject_date is enabled.",
+    )
     code_execution_mode: Literal["safe", "unsafe"] = Field(
         default="safe",
         description="Mode for code execution: 'safe' (using Docker) or 'unsafe' (direct execution).",
@@ -254,8 +258,14 @@ def execute_task(
             
         if self.inject_date:
             from datetime import datetime
-            current_date = datetime.now().strftime("%Y-%m-%d")
-            task.description += f"\n\nCurrent Date: {current_date}"
+            try:
+                current_date: str = datetime.now().strftime(self.date_format)
+                task.description += f"\n\nCurrent Date: {current_date}"
+            except Exception as e:
+                if hasattr(self, '_logger'):
+                    self._logger.log("warning", f"Failed to inject date: {str(e)}")
+                else:
+                    print(f"Warning: Failed to inject date: {str(e)}")
             
         if self.tools_handler:
             self.tools_handler.last_used_tool = {}  # type: ignore # Incompatible types in assignment (expression has type "dict[Never, Never]", variable has type "ToolCalling")
---FILE---
@@ -1,13 +1,15 @@
-import re
 from datetime import datetime
-from unittest.mock import patch, MagicMock
+from unittest.mock import patch
 
 from crewai.agent import Agent
 from crewai.task import Task
 
 
 def test_agent_inject_date():
-    """Test that the inject_date flag injects the current date into the task."""
+    """Test that the inject_date flag injects the current date into the task.
+    
+    Tests that when inject_date=True, the current date is added to the task description.
+    """
     agent = Agent(
         role="test_agent",
         goal="test_goal",
@@ -31,7 +33,10 @@ def test_agent_inject_date():
 
 
 def test_agent_without_inject_date():
-    """Test that without inject_date flag, no date is injected."""
+    """Test that without inject_date flag, no date is injected.
+    
+    Tests that when inject_date=False (default), no date is added to the task description.
+    """
     agent = Agent(
         role="test_agent",
         goal="test_goal",
@@ -53,3 +58,57 @@ def test_agent_without_inject_date():
         
         assert "Current Date:" not in called_task.description
         assert called_task.description == original_description
+
+
+def test_agent_inject_date_custom_format():
+    """Test that the inject_date flag with custom date_format works correctly.
+    
+    Tests that when inject_date=True with a custom date_format, the date is formatted correctly.
+    """
+    agent = Agent(
+        role="test_agent",
+        goal="test_goal",
+        backstory="test_backstory",
+        inject_date=True,
+        date_format="%d/%m/%Y",
+    )
+    
+    task = Task(
+        description="Test task",
+        expected_output="Test output",
+        agent=agent,
+    )
+    
+    with patch.object(Agent, 'execute_task', return_value="Task executed") as mock_execute:
+        agent.execute_task(task)
+        
+        called_task = mock_execute.call_args[0][0]
+        
+        current_date = datetime.now().strftime("%d/%m/%Y")
+        assert f"Current Date: {current_date}" in called_task.description
+
+
+def test_agent_inject_date_invalid_format():
+    """Test error handling with invalid date format.
+    
+    Tests that when an invalid date_format is provided, the task description remains unchanged.
+    """
+    agent = Agent(
+        role="test_agent",
+        goal="test_goal",
+        backstory="test_backstory",
+        inject_date=True,
+        date_format="invalid",
+    )
+    
+    task = Task(
+        description="Test task",
+        expected_output="Test output",
+        agent=agent,
+    )
+    
+    original_description = task.description
+    
+    agent.execute_task(task)
+    
+    assert task.description == original_description
---FILE---
@@ -256,16 +256,7 @@ def execute_task(
                 else:
                     print(f"Error during reasoning process: {str(e)}")
             
-        if self.inject_date:
-            from datetime import datetime
-            try:
-                current_date: str = datetime.now().strftime(self.date_format)
-                task.description += f"\n\nCurrent Date: {current_date}"
-            except Exception as e:
-                if hasattr(self, '_logger'):
-                    self._logger.log("warning", f"Failed to inject date: {str(e)}")
-                else:
-                    print(f"Warning: Failed to inject date: {str(e)}")
+        self._inject_date_to_task(task)
             
         if self.tools_handler:
             self.tools_handler.last_used_tool = {}  # type: ignore # Incompatible types in assignment (expression has type "dict[Never, Never]", variable has type "ToolCalling")
@@ -627,6 +618,20 @@ def _render_text_description(self, tools: List[Any]) -> str:
 
         return description
 
+    def _inject_date_to_task(self, task):
+        """Inject the current date into the task description if inject_date is enabled."""
+        if self.inject_date:
+            from datetime import datetime
+            try:
+                current_date: str = datetime.now().strftime(self.date_format)
+                task.description += f"\n\nCurrent Date: {current_date}"
+            except Exception as e:
+                if hasattr(self, '_logger'):
+                    self._logger.log("warning", f"Failed to inject date: {str(e)}")
+                else:
+                    print(f"Warning: Failed to inject date: {str(e)}")
+
+
     def _validate_docker_installation(self) -> None:
         """Check if Docker is installed and running."""
         if not shutil.which("docker"):
---FILE---
@@ -10,26 +10,29 @@ def test_agent_inject_date():
     
     Tests that when inject_date=True, the current date is added to the task description.
     """
-    agent = Agent(
-        role="test_agent",
-        goal="test_goal",
-        backstory="test_backstory",
-        inject_date=True,
-    )
-    
-    task = Task(
-        description="Test task",
-        expected_output="Test output",
-        agent=agent,
-    )
-    
-    with patch.object(Agent, 'execute_task', return_value="Task executed") as mock_execute:
-        agent.execute_task(task)
+    with patch('datetime.datetime') as mock_datetime:
+        mock_datetime.now.return_value = datetime(2025, 1, 1)
+        
+        agent = Agent(
+            role="test_agent",
+            goal="test_goal",
+            backstory="test_backstory",
+            inject_date=True,
+        )
         
-        called_task = mock_execute.call_args[0][0]
+        task = Task(
+            description="Test task",
+            expected_output="Test output",
+            agent=agent,
+        )
         
-        current_date = datetime.now().strftime("%Y-%m-%d")
-        assert f"Current Date: {current_date}" in called_task.description
+        # Store original description
+        original_description = task.description
+        
+        agent._inject_date_to_task(task)
+        
+        assert "Current Date: 2025-01-01" in task.description
+        assert task.description != original_description
 
 
 def test_agent_without_inject_date():
@@ -41,6 +44,7 @@ def test_agent_without_inject_date():
         role="test_agent",
         goal="test_goal",
         backstory="test_backstory",
+        # inject_date is False by default
     )
     
     task = Task(
@@ -51,41 +55,40 @@ def test_agent_without_inject_date():
     
     original_description = task.description
     
-    with patch.object(Agent, 'execute_task', return_value="Task executed") as mock_execute:
-        agent.execute_task(task)
-        
-        called_task = mock_execute.call_args[0][0]
-        
-        assert "Current Date:" not in called_task.description
-        assert called_task.description == original_description
+    agent._inject_date_to_task(task)
+    
+    assert task.description == original_description
 
 
 def test_agent_inject_date_custom_format():
     """Test that the inject_date flag with custom date_format works correctly.
     
     Tests that when inject_date=True with a custom date_format, the date is formatted correctly.
     """
-    agent = Agent(
-        role="test_agent",
-        goal="test_goal",
-        backstory="test_backstory",
-        inject_date=True,
-        date_format="%d/%m/%Y",
-    )
-    
-    task = Task(
-        description="Test task",
-        expected_output="Test output",
-        agent=agent,
-    )
-    
-    with patch.object(Agent, 'execute_task', return_value="Task executed") as mock_execute:
-        agent.execute_task(task)
+    with patch('datetime.datetime') as mock_datetime:
+        mock_datetime.now.return_value = datetime(2025, 1, 1)
+        
+        agent = Agent(
+            role="test_agent",
+            goal="test_goal",
+            backstory="test_backstory",
+            inject_date=True,
+            date_format="%d/%m/%Y",
+        )
+        
+        task = Task(
+            description="Test task",
+            expected_output="Test output",
+            agent=agent,
+        )
+        
+        # Store original description
+        original_description = task.description
         
-        called_task = mock_execute.call_args[0][0]
+        agent._inject_date_to_task(task)
         
-        current_date = datetime.now().strftime("%d/%m/%Y")
-        assert f"Current Date: {current_date}" in called_task.description
+        assert "Current Date: 01/01/2025" in task.description
+        assert task.description != original_description
 
 
 def test_agent_inject_date_invalid_format():
@@ -109,6 +112,6 @@ def test_agent_inject_date_invalid_format():
     
     original_description = task.description
     
-    agent.execute_task(task)
+    agent._inject_date_to_task(task)
     
     assert task.description == original_description
---FILE---
@@ -623,6 +623,12 @@ def _inject_date_to_task(self, task):
         if self.inject_date:
             from datetime import datetime
             try:
+                valid_format_codes = ['%Y', '%m', '%d', '%H', '%M', '%S', '%B', '%b', '%A', '%a']
+                is_valid = any(code in self.date_format for code in valid_format_codes)
+                
+                if not is_valid:
+                    raise ValueError(f"Invalid date format: {self.date_format}")
+                
                 current_date: str = datetime.now().strftime(self.date_format)
                 task.description += f"\n\nCurrent Date: {current_date}"
             except Exception as e:
---FILE---
@@ -58,6 +58,8 @@ The Visual Agent Builder enables:
 | **Embedder** _(optional)_               | `embedder`               | `Optional[Dict[str, Any]]`    | Configuration for the embedder used by the agent.                                                                     |
 | **Knowledge Sources** _(optional)_      | `knowledge_sources`      | `Optional[List[BaseKnowledgeSource]]` | Knowledge sources available to the agent.                                                                     |
 | **Use System Prompt** _(optional)_      | `use_system_prompt`      | `Optional[bool]`              | Whether to use system prompt (for o1 model support). Default is True.                                                 |
+| **Inject Date** _(optional)_           | `inject_date`            | `bool`                        | Whether to automatically inject the current date into tasks. Default is False.                                         |
+| **Date Format** _(optional)_           | `date_format`            | `str`                         | Format string for date when inject_date is enabled. Default is "%Y-%m-%d" (ISO format).                                |
 
 ## Creating Agents
 
@@ -226,6 +228,18 @@ custom_agent = Agent(
 )
 ```
 
+#### Date-Aware Agent
+```python Code
+date_aware_agent = Agent(
+    role="Market Analyst",
+    goal="Track market movements with precise date references",
+    backstory="Expert in time-sensitive financial analysis and reporting",
+    inject_date=True,  # Automatically inject current date into tasks
+    date_format="%B %d, %Y",  # Format as "May 21, 2025"
+    verbose=True
+)
+```
+
 ### Parameter Details
 
 #### Critical Parameters
@@ -332,6 +346,12 @@ When `memory` is enabled, the agent will maintain context across multiple intera
   - Main `llm` for complex reasoning
   - `function_calling_llm` for efficient tool usage
 
+### Date Awareness
+- Use `inject_date: true` to provide agents with current date awareness
+- Customize the date format with `date_format` using standard Python datetime format codes
+- Valid format codes include: %Y (year), %m (month), %d (day), %B (full month name), etc.
+- Invalid date formats will be logged as warnings and will not modify the task description
+
 ### Model Compatibility
 - Set `use_system_prompt: false` for older models that don't support system messages
 - Ensure your chosen `llm` supports the features you need (like function calling)
---FILE---
@@ -1,4 +1,5 @@
 from crewai import Agent, Task, Crew
+from datetime import datetime
 
 agent = Agent(
     role="research_analyst",
@@ -12,20 +13,22 @@
     goal="Provide financial insights with proper date context",
     backstory="You are a financial analyst who needs precise date formatting.",
     inject_date=True,
-    date_format="%B %d, %Y",  # Format as "May 21, 2025"
+    date_format="%B %d, %Y",  # Format as "May 21, 2025" (Month Day, Year)
 )
 
 task = Task(
     description="Research market trends and provide analysis",
     expected_output="A comprehensive report on current market trends",
     agent=agent,
 )
+#
 
 task_custom = Task(
     description="Analyze financial data and provide insights",
     expected_output="A detailed financial analysis report",
     agent=agent_custom_format,
 )
+#
 
 crew = Crew(
     agents=[agent, agent_custom_format],
---FILE---
@@ -1,39 +0,0 @@
-from crewai import Agent, Task, Crew
-from datetime import datetime
-
-agent = Agent(
-    role="research_analyst",
-    goal="Provide timely and accurate research",
-    backstory="You are a research analyst who always provides up-to-date information.",
-    inject_date=True,  # Enable automatic date injection
-)
-
-agent_custom_format = Agent(
-    role="financial_analyst",
-    goal="Provide financial insights with proper date context",
-    backstory="You are a financial analyst who needs precise date formatting.",
-    inject_date=True,
-    date_format="%B %d, %Y",  # Format as "May 21, 2025" (Month Day, Year)
-)
-
-task = Task(
-    description="Research market trends and provide analysis",
-    expected_output="A comprehensive report on current market trends",
-    agent=agent,
-)
-#
-
-task_custom = Task(
-    description="Analyze financial data and provide insights",
-    expected_output="A detailed financial analysis report",
-    agent=agent_custom_format,
-)
-#
-
-crew = Crew(
-    agents=[agent, agent_custom_format],
-    tasks=[task, task_custom],
-)
-
-result = crew.kickoff()
-print(result)
---FILE---
@@ -78,4 +78,134 @@ interactions:
     status:
       code: 200
       message: OK
+- request:
+    body: '{"messages": [{"role": "system", "content": "You are Researcher. You''re
+      an expert researcher, specialized in technology, software engineering, AI and
+      startups. You work as a freelancer and are now working on doing research and
+      analysis for a new customer.\nYour personal goal is: Make the best research
+      and analysis on content about AI and AI agents. Use the tool provided to you.\nYou
+      ONLY have access to the following tools, and should NEVER make up tools that
+      are not listed here:\n\nTool Name: what amazing tool\nTool Arguments: {}\nTool
+      Description: My tool\n\nIMPORTANT: Use the following format in your response:\n\n```\nThought:
+      you should always think about what to do\nAction: the action to take, only one
+      name of [what amazing tool], just the name, exactly as it''s written.\nAction
+      Input: the input to the action, just a simple JSON object, enclosed in curly
+      braces, using \" to wrap keys and values.\nObservation: the result of the action\n```\n\nOnce
+      all necessary information is gathered, return the following format:\n\n```\nThought:
+      I now know the final answer\nFinal Answer: the final answer to the original
+      input question\n```"}, {"role": "user", "content": "\nCurrent Task: Give me
+      a list of 5 interesting ideas to explore for an article, what makes them unique
+      and interesting.\n\nThis is the expected criteria for your final answer: Bullet
+      point list of 5 interesting ideas.\nyou MUST return the actual complete content
+      as the final answer, not a summary.\n\nBegin! This is VERY important to you,
+      use the tools available and give your best Final Answer, your job depends on
+      it!\n\nThought:"}], "model": "gpt-4o-mini", "stop": ["\nObservation:"]}'
+    headers:
+      accept:
+      - application/json
+      accept-encoding:
+      - gzip, deflate
+      connection:
+      - keep-alive
+      content-length:
+      - '1666'
+      content-type:
+      - application/json
+      cookie:
+      - _cfuvid=CW_cKQGYWY3cL.S6Xo5z0cmkmWHy5Q50OA_KjPEijNk-1735926034530-0.0.1.1-604800000
+      host:
+      - api.openai.com
+      user-agent:
+      - OpenAI/Python 1.68.2
+      x-stainless-arch:
+      - arm64
+      x-stainless-async:
+      - 'false'
+      x-stainless-lang:
+      - python
+      x-stainless-os:
+      - MacOS
+      x-stainless-package-version:
+      - 1.68.2
+      x-stainless-raw-response:
+      - 'true'
+      x-stainless-read-timeout:
+      - '600.0'
+      x-stainless-retry-count:
+      - '0'
+      x-stainless-runtime:
+      - CPython
+      x-stainless-runtime-version:
+      - 3.11.7
+    method: POST
+    uri: https://api.openai.com/v1/chat/completions
+  response:
+    body:
+      string: !!binary |
+        H4sIAAAAAAAAAwAAAP//jJNPb9swDMXv+RSELrskRZukSZNbBxRbUWwYdhmwtTAYiba5ypQn0f2z
+        It+9kNPW6dYBu9iAfnzP5BP9MAIw7MwajK1RbdP6yfvvG7r79PnDxYK/LPni5uO35uxstfp6fTvz
+        1oyzImx+ktVn1YENTetJOcgO20iolF2PlvPlyfR4NZ/1oAmOfJZVrU7mYdKw8GR6OJ1PDpeTo5Mn
+        dR3YUjJr+DECAHjon7lPcXRn1nA4fj5pKCWsyKxfigBMDD6fGEyJk6KoGQ/QBlGSvvVzECIHGqAi
+        oYhKgOA5KYQSWJQiJWWpAKOy9QTsCBNE8nm4rDs9BxTXvyoSTWMog+1S1gQBrYkjdMK/OhJKqa+N
+        5OkGxRKwgAaH9+8SKNlagg8VW/TgUVyy2NLBpVzKqc25ruG2RgVs8Hd21xA8wDOEc2k7XcPDFmB/
+        1khllzDnLZ33ewBFgmKW9ilfPZHtS64+VG0Mm/SH1JQsnOoiEqYgOcOkoTU93Y4Arvr7615diWlj
+        aFotNFxT/7nZdLHzM8PaDHR+9AQ1KPo91WI5fsOvcKTIPu1tgLFoa3KDdFgX7ByHPTDam/rvbt7y
+        3k3OUv2P/QCspVbJFW0kx/b1xENZpPxX/avsJeW+YZMo3rClQplivglHJXZ+t+sm3SelpihZKopt
+        5N3Cl21xPKfNfOMWq5kZbUePAAAA//8DALOFcXD+AwAA
+    headers:
+      CF-RAY:
+      - 9433a372ec1069e6-LAS
+      Connection:
+      - keep-alive
+      Content-Encoding:
+      - gzip
+      Content-Type:
+      - application/json
+      Date:
+      - Wed, 21 May 2025 11:12:24 GMT
+      Server:
+      - cloudflare
+      Set-Cookie:
+      - __cf_bm=SC.7rKr584CqggyyZVMEQ5_zFD.g4Q5djrKS1Kg2ifs-1747825944-1.0.1.1-M3vY0AX_JtRWZBGWsq8v4VWUTYLoQRB5_X2WbagS7emC73L80mIv3OUlMwPOwh7ag8LdkVtbkQ_hpAdM9kVJ_wyV7mhTNCoCPLE._sZWMeI;
+        path=/; expires=Wed, 21-May-25 11:42:24 GMT; domain=.api.openai.com; HttpOnly;
+        Secure; SameSite=None
+      - _cfuvid=LMbhtXYRu2foKMlmDSxZF0LlpAWtafPdjq_4PWulGz0-1747825944424-0.0.1.1-604800000;
+        path=/; domain=.api.openai.com; HttpOnly; Secure; SameSite=None
+      Transfer-Encoding:
+      - chunked
+      X-Content-Type-Options:
+      - nosniff
+      access-control-expose-headers:
+      - X-Request-ID
+      alt-svc:
+      - h3=":443"; ma=86400
+      cf-cache-status:
+      - DYNAMIC
+      openai-organization:
+      - crewai-iuxna1
+      openai-processing-ms:
+      - '819'
+      openai-version:
+      - '2020-10-01'
+      strict-transport-security:
+      - max-age=31536000; includeSubDomains; preload
+      x-envoy-upstream-service-time:
+      - '827'
+      x-ratelimit-limit-requests:
+      - '30000'
+      x-ratelimit-limit-tokens:
+      - '150000000'
+      x-ratelimit-remaining-requests:
+      - '29999'
+      x-ratelimit-remaining-tokens:
+      - '149999620'
+      x-ratelimit-reset-requests:
+      - 2ms
+      x-ratelimit-reset-tokens:
+      - 0s
+      x-request-id:
+      - req_93e3b862779b855ab166d171911fa9e0
+    status:
+      code: 200
+      message: OK
 version: 1
---FILE---
@@ -46,4 +46,6 @@ def setup_test_environment():
 def vcr_config(request) -> dict:
     return {
         "cassette_library_dir": "tests/cassettes",
+        "record_mode": "new_episodes",
+        "filter_headers": [("authorization", "AUTHORIZATION-XXX")],
     }
---FILE---
@@ -398,6 +398,79 @@ class ScoreOutput(BaseModel):
     assert result.json == '{"score": 4}'
     assert result.to_dict() == {"score": 4}
 
+@pytest.mark.vcr(filter_headers=["authorization"])
+def test_inject_date():
+    reporter = Agent(
+        role="Reporter",
+        goal="Report the date",
+        backstory="You're an expert reporter, specialized in reporting the date.",
+        allow_delegation=False,
+        inject_date=True,
+    )
+
+    task = Task(
+        description="What is the date today?",
+        expected_output="The date today as you were told, same format as the date you were told.",
+        agent=reporter,
+    )
+
+    crew = Crew(
+        agents=[reporter],
+        tasks=[task],
+        process=Process.sequential,
+    )
+    result = crew.kickoff()
+    assert "2025-05-21" in result.raw
+
+@pytest.mark.vcr(filter_headers=["authorization"])
+def test_inject_date_custom_format():
+    reporter = Agent(
+        role="Reporter",
+        goal="Report the date",
+        backstory="You're an expert reporter, specialized in reporting the date.",
+        allow_delegation=False,
+        inject_date=True,
+        date_format="%B %d, %Y",
+    )
+
+    task = Task(
+        description="What is the date today?",
+        expected_output="The date today.",
+        agent=reporter,
+    )
+
+    crew = Crew(
+        agents=[reporter],
+        tasks=[task],
+        process=Process.sequential,
+    )
+    result = crew.kickoff()
+    assert "May 21, 2025" in result.raw
+
+@pytest.mark.vcr(filter_headers=["authorization"])
+def test_no_inject_date():
+    reporter = Agent(
+        role="Reporter",
+        goal="Report the date",
+        backstory="You're an expert reporter, specialized in reporting the date.",
+        allow_delegation=False,
+        inject_date=False,
+    )
+
+    task = Task(
+        description="What is the date today?",
+        expected_output="The date today.",
+        agent=reporter,
+    )
+
+    crew = Crew(
+        agents=[reporter],
+        tasks=[task],
+        process=Process.sequential,
+    )
+    result = crew.kickoff()
+    assert "2025-05-21" not in result.raw
+
 
 @pytest.mark.vcr(filter_headers=["authorization"])
 def test_json_property_without_output_json():

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR description accurately describes the core feature (inject_date flag and automatic date injection), and the code implementation matches these claims with proper tests and documentation.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Implementation correctly adds the inject_date flag, modifies execute_task to inject dates, includes comprehensive tests covering default and custom formats, and provides proper error handling and documentation.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR is aligned - the description matches the implementation, with the code delivering the stated feature plus enhancements (custom date format, validation) that are demonstrated in the usage examples.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
