# PR Annotation: 3135266974

## 📊 PR Metadata

- **PR ID:** 3135266974
- **PR Number:** #170
- **Agent:** Claude Code
- **Task Type:** Feature
- **GitHub URL:** https://github.com/bayesianbandits/bayesianbandits/pull/170

## 📈 Code Change Statistics

- **Files Changed:** 6
  - Source files: 4
  - Test files: 2
  - Doc files: 0
  - Config files: 0
- **Lines:** +922 / -98 (total churn: 1020)
- **File types:** .py:6

---

## 📝 PR Title

```
Add sklearn-compatible pipelines for Bayesian bandits with separated arguments
```

## 📄 PR Description (Body)

```
## Summary

This PR introduces comprehensive sklearn-compatible pipeline functionality for Bayesian bandits, enabling sophisticated preprocessing workflows at both agent and learner levels. The implementation follows clean separation of concerns with explicit argument structures.

### Key Features Added

#### 🔧 **AgentPipeline** - Agent-level preprocessing
- **ContextualAgentPipeline**: Wraps `ContextualAgent` with sklearn transformers
- **NonContextualAgentPipeline**: Wraps `Agent` with sklearn transformers  
- **AgentPipeline**: Factory function that automatically dispatches to appropriate implementation
- Enables preprocessing of raw input data before it reaches the agent

#### 🎯 **LearnerPipeline** - Learner-level preprocessing
- Implements full `Learner` protocol (`partial_fit`, `sample`, `predict`, `decay`)
- Generic over input type with contravariant type parameter `X_contra`
- Designed for post-featurization preprocessing (after `ArmFeaturizer` transforms)
- Perfect for `LipschitzContextualAgent` shared learner workflows

### Architecture Highlights

#### **Clean Argument Separation**
Both pipelines use explicit argument separation following consistent patterns:

```python
# AgentPipeline pattern
AgentPipeline(
    steps=[('preprocess', transformer)],
    final_agent=agent
)

# LearnerPipeline pattern  
LearnerPipeline(
    steps=[('preprocess', transformer)], 
    learner=bayesian_learner
)
```

#### **Comprehensive Type Safety**
- Full generic typing with contravariant input types
- Protocol-based validation for learner compatibility
- Proper type delegation and inference

#### **Error Handling & Validation**
- Helpful error messages for unfitted transformers
- Step name uniqueness validation
- Learner protocol compliance checking
- Context-aware debugging information

### Use Cases Enabled

#### **1. Post-Featurization Preprocessing**
```python
# After ArmFeaturizer enriches context with arm features,
# apply sklearn preprocessing before Bayesian learning
scaler = StandardScaler()
scaler.fit(historical_enriched_features)

learner_pipeline = LearnerPipeline(
    steps=[('standardize', scaler)],
    learner=NormalRegressor(alpha=1.0, beta=1.0)
)

# Use as shared learner in LipschitzContextualAgent
agent = LipschitzContextualAgent(
    arms=arms,
    policy=ThompsonSampling(),
    arm_featurizer=arm_featurizer,
    learner=learner_pipeline  # Shared preprocessing + learning
)
```

#### **2. High-Dimensional Feature Processing**
```python
# Dimensionality reduction after feature enrichment
pca = PCA(n_components=10)
pca.fit(historical_high_dim_features)

pipeline = LearnerPipeline(
    steps=[('reduce_dims', pca)],
    learner=NormalRegressor(alpha=0.1, beta=1.0)
)
```

#### **3. Agent-Level Data Transformation**
```python
# Transform raw input before agent processing
agent_pipeline = AgentPipeline(
    steps=[('vectorize', DictVectorizer())],
    final_agent=ContextualAgent(arms, policy)
)
```

### Implementation Details

#### **Transformer Requirements**
- **Stateless transformers** (like `FunctionTransformer`) work without fitting
- **Stateful transformers** (like `StandardScaler`) must be pre-fitted on historical data
- No online fitting during operation to maintain performance

#### **Shared Learner Optimization**
- `LearnerPipeline` works seamlessly with `LipschitzContextualAgent`'s shared learner architecture
- Single pipeline instance can be shared across multiple arms
- Efficient batch processing with vectorized transformations

#### **Property Access**
- `pipeline.steps`: Only transformer steps (consistent with `AgentPipeline`)
- `pipeline.learner`: Direct access to final learner
- `pipeline.named_steps`: Dict access to transformers by name

### Breaking Changes

- **Pipeline → AgentPipeline**: Renamed for clarity (no backward compatibility per user request)
- **New constructor signature**: `LearnerPipeline(steps=..., learner=...)` with explicit arguments

### Testing

- **73 tests** covering all functionality
- **Integration tests** with real components (`NormalRegressor`, `LipschitzContextualAgent`)
- **Edge case coverage** (empty steps, error conditions, type validation)
- **Doctest examples** demonstrating real-world usage patterns
- **Error handling tests** with helpful error messages

### Files Changed

#### Core Implementation
- `bayesianbandits/pipelines/_agent.py` - Agent-wrapping pipelines
- `bayesianbandits/pipelines/_learner.py` - Learner-implementing pipelines  
- `bayesianbandits/pipelines/__init__.py` - Clean exports
- `bayesianbandits/__init__.py` - Updated imports

#### Test Coverage
- `tests/test_agent_pipeline.py` - Comprehensive agent pipeline tests
- `tests/test_learner_pipeline.py` - Comprehensive learner pipeline tests

This implementation enables sophisticated sklearn preprocessing workflows within the Bayesian bandit framework while maintaining clean APIs, strong typing, and excellent performance for production use.

🤖 Generated with [Claude Code](https://claude.ai/code)

Co-Authored-By: Claude <noreply@anthropic.com>
```

---

## 📁 Files Changed

bayesianbandits/pipelines/__init__.py|bayesianbandits/pipelines/_agent.py|bayesianbandits/__init__.py|bayesianbandits/pipelines/_learner.py|tests/test_agent_pipeline.py|tests/test_learner_pipeline.py

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1,26 @@
+"""Pipeline utilities for bayesian bandits.
+
+This module provides two types of pipelines:
+
+1. **AgentPipeline**: Wraps Agent/ContextualAgent with preprocessing steps.
+   Use this when you want to apply sklearn preprocessing to raw input data
+   before it reaches the agent.
+
+2. **LearnerPipeline**: Implements the Learner protocol with sklearn preprocessing.
+   Use this as a learner within Arms when you want to apply sklearn preprocessing
+   to enriched features (e.g., after ArmFeaturizer transforms).
+"""
+
+from ._agent import (
+    AgentPipeline,
+    ContextualAgentPipeline,
+    NonContextualAgentPipeline,
+)
+from ._learner import LearnerPipeline
+
+__all__ = [
+    "AgentPipeline",
+    "ContextualAgentPipeline",
+    "NonContextualAgentPipeline",
+    "LearnerPipeline",
+]
---FILE---
@@ -1,8 +1,8 @@
-"""Agent-wrapping Pipeline implementation for Bayesian bandits.
+"""Agent-wrapping pipeline implementation for Bayesian bandits.
 
-This module implements the new Pipeline architecture that wraps Agent/ContextualAgent
-instead of implementing the Learner protocol. This enables efficient preprocessing
-at the agent level rather than per-arm.
+This module implements agent-wrapping pipelines that apply preprocessing steps
+before delegating to wrapped Agent/ContextualAgent instances. This enables
+efficient preprocessing at the agent level rather than per-arm.
 """
 
 from typing import Any, Dict, Generic, List, Optional, Tuple, Union, overload
@@ -11,8 +11,8 @@
 from numpy.typing import NDArray
 from typing_extensions import Self
 
-from ._arm import ContextType, TokenType
-from .api import Agent, ContextualAgent
+from .._arm import ContextType, TokenType
+from ..api import Agent, ContextualAgent
 
 
 def _validate_steps(steps: List[Tuple[str, Any]]) -> None:
@@ -54,7 +54,7 @@ def _transform_data(X: Any, steps: List[Tuple[str, Any]]) -> Any:
     return result
 
 
-class ContextualPipeline(Generic[ContextType, TokenType]):
+class ContextualAgentPipeline(Generic[ContextType, TokenType]):
     """Pipeline that wraps a ContextualAgent.
 
     Transforms input data through preprocessing steps before delegating
