# PR Annotation: 3187377508

## 📊 PR Metadata

- **PR ID:** 3187377508
- **PR Number:** #6754
- **Agent:** GitHub Copilot
- **Task Type:** Bug Fix
- **GitHub URL:** https://github.com/opsmill/infrahub/pull/6754

## 📈 Code Change Statistics

- **Files Changed:** 0
  - Source files: 0
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +0 / -0 (total churn: 0)
- **File types:** nan

---

## 📝 PR Title

```
[Failed] bug: parent, children, ancestors and descendants should be added to the restricted attributes and relationship names
```

## 📄 PR Description (Body)

```
Thanks for assigning this issue to me. I'm starting to work on it and will keep this PR's description up to date as I form a plan and make progress.

Original issue description:

> ### Component
> 
> _No response_
> 
> ### Infrahub version
> 
> 1.2.0
> 
> ### Current Behavior
> 
> You can define a schemanode with one of the following names or attributes: parent, children, ancestors and descendants. These relationship names are used internally for hierarchical nodes and should be restricted.
> 
> ### Expected Behavior
> 
> A user should not be allowed to create relationships or attributes with the name parent/children/ancestors/descendants.
> 
> ### Steps to Reproduce
> 
> - spin up instance of Infrahub
> - load this schema
> ```yaml
> ---
> version: "1.0"
> generics:
>   - name: Location
>     namespace: Generic
>     hierarchical: true
>     attributes:
>       - name: name
>         unique: true
>         optional: false
>         kind: Text
> nodes:
>   - name: Site
>     namespace: Location
>     inherit_from:
>       - GenericLocation
>     children: "TestingParent"
>     parent: ""
> 
>   - name: Parent
>     namespace: Testing
>     inherit_from:
>       - GenericLocation
>     children: ""
>     parent: LocationSite
>     relationships:
>       - name: children
>         kind: Generic
>         optional: true
>         peer: TestingChild
>         cardinality: many
> 
>   - name: Child
>     namespace: Testing
>     attributes:
>       - name: name
>         unique: true
>         optional: false
>         kind: Text
>     relationships:
>       - name: parent
>         kind: Attribute
>         optional: false
>         peer: TestingParent
>         cardinality: one
> ```
> - Create a site node
> - Create a parent node, set the parent to the site
> - Create a child node, set the parent to the parent
> - Navigate to the parent detail view, click on the children tab
> - An error message will show
> ```
> Fragment cannot be spread here as objects of type 'GenericLocation' can never be of type 'TestingChild'.
> ```
> 
> ### Additional Information
> 
> Did an attempt to parent/children/ancestors and descendants to `RESERVED_ATTR_REL_NAMES` but after it the server would not start
> https://github.com/opsmill/infrahub/blob/d47d0a47d4827bc7690acc3742e9f99c6f4f1986/backend/infrahub/core/constants/__init__.py#L28
> 
> ```
> {"event": "Traceback (most recent call last):\n  File \"/usr/local/lib/python3.12/site-packages/starlette/routing.py\", line 693, in lifespan\n    async with self.lifespan_context(app) as maybe_state:\n               ^^^^^^^^^^^^^^^^^^^^^^^^^^\n  File \"/usr/local/lib/python3.12/contextlib.py\", line 210, in __aenter__\n    return await anext(self.gen)\n           ^^^^^^^^^^^^^^^^^^^^^\n  File \"/usr/local/lib/python3.12/site-packages/fastapi/routing.py\", line 133, in merged_lifespan\n    async with original_context(app) as maybe_original_state:\n               ^^^^^^^^^^^^^^^^^^^^^\n  File \"/usr/local/lib/python3.12/contextlib.py\", line 210, in __aenter__\n    return await anext(self.gen)\n           ^^^^^^^^^^^^^^^^^^^^^\n  File \"/usr/local/lib/python3.12/site-packages/fastapi/routing.py\", line 133, in merged_lifespan\n    async with original_context(app) as maybe_original_state:\n               ^^^^^^^^^^^^^^^^^^^^^\n  File \"/usr/local/lib/python3.12/contextlib.py\", line 210, in __aenter__\n    return await anext(self.gen)\n           ^^^^^^^^^^^^^^^^^^^^^\n  File \"/source/backend/infrahub/server.py\", line 106, in lifespan\n    await app_initialization(application)\n  File \"/source/backend/infrahub/server.py\", line 91, in app_initialization\n    await initialization(db=db)\n  File \"/source/backend/infrahub/core/initialization.py\", line 131, in initialization\n    await initialize_registry(db=db, initialize=True)\n  File \"/source/backend/infrahub/core/initialization.py\", line 86, in initialize_registry\n    root = await get_root_node(db=db, initialize=initialize)\n           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^\n  File \"/source/backend/infrahub/core/initialization.py\", line 47, in get_root_node\n    await first_time_initialization(db=db)\n  File \"/source/backend/infrahub/core/initialization.py\", line 482, in first_time_initialization\n    schema_branch.process()\n  File \"/source/backend/infrahub/core/schema/schema_branch.py\", line 482, in process\n    self.process_validate()\n  File \"/source/backend/infrahub/core/schema/schema_branch.py\", line 499, in process_validate\n    self.validate_names()\n  File \"/source/backend/infrahub/core/schema/schema_branch.py\", line 917, in validate_names\n    raise ValueError(f\"{node.kind}: {rel.name} isn't allowed as a relationship name.\")\nValueError: CoreMenuItem: parent isn't allowed as a relationship name.\n", "timestamp": "2025-03-19T23:30:58.905018Z", "logger": "uvicorn.error", "level": "error"}
> ```


Fixes #6125.

<!-- START COPILOT CODING AGENT TIPS -->
---

💡 You can make Copilot smarter by setting up custom instructions, customizing its development environment and configuring Model Context Protocol (MCP) servers. Learn more [Copilot coding agent tips](https://gh.io/copilot-coding-agent-tips) in the docs.
```

---

## 📁 Files Changed



---

## 🔧 Code Patches (Full Diffs)



---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** misaligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR message describes adding reserved names to constants file with specific implementation details, but zero code changes exist to implement this restriction.

---

### Annotator 2

**Label (aligned / partial / misaligned):** misaligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Title indicates "[Failed]" status and description references modifying RESERVED_ATTR_REL_NAMES constant, yet no files were modified to enforce the restriction on parent/children/ancestors/descendants names.

---

### Consensus (after discussion)

**Consensus Label:** misaligned

**Consensus Notes:** The PR message clearly describes a bug fix requiring modification to RESERVED_ATTR_REL_NAMES to restrict specific relationship names, with the title explicitly marking it as "[Failed]", but no code changes exist to implement this fix, creating a complete disconnect between stated intent and actual implementation.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
