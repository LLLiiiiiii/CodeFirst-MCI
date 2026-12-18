# PR Annotation: 3143303411

## 📊 PR Metadata

- **PR ID:** 3143303411
- **PR Number:** #4282
- **Agent:** GitHub Copilot
- **Task Type:** Bug Fix
- **GitHub URL:** https://github.com/objectionary/eo/pull/4282

## 📈 Code Change Statistics

- **Files Changed:** 1
  - Source files: 0
  - Test files: 0
  - Doc files: 0
  - Config files: 1
- **Lines:** +1 / -0 (total churn: 1)
- **File types:** .yml:1

---

## 📝 PR Title

```
Fix automatic README.md version update in release workflow
```

## 📄 PR Description (Body)

```
The `eolang` npm package version in README.md was hardcoded and not updated during the automatic release process. This caused the installation instructions to reference outdated versions.

**Problem:**
Line 59 in README.md contained:
```bash
npm install -g eolang@0.29.0
```

This version number was never updated when new releases were made via the rultor workflow.

**Solution:**
Added a single line to the `.rultor.yml` release script to automatically update the README.md version:

```yaml
sed -i "s/npm install -g eolang@[0-9]\+\.[0-9]\+\.[0-9]\+/npm install -g eolang@${tag}/g" README.md
```

**How it works:**
1. When a release is triggered (`@rultor release, tag is X.Y.Z`)
2. The script validates the version format
3. Updates Maven project version using `mvn versions:set`
4. **NEW:** Updates README.md npm package version using the sed command
5. Commits both changes together in the same commit
6. Continues with deployment and release tasks

**Testing:**
- ✅ Verified the regex pattern only matches `npm install -g eolang@X.Y.Z` format
- ✅ Confirmed other packages and non-matching lines are preserved
- ✅ Tested with various version formats (1.2.3, 0.30.0, 2.0.0, 10.15.25)
- ✅ Validated YAML syntax and minimal change (1 line added)

The next release will automatically update the installation instructions with the correct version.

Fixes #4091.

<!-- START COPILOT CODING AGENT TIPS -->
---

💡 You can make Copilot smarter by setting up custom instructions, customizing its development environment and configuring Model Context Protocol (MCP) servers. Learn more [Copilot coding agent tips](https://gh.io/copilot-coding-agent-tips) in the docs.
```

---

## 📁 Files Changed

.rultor.yml

---

## 🔧 Code Patches (Full Diffs)

@@ -30,6 +30,7 @@ release:
 
     mvn flatten:flatten
     mvn versions:set "-DnewVersion=${tag}" -Dstyle.color=never
+    sed -i "s/npm install -g eolang@[0-9]\+\.[0-9]\+\.[0-9]\+/npm install -g eolang@${tag}/g" README.md
     git commit -am "${tag}"
     mvn clean install -DskipTests -Dinvoker.skip
     mvn clean deploy -DskipTests -Pobjectionary -Psonatype --errors --settings ../settings.xml -Dstyle.color=never

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Description clearly explains the README version issue and the single sed command added to the release workflow that directly matches the diff.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Code change adds exactly one sed line to update the npm install command in README during release, matching the stated fix and behavior.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both perspectives agree the minimal workflow update fully solves the documented problem of stale README installation instructions.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
