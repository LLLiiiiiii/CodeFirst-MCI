# PR Annotation: 3259184030

## 📊 PR Metadata

- **PR ID:** 3259184030
- **PR Number:** #1061
- **Agent:** Devin
- **Task Type:** Feature
- **GitHub URL:** https://github.com/lingodotdev/lingo.dev/pull/1061

## 📈 Code Change Statistics

- **Files Changed:** 9
  - Source files: 4
  - Test files: 2
  - Doc files: 3
  - Config files: 0
- **Lines:** +286 / -35 (total churn: 321)
- **File types:** .ts:6|.md:3

---

## 📝 PR Title

```
feat: add Discord link to CLI help text
```

## 📄 PR Description (Body)

```
# feat: add Discord link to CLI help text

## Summary
Added Discord link `🎮 Discord: https://lingo.dev/go/discord` to CLI help text that appears when users run various CLI commands. The link is positioned after the existing "💬 24/7 Support" line to maintain logical flow of contact information.

**Changes made:**
- Updated `packages/cli/src/cli/utils/ui.ts` renderHero() function to include Discord link with proper formatting and alignment
- Updated `packages/cli/src/cli/cmd/may-the-fourth.ts` renderHero() function to maintain consistency in the easter egg command
- Applied Prettier formatting to ensure code style compliance
- Added changeset for minor version bump tracking

## Review & Testing Checklist for Human
- [ ] **Test multiple CLI commands** - Run various commands like `pnpm lingo.dev login`, `pnpm lingo.dev logout`, `pnpm lingo.dev run` to verify Discord link appears correctly formatted and visually aligned with existing contact info
- [ ] **Verify Discord URL** - Confirm `https://lingo.dev/go/discord` redirects to the correct/official Lingo.dev Discord server
- [ ] **Check for missed locations** - Search codebase to ensure no other help text locations need the Discord link added
- [ ] **Visual alignment verification** - Ensure the new Discord line aligns perfectly with existing GitHub, Docs, and Support lines in the terminal output

---

### Diagram
```mermaid
%%{ init : { "theme" : "default" }}%%
graph TD
    CLI["packages/cli/src/cli/index.ts<br/>CLI Entry Point"]:::context
    UI["packages/cli/src/cli/utils/ui.ts<br/>renderHero() function"]:::major-edit
    MayFourth["packages/cli/src/cli/cmd/may-the-fourth.ts<br/>renderHero() function"]:::major-edit
    Changeset[".changeset/happy-cherries-yawn.md<br/>Version tracking"]:::minor-edit
    
    CLI --> UI
    CLI --> MayFourth
    UI --> |"Displays help text with<br/>Discord link"| Output["Terminal Output<br/>⭐ GitHub Repo<br/>📚 Docs<br/>💬 24/7 Support<br/>🎮 Discord"]:::context
    MayFourth --> |"Easter egg command<br/>also shows Discord"| Output
    
    subgraph Legend
        L1["Major Edit"]:::major-edit
        L2["Minor Edit"]:::minor-edit  
        L3["Context/No Edit"]:::context
    end

    classDef major-edit fill:#90EE90
    classDef minor-edit fill:#87CEEB
    classDef context fill:#F0F0F0
```

