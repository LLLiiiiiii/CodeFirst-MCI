# PR Annotation: 3239343804

## 📊 PR Metadata

- **PR ID:** 3239343804
- **PR Number:** #5651
- **Agent:** Cursor
- **Task Type:** Chore
- **GitHub URL:** https://github.com/getsentry/sentry-cocoa/pull/5651

## 📈 Code Change Statistics

- **Files Changed:** 1
  - Source files: 0
  - Test files: 0
  - Doc files: 1
  - Config files: 0
- **Lines:** +2 / -2 (total churn: 4)
- **File types:** .md:1

---

## 📝 PR Title

```
chore: Update Discord link
```

## 📄 PR Description (Body)

```
## :scroll: Description



Updated the Discord invitation links in `README.md` from the expired link to the current Sentry Discord invite.



## :bulb: Motivation and Context



The previous Discord invitation link was expired, leading to a broken user experience. This change updates the links to ensure users can correctly join the Sentry Discord server.

Fixes #5650.



#skip-changelog



[Slack Thread](https://sentry.slack.com/archives/C040TTUKQT1/p1752753902994749?thread_ts=1752753902.994749&cid=C040TTUKQT1)
```

---

## 📁 Files Changed

README.md

---

## 🔧 Code Patches (Full Diffs)

@@ -15,7 +15,7 @@ _Bad software is everywhere, and we're tired of it. Sentry is on a mission to he
 [![SwiftPM compatible](https://img.shields.io/badge/spm-compatible-brightgreen.svg?style=flat)](https://swift.org/package-manager)
 ![platforms](https://img.shields.io/cocoapods/p/Sentry.svg?style=flat)
 [![Swift Package Index](https://img.shields.io/endpoint?url=https%3A%2F%2Fswiftpackageindex.com%2Fapi%2Fpackages%2Fgetsentry%2Fsentry-cocoa%2Fbadge%3Ftype%3Dswift-versions)](https://swiftpackageindex.com/getsentry/sentry-cocoa)
-[![Discord Chat](https://img.shields.io/discord/621778831602221064?logo=discord&logoColor=ffffff&color=7389D8)](https://discord.gg/PXa5Apfe7K)
+[![Discord Chat](https://img.shields.io/discord/621778831602221064?logo=discord&logoColor=ffffff&color=7389D8)](https://discord.com/invite/sentry)
 
 # Installation
 
@@ -66,7 +66,7 @@ For more information checkout the [docs](https://docs.sentry.io/platforms/apple)
 
 - [![Documentation](https://img.shields.io/badge/documentation-sentry.io-green.svg)](https://docs.sentry.io/platforms/apple/)
 - [![Discussions](https://img.shields.io/github/discussions/getsentry/sentry-cocoa.svg)](https://github.com/getsentry/sentry-cocoa/discussions)
-- [![Discord Chat](https://img.shields.io/discord/621778831602221064?logo=discord&logoColor=ffffff&color=7389D8)](https://discord.gg/PXa5Apfe7K)
+- [![Discord Chat](https://img.shields.io/discord/621778831602221064?logo=discord&logoColor=ffffff&color=7389D8)](https://discord.com/invite/sentry)
 - [![Stack Overflow](https://img.shields.io/badge/stack%20overflow-sentry-green.svg)](http://stackoverflow.com/questions/tagged/sentry)
 - [![Code of Conduct](https://img.shields.io/badge/code%20of%20conduct-sentry-green.svg)](https://github.com/getsentry/.github/blob/master/CODE_OF_CONDUCT.md)
 - [![Twitter Follow](https://img.shields.io/twitter/follow/getsentry?label=getsentry&style=social)](https://twitter.com/intent/follow?screen_name=getsentry)

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR title and description accurately describe updating Discord links in README.md, and the code changes exactly match this description by replacing expired Discord invite links with the current one.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The implementation perfectly matches the stated purpose - two Discord link updates in README.md, replacing expired links with the current Sentry Discord invite URL.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR description and code changes are perfectly aligned, with the code implementing exactly what is described in the title and description.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
