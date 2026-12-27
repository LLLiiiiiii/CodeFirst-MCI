# PR Annotation: 3155326834

## 📊 PR Metadata

- **PR ID:** 3155326834
- **PR Number:** #3527
- **Agent:** OpenAI Codex
- **Task Type:** Test
- **GitHub URL:** https://github.com/gofiber/fiber/pull/3527

## 📈 Code Change Statistics

- **Files Changed:** 1
  - Source files: 1
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +38 / -0 (total churn: 38)
- **File types:** .go:1

---

## 📝 PR Title

```
🧹 chore: Add missing CSRF token extractor tests
```

## 📄 PR Description (Body)

```
## Summary

- add tests for missing CSRF token extractors
```

---

## 📁 Files Changed

middleware/csrf/extractors_test.go

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1,38 @@
+package csrf
+
+import (
+	"testing"
+
+	"github.com/gofiber/fiber/v3"
+	"github.com/stretchr/testify/require"
+	"github.com/valyala/fasthttp"
+)
+
+// go test -run Test_Extractors_Missing
+func Test_Extractors_Missing(t *testing.T) {
+	t.Parallel()
+
+	app := fiber.New()
+	ctx := app.AcquireCtx(&fasthttp.RequestCtx{})
+	defer app.ReleaseCtx(ctx)
+
+	// Missing param
+	token, err := FromParam("csrf")(ctx)
+	require.Empty(t, token)
+	require.Equal(t, ErrMissingParam, err)
+
+	// Missing cookie
+	token, err = FromCookie("csrf")(ctx)
+	require.Empty(t, token)
+	require.Equal(t, ErrMissingCookie, err)
+
+	// Missing form
+	token, err = FromForm("csrf")(ctx)
+	require.Empty(t, token)
+	require.Equal(t, ErrMissingForm, err)
+
+	// Missing query
+	token, err = FromQuery("csrf")(ctx)
+	require.Empty(t, token)
+	require.Equal(t, ErrMissingQuery, err)
+}

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The new test file exactly adds missing CSRF token extractor tests for the various locations as the PR summary states.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Each extractor is exercised to return the expected missing-token errors, matching the intent to cover missing CSRF token cases.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotations agree that the added tests fully and directly implement the described missing CSRF token extractor coverage.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