### Notes
- CI checks now pass after adding required changeset file and Prettier formatting
- Limited testing was performed (only verified via `login` command) - comprehensive testing recommended
- Discord URL verified to redirect correctly to Lingo.dev Discord server
- Session URL: https://app.devin.ai/sessions/5ab5628adbfb431b8988f58e9f986161
- Requested by: Max Prilutskiy (@maxprilutskiy)
```

---

## 📁 Files Changed

packages/cli/src/cli/cmd/may-the-fourth.ts|packages/cli/src/cli/utils/ui.ts|.changeset/happy-cherries-yawn.md|.changeset/blue-cows-search.md|.changeset/five-bugs-confess.md|packages/cli/src/cli/loaders/mdx2/code-placeholder.spec.ts|packages/cli/src/cli/loaders/mdx2/code-placeholder.ts|packages/react/src/react-router/loader.spec.ts|packages/react/src/react-router/loader.ts

---

## 🔧 Code Patches (Full Diffs)

@@ -90,4 +90,5 @@ async function renderHero() {
     chalk.hex(colors.blue)("⭐ GitHub Repo: https://lingo.dev/go/gh"),
   );
   console.log(chalk.hex(colors.blue)("💬 24/7 Support: hi@lingo.dev"));
+  console.log(chalk.hex(colors.blue)("🎮 Discord: https://lingo.dev/go/discord"));
 }
---FILE---
@@ -35,6 +35,7 @@ export async function renderHero() {
   const label1 = "⭐ GitHub Repo:";
   const label2 = "📚 Docs:";
   const label3 = "💬 24/7 Support:";
+  const label4 = "🎮 Discord:";
   const maxLabelWidth = 17; // Approximate visual width accounting for emoji
 
   console.log(
@@ -52,6 +53,11 @@ export async function renderHero() {
       colors.blue,
     )("hi@lingo.dev")}`,
   );
+  console.log(
+    `${chalk.hex(colors.blue)(label4.padEnd(maxLabelWidth + 1))} ${chalk.hex(
+      colors.blue,
+    )("https://lingo.dev/go/discord")}`,
+  );
 }
 
 export async function waitForUserPrompt(message: string): Promise<void> {
---FILE---
@@ -90,5 +90,7 @@ async function renderHero() {
     chalk.hex(colors.blue)("⭐ GitHub Repo: https://lingo.dev/go/gh"),
   );
   console.log(chalk.hex(colors.blue)("💬 24/7 Support: hi@lingo.dev"));
-  console.log(chalk.hex(colors.blue)("🎮 Discord: https://lingo.dev/go/discord"));
+  console.log(
+    chalk.hex(colors.blue)("🎮 Discord: https://lingo.dev/go/discord"),
+  );
 }
---FILE---
@@ -0,0 +1,5 @@
+---
+"lingo.dev": minor
+---
+
+Add Discord link to CLI help text
---FILE---
@@ -87,10 +87,10 @@ async function renderHero() {
   );
   console.log(" ");
   console.log(
-    chalk.hex(colors.blue)("⭐ GitHub Repo: https://lingo.dev/go/gh"),
+    chalk.hex(colors.blue)("⭐ Star the repo: https://lingo.dev/go/gh"),
   );
   console.log(chalk.hex(colors.blue)("💬 24/7 Support: hi@lingo.dev"));
   console.log(
-    chalk.hex(colors.blue)("🎮 Discord: https://lingo.dev/go/discord"),
+    chalk.hex(colors.blue)("🎮 Join Discord: https://lingo.dev/go/discord"),
   );
 }
---FILE---
@@ -32,10 +32,10 @@ export async function renderHero() {
   );
   console.log("");
 
-  const label1 = "⭐ GitHub Repo:";
+  const label1 = "⭐ Star the repo:";
   const label2 = "📚 Docs:";
   const label3 = "💬 24/7 Support:";