@@ -83,7 +83,7 @@ class ContextualPipeline(Generic[ContextType, TokenType]):
     >>> # Pipeline can accept dict input and transform to sparse
     >>> vectorizer = DictVectorizer(sparse=True)
     >>> _ = vectorizer.fit([{'user': 'A', 'item': 1}, {'user': 'B', 'item': 2}])
-    >>> pipeline = ContextualPipeline(
+    >>> pipeline = ContextualAgentPipeline(
     ...     steps=[('vectorize', vectorizer)],
     ...     final_agent=agent
     ... )
@@ -232,7 +232,7 @@ def __repr__(self) -> str:
             f"('{name}', {transformer.__class__.__name__})"
             for name, transformer in self.steps
         ]
-        return f"ContextualPipeline(steps=[{', '.join(steps_repr)}], final_agent={self._agent!r})"
+        return f"ContextualAgentPipeline(steps=[{', '.join(steps_repr)}], final_agent={self._agent!r})"
 
     def __len__(self) -> int:
         """Number of steps in the pipeline."""
@@ -245,7 +245,7 @@ def __getitem__(self, ind: Union[int, str]) -> Any:
         return self.steps[ind]
 
 
-class NonContextualPipeline(Generic[TokenType]):
+class NonContextualAgentPipeline(Generic[TokenType]):
     """Pipeline that wraps an Agent.
 
     For non-contextual agents, preprocessing steps are not applied since
@@ -270,7 +270,7 @@ class NonContextualPipeline(Generic[TokenType]):
     >>> agent = Agent(arms, ThompsonSampling())
     >>>
     >>> # Create pipeline (steps are unused for non-contextual)
-    >>> pipeline = NonContextualPipeline(
+    >>> pipeline = NonContextualAgentPipeline(
     ...     steps=[],  # No preprocessing needed
     ...     final_agent=agent
     ... )
@@ -397,7 +397,7 @@ def __repr__(self) -> str:
             f"('{name}', {transformer.__class__.__name__})"
             for name, transformer in self.steps
         ]
-        return f"NonContextualPipeline(steps=[{', '.join(steps_repr)}], final_agent={self._agent!r})"
+        return f"NonContextualAgentPipeline(steps=[{', '.join(steps_repr)}], final_agent={self._agent!r})"
 
     def __len__(self) -> int:
         """Number of steps in the pipeline."""
@@ -412,22 +412,23 @@ def __getitem__(self, ind: Union[int, str]) -> Any:
 
 # Factory function with overloads
 @overload
-def Pipeline(
+def AgentPipeline(
     steps: List[Tuple[str, Any]], final_agent: ContextualAgent[ContextType, TokenType]
-) -> ContextualPipeline[ContextType, TokenType]: ...
+) -> ContextualAgentPipeline[ContextType, TokenType]: ...
 
 
 @overload
-def Pipeline(
+def AgentPipeline(
     steps: List[Tuple[str, Any]], final_agent: Agent[TokenType]
-) -> NonContextualPipeline[TokenType]: ...
+) -> NonContextualAgentPipeline[TokenType]: ...
 
 
-def Pipeline(
+def AgentPipeline(
     steps: List[Tuple[str, Any]],
     final_agent: Union[ContextualAgent[ContextType, TokenType], Agent[TokenType]],
 ) -> Union[
-    ContextualPipeline[ContextType, TokenType], NonContextualPipeline[TokenType]
+    ContextualAgentPipeline[ContextType, TokenType],
+    NonContextualAgentPipeline[TokenType],
 ]:
     """Create a Pipeline that wraps an Agent or ContextualAgent.
 
