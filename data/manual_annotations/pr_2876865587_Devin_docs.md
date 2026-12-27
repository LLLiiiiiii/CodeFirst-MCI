# PR Annotation: 2876865587

## 📊 PR Metadata

- **PR ID:** 2876865587
- **PR Number:** #777
- **Agent:** Devin
- **Task Type:** Documentation
- **GitHub URL:** https://github.com/liam-hq/liam/pull/777

## 📈 Code Change Statistics

- **Files Changed:** 1
  - Source files: 0
  - Test files: 0
  - Doc files: 1
  - Config files: 0
- **Lines:** +52 / -26 (total churn: 78)
- **File types:** .mdx:1

---

## 📝 PR Title

```
docs: add guide for loading non-GitHub hosted schema files
```

## 📄 PR Description (Body)

```
# Add guide for loading non-GitHub hosted schema files

This PR adds documentation to the troubleshooting guide explaining how to load schema files hosted outside of GitHub in Liam ERD Web.

## Changes

- Added a new section to the troubleshooting guide explaining how Liam ERD Web handles GitHub URLs
- Provided instructions for using raw content URLs from non-GitHub sources
- Added examples for common hosting platforms (GitHub Gist, GitLab, Bitbucket, etc.)
- Explained the URL conversion process and requirements for non-GitHub sources

Link to Devin run: https://app.devin.ai/sessions/f7fd12020d63480394e427029c0c0df8
Requested by: ryota.sasazawa@route06.co.jp

```

---

## 📁 Files Changed

frontend/apps/docs/content/docs/web/troubleshooting.mdx

---

## 🔧 Code Patches (Full Diffs)

@@ -2,4 +2,54 @@
 title: Troubleshooting Web
 ---
 
-TBD
+## Loading Schema Files Hosted Outside GitHub
+
+Liam ERD Web supports loading schema files hosted on GitHub by default. When you specify a GitHub URL (e.g., `github.com/username/repo/blob/branch/path/to/schema.rb`), Liam ERD automatically converts it to a raw content URL (`raw.githubusercontent.com/username/repo/branch/path/to/schema.rb`).
+
+However, when loading schema files hosted on platforms other than GitHub, please note the following:
+
+### Important Notes for Files Hosted Outside GitHub
+
+- Liam ERD Web does not perform URL conversion for non-GitHub sources
+- You must provide a direct link to the raw content file, not an HTML page
+- The URL should point to a page that returns only the schema file content without HTML markup
+
+### Examples
+
+✅ **Correct URL Format (Raw Content)**
+```
+https://gist.githubusercontent.com/username/gistid/raw/commitsha/filename.yml
+https://gitlab.com/username/repo/-/raw/main/db/schema.rb
+https://bitbucket.org/username/repo/raw/main/prisma.schema
+```
+
+❌ **Incorrect URL Format (HTML Pages)**
+```
+https://gist.github.com/username/gistid
+https://gitlab.com/username/repo/-/blob/main/db/schema.rb
+https://bitbucket.org/username/repo/src/main/prisma.schema
+```
+
+### Common Hosting Platforms
+
+Here's how to get raw content URLs for common hosting platforms:
+
+#### GitHub Gist
+For Gists, you need to convert from the HTML page URL to the raw content URL:
+- HTML page: `https://gist.github.com/username/gistid`
+- Raw content: `https://gist.githubusercontent.com/username/gistid/raw/commitsha/filename.yml`
+
+To get the raw content URL for a Gist, click the "Raw" button on the Gist page and copy the URL.
+
+#### GitLab
+Change `/blob/` to `/raw/` in the URL:
+- HTML page: `https://gitlab.com/username/repo/-/blob/main/schema.rb`
+- Raw content: `https://gitlab.com/username/repo/-/raw/main/schema.rb`
+
+#### Bitbucket
+Change `/src/` to `/raw/` in the URL:
+- HTML page: `https://bitbucket.org/username/repo/src/main/schema.rb`
+- Raw content: `https://bitbucket.org/username/repo/raw/main/schema.rb`
+
+#### Self-hosted Git Services
+Most self-hosted Git services (Gitea, Gogs, etc.) follow similar patterns. Look for a "Raw" button when viewing a file and use that URL.
---FILE---
@@ -29,27 +29,3 @@ https://gist.github.com/username/gistid
 https://gitlab.com/username/repo/-/blob/main/db/schema.rb
 https://bitbucket.org/username/repo/src/main/prisma.schema
 ```
-
-### Common Hosting Platforms
-
-Here's how to get raw content URLs for common hosting platforms:
-
-#### GitHub Gist
-For Gists, you need to convert from the HTML page URL to the raw content URL:
-- HTML page: `https://gist.github.com/username/gistid`
-- Raw content: `https://gist.githubusercontent.com/username/gistid/raw/commitsha/filename.yml`
-
-To get the raw content URL for a Gist, click the "Raw" button on the Gist page and copy the URL.
-
-#### GitLab
-Change `/blob/` to `/raw/` in the URL:
-- HTML page: `https://gitlab.com/username/repo/-/blob/main/schema.rb`
-- Raw content: `https://gitlab.com/username/repo/-/raw/main/schema.rb`
-
-#### Bitbucket
-Change `/src/` to `/raw/` in the URL:
-- HTML page: `https://bitbucket.org/username/repo/src/main/schema.rb`
-- Raw content: `https://bitbucket.org/username/repo/raw/main/schema.rb`
-
-#### Self-hosted Git Services
-Most self-hosted Git services (Gitea, Gogs, etc.) follow similar patterns. Look for a "Raw" button when viewing a file and use that URL.
---FILE---
@@ -1,5 +1,5 @@
 ---
-title: Troubleshooting Web
+title: Troubleshooting Web Version
 ---
 
 ## Loading Schema Files Hosted Outside GitHub

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR description explicitly states adding documentation for loading non-GitHub hosted schema files, and the code patches add exactly that content with detailed instructions, examples, and platform-specific guidance.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The changes match the description perfectly - documentation is added explaining how to load schema files from non-GitHub sources, including examples and platform-specific instructions as described.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR message accurately describes the documentation changes, with the code adding comprehensive guidance for loading non-GitHub hosted schema files as stated in the description.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