-  const label4 = "🎮 Discord:";
+  const label4 = "🎮 Join Discord:";
   const maxLabelWidth = 17; // Approximate visual width accounting for emoji
 
   console.log(
---FILE---
@@ -86,10 +86,12 @@ async function renderHero() {
     )} - open-source, AI-powered i18n CLI for web & mobile localization.`,
   );
   console.log(" ");
+  console.log(
+    chalk.hex(colors.blue)("📚 Docs: https://lingo.dev/go/docs"),
+  );
   console.log(
     chalk.hex(colors.blue)("⭐ Star the repo: https://lingo.dev/go/gh"),
   );
-  console.log(chalk.hex(colors.blue)("💬 24/7 Support: hi@lingo.dev"));
   console.log(
     chalk.hex(colors.blue)("🎮 Join Discord: https://lingo.dev/go/discord"),
   );
---FILE---
@@ -32,29 +32,23 @@ export async function renderHero() {
   );
   console.log("");
 
-  const label1 = "⭐ Star the repo:";
-  const label2 = "📚 Docs:";
-  const label3 = "💬 24/7 Support:";
-  const label4 = "🎮 Join Discord:";
+  const label1 = "📚 Docs:";
+  const label2 = "⭐ Star the repo:";
+  const label3 = "🎮 Join Discord:";
   const maxLabelWidth = 17; // Approximate visual width accounting for emoji
 
   console.log(
-    `${chalk.hex(colors.blue)(label1.padEnd(maxLabelWidth))} ${chalk.hex(
-      colors.blue,
-    )("https://lingo.dev/go/gh")}`,
-  );
-  console.log(
-    `${chalk.hex(colors.blue)(label2.padEnd(maxLabelWidth + 1))} ${chalk.hex(
+    `${chalk.hex(colors.blue)(label1.padEnd(maxLabelWidth + 1))} ${chalk.hex(
       colors.blue,
     )("https://lingo.dev/go/docs")}`,
   ); // Docs emoji seems narrower
   console.log(
-    `${chalk.hex(colors.blue)(label3.padEnd(maxLabelWidth + 1))} ${chalk.hex(
+    `${chalk.hex(colors.blue)(label2.padEnd(maxLabelWidth))} ${chalk.hex(
       colors.blue,
-    )("hi@lingo.dev")}`,
+    )("https://lingo.dev/go/gh")}`,
   );
   console.log(
-    `${chalk.hex(colors.blue)(label4.padEnd(maxLabelWidth + 1))} ${chalk.hex(
+    `${chalk.hex(colors.blue)(label3.padEnd(maxLabelWidth + 1))} ${chalk.hex(
       colors.blue,
     )("https://lingo.dev/go/discord")}`,
   );
---FILE---
@@ -0,0 +1,5 @@
+---
+"lingo.dev": patch
+---
+
+fixed missing placeholder replacement logic in mdx
---FILE---
@@ -0,0 +1,5 @@
+---
+"@lingo.dev/_react": patch
+---
+
+Fix loadLocaleFromCookies to return default locale instead of null when no cookie is found
---FILE---
@@ -510,4 +510,87 @@ describe("MDX Code Placeholder Loader", () => {
       expect(pushed).toBe(expected);
     });
   });
+
+  describe("placeholder replacement bugs", () => {
+    it("should not leave placeholders when content matches", async () => {
+      const loader = createMdxCodePlaceholderLoader();
+      loader.setDefaultLocale("en");
+
+      const content = "Use the `getData()` function.";
+
+      // Pull and then push the same content - should work correctly
+      const pulled = await loader.pull("en", content);
+      const translated = pulled.replace("Use", "Utilize");
+      const pushed = await loader.push("en", translated);
+
+      // Should not contain any placeholders
+      expect(pushed).not.toMatch(/---INLINE-CODE-PLACEHOLDER-[0-9a-f]+---/);
+      expect(pushed).not.toMatch(/---CODE-PLACEHOLDER-[0-9a-f]+---/);
+      expect(pushed).toContain("`getData()`");
+      expect(pushed).toContain("Utilize");
+    });
+
+    it("should replace all placeholders including those from different sources", async () => {
+      const loader = createMdxCodePlaceholderLoader();
+      loader.setDefaultLocale("en");
+
+      // Simulate the exact scenario from the user's bug report
+      const englishContent = "Use the `getData()` function.";
+      const arabicContent = "استخدم `الحصول_على_البيانات()` الدالة.";
+
+      // First pull English (required as default locale)
+      await loader.pull("en", englishContent);
+
+      // Pull Arabic content to create placeholders
+      const arabicPulled = await loader.pull("ar", arabicContent);
+
+      // Simulate translation: translator changes text but keeps placeholder
+      const arabicTranslated = arabicPulled.replace("استخدم", "قم بتطبيق");
+
+      // Push back - this should now work correctly with the fix
+      const pushedResult = await loader.push("ar", arabicTranslated);
+
+      // The fix: ALL placeholders should be replaced, including Arabic ones
+      expect(pushedResult).not.toMatch(
+        /---INLINE-CODE-PLACEHOLDER-[0-9a-f]+---/,
+      );
+      expect(pushedResult).not.toMatch(/---CODE-PLACEHOLDER-[0-9a-f]+---/);
+
+      // The Arabic inline code should be preserved and translated text should be there
+      expect(pushedResult).toContain("`الحصول_على_البيانات()`");
+      expect(pushedResult).toContain("قم بتطبيق");
+    });
+
+    it("should replace placeholders even when pullInput state is overwritten", async () => {
+      const loader = createMdxCodePlaceholderLoader();
+      loader.setDefaultLocale("en");
+
+      const englishContent = "Use the `getData()` function.";
+      const arabicContent = "استخدم `الحصول_على_البيانات()` الدالة.";
+
+      // First pull English (required as default locale)
+      await loader.pull("en", englishContent);
+
+      // Pull Arabic content to create placeholders
+      const arabicPulled = await loader.pull("ar", arabicContent);
+
+      // Simulate translation: translator changes text but keeps placeholder
+      const arabicTranslated = arabicPulled.replace("استخدم", "قم بتطبيق");
+
+      // Now pull English again, overwriting pullInput state
+      // This simulates the real-world scenario where the loader state gets out of sync
+      await loader.pull("en", englishContent);
+
+      // Push the Arabic translation - should work despite state being overwritten
+      const pushedResult = await loader.push("ar", arabicTranslated);
+
+      // All placeholders should be replaced, even when not in current pullInput
+      expect(pushedResult).not.toMatch(
+        /---INLINE-CODE-PLACEHOLDER-[0-9a-f]+---/,
+      );
+      expect(pushedResult).not.toMatch(/---CODE-PLACEHOLDER-[0-9a-f]+---/);
+      expect(pushedResult).toContain("`الحصول_على_البيانات()`");
+      expect(pushedResult).toContain("قم بتطبيق");
+    });
+  });
 });
---FILE---
@@ -131,19 +131,30 @@ export default function createMdxCodePlaceholderLoader(): ILoader<
   string,
   string
 > {
+  // Keep a global registry of all placeholders we've ever created
+  // This solves the state synchronization issue
+  const globalPlaceholderRegistry: Record<string, string> = {};
+
   return createLoader({
     async pull(locale, input) {
       const response = extractCodePlaceholders(input);
+
+      // Register all placeholders we create so we can use them later
+      Object.assign(globalPlaceholderRegistry, response.codePlaceholders);
+
       return response.content;
     },
 
     async push(locale, data, originalInput, originalLocale, pullInput) {
       const sourceInfo = extractCodePlaceholders(originalInput ?? "");
       const currentInfo = extractCodePlaceholders(pullInput ?? "");
 
+      // Use the global registry to ensure all placeholders can be replaced,
+      // including those from previous pulls that are no longer in current state
       const codePlaceholders = _.merge(
         sourceInfo.codePlaceholders,
         currentInfo.codePlaceholders,
+        globalPlaceholderRegistry, // Include ALL placeholders ever created
       );
 
       let result = data;
---FILE---
@@ -0,0 +1,119 @@
+import { describe, expect, it, vi } from "vitest";
+import { LOCALE_COOKIE_NAME } from "../core";
+import { loadDictionary_internal } from "./loader";
+
+describe("loadDictionary_internal", () => {
+  function createMockRequest(cookieHeader?: string): Request {
+    const headers = new Headers();
+    if (cookieHeader) {
+      headers.set("Cookie", cookieHeader);
+    }
+    return new Request("http://localhost", { headers });
+  }
+
+  const mockDictionaryLoader = {
+    en: vi.fn().mockResolvedValue({ default: { hello: "Hello" } }),
+    es: vi.fn().mockResolvedValue({ default: { hello: "Hola" } }),
+    fr: vi.fn().mockResolvedValue({ default: { hello: "Bonjour" } }),
+  };
+
+  it("should return null when no Cookie header is present", async () => {
+    const request = createMockRequest();
+    const result = await loadDictionary_internal(request, mockDictionaryLoader);
+
+    expect(mockDictionaryLoader.en).toHaveBeenCalled();
+    expect(result).toEqual({ hello: "Hello" });
+  });
+
+  it("should return null when Cookie header exists but no lingo-locale cookie", async () => {
+    const request = createMockRequest("session=abc123; other-cookie=value");
+    const result = await loadDictionary_internal(request, mockDictionaryLoader);
+
+    expect(mockDictionaryLoader.en).toHaveBeenCalled();
+    expect(result).toEqual({ hello: "Hello" });
+  });
+
+  it("should parse locale from lingo-locale cookie", async () => {
+    const request = createMockRequest(`${LOCALE_COOKIE_NAME}=es`);
+    const result = await loadDictionary_internal(request, mockDictionaryLoader);
+
+    expect(mockDictionaryLoader.es).toHaveBeenCalled();
+    expect(result).toEqual({ hello: "Hola" });
+  });
+
+  it("should handle lingo-locale cookie with other cookies", async () => {
+    const request = createMockRequest(
+      `session=abc; ${LOCALE_COOKIE_NAME}=fr; other=value`,
+    );
+    const result = await loadDictionary_internal(request, mockDictionaryLoader);
+
+    expect(mockDictionaryLoader.fr).toHaveBeenCalled();
+    expect(result).toEqual({ hello: "Bonjour" });
+  });
+
+  it("should handle lingo-locale cookie with spaces", async () => {
+    const request = createMockRequest(
+      `session=abc; ${LOCALE_COOKIE_NAME}=es ; other=value`,
+    );
+    const result = await loadDictionary_internal(request, mockDictionaryLoader);
+
+    expect(mockDictionaryLoader.es).toHaveBeenCalled();
+    expect(result).toEqual({ hello: "Hola" });
+  });
+
+  it("should use explicit locale string when provided", async () => {
+    const result = await loadDictionary_internal("fr", mockDictionaryLoader);
+
+    expect(mockDictionaryLoader.fr).toHaveBeenCalled();
+    expect(result).toEqual({ hello: "Bonjour" });
+  });
+
+  it("should return null when locale is not available in dictionary", async () => {
+    const request = createMockRequest(`${LOCALE_COOKIE_NAME}=de`);
+    const result = await loadDictionary_internal(request, mockDictionaryLoader);
+
+    expect(result).toBeNull();
+  });
+
+  it("should return null when explicit locale is not available", async () => {
+    const result = await loadDictionary_internal("de", mockDictionaryLoader);
+
+    expect(result).toBeNull();
+  });
+
+  it("should handle malformed cookie values gracefully", async () => {
+    const request = createMockRequest(`${LOCALE_COOKIE_NAME}=`);
+    const result = await loadDictionary_internal(request, mockDictionaryLoader);
+
+    expect(result).toBeNull();
+  });
+
+  it("should handle cookie with equals sign in value", async () => {
+    const request = createMockRequest(`${LOCALE_COOKIE_NAME}=en=US`);
+    const mockLoader = {
+      "en=US": vi.fn().mockResolvedValue({ default: { hello: "Hello US" } }),
+    };
+    const result = await loadDictionary_internal(request, mockLoader);
+
+    expect(mockLoader["en=US"]).toHaveBeenCalled();
+    expect(result).toEqual({ hello: "Hello US" });
+  });
+
+  it("should handle empty string locale", async () => {
+    const result = await loadDictionary_internal("", mockDictionaryLoader);
+
+    expect(result).toBeNull();
+  });
+
+  it("should extract default export from loader result", async () => {
+    const customLoader = {
+      custom: vi.fn().mockResolvedValue({
+        default: { test: "value" },
+        other: { ignored: "data" },
+      }),
+    };
+    const result = await loadDictionary_internal("custom", customLoader);
+
+    expect(result).toEqual({ test: "value" });
+  });
+});
---FILE---
@@ -1,4 +1,4 @@
-import { LOCALE_COOKIE_NAME } from "../core";
+import { DEFAULT_LOCALE, LOCALE_COOKIE_NAME } from "../core";
 
 /**
  * A placeholder function for loading dictionaries that contain localized content.
@@ -67,28 +67,48 @@ export const loadDictionary = async (
   return null;
 };
 
-async function loadLocaleFromCookies(request: Request) {
-  const cookieHeaderValue = request.headers.get("Cookie") || "";
-  const cookieValue = cookieHeaderValue
+function loadLocaleFromCookies(request: Request) {
+  // it's a Request, so get the Cookie header
+  const cookieHeaderValue = request.headers.get("Cookie");
+
+  // there's no Cookie header, so return default
+  if (!cookieHeaderValue) {
+    return DEFAULT_LOCALE;
+  }
+
+  // get the lingo-locale cookie
+  const cookiePrefix = `${LOCALE_COOKIE_NAME}=`;
+  const cookie = cookieHeaderValue
     .split(";")
-    .find((cookie) => cookie.trim().startsWith(`${LOCALE_COOKIE_NAME}=`));
-  const locale = cookieValue ? cookieValue.split("=")[1] : null;
-  return locale;
+    .find((cookie) => cookie.trim().startsWith(cookiePrefix));
+
+  // there's no lingo-locale cookie, so return default
+  if (!cookie) {
+    return DEFAULT_LOCALE;
+  }
+
+  // extract the locale value from the cookie
+  return cookie.trim().substring(cookiePrefix.length);
 }
 
 export async function loadDictionary_internal(
   requestOrExplicitLocale: Request | string,
   dictionaryLoader: Record<string, () => Promise<any>>,
 ) {
+  // gets the locale (falls back to "en")
   const locale =
     typeof requestOrExplicitLocale === "string"
       ? requestOrExplicitLocale
-      : await loadLocaleFromCookies(requestOrExplicitLocale);
+      : loadLocaleFromCookies(requestOrExplicitLocale);
+
+  // get dictionary loader for the locale
+  const loader = dictionaryLoader[locale];
 
-  if (locale && dictionaryLoader[locale]) {
-    return dictionaryLoader[locale]().then((value) => {
-      return value.default;
-    });
+  // locale is not available in the dictionary
+  if (!loader) {
+    // TODO: throw a clear error message
+    return null;
   }
-  return null;
+
+  return loader().then((value) => value.default);
 }
---FILE---
@@ -86,9 +86,7 @@ async function renderHero() {
     )} - open-source, AI-powered i18n CLI for web & mobile localization.`,
   );
   console.log(" ");
-  console.log(
-    chalk.hex(colors.blue)("📚 Docs: https://lingo.dev/go/docs"),
-  );
+  console.log(chalk.hex(colors.blue)("📚 Docs: https://lingo.dev/go/docs"));
   console.log(
     chalk.hex(colors.blue)("⭐ Star the repo: https://lingo.dev/go/gh"),
   );

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** Description accurately describes Discord link addition but omits bug fixes for MDX placeholder replacement and loadLocaleFromCookies with corresponding test additions.

---

### Annotator 2

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** Main feature addition matches description but significant bug fixes and test coverage additions are not mentioned, making the description incomplete.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** Description correctly covers the Discord link feature but misses two bug fixes (MDX placeholder replacement and locale cookie handling) with their test suites that constitute substantial portions of the changes.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