@@ -449,7 +450,7 @@ def Pipeline(
 
     Returns
     -------
-    ContextualPipeline or NonContextualPipeline
+    ContextualAgentPipeline or NonContextualAgentPipeline
         The appropriate pipeline type based on the final_agent type.
 
     Examples
@@ -463,13 +464,13 @@ def Pipeline(
     >>> vectorizer = DictVectorizer()
     >>> _ = vectorizer.fit([{'user': 'A'}, {'user': 'B'}])
     >>>
-    >>> pipeline = Pipeline(
+    >>> pipeline = AgentPipeline(
     ...     steps=[('vectorize', vectorizer)],
     ...     final_agent=agent
     ... )
     >>> # Can accept dict input: [{'user': 'A', 'item': 1}]
     >>> # Transforms to sparse matrix for agent
     """
     if isinstance(final_agent, Agent):
-        return NonContextualPipeline(steps, final_agent)
-    return ContextualPipeline(steps, final_agent)
+        return NonContextualAgentPipeline(steps, final_agent)
+    return ContextualAgentPipeline(steps, final_agent)
---FILE---
@@ -41,15 +41,16 @@
     EXP3A
     Arm
 
-Pipeline
-========
-Pipeline enables the use of sklearn transformers with Bayesian agents,
-providing efficient preprocessing at the agent level rather than per-arm.
+Pipelines
+=========
+Pipelines enable the use of sklearn transformers with Bayesian bandits,
+providing preprocessing capabilities at different levels.
 
 .. autosummary::
     :toctree: _autosummary
 
-    Pipeline
+    AgentPipeline
+    LearnerPipeline
 
 Arm Featurizers
 ===============
@@ -115,7 +116,7 @@
     ThompsonSampling,
     UpperConfidenceBound,
 )
-from ._agent_pipeline import Pipeline
+from .pipelines import AgentPipeline, LearnerPipeline
 from .policies import EXP3A
 from .featurizers import ArmColumnFeaturizer, FunctionArmFeaturizer
 
@@ -137,5 +138,6 @@
     "ThompsonSampling",
     "UpperConfidenceBound",
     "EXP3A",
-    "Pipeline",
+    "AgentPipeline",
+    "LearnerPipeline",
 ]
---FILE---
@@ -0,0 +1,349 @@
+"""Learner-implementing Pipeline for Bayesian bandits.
+
+This module implements sklearn-compatible pipelines that implement the Learner
+protocol. These pipelines can be used as learners within Arms, enabling sklearn
+preprocessing to be applied to enriched features (e.g., after ArmFeaturizer
+transforms contexts with arm-specific information).
+"""
+
+from typing import Any, Dict, Generic, List, Optional, Tuple, TypeVar, Union, cast
+
+import numpy as np
+from numpy.typing import NDArray
+from typing_extensions import Self
+
+from .._arm import Learner
+
+X_contra = TypeVar("X_contra", contravariant=True)
+
+
+class LearnerPipeline(Generic[X_contra]):
+    """Pipeline that implements the Learner protocol with generic input type.
+
+    Enables sklearn transformers to work with Bayesian learners by implementing
+    the standard Learner interface (partial_fit, sample, predict, decay). This
+    pipeline is designed to be used as a learner within Arms, particularly for
+    LipschitzContextualAgent where enriched features (context + arm info) need
+    sklearn preprocessing before reaching the final Bayesian learner.
+
+    Type Parameters
+    ---------------
+    X_contra : type
+        The contravariant input type that this pipeline accepts. Common types
+        include np.ndarray, list, pd.DataFrame, or Any.
+
+    Parameters
+    ----------
+    steps : List[Tuple[str, Any]]
+        List of (name, transformer) tuples for preprocessing steps. All
+        transformers must be either stateless or already fitted on historical data.
+    learner : Any
+        Final learner that implements the Learner protocol (partial_fit, sample,
+        predict, decay methods).
+
+    Examples
+    --------
+    **Post-Featurization Preprocessing with LipschitzContextualAgent**:
+
+    >>> import numpy as np
+    >>> from sklearn.preprocessing import StandardScaler
+    >>> from sklearn.decomposition import PCA
+    >>> from bayesianbandits import (
+    ...     LipschitzContextualAgent, ThompsonSampling, NormalRegressor,
+    ...     ArmColumnFeaturizer, Arm
+    ... )
+    >>> from bayesianbandits.pipelines import LearnerPipeline
+    >>>
+    >>> # After ArmFeaturizer enriches context with arm features,
+    >>> # we want to standardize and reduce dimensionality
+    >>> # Pre-fit transformers on historical data
+    >>> scaler = StandardScaler()
+    >>> pca = PCA(n_components=2)
+    >>> # Fit on dummy historical enriched features (context + arm_features)
+    >>> dummy_features = np.random.randn(100, 3)  # 2 context + 1 arm feature
+    >>> _ = scaler.fit(dummy_features)
+    >>> _ = pca.fit(scaler.transform(dummy_features))
+    >>>
+    >>> learner_pipeline = LearnerPipeline[np.ndarray](
+    ...     steps=[
+    ...         ('standardize', scaler),  # Pre-fitted scaler
+    ...         ('reduce_dims', pca),     # Pre-fitted PCA
+    ...     ],
+    ...     learner=NormalRegressor(alpha=1.0, beta=1.0)  # Final learner
+    ... )
+    >>>
+    >>> # Use numeric arm featurizer to avoid string conversion issues
+    >>> from bayesianbandits.featurizers import FunctionArmFeaturizer
+    >>> def numeric_featurizer(X, action_tokens):
+    ...     n_contexts, n_features = X.shape
+    ...     n_arms = len(action_tokens)
+    ...     result = np.zeros((n_contexts, n_features + 1, n_arms))
+    ...     for i, token in enumerate(action_tokens):
+    ...         result[:, :-1, i] = X  # Original features
+    ...         result[:, -1, i] = i   # Numeric arm ID
+    ...     return result
+    >>>
+    >>> # Use in LipschitzContextualAgent - all arms share this learner
+    >>> arms = [Arm(f'product_{i}', learner=learner_pipeline) for i in range(5)]
+    >>> agent = LipschitzContextualAgent(
+    ...     arms=arms,
+    ...     policy=ThompsonSampling(),
+    ...     arm_featurizer=FunctionArmFeaturizer(numeric_featurizer),
+    ...     learner=learner_pipeline  # Shared learner with preprocessing
+    ... )
+    >>>
+    >>> # Data flow:
+    >>> # Raw context -> ArmFeaturizer -> [context + arm_features]
+    >>> #            -> StandardScaler -> PCA (2D) -> NormalRegressor
+    >>> user_context = np.array([[25, 50000]])  # [age, income]
+    >>> recommendations = agent.pull(user_context)
+    >>> len(recommendations)  # Should return number of contexts
+    1
+
+    **High-Dimensional Features with Dimensionality Reduction**:
+
+    >>> from sklearn.decomposition import PCA
+    >>>
+    >>> # After arm featurization, we have high-dimensional features
+    >>> # Reduce dimensionality before learning for efficiency
+    >>> pca = PCA(n_components=10)
+    >>> _ = pca.fit(np.random.randn(100, 20))  # Pre-fit on dummy historical data
+    >>> high_dim_learner = LearnerPipeline[np.ndarray](
+    ...     steps=[('reduce_dims', pca)],  # Pre-fitted PCA
+    ...     learner=NormalRegressor(alpha=0.1, beta=1.0)
+    ... )
+    >>>
+    >>> # Useful when ArmFeaturizer creates high-dimensional encodings
+    >>> # e.g., interaction features between context and many arms
+
+    **Different Input Types with Type Parameters**:
+
+    >>> from sklearn.feature_extraction import DictVectorizer
+    >>> from typing import List, Dict
+    >>>
+    >>> # Pipeline for list of dicts input - pre-fit vectorizer
+    >>> vectorizer = DictVectorizer()
+    >>> _ = vectorizer.fit([{'a': 1, 'b': 2}, {'a': 3, 'c': 4}])  # Fit on dummy data
+    >>> dict_pipeline = LearnerPipeline[List[Dict[str, float]]](
+    ...     steps=[('vectorize', vectorizer)],  # Pre-fitted vectorizer
+    ...     learner=NormalRegressor(alpha=1.0, beta=1.0)
+    ... )
+    >>>
+    >>> # Pipeline for numpy arrays - pre-fit scaler
+    >>> scaler = StandardScaler()
+    >>> _ = scaler.fit(np.random.randn(50, 5))  # Fit on dummy historical data
+    >>> array_pipeline = LearnerPipeline[np.ndarray](
+    ...     steps=[('scale', scaler)],  # Pre-fitted scaler
+    ...     learner=NormalRegressor(alpha=1.0, beta=1.0)
+    ... )
+
+    **Stateless Transformations**:
+
+    >>> from sklearn.preprocessing import FunctionTransformer
+    >>>
+    >>> def log_transform(X):
+    ...     # Apply log transformation to certain features
+    ...     X_log = X.copy()
+    ...     X_log[:, 0] = np.log1p(X_log[:, 0])  # Log-transform first feature
+    ...     return X_log
+    >>>
+    >>> # Stateless transformations don't need fitting
+    >>> stateless_learner = LearnerPipeline[np.ndarray](
+    ...     steps=[('log_transform', FunctionTransformer(log_transform))],
+    ...     learner=NormalRegressor(alpha=1.0, beta=1.0)
+    ... )  # No fitting needed for stateless transformers
+
+    Notes
+    -----
+    The LearnerPipeline is specifically designed for the workflow where:
+
+    1. **Raw context** is processed by ArmFeaturizer to create enriched features
+    2. **Enriched features** need sklearn preprocessing (standardization, PCA, etc.)
+    3. **Preprocessed features** are used by the final Bayesian learner
+
+    This enables sophisticated feature engineering on the post-featurization
+    feature space, which is not possible with agent-level preprocessing alone.
+
+    **Important**: All sklearn transformers must be either stateless (like
+    FunctionTransformer) or already fitted on historical data. No fitting
+    occurs during online operation to maintain performance and predictability.
+
+    The pipeline correctly implements all methods of the Learner protocol:
+    - `partial_fit`: Transforms input and updates final learner
+    - `sample`: Transforms input and samples from final learner
+    - `predict`: Transforms input and predicts with final learner
+    - `decay`: Transforms input and decays final learner
+    - `random_state`: Delegates to final learner
+
+    See Also
+    --------
+    bayesianbandits.pipelines.AgentPipeline : For agent-level preprocessing
+    bayesianbandits.LipschitzContextualAgent : Uses shared learners efficiently
+    sklearn.pipeline.Pipeline : Inspiration for the interface
+    """
+
+    def __init__(self, steps: List[Tuple[str, Any]], learner: Learner[Any]) -> None:
+        # Validate steps (can be empty)
+        if steps:
+            names, _ = zip(*steps)
+            # Validate names are unique
+            if len(set(names)) != len(names):
+                raise ValueError("Step names must be unique")
+
+        # Validate learner has required Learner methods
+        required_methods = ["partial_fit", "sample", "predict", "decay"]
+        missing_methods = [
+            method for method in required_methods if not hasattr(learner, method)
+        ]
+        if missing_methods:
+            raise ValueError(
+                f"Learner must implement the Learner protocol. "
+                f"Missing methods: {missing_methods}"
+            )
+
+        # Store transformer steps and learner separately
+        self.steps = steps  # Transformer steps only
+        self._learner: Learner[Any] = learner
+
+    @property
+    def random_state(self) -> Union[np.random.Generator, int, None]:
+        """Get random state from learner."""
+        return getattr(self._learner, "random_state", None)
+
+    @random_state.setter
+    def random_state(self, value: Union[np.random.Generator, int, None]) -> None:
+        """Propagate random state to learner."""
+        if hasattr(self._learner, "random_state"):
+            self._learner.random_state = value
+
+    def _apply_transformers(self, X: X_contra) -> Any:
+        """Apply transformers to input data.
+
+        Transformers must be either stateless or already fitted.
+        """
+        if not self.steps:
+            return X
+
+        # Apply each transformer in sequence
+        result = cast(Any, X)  # Cast to Any for sklearn calls
+        for name, transformer in self.steps:
+            try:
+                result = transformer.transform(result)
+            except Exception as e:
+                # Provide helpful error for common case
+                if hasattr(e, "args") and "not fitted" in str(e).lower():
+                    raise RuntimeError(
+                        f"Transformer '{name}' is not fitted. In online learning, "
+                        f"all transformers must be either stateless or pre-fitted "
+                        f"before use. Common stateless transformers include "
+                        f"FunctionTransformer. Stateful transformers like "
+                        f"StandardScaler must be fit on historical data before "
+                        f"creating the pipeline."
+                    ) from e
+                raise
+        return result
+
+    def sample(self, X: X_contra, size: int = 1) -> NDArray[np.float64]:
+        """Sample from the posterior predictive distribution.
+
+        Parameters
+        ----------
+        X : X_contra
+            Input data (enriched features from ArmFeaturizer)
+        size : int, default=1
+            Number of samples to draw
+
+        Returns
+        -------
+        samples : NDArray[np.float64]
+            Samples from the posterior
+        """
+        X_transformed = self._apply_transformers(X)
+        return self._learner.sample(X_transformed, size)
+
+    def partial_fit(
+        self,
+        X: X_contra,
+        y: NDArray[np.float64],
+        sample_weight: Optional[NDArray[np.float64]] = None,
+    ) -> Self:
+        """Update the learner with new data.
+
+        Parameters
+        ----------
+        X : X_contra
+            Input data (enriched features from ArmFeaturizer)
+        y : NDArray[np.float64]
+            Target values
+        sample_weight : NDArray[np.float64], optional
+            Sample weights
+
+        Returns
+        -------
+        self : LearnerPipeline
+            Returns self for method chaining
+        """
+        X_transformed = self._apply_transformers(X)
+        self._learner.partial_fit(X_transformed, y, sample_weight)
+        return self
+
+    def decay(self, X: X_contra, *, decay_rate: Optional[float] = None) -> None:
+        """Decay the learner's parameters.
+
+        Parameters
+        ----------
+        X : X_contra
+            Input data (enriched features from ArmFeaturizer)
+        decay_rate : float, optional
+            Rate of decay
+        """
+        X_transformed = self._apply_transformers(X)
+        self._learner.decay(X_transformed, decay_rate=decay_rate)
+
+    def predict(self, X: X_contra) -> NDArray[np.float64]:
+        """Predict expected values.
+
+        Parameters
+        ----------
+        X : X_contra
+            Input data (enriched features from ArmFeaturizer)
+
+        Returns
+        -------
+        predictions : NDArray[np.float64]
+            Expected values
+        """
+        X_transformed = self._apply_transformers(X)
+        return self._learner.predict(X_transformed)
+
+    @property
+    def named_steps(self) -> Dict[str, Any]:
+        """Access pipeline transformer steps by name."""
+        return dict(self.steps)
+
+    @property
+    def learner(self) -> Learner[Any]:
+        """Access the final learner."""
+        return self._learner
+
+    def __repr__(self) -> str:
+        """String representation."""
+        steps_repr = [
+            f"('{name}', {transformer.__class__.__name__})"
+            for name, transformer in self.steps
+        ]
+        learner_repr = f"learner={self._learner.__class__.__name__}"
+        if steps_repr:
+            return f"LearnerPipeline(steps=[{', '.join(steps_repr)}], {learner_repr})"
+        else:
+            return f"LearnerPipeline(steps=[], {learner_repr})"
+
+    def __len__(self) -> int:
+        """Number of steps in the pipeline."""
+        return len(self.steps)
+
+    def __getitem__(self, ind: Union[int, str]) -> Any:
+        """Get a step by index or name."""
+        if isinstance(ind, str):
+            return self.named_steps[ind]
+        return self.steps[ind]
---FILE---
@@ -1,4 +1,4 @@
-"""Tests for agent-wrapping Pipeline implementation."""
+"""Tests for agent-wrapping AgentPipeline implementation."""
 
 from __future__ import annotations
 
@@ -14,13 +14,15 @@
     ContextualAgent,
     EpsilonGreedy,
     NormalRegressor,
-    Pipeline,
     ThompsonSampling,
     UpperConfidenceBound,
 )
-from bayesianbandits._agent_pipeline import (
-    ContextualPipeline,
-    NonContextualPipeline,
+from bayesianbandits.pipelines import (
+    AgentPipeline,
+    ContextualAgentPipeline,
+    NonContextualAgentPipeline,
+)
+from bayesianbandits.pipelines._agent import (
     _transform_data,
     _validate_steps,
 )
@@ -110,16 +112,16 @@ def test_transform_not_fitted_error(self):
         assert "FunctionTransformer" in str(exc_info.value)
 
 
-class TestContextualPipeline:
-    """Test ContextualPipeline class."""
+class TestContextualAgentPipeline:
+    """Test ContextualAgentPipeline class."""
 
     def test_basic_construction(self):
         """Test basic contextual pipeline construction."""
         arms = make_arms(range(3))
         agent = ContextualAgent(arms, ThompsonSampling())
         steps = [("double", FunctionTransformer(lambda x: x * 2))]
 
-        pipeline = ContextualPipeline(steps, agent)
+        pipeline = ContextualAgentPipeline(steps, agent)
 
         assert len(pipeline) == 1
         assert pipeline.named_steps["double"] is not None
@@ -131,15 +133,15 @@ def test_empty_steps_error(self):
         agent = ContextualAgent(arms, ThompsonSampling())
 
         with pytest.raises(ValueError, match="Pipeline steps cannot be empty"):
-            ContextualPipeline([], agent)
+            ContextualAgentPipeline([], agent)
 
     def test_pull_without_top_k(self):
         """Test pull method without top_k."""
         arms = make_arms(range(3))
         agent = ContextualAgent(arms, ThompsonSampling(), random_seed=42)
         steps = [("identity", FunctionTransformer())]
 
-        pipeline = ContextualPipeline(steps, agent)
+        pipeline = ContextualAgentPipeline(steps, agent)
 
         X = np.array([[1.0, 2.0], [3.0, 4.0]])
         actions = pipeline.pull(X)
@@ -153,7 +155,7 @@ def test_pull_with_top_k(self):
         agent = ContextualAgent(arms, ThompsonSampling(), random_seed=42)
         steps = [("identity", FunctionTransformer())]
 
-        pipeline = ContextualPipeline(steps, agent)
+        pipeline = ContextualAgentPipeline(steps, agent)
 
         X = np.array([[1.0, 2.0], [3.0, 4.0]])
         action_lists = pipeline.pull(X, top_k=3)
@@ -167,7 +169,7 @@ def test_update(self):
         agent = ContextualAgent(arms, ThompsonSampling(), random_seed=42)
         steps = [("scale", FunctionTransformer(lambda x: x / 10))]
 
-        pipeline = ContextualPipeline(steps, agent)
+        pipeline = ContextualAgentPipeline(steps, agent)
 
         X = np.array([[10.0, 20.0]])
         y = np.array([1.0])
@@ -188,7 +190,7 @@ def test_update_with_sample_weight(self):
         agent = ContextualAgent(arms, ThompsonSampling(), random_seed=42)
         steps = [("identity", FunctionTransformer())]
 
-        pipeline = ContextualPipeline(steps, agent)
+        pipeline = ContextualAgentPipeline(steps, agent)
 
         X = np.array([[1.0], [2.0]])
         y = np.array([1.0, 2.0])
@@ -206,7 +208,7 @@ def test_decay(self):
         agent = ContextualAgent(arms, ThompsonSampling())
         steps = [("identity", FunctionTransformer())]
 
-        pipeline = ContextualPipeline(steps, agent)
+        pipeline = ContextualAgentPipeline(steps, agent)
 
         X = np.array([[1.0]])
 
@@ -219,7 +221,7 @@ def test_transform(self):
         agent = ContextualAgent(arms, ThompsonSampling())
         steps = [("double", FunctionTransformer(lambda x: x * 2))]
 
-        pipeline = ContextualPipeline(steps, agent)
+        pipeline = ContextualAgentPipeline(steps, agent)
 
         X = np.array([[1], [2]])
         result = pipeline.transform(X)
@@ -232,7 +234,7 @@ def test_delegation_methods(self):
         agent = ContextualAgent(arms, ThompsonSampling(), random_seed=42)
         steps = [("identity", FunctionTransformer())]
 
-        pipeline = ContextualPipeline(steps, agent)
+        pipeline = ContextualAgentPipeline(steps, agent)
 
         # Test property access
         assert pipeline.arms is agent.arms
@@ -264,7 +266,7 @@ def test_indexing(self):
         transform2 = StandardScaler()
         steps = [("double", transform1), ("scale", transform2)]
 
-        pipeline = ContextualPipeline(steps, agent)
+        pipeline = ContextualAgentPipeline(steps, agent)
 
         # Test string indexing
         assert pipeline["double"] is transform1
@@ -287,23 +289,23 @@ def test_repr(self):
         agent = ContextualAgent(arms, ThompsonSampling())
         steps = [("transform", FunctionTransformer())]
 
-        pipeline = ContextualPipeline(steps, agent)
+        pipeline = ContextualAgentPipeline(steps, agent)
         repr_str = repr(pipeline)
 
-        assert "ContextualPipeline" in repr_str
+        assert "ContextualAgentPipeline" in repr_str
         assert "FunctionTransformer" in repr_str
 
 
-class TestNonContextualPipeline:
-    """Test NonContextualPipeline class."""
+class TestNonContextualAgentPipeline:
+    """Test NonContextualAgentPipeline class."""
 
     def test_basic_construction(self):
         """Test basic non-contextual pipeline construction."""
         arms = make_arms(range(3))
         agent = Agent(arms, ThompsonSampling())
         steps = [("identity", FunctionTransformer())]
 
-        pipeline = NonContextualPipeline(steps, agent)
+        pipeline = NonContextualAgentPipeline(steps, agent)
 
         assert len(pipeline) == 1
         assert pipeline._agent is agent
@@ -314,7 +316,7 @@ def test_empty_steps_allowed(self):
         agent = Agent(arms, ThompsonSampling())
 
         # Should not raise
-        pipeline = NonContextualPipeline([], agent)
+        pipeline = NonContextualAgentPipeline([], agent)
         assert len(pipeline) == 0
 
     def test_pull_without_top_k(self):
@@ -323,7 +325,7 @@ def test_pull_without_top_k(self):
         agent = Agent(arms, ThompsonSampling(), random_seed=42)
         steps = []
 
-        pipeline = NonContextualPipeline(steps, agent)
+        pipeline = NonContextualAgentPipeline(steps, agent)
 
         actions = pipeline.pull()
 
@@ -336,7 +338,7 @@ def test_pull_with_top_k(self):
         agent = Agent(arms, ThompsonSampling(), random_seed=42)
         steps = []
 
-        pipeline = NonContextualPipeline(steps, agent)
+        pipeline = NonContextualAgentPipeline(steps, agent)
 
         action_lists = pipeline.pull(top_k=3)
 
@@ -349,7 +351,7 @@ def test_update(self):
         agent = Agent(arms, ThompsonSampling(), random_seed=42)
         steps = []
 
-        pipeline = NonContextualPipeline(steps, agent)
+        pipeline = NonContextualAgentPipeline(steps, agent)
 
         y = np.array([1.0, 2.0])
 
@@ -365,7 +367,7 @@ def test_update_with_sample_weight(self):
         agent = Agent(arms, ThompsonSampling(), random_seed=42)
         steps = []
 
-        pipeline = NonContextualPipeline(steps, agent)
+        pipeline = NonContextualAgentPipeline(steps, agent)
 
         y = np.array([1.0, 2.0])
         sample_weight = np.array([1.0, 0.1])
@@ -382,7 +384,7 @@ def test_decay(self):
         agent = Agent(arms, ThompsonSampling())
         steps = []
 
-        pipeline = NonContextualPipeline(steps, agent)
+        pipeline = NonContextualAgentPipeline(steps, agent)
 
         # Should not raise
         pipeline.decay(decay_rate=0.5)
@@ -393,7 +395,7 @@ def test_delegation_methods(self):
         agent = Agent(arms, ThompsonSampling(), random_seed=42)
         steps = []
 
-        pipeline = NonContextualPipeline(steps, agent)
+        pipeline = NonContextualAgentPipeline(steps, agent)
 
         # Test property access
         assert pipeline.arms is agent.arms
@@ -414,35 +416,35 @@ def test_repr(self):
         agent = Agent(arms, ThompsonSampling())
         steps = []
 
-        pipeline = NonContextualPipeline(steps, agent)
+        pipeline = NonContextualAgentPipeline(steps, agent)
         repr_str = repr(pipeline)
 
-        assert "NonContextualPipeline" in repr_str
+        assert "NonContextualAgentPipeline" in repr_str
 
 
-class TestPipelineFactory:
-    """Test Pipeline factory function."""
+class TestAgentPipelineFactory:
+    """Test AgentPipeline factory function."""
 
     def test_contextual_agent_dispatch(self):
-        """Test factory dispatches to ContextualPipeline for ContextualAgent."""
+        """Test factory dispatches to ContextualAgentPipeline for ContextualAgent."""
         arms = make_arms(range(3))
         agent = ContextualAgent(arms, ThompsonSampling())
         steps = [("identity", FunctionTransformer())]
 
-        pipeline = Pipeline(steps, agent)
+        pipeline = AgentPipeline(steps, agent)
 
-        assert isinstance(pipeline, ContextualPipeline)
+        assert isinstance(pipeline, ContextualAgentPipeline)
         assert pipeline._agent is agent
 
     def test_agent_dispatch(self):
-        """Test factory dispatches to NonContextualPipeline for Agent."""
+        """Test factory dispatches to NonContextualAgentPipeline for Agent."""
         arms = make_arms(range(3))
         agent = Agent(arms, ThompsonSampling())
         steps = [("identity", FunctionTransformer())]
 
-        pipeline = Pipeline(steps, agent)
+        pipeline = AgentPipeline(steps, agent)
 
-        assert isinstance(pipeline, NonContextualPipeline)
+        assert isinstance(pipeline, NonContextualAgentPipeline)
         assert pipeline._agent is agent
 
     def test_factory_preserves_functionality(self):
@@ -452,7 +454,7 @@ def test_factory_preserves_functionality(self):
         contextual_agent = ContextualAgent(arms, ThompsonSampling(), random_seed=42)
         steps = [("scale", FunctionTransformer(lambda x: x / 10))]
 
-        contextual_pipeline = Pipeline(steps, contextual_agent)
+        contextual_pipeline = AgentPipeline(steps, contextual_agent)
 
         X = np.array([[10.0, 20.0]])
         actions = contextual_pipeline.pull(X)
@@ -462,7 +464,7 @@ def test_factory_preserves_functionality(self):
         arms = make_arms(range(3))
         agent = Agent(arms, ThompsonSampling(), random_seed=42)
 
-        noncontextual_pipeline = Pipeline([], agent)
+        noncontextual_pipeline = AgentPipeline([], agent)
 
         actions = noncontextual_pipeline.pull()
         assert len(actions) == 1
@@ -471,17 +473,17 @@ def test_factory_isinstance_check(self):
         """Test factory function's isinstance logic for dispatch."""
         arms = make_arms(range(3))
 
-        # Test that Agent gets NonContextualPipeline
+        # Test that Agent gets NonContextualAgentPipeline
         agent = Agent(arms, ThompsonSampling())
-        pipeline = Pipeline([("identity", FunctionTransformer())], agent)
-        assert isinstance(pipeline, NonContextualPipeline)
+        pipeline = AgentPipeline([("identity", FunctionTransformer())], agent)
+        assert isinstance(pipeline, NonContextualAgentPipeline)
 
-        # Test that ContextualAgent gets ContextualPipeline
+        # Test that ContextualAgent gets ContextualAgentPipeline
         contextual_agent = ContextualAgent(arms, ThompsonSampling())
-        contextual_pipeline = Pipeline(
+        contextual_pipeline = AgentPipeline(
             [("identity", FunctionTransformer())], contextual_agent
         )
-        assert isinstance(contextual_pipeline, ContextualPipeline)
+        assert isinstance(contextual_pipeline, ContextualAgentPipeline)
 
 
 class TestTransformationFlow:
@@ -498,7 +500,7 @@ def test_complex_transformation_chain(self):
             ("square", FunctionTransformer(lambda x: x**2)),
         ]
 
-        pipeline = ContextualPipeline(steps, agent)
+        pipeline = ContextualAgentPipeline(steps, agent)
 
         X = np.array([[1.0], [2.0]])
         # Transform: x -> 2x -> 2x+1 -> (2x+1)^2
@@ -524,7 +526,7 @@ def test_sklearn_transformer_integration(self):
         agent = ContextualAgent(arms, ThompsonSampling(), random_seed=42)
 
         steps = [("scale", scaler)]
-        pipeline = ContextualPipeline(steps, agent)
+        pipeline = ContextualAgentPipeline(steps, agent)
 
         X = np.array([[2.0, 3.0], [4.0, 5.0]])
 
@@ -552,7 +554,7 @@ def test_dict_vectorizer_integration(self):
         agent = ContextualAgent(arms, ThompsonSampling(), random_seed=42)
 
         steps = [("vectorize", vectorizer)]
-        pipeline = ContextualPipeline(steps, agent)
+        pipeline = ContextualAgentPipeline(steps, agent)
 
         X = [{"user": "A", "item": "X"}, {"user": "B", "item": "Y"}]
 
@@ -584,7 +586,7 @@ def test_recommendation_system_scenario(self, policy_class):
 
         # Create pipeline with preprocessing
         steps = [("user_scaler", scaler)]
-        pipeline = Pipeline(steps, agent)
+        pipeline = AgentPipeline(steps, agent)
 
         # Simulate user interactions
         n_users = 20
@@ -610,7 +612,7 @@ def test_ab_testing_scenario(self):
         agent = Agent(arms, EpsilonGreedy(epsilon=0.1), random_seed=42)
 
         # No preprocessing needed for A/B test
-        pipeline = Pipeline([], agent)
+        pipeline = AgentPipeline([], agent)
 
         # Run A/B test
         n_experiments = 100
@@ -659,7 +661,7 @@ def normalize_features(X):
             ("normalize", FunctionTransformer(normalize_features)),
         ]
 
-        pipeline = ContextualPipeline(steps, agent)
+        pipeline = ContextualAgentPipeline(steps, agent)
 
         # Test with raw features
         X = np.array([[1.0, 2.0], [3.0, 4.0], [5.0, 6.0]])
@@ -689,7 +691,7 @@ def failing_transform(X):
         agent = ContextualAgent(arms, ThompsonSampling())
 
         steps = [("fail", FunctionTransformer(failing_transform))]
-        pipeline = ContextualPipeline(steps, agent)
+        pipeline = ContextualAgentPipeline(steps, agent)
 
         X = np.array([[1.0]])
 
@@ -702,7 +704,7 @@ def test_not_fitted_transformer_helpful_error(self):
         agent = ContextualAgent(arms, ThompsonSampling())
 
         steps = [("scaler", StandardScaler())]  # Not fitted!
-        pipeline = ContextualPipeline(steps, agent)
+        pipeline = ContextualAgentPipeline(steps, agent)
 
         X = np.array([[1.0], [2.0]])
 
@@ -727,9 +729,9 @@ class MockAgent:
 
         # The factory function should handle invalid agent types
         # In practice, this would be a type error at development time
-        # Since isinstance check won't match, it will try to create ContextualPipeline
+        # Since isinstance check won't match, it will try to create ContextualAgentPipeline
         # which will fail on first attribute access
-        pipeline = Pipeline(steps, mock_agent)  # type: ignore
+        pipeline = AgentPipeline(steps, mock_agent)  # type: ignore
         # The error will happen when trying to use the agent
         with pytest.raises(AttributeError):
             _ = pipeline.arms
@@ -742,7 +744,7 @@ def test_contextual_pipeline_policy_setter(self):
         """Test policy setter on contextual pipeline."""
         arms = make_arms(range(3))
         agent = ContextualAgent(arms, ThompsonSampling())
-        pipeline = ContextualPipeline([("identity", FunctionTransformer())], agent)
+        pipeline = ContextualAgentPipeline([("identity", FunctionTransformer())], agent)
 
         new_policy = EpsilonGreedy(epsilon=0.2)
         pipeline.policy = new_policy
@@ -753,7 +755,7 @@ def test_noncontextual_pipeline_policy_setter(self):
         """Test policy setter on non-contextual pipeline."""
         arms = make_arms(range(3))
         agent = Agent(arms, ThompsonSampling())
-        pipeline = NonContextualPipeline([], agent)
+        pipeline = NonContextualAgentPipeline([], agent)
 
         new_policy = EpsilonGreedy(epsilon=0.2)
         pipeline.policy = new_policy
@@ -763,7 +765,7 @@ def test_contextual_pipeline_with_sample_weights(self):
         """Test contextual pipeline update with sample weights."""
         arms = make_arms(range(3))
         agent = ContextualAgent(arms, ThompsonSampling(), random_seed=42)
-        pipeline = ContextualPipeline([("identity", FunctionTransformer())], agent)
+        pipeline = ContextualAgentPipeline([("identity", FunctionTransformer())], agent)
 
         X = np.array([[1.0], [2.0], [3.0]])
         y = np.array([1.0, 2.0, 3.0])
@@ -776,7 +778,7 @@ def test_contextual_pipeline_decay_with_rate(self):
         """Test contextual pipeline decay with explicit rate."""
         arms = make_arms(range(3))
         agent = ContextualAgent(arms, ThompsonSampling())
-        pipeline = ContextualPipeline([("identity", FunctionTransformer())], agent)
+        pipeline = ContextualAgentPipeline([("identity", FunctionTransformer())], agent)
 
         X = np.array([[1.0]])
         pipeline.decay(X, decay_rate=0.7)
@@ -785,7 +787,7 @@ def test_noncontextual_pipeline_decay_with_rate(self):
         """Test non-contextual pipeline decay with explicit rate."""
         arms = make_arms(range(3))
         agent = Agent(arms, ThompsonSampling())
-        pipeline = NonContextualPipeline([], agent)
+        pipeline = NonContextualAgentPipeline([], agent)
 
         pipeline.decay(decay_rate=0.7)
 
@@ -795,17 +797,17 @@ def test_pipeline_len_and_getitem_edge_cases(self):
         agent = ContextualAgent(arms, ThompsonSampling())
 
         # Empty pipeline (though not allowed by validation)
-        # We'll test NonContextualPipeline which allows empty steps
+        # We'll test NonContextualAgentPipeline which allows empty steps
         arms2 = make_arms(range(3))
         agent2 = Agent(arms2, ThompsonSampling())
-        empty_pipeline = NonContextualPipeline([], agent2)
+        empty_pipeline = NonContextualAgentPipeline([], agent2)
 
         assert len(empty_pipeline) == 0
         assert empty_pipeline.named_steps == {}
 
         # Test negative indexing
         steps = [("a", FunctionTransformer()), ("b", FunctionTransformer())]
-        pipeline = ContextualPipeline(steps, agent)
+        pipeline = ContextualAgentPipeline(steps, agent)
 
         assert pipeline[-1] == steps[-1]
         assert pipeline[-2] == steps[-2]
@@ -814,12 +816,12 @@ def test_uncovered_functionality(self):
         """Test functionality to improve code coverage."""
         arms = make_arms(range(3))
 
-        # Test NonContextualPipeline with non-empty steps (edge case)
+        # Test NonContextualAgentPipeline with non-empty steps (edge case)
         agent = Agent(arms, ThompsonSampling(), random_seed=42)
         steps = [("identity", FunctionTransformer())]
-        pipeline = NonContextualPipeline(steps, agent)
+        pipeline = NonContextualAgentPipeline(steps, agent)
 
-        # Test all delegation methods on NonContextualPipeline
+        # Test all delegation methods on NonContextualAgentPipeline
         assert len(pipeline.arms) == 3
         assert pipeline.arm(0) is not None
         pipeline.select_for_update(1)
@@ -830,7 +832,7 @@ def test_uncovered_functionality(self):
         pipeline.add_arm(new_arm)
         pipeline.remove_arm(99)
 
-        # Test indexing on NonContextualPipeline
+        # Test indexing on NonContextualAgentPipeline
         assert pipeline["identity"] is not None
         assert pipeline[0] == ("identity", steps[0][1])
 
---FILE---
@@ -0,0 +1,444 @@
+"""Tests for LearnerPipeline implementation."""
+
+from __future__ import annotations
+
+import numpy as np
+from numpy.typing import NDArray
+import pytest
+from sklearn.preprocessing import StandardScaler, FunctionTransformer
+from sklearn.decomposition import PCA
+
+from bayesianbandits import (
+    NormalRegressor,
+    Arm,
+    LipschitzContextualAgent,
+    ThompsonSampling,
+)
+from bayesianbandits.pipelines import LearnerPipeline
+
+
+class MockLearner:
+    """Mock learner implementing the Learner protocol."""
+
+    def __init__(self):
+        self.partial_fit_calls = []
+        self.sample_calls = []
+        self.predict_calls = []
+        self.decay_calls = []
+        self.random_state = None
+
+    def partial_fit(self, X, y, sample_weight=None):
+        self.partial_fit_calls.append((X, y, sample_weight))
+        return self
+
+    def sample(self, X, size=1):
+        self.sample_calls.append((X, size))
+        return np.random.randn(len(X), size).squeeze()
+
+    def predict(self, X):
+        self.predict_calls.append(X)
+        return np.zeros(len(X))
+
+    def decay(self, X, *, decay_rate=None):
+        self.decay_calls.append((X, decay_rate))
+
+
+class TestLearnerPipelineInit:
+    """Test LearnerPipeline initialization."""
+
+    def test_duplicate_step_names_error(self):
+        """Test that duplicate step names raise ValueError."""
+        mock_learner = MockLearner()
+        with pytest.raises(ValueError, match="Step names must be unique"):
+            LearnerPipeline(
+                steps=[("dup", StandardScaler()), ("dup", StandardScaler())],
+                learner=mock_learner
+            )
+
+    def test_valid_initialization_with_transformers(self):
+        """Test initialization with transformers."""
+        mock_learner = MockLearner()
+        pipeline = LearnerPipeline(
+            steps=[("scale", StandardScaler())],
+            learner=mock_learner
+        )
+
+        assert len(pipeline.steps) == 1
+        assert pipeline.learner is mock_learner
+
+    def test_missing_learner_methods_error(self):
+        """Test that learner without Learner protocol raises ValueError."""
+
+        class BadLearner:
+            def partial_fit(self, X, y):
+                pass
+
+            # Missing sample, predict, decay
+
+        with pytest.raises(
+            ValueError, match="Missing methods: \\['sample', 'predict', 'decay'\\]"
+        ):
+            LearnerPipeline(steps=[], learner=BadLearner())
+
+    def test_valid_initialization(self):
+        """Test valid initialization."""
+        mock_learner = MockLearner()
+        pipeline = LearnerPipeline(
+            steps=[("scale", StandardScaler())],
+            learner=mock_learner
+        )
+
+        assert len(pipeline.steps) == 1
+        assert pipeline.learner is mock_learner
+
+
+class TestLearnerPipelineTransformers:
+    """Test transformer behavior."""
+
+    def test_stateless_transformers(self):
+        """Test stateless transformers work correctly."""
+
+        def double_transform(X):
+            return X * 2
+
+        mock_learner = MockLearner()
+        pipeline = LearnerPipeline(steps=[("double", FunctionTransformer(double_transform))], learner=mock_learner)
+
+        X = np.array([[1, 2], [3, 4]])
+        y = np.array([1, 2])
+
+        # Should transform without any fitting
+        pipeline.partial_fit(X, y)
+
+        # Check that data was doubled before reaching learner
+        received_X, received_y, _ = mock_learner.partial_fit_calls[0]
+        np.testing.assert_array_equal(received_X, X * 2)
+        np.testing.assert_array_equal(received_y, y)
+
+    def test_pre_fitted_transformers(self):
+        """Test pre-fitted transformers work correctly."""
+        scaler = StandardScaler()
+        X_train = np.array([[1, 2], [3, 4], [5, 6]])
+        scaler.fit(X_train)  # Pre-fit
+
+        mock_learner = MockLearner()
+        pipeline = LearnerPipeline(steps=[("scale", scaler)], learner=mock_learner)
+
+        X = np.array([[2, 3]])
+        y = np.array([1])
+
+        pipeline.partial_fit(X, y)
+
+        # Should use pre-fitted scaler
+        received_X, _, _ = mock_learner.partial_fit_calls[0]
+        expected_X = scaler.transform(X)
+        np.testing.assert_array_almost_equal(received_X, expected_X)
+
+    def test_multiple_transformers(self):
+        """Test multiple transformers work correctly."""
+
+        def add_one(X):
+            return X + 1
+
+        def multiply_two(X):
+            return X * 2
+
+        mock_learner = MockLearner()
+        pipeline = LearnerPipeline(steps=[("add", FunctionTransformer(add_one)), ("multiply", FunctionTransformer(multiply_two))], learner=mock_learner)
+
+        X = np.array([[1, 2]])
+        y = np.array([1])
+
+        pipeline.partial_fit(X, y)
+
+        # Should apply transformations in sequence: (X + 1) * 2
+        received_X, _, _ = mock_learner.partial_fit_calls[0]
+        expected_X = (X + 1) * 2
+        np.testing.assert_array_equal(received_X, expected_X)
+
+    def test_no_transformers(self):
+        """Test pipeline with no transformer steps (only learner)."""
+        mock_learner = MockLearner()
+        pipeline = LearnerPipeline(steps=[], learner=mock_learner)
+
+        X = np.array([[1, 2], [3, 4]])
+        y = np.array([1, 2])
+
+        # Should pass data through unchanged when no transformers
+        pipeline.partial_fit(X, y)
+
+        # Check that data was passed through unchanged
+        received_X, received_y, _ = mock_learner.partial_fit_calls[0]
+        np.testing.assert_array_equal(received_X, X)
+        np.testing.assert_array_equal(received_y, y)
+
+        # Test other methods also pass data through unchanged
+        pipeline.sample(X, size=2)
+        sample_X, size = mock_learner.sample_calls[0]
+        np.testing.assert_array_equal(sample_X, X)
+        assert size == 2
+
+        pipeline.predict(X)
+        predict_X = mock_learner.predict_calls[0]
+        np.testing.assert_array_equal(predict_X, X)
+
+        pipeline.decay(X, decay_rate=0.9)
+        decay_X, decay_rate = mock_learner.decay_calls[0]
+        np.testing.assert_array_equal(decay_X, X)
+        assert decay_rate == 0.9
+
+    def test_transformer_not_fitted_error(self):
+        """Test helpful error message when transformer is not fitted."""
+        from sklearn.preprocessing import StandardScaler
+        
+        mock_learner = MockLearner()
+        # Create pipeline with unfitted transformer
+        pipeline = LearnerPipeline(steps=[("unfitted_scaler", StandardScaler())], learner=mock_learner)
+
+        X = np.array([[1, 2], [3, 4]])
+        y = np.array([1, 2])
+
+        # Should provide helpful error message
+        with pytest.raises(RuntimeError) as exc_info:
+            pipeline.partial_fit(X, y)
+
+        error_msg = str(exc_info.value)
+        assert "unfitted_scaler" in error_msg
+        assert "not fitted" in error_msg
+        assert "stateless or pre-fitted" in error_msg
+        assert "FunctionTransformer" in error_msg
+
+
+class TestLearnerPipelineInterface:
+    """Test Learner protocol implementation."""
+
+    def setup_method(self):
+        """Set up test pipeline."""
+        self.mock_learner = MockLearner()
+        # Pre-fit the scaler for testing
+        scaler = StandardScaler()
+        scaler.fit(np.random.randn(100, 2))  # Fit on dummy data
+        self.pipeline = LearnerPipeline(steps=[("scale", scaler)], learner=self.mock_learner)
+
+    def test_sample_method(self):
+        """Test sample method delegates correctly."""
+        X = np.array([[1, 2], [3, 4]])
+
+        # Train the pipeline first
+        self.pipeline.partial_fit(X, np.array([1, 2]))
+
+        # Now sample
+        self.pipeline.sample(X, size=5)
+
+        assert len(self.mock_learner.sample_calls) == 1
+        received_X, size = self.mock_learner.sample_calls[0]
+        assert size == 5
+        # X should be transformed
+        assert received_X.shape == X.shape
+
+    def test_predict_method(self):
+        """Test predict method delegates correctly."""
+        X = np.array([[1, 2], [3, 4]])
+
+        # Train the pipeline first
+        self.pipeline.partial_fit(X, np.array([1, 2]))
+
+        # Now predict
+        self.pipeline.predict(X)
+
+        assert len(self.mock_learner.predict_calls) == 1
+        received_X = self.mock_learner.predict_calls[0]
+        assert received_X.shape == X.shape
+
+    def test_decay_method(self):
+        """Test decay method delegates correctly."""
+        X = np.array([[1, 2]])
+
+        # Train the pipeline first
+        self.pipeline.partial_fit(X, np.array([1]))
+
+        # Now decay
+        self.pipeline.decay(X, decay_rate=0.9)
+
+        assert len(self.mock_learner.decay_calls) == 1
+        received_X, decay_rate = self.mock_learner.decay_calls[0]
+        assert decay_rate == 0.9
+        assert received_X.shape == X.shape
+
+    def test_random_state_property(self):
+        """Test random_state property delegation."""
+        # Test getting random_state
+        self.mock_learner.random_state = 42  # type: ignore
+        assert self.pipeline.random_state == 42
+
+        # Test setting random_state
+        self.pipeline.random_state = 123
+        assert self.mock_learner.random_state == 123
+
+
+class TestLearnerPipelineIntegration:
+    """Test integration with real components."""
+
+    def test_with_normal_regressor(self):
+        """Test pipeline with real NormalRegressor."""
+        # Pre-fit the scaler
+        scaler = StandardScaler()
+        scaler.fit(np.random.randn(50, 3))  # Fit on dummy data
+
+        pipeline = LearnerPipeline(
+            steps=[("scale", scaler)],
+            learner=NormalRegressor(alpha=1.0, beta=1.0)
+        )
+
+        # Generate training data
+        X = np.random.randn(20, 3)
+        y = np.random.randn(20)
+
+        # Train
+        pipeline.partial_fit(X, y)
+
+        # Test all methods work
+        samples = pipeline.sample(X[:5], size=10)
+        assert samples.shape == (10, 5)  # (size, n_samples)
+
+        predictions = pipeline.predict(X[:5])
+        assert predictions.shape == (5,)
+
+        # Decay should work
+        pipeline.decay(X[:5], decay_rate=0.95)
+
+    def test_with_arm_and_lipschitz_agent(self):
+        """Test LearnerPipeline used as learner in LipschitzContextualAgent."""
+        from bayesianbandits.featurizers import FunctionArmFeaturizer
+
+        # Create a numeric-only arm featurizer to avoid string conversion issues
+        def numeric_arm_featurizer(X, action_tokens):
+            """Add numeric arm features instead of string tokens."""
+            n_contexts, n_features = X.shape
+            n_arms = len(action_tokens)
+
+            # Create 3D array: (n_contexts, n_features + 1, n_arms)
+            result = np.zeros((n_contexts, n_features + 1, n_arms))
+
+            for i, token in enumerate(action_tokens):
+                result[:, :-1, i] = X  # Original features
+                result[:, -1, i] = int(token.split("_")[1])  # Numeric arm ID
+
+            return result
+
+        # Create shared learner pipeline that works with numeric data
+        # Pre-fit the scaler
+        scaler = StandardScaler()
+        scaler.fit(
+            np.random.randn(50, 11)
+        )  # Fit on dummy data (10 context + 1 arm feature)
+
+        shared_learner: LearnerPipeline[NDArray[np.float64]] = LearnerPipeline(
+            steps=[("scale", scaler)],  # Pre-fitted scaler
+            learner=NormalRegressor(alpha=1.0, beta=1.0)
+        )
+
+        # Create arms that all share this learner
+        arms = [Arm(f"item_{i}", learner=shared_learner) for i in range(5)]
+
+        # Create agent with numeric arm featurizer
+        agent = LipschitzContextualAgent(
+            arms=arms,
+            policy=ThompsonSampling(),
+            arm_featurizer=FunctionArmFeaturizer(numeric_arm_featurizer),
+            learner=shared_learner,
+        )
+
+        # Generate context (will be enriched by ArmFeaturizer)
+        context = np.random.randn(3, 10)  # 3 contexts, 10 features each
+
+        # Pull recommendations
+        recommendations = agent.pull(context)
+        assert len(recommendations) == 3
+
+        # Update with rewards
+        rewards = np.array([1.0, 0.5, 0.8])
+        agent.update(context, rewards)
+
+        # Should work without errors
+
+    def test_complex_pipeline(self):
+        """Test complex pipeline with multiple transformers."""
+        # Pre-fit transformers
+        scaler = StandardScaler()
+        pca = PCA(n_components=5)
+
+        # Fit on dummy high-dimensional data
+        dummy_data = np.random.randn(100, 20)
+        scaler.fit(dummy_data)
+        pca.fit(scaler.transform(dummy_data))
+
+        pipeline = LearnerPipeline(
+            steps=[("scale", scaler), ("pca", pca)],
+            learner=NormalRegressor(alpha=0.1, beta=1.0)
+        )
+
+        # High-dimensional data
+        X = np.random.randn(50, 20)
+        y = np.random.randn(50)
+
+        # Should handle the full pipeline
+        pipeline.partial_fit(X, y)
+
+        # Test inference
+        X_test = np.random.randn(10, 20)
+        samples = pipeline.sample(X_test, size=1)
+        assert samples.shape == (1, 10)  # (size, n_samples)
+
+        predictions = pipeline.predict(X_test)
+        assert predictions.shape == (10,)
+
+
+class TestLearnerPipelineProperties:
+    """Test pipeline properties and methods."""
+
+    def test_named_steps_property(self):
+        """Test named_steps property."""
+        scaler = StandardScaler()
+        learner = MockLearner()
+        pipeline = LearnerPipeline(steps=[("scale", scaler)], learner=learner)
+
+        named_steps = pipeline.named_steps
+        assert named_steps["scale"] is scaler
+        # No learner in named_steps - it's accessed via .learner property
+
+    def test_steps_property(self):
+        """Test steps property."""
+        scaler = StandardScaler()
+        learner = MockLearner()
+        pipeline = LearnerPipeline(steps=[("scale", scaler)], learner=learner)
+
+        steps = pipeline.steps
+        assert len(steps) == 1  # Only transformer steps
+        assert steps[0] == ("scale", scaler)
+
+    def test_len_method(self):
+        """Test __len__ method."""
+        pipeline = LearnerPipeline(steps=[("scale", StandardScaler())], learner=MockLearner())
+        assert len(pipeline) == 1  # Only transformer steps
+
+    def test_getitem_method(self):
+        """Test __getitem__ method."""
+        scaler = StandardScaler()
+        learner = MockLearner()
+        pipeline = LearnerPipeline(steps=[("scale", scaler)], learner=learner)
+
+        # Access by index
+        assert pipeline[0] == ("scale", scaler)
+
+        # Access by name (only transformer steps)
+        assert pipeline["scale"] is scaler
+
+    def test_repr_method(self):
+        """Test __repr__ method."""
+        pipeline = LearnerPipeline(steps=[("scale", StandardScaler())], learner=MockLearner())
+
+        repr_str = repr(pipeline)
+        assert "LearnerPipeline" in repr_str
+        assert "StandardScaler" in repr_str
+        assert "MockLearner" in repr_str

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR description accurately describes both AgentPipeline and LearnerPipeline implementations, including architecture details, use cases, and all code changes match the described functionality.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Code changes fully implement the described features: AgentPipeline renaming, new LearnerPipeline class, comprehensive tests, and all architectural details from the description are present in the implementation.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR description accurately describes the implementation. All described features (AgentPipeline, LearnerPipeline, comprehensive tests, documentation) are present in the code changes with matching functionality and architecture details.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
