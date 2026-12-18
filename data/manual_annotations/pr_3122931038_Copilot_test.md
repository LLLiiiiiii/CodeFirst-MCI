# PR Annotation: 3122931038

## 📊 PR Metadata

- **PR ID:** 3122931038
- **PR Number:** #9719
- **Agent:** GitHub Copilot
- **Task Type:** Test
- **GitHub URL:** https://github.com/dotnet/aspire/pull/9719

## 📈 Code Change Statistics

- **Files Changed:** 1
  - Source files: 0
  - Test files: 1
  - Doc files: 0
  - Config files: 0
- **Lines:** +1 / -0 (total churn: 1)
- **File types:** .cs:1

---

## 📝 PR Title

```
Quarantine flaky test CanOverrideLaunchProfileViaArgsAdHocBuilder
```

## 📄 PR Description (Body)

```
Quarantines the flaky test `CanOverrideLaunchProfileViaArgsAdHocBuilder` in `Aspire.Hosting.Testing.Tests.TestingBuilderTests` by adding the `QuarantinedTest` attribute with a reference to the GitHub issue tracking the flaky behavior.

This test has been experiencing intermittent failures and needs to be moved to the outerloop workflow until the underlying issue can be resolved. The test will continue to run in the outerloop builds but won't block regular CI builds.

**Changes:**
- Added `[QuarantinedTest("https://github.com/dotnet/aspire/issues/9712")]` attribute to the `CanOverrideLaunchProfileViaArgsAdHocBuilder` test method

The quarantined test will be included in the outerloop workflow (`tests-outerloop.yml`) instead of the regular tests workflow (`tests.yml`), following the established pattern for handling flaky tests in this repository.

Fixes #9718.

> [!WARNING]
>
> <details>
> <summary>Firewall rules blocked me from connecting to one or more addresses</summary>
>
> #### I tried to connect to the following addresses, but was blocked by firewall rules:
>
> - `0t3vsblobprodcus362.vsblob.vsassets.io`
>   - Triggering command: `/home/REDACTED/work/aspire/aspire/.dotnet/dotnet build tests/Aspire.Hosting.Testing.Tests/Aspire.Hosting.Testing.Tests.csproj ` (dns block)
> - `7devsblobprodcus323.vsblob.vsassets.io`
>   - Triggering command: `/home/REDACTED/work/aspire/aspire/.dotnet/dotnet build tests/Aspire.Hosting.Testing.Tests/Aspire.Hosting.Testing.Tests.csproj ` (dns block)
> - `7k6vsblobprodcus337.vsblob.vsassets.io`
>   - Triggering command: `/home/REDACTED/work/aspire/aspire/.dotnet/dotnet build tests/Aspire.Hosting.Testing.Tests/Aspire.Hosting.Testing.Tests.csproj ` (dns block)
> - `dlbvsblobprodcus316.vsblob.vsassets.io`
>   - Triggering command: `/home/REDACTED/work/aspire/aspire/.dotnet/dotnet build tests/Aspire.Hosting.Testing.Tests/Aspire.Hosting.Testing.Tests.csproj ` (dns block)
> - `h6tvsblobprodcus346.vsblob.vsassets.io`
>   - Triggering command: `/home/REDACTED/work/aspire/aspire/.dotnet/dotnet build tests/Aspire.Hosting.Testing.Tests/Aspire.Hosting.Testing.Tests.csproj ` (dns block)
> - `i1qvsblobprodcus353.vsblob.vsassets.io`
>   - Triggering command: `/home/REDACTED/work/aspire/aspire/.dotnet/dotnet build tests/Aspire.Hosting.Testing.Tests/Aspire.Hosting.Testing.Tests.csproj ` (dns block)
> - `imzvsblobprodcus368.vsblob.vsassets.io`
>   - Triggering command: `/home/REDACTED/work/aspire/aspire/.dotnet/dotnet build tests/Aspire.Hosting.Testing.Tests/Aspire.Hosting.Testing.Tests.csproj ` (dns block)
> - `jd4vsblobprodcus366.vsblob.vsassets.io`
>   - Triggering command: `/home/REDACTED/work/aspire/aspire/.dotnet/dotnet build tests/Aspire.Hosting.Testing.Tests/Aspire.Hosting.Testing.Tests.csproj ` (dns block)
> - `kh4vsblobprodcus325.vsblob.vsassets.io`
>   - Triggering command: `/home/REDACTED/work/aspire/aspire/.dotnet/dotnet build tests/Aspire.Hosting.Testing.Tests/Aspire.Hosting.Testing.Tests.csproj ` (dns block)
> - `l49vsblobprodcus358.vsblob.vsassets.io`
>   - Triggering command: `/home/REDACTED/work/aspire/aspire/.dotnet/dotnet build tests/Aspire.Hosting.Testing.Tests/Aspire.Hosting.Testing.Tests.csproj ` (dns block)
> - `ofvvsblobprodcus315.vsblob.vsassets.io`
>   - Triggering command: `/home/REDACTED/work/aspire/aspire/.dotnet/dotnet build tests/Aspire.Hosting.Testing.Tests/Aspire.Hosting.Testing.Tests.csproj ` (dns block)
> - `p2ovsblobprodcus312.vsblob.vsassets.io`
>   - Triggering command: `/home/REDACTED/work/aspire/aspire/.dotnet/dotnet build tests/Aspire.Hosting.Testing.Tests/Aspire.Hosting.Testing.Tests.csproj ` (dns block)
> - `pe4vsblobprodcus351.vsblob.vsassets.io`
>   - Triggering command: `/home/REDACTED/work/aspire/aspire/.dotnet/dotnet build tests/Aspire.Hosting.Testing.Tests/Aspire.Hosting.Testing.Tests.csproj ` (dns block)
> - `x3yvsblobprodcus370.vsblob.vsassets.io`
>   - Triggering command: `/home/REDACTED/work/aspire/aspire/.dotnet/dotnet build tests/Aspire.Hosting.Testing.Tests/Aspire.Hosting.Testing.Tests.csproj ` (dns block)
>
> If you need me to access, download, or install something from one of these locations, you can either:
>
> - Configure [Actions setup steps](https://gh.io/copilot/actions-setup-steps) to set up my environment, which run before the firewall is enabled
> - Add the appropriate URLs or hosts to my [firewall allow list](https://gh.io/copilot/firewall-config)
>
> </details>


---

💡 You can make Copilot smarter by setting up custom instructions, customizing its development environment and configuring Model Context Protocol (MCP) servers. Learn more [Copilot coding agent tips](https://gh.io/copilot-coding-agent-tips) in the docs.
```

---

## 📁 Files Changed

tests/Aspire.Hosting.Testing.Tests/TestingBuilderTests.cs

---

## 🔧 Code Patches (Full Diffs)

@@ -342,6 +342,7 @@ public async Task CanOverrideLaunchProfileViaArgs(string launchProfileName, bool
     [InlineData("http", true)]
     [InlineData("https", false)]
     [InlineData("https", true)]
+    [QuarantinedTest("https://github.com/dotnet/aspire/issues/9712")]
     public async Task CanOverrideLaunchProfileViaArgsAdHocBuilder(string launchProfileName, bool directArgs)
     {
         var arg = $"DOTNET_LAUNCH_PROFILE={launchProfileName}";

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Description says it quarantines a flaky test by adding a QuarantinedTest attribute with a GitHub issue link, and the diff shows exactly that single attribute addition on the specified test.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The only code change marks the named test as quarantined with the referenced issue URL, matching the stated goal and scope.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotations agree the minimal code change directly implements the described test quarantine without extra behavior.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
