# PR Annotation: 3181823036

## 📊 PR Metadata

- **PR ID:** 3181823036
- **PR Number:** #3724
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/mochilang/mochi/pull/3724

## 📈 Code Change Statistics

- **Files Changed:** 2
  - Source files: 0
  - Test files: 2
  - Doc files: 1
  - Config files: 0
- **Lines:** +177 / -0 (total churn: 177)
- **File types:** .md:1|.mochi:1

---

## 📝 PR Title

```
Add Join Order Benchmark query 22 example
```

## 📄 PR Description (Body)

```
## Summary
- add q22.mochi implementing JOB query 22a
- document JOB query 22 in q22.md

## Testing
- `make test` *(fails: TestLuaCompiler_TPCHQ1)*

------
https://chatgpt.com/codex/tasks/task_e_685e4e07a6b883208e1e1c360b56db34
```

---

## 📁 Files Changed

tests/dataset/job/q22.md|tests/dataset/job/q22.mochi

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1,71 @@
+# JOB Query 22 – Western Violent Movies
+
+[q22.mochi](./q22.mochi) demonstrates Join Order Benchmark query 22. The sample
+data models a handful of movies produced by different companies. Only one
+non-U.S. production from 2009 matches all predicates for violent keywords,
+country information, rating below 7.0 and a note containing a 200x year. The
+query returns the minimum company name, rating and title of the qualifying
+movie.
+
+## SQL
+```sql
+SELECT MIN(cn.name) AS movie_company,
+       MIN(mi_idx.info) AS rating,
+       MIN(t.title) AS western_violent_movie
+FROM company_name AS cn,
+     company_type AS ct,
+     info_type AS it1,
+     info_type AS it2,
+     keyword AS k,
+     kind_type AS kt,
+     movie_companies AS mc,
+     movie_info AS mi,
+     movie_info_idx AS mi_idx,
+     movie_keyword AS mk,
+     title AS t
+WHERE cn.country_code != '[us]'
+  AND it1.info = 'countries'
+  AND it2.info = 'rating'
+  AND k.keyword IN ('murder',
+                    'murder-in-title',
+                    'blood',
+                    'violence')
+  AND kt.kind IN ('movie',
+                  'episode')
+  AND mc.note NOT LIKE '%(USA)%'
+  AND mc.note LIKE '%(200%)%'
+  AND mi.info IN ('Germany',
+                  'German',
+                  'USA',
+                  'American')
+  AND mi_idx.info < '7.0'
+  AND t.production_year > 2008
+  AND kt.id = t.kind_id
+  AND t.id = mi.movie_id
+  AND t.id = mk.movie_id
+  AND t.id = mi_idx.movie_id
+  AND t.id = mc.movie_id
+  AND mk.movie_id = mi.movie_id
+  AND mk.movie_id = mi_idx.movie_id
+  AND mk.movie_id = mc.movie_id
+  AND mi.movie_id = mi_idx.movie_id
+  AND mi.movie_id = mc.movie_id
+  AND mc.movie_id = mi_idx.movie_id
+  AND k.id = mk.keyword_id
+  AND it1.id = mi.info_type_id
+  AND it2.id = mi_idx.info_type_id
+  AND ct.id = mc.company_type_id
+  AND cn.id = mc.company_id;
+```
+
+## Expected Output
+The sample data contains a single qualifying film, so the query yields:
+```json
+[
+  {
+    "movie_company": "Euro Films",
+    "rating": 6.5,
+    "western_violent_movie": "Violent Western"
+  }
+]
+```
---FILE---
@@ -0,0 +1,106 @@
+let company_name = [
+  { id: 1, name: "Euro Films", country_code: "[de]" },
+  { id: 2, name: "US Films", country_code: "[us]" }
+]
+
+let company_type = [
+  { id: 1, kind: "production" }
+]
+
+let info_type = [
+  { id: 10, info: "countries" },
+  { id: 20, info: "rating" }
+]
+
+let keyword = [
+  { id: 1, keyword: "murder" },
+  { id: 2, keyword: "comedy" }
+]
+
+let kind_type = [
+  { id: 100, kind: "movie" },
+  { id: 200, kind: "episode" }
+]
+
+let movie_companies = [
+  { movie_id: 10, company_id: 1, company_type_id: 1, note: "release (2009) (worldwide)" },
+  { movie_id: 20, company_id: 2, company_type_id: 1, note: "release (2007) (USA)" }
+]
+
+let movie_info = [
+  { movie_id: 10, info_type_id: 10, info: "Germany" },
+  { movie_id: 20, info_type_id: 10, info: "USA" }
+]
+
+let movie_info_idx = [
+  { movie_id: 10, info_type_id: 20, info: 6.5 },
+  { movie_id: 20, info_type_id: 20, info: 7.8 }
+]
+
+let movie_keyword = [
+  { movie_id: 10, keyword_id: 1 },
+  { movie_id: 20, keyword_id: 2 }
+]
+
+let title = [
+  { id: 10, kind_id: 100, production_year: 2009, title: "Violent Western" },
+  { id: 20, kind_id: 100, production_year: 2007, title: "Old Western" }
+]
+
+let rows =
+  from cn in company_name
+  join mc in movie_companies on cn.id == mc.company_id
+  join ct in company_type on ct.id == mc.company_type_id
+  join t in title on t.id == mc.movie_id
+  join mk in movie_keyword on mk.movie_id == t.id
+  join k in keyword on k.id == mk.keyword_id
+  join mi in movie_info on mi.movie_id == t.id
+  join it1 in info_type on it1.id == mi.info_type_id
+  join mi_idx in movie_info_idx on mi_idx.movie_id == t.id
+  join it2 in info_type on it2.id == mi_idx.info_type_id
+  join kt in kind_type on kt.id == t.kind_id
+  where (
+    cn.country_code != "[us]" &&
+    it1.info == "countries" &&
+    it2.info == "rating" &&
+    (k.keyword == "murder" || k.keyword == "murder-in-title" || k.keyword == "blood" || k.keyword == "violence") &&
+    (kt.kind == "movie" || kt.kind == "episode") &&
+    !(mc.note.contains("(USA)")) &&
+    mc.note.contains("(200") &&
+    (mi.info == "Germany" || mi.info == "German" || mi.info == "USA" || mi.info == "American") &&
+    mi_idx.info < 7.0 &&
+    t.production_year > 2008 &&
+    kt.id == t.kind_id &&
+    t.id == mi.movie_id &&
+    t.id == mk.movie_id &&
+    t.id == mi_idx.movie_id &&
+    t.id == mc.movie_id &&
+    mk.movie_id == mi.movie_id &&
+    mk.movie_id == mi_idx.movie_id &&
+    mk.movie_id == mc.movie_id &&
+    mi.movie_id == mi_idx.movie_id &&
+    mi.movie_id == mc.movie_id &&
+    mc.movie_id == mi_idx.movie_id &&
+    k.id == mk.keyword_id &&
+    it1.id == mi.info_type_id &&
+    it2.id == mi_idx.info_type_id &&
+    ct.id == mc.company_type_id &&
+    cn.id == mc.company_id
+  )
+  select { company: cn.name, rating: mi_idx.info, title: t.title }
+
+let result = [
+  {
+    movie_company: min(from r in rows select r.company),
+    rating: min(from r in rows select r.rating),
+    western_violent_movie: min(from r in rows select r.title)
+  }
+]
+
+json(result)
+
+test "Q22 finds western violent movie with low rating" {
+  expect result == [
+    { movie_company: "Euro Films", rating: 6.5, western_violent_movie: "Violent Western" }
+  ]
+}

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR description matches the added benchmark query, documentation, and expected output for JOB query 22.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Implemented data, query, and test exactly correspond to adding JOB query 22 example described in the PR text.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotations agree the implementation fully reflects the described new JOB query 22 example and its behavior.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
