# PR Annotation: 3275134373

## 📊 PR Metadata

- **PR ID:** 3275134373
- **PR Number:** #5836
- **Agent:** Claude Code
- **Task Type:** Feature
- **GitHub URL:** https://github.com/jdx/mise/pull/5836

## 📈 Code Change Statistics

- **Files Changed:** 8
  - Source files: 6
  - Test files: 0
  - Doc files: 2
  - Config files: 0
- **Lines:** +333 / -38 (total churn: 371)
- **File types:** .rs:3|.md:2|.kdl:1|.ts:1

---

## 📝 PR Title

```
feat(tool-stubs): add auto-platform detection from URLs
```

## 📄 PR Description (Body)

```
Allow specifying just URLs in --platform-url without explicit platform names.
The system now auto-detects platform information from URL filenames using the
existing asset_detector.rs patterns.

Key changes:
- Extended asset_detector.rs with platform detection from URLs
- Added DetectedPlatform struct to convert detected components to platform strings
- Modified parse_platform_spec to handle both 'platform:url' and 'url' formats
- URLs are checked first before attempting colon-split parsing
- Added comprehensive tests for auto-detection functionality
- Updated documentation with examples of the new format

Examples:
- `--platform-url https://nodejs.org/dist/v22.17.1/node-v22.17.1-darwin-arm64.tar.gz`
  → Auto-detects as 'macos-arm64'
- `--platform-url https://github.com/BurntSushi/ripgrep/releases/download/14.0.3/ripgrep-14.0.3-x86_64-unknown-linux-musl.tar.gz`
  → Auto-detects as 'linux-x64'

🤖 Generated with [Claude Code](https://claude.ai/code)

Co-Authored-By: Claude <noreply@anthropic.com>

```

---

## 📁 Files Changed

docs/cli/generate/tool-stub.md|docs/dev-tools/tool-stubs.md|e2e/generate/test_generate_tool_stub|mise.usage.kdl|src/backend/asset_detector.rs|src/backend/mod.rs|src/cli/generate/tool_stub.rs|xtasks/fig/src/mise.ts

---

## 🔧 Code Patches (Full Diffs)

@@ -33,11 +33,13 @@ Example: <https://github.com/owner/repo/releases/download/v2.0.0/tool-linux-x64.
 
 ### `--platform-url… <PLATFORM_URL>`
 
-Platform-specific URLs in the format platform:url
+Platform-specific URLs in the format platform:url or just url (auto-detect platform)
 
 When the output file already exists, new platforms will be appended to the existing platforms table. Existing platform URLs will be updated if specified again.
 
-Examples: --platform-url linux-x64:https://... --platform-url darwin-arm64:https://...
+If only a URL is provided (without platform:), the platform will be automatically detected from the URL filename.
+
+Examples: --platform-url linux-x64:https://... --platform-url <https://nodejs.org/dist/v22.17.1/node-v22.17.1-darwin-arm64.tar.gz>
 
 ### `--platform-bin… <PLATFORM_BIN>`
 
@@ -77,6 +79,11 @@ $ mise generate tool-stub ./bin/rg \
     --platform-url darwin-arm64:https://example.com/rg-darwin.tar.gz
 # The stub now contains both platforms
 
+Use auto-detection for platform from URL:
+$ mise generate tool-stub ./bin/node \
+    --platform-url https://nodejs.org/dist/v22.17.1/node-v22.17.1-darwin-arm64.tar.gz
+# Platform 'macos-arm64' will be auto-detected from the URL
+
 Generate with platform-specific binary paths:
 $ mise generate tool-stub ./bin/tool \
     --platform-url linux-x64:https://example.com/tool-linux.tar.gz \
---FILE---
@@ -113,20 +113,32 @@ mise generate tool-stub ./bin/rg \
   --platform-url darwin-arm64:https://github.com/BurntSushi/ripgrep/releases/download/14.0.3/ripgrep-14.0.3-aarch64-apple-darwin.tar.gz
 ```
 
+**Auto-Platform Detection**: If the URL contains platform information, you can omit the platform prefix and let mise auto-detect it:
+
+```bash
+# Auto-detect platform from URL (detects as 'macos-arm64')
+mise generate tool-stub ./bin/node \
+  --platform-url https://nodejs.org/dist/v22.17.1/node-v22.17.1-darwin-arm64.tar.gz
+
+# Auto-detect platform from URL (detects as 'linux-x64')
+mise generate tool-stub ./bin/node \
+  --platform-url https://github.com/BurntSushi/ripgrep/releases/download/14.0.3/ripgrep-14.0.3-x86_64-unknown-linux-musl.tar.gz
+```
+
 Or build them incrementally by adding platforms one at a time:
 
 ```bash
-# Start with Linux support
+# Start with Linux support (explicit platform)
 mise generate tool-stub ./bin/rg \
   --platform-url linux-x64:https://github.com/BurntSushi/ripgrep/releases/download/14.0.3/ripgrep-14.0.3-x86_64-unknown-linux-musl.tar.gz
 
-# Later, add macOS support (appends to existing file)
+# Later, add macOS support using auto-detection (appends to existing file)
 mise generate tool-stub ./bin/rg \
-  --platform-url darwin-arm64:https://github.com/BurntSushi/ripgrep/releases/download/14.0.3/ripgrep-14.0.3-aarch64-apple-darwin.tar.gz
+  --platform-url https://github.com/BurntSushi/ripgrep/releases/download/14.0.3/ripgrep-14.0.3-aarch64-apple-darwin.tar.gz
 
-# Add Windows support (appends to existing file)
+# Add Windows support using auto-detection (appends to existing file)
 mise generate tool-stub ./bin/rg \
-  --platform-url windows-x64:https://github.com/BurntSushi/ripgrep/releases/download/14.0.3/ripgrep-14.0.3-x86_64-pc-windows-msvc.zip
+  --platform-url https://github.com/BurntSushi/ripgrep/releases/download/14.0.3/ripgrep-14.0.3-x86_64-pc-windows-msvc.zip
 ```
 
 The generator will preserve existing configuration and merge new platforms into the `[platforms]` table. If you specify a platform that already exists, its URL will be updated.
@@ -136,6 +148,7 @@ The generator will preserve existing configuration and merge new platforms into
 - `--version VERSION` - Specify tool version (defaults to "latest"). Cannot be changed for existing stubs.
 - `--bin PATH` - Override auto-detected binary path
 - `--platform-url PLATFORM:URL` - Add platform-specific URL (can be used multiple times)
+- `--platform-url URL` - Add platform-specific URL with auto-detected platform from URL filename
 - `--platform-bin PLATFORM:PATH` - Set platform-specific binary path
 - `--skip-download` - Skip downloading for faster generation (no checksums or binary detection)
 
---FILE---
@@ -99,6 +99,31 @@ assert_contains "cat version-test" 'version = "1.0.0"'
 # Try to change version - should fail
 assert_fail "mise generate tool-stub version-test --version '2.0.0' --url 'https://httpbin.org/status/200' --skip-download"
 
+# Test 14: Test auto-platform detection from URL
+# Use a URL that contains platform information
+assert_succeed "mise generate tool-stub auto-platform-test --platform-url 'https://nodejs.org/dist/v22.17.1/node-v22.17.1-darwin-arm64.tar.gz' --skip-download"
+assert_contains "cat auto-platform-test" "[platforms.macos-arm64]"
+assert_contains "cat auto-platform-test" 'url = "https://nodejs.org/dist/v22.17.1/node-v22.17.1-darwin-arm64.tar.gz"'
+
+# Test 15: Test auto-platform detection with Linux URL
+assert_succeed "mise generate tool-stub linux-auto-test --platform-url 'https://github.com/BurntSushi/ripgrep/releases/download/14.0.3/ripgrep-14.0.3-x86_64-unknown-linux-musl.tar.gz' --skip-download"
+assert_contains "cat linux-auto-test" "[platforms.linux-x64]"
+assert_contains "cat linux-auto-test" 'url = "https://github.com/BurntSushi/ripgrep/releases/download/14.0.3/ripgrep-14.0.3-x86_64-unknown-linux-musl.tar.gz"'
+
+# Test 16: Test mixed explicit and auto-detected platforms
+# First add with explicit platform
+assert_succeed "mise generate tool-stub mixed-test --platform-url 'linux-x64:https://httpbin.org/status/200' --skip-download"
+assert_contains "cat mixed-test" "[platforms.linux-x64]"
+
+# Then add with auto-detected platform
+assert_succeed "mise generate tool-stub mixed-test --platform-url 'https://nodejs.org/dist/v22.17.1/node-v22.17.1-darwin-arm64.tar.gz' --skip-download"
+# Should have both platforms
+assert_contains "cat mixed-test" "[platforms.linux-x64]"
+assert_contains "cat mixed-test" "[platforms.macos-arm64]"
+
+# Test 17: Test error when platform cannot be auto-detected
+assert_fail "mise generate tool-stub bad-auto-test --platform-url 'https://example.com/generic-tool.tar.gz' --skip-download"
+
 echo "All tool-stub generation tests passed!"
 
 #!/usr/bin/env bash
---FILE---
@@ -373,16 +373,16 @@ cmd generate subcommand_required=#true help="[experimental] Generate files for v
     }
     cmd tool-stub help="[experimental] Generate a tool stub for HTTP-based tools" {
         long_help "[experimental] Generate a tool stub for HTTP-based tools\n\nThis command generates tool stubs that can automatically download and execute\ntools from HTTP URLs. It can detect checksums, file sizes, and binary paths\nautomatically by downloading and analyzing the tool.\n\nWhen generating stubs with platform-specific URLs, the command will append new\nplatforms to existing stub files rather than overwriting them. This allows you\nto incrementally build cross-platform tool stubs."
-        after_long_help "Examples:\n\n    Generate a tool stub for a single URL:\n    $ mise generate tool-stub ./bin/gh --url \"https://github.com/cli/cli/releases/download/v2.336.0/gh_2.336.0_linux_amd64.tar.gz\"\n\n    Generate a tool stub with platform-specific URLs:\n    $ mise generate tool-stub ./bin/rg \\\n        --platform-url linux-x64:https://github.com/BurntSushi/ripgrep/releases/download/14.0.3/ripgrep-14.0.3-x86_64-unknown-linux-musl.tar.gz \\\n        --platform-url darwin-arm64:https://github.com/BurntSushi/ripgrep/releases/download/14.0.3/ripgrep-14.0.3-aarch64-apple-darwin.tar.gz\n\n    Append additional platforms to an existing stub:\n    $ mise generate tool-stub ./bin/rg \\\n        --platform-url linux-x64:https://example.com/rg-linux.tar.gz\n    $ mise generate tool-stub ./bin/rg \\\n        --platform-url darwin-arm64:https://example.com/rg-darwin.tar.gz\n    # The stub now contains both platforms\n\n    Generate with platform-specific binary paths:\n    $ mise generate tool-stub ./bin/tool \\\n        --platform-url linux-x64:https://example.com/tool-linux.tar.gz \\\n        --platform-url windows-x64:https://example.com/tool-windows.zip \\\n        --platform-bin windows-x64:tool.exe\n\n    Generate without downloading (faster):\n    $ mise generate tool-stub ./bin/tool --url \"https://example.com/tool.tar.gz\" --skip-download\n"
+        after_long_help "Examples:\n\n    Generate a tool stub for a single URL:\n    $ mise generate tool-stub ./bin/gh --url \"https://github.com/cli/cli/releases/download/v2.336.0/gh_2.336.0_linux_amd64.tar.gz\"\n\n    Generate a tool stub with platform-specific URLs:\n    $ mise generate tool-stub ./bin/rg \\\n        --platform-url linux-x64:https://github.com/BurntSushi/ripgrep/releases/download/14.0.3/ripgrep-14.0.3-x86_64-unknown-linux-musl.tar.gz \\\n        --platform-url darwin-arm64:https://github.com/BurntSushi/ripgrep/releases/download/14.0.3/ripgrep-14.0.3-aarch64-apple-darwin.tar.gz\n\n    Append additional platforms to an existing stub:\n    $ mise generate tool-stub ./bin/rg \\\n        --platform-url linux-x64:https://example.com/rg-linux.tar.gz\n    $ mise generate tool-stub ./bin/rg \\\n        --platform-url darwin-arm64:https://example.com/rg-darwin.tar.gz\n    # The stub now contains both platforms\n\n    Use auto-detection for platform from URL:\n    $ mise generate tool-stub ./bin/node \\\n        --platform-url https://nodejs.org/dist/v22.17.1/node-v22.17.1-darwin-arm64.tar.gz\n    # Platform 'macos-arm64' will be auto-detected from the URL\n\n    Generate with platform-specific binary paths:\n    $ mise generate tool-stub ./bin/tool \\\n        --platform-url linux-x64:https://example.com/tool-linux.tar.gz \\\n        --platform-url windows-x64:https://example.com/tool-windows.zip \\\n        --platform-bin windows-x64:tool.exe\n\n    Generate without downloading (faster):\n    $ mise generate tool-stub ./bin/tool --url \"https://example.com/tool.tar.gz\" --skip-download\n"
         flag --version help="Version of the tool" {
             arg <VERSION>
         }
         flag "-u --url" help="URL for downloading the tool" {
             long_help "URL for downloading the tool\n\nExample: https://github.com/owner/repo/releases/download/v2.0.0/tool-linux-x64.tar.gz"
             arg <URL>
         }
-        flag --platform-url help="Platform-specific URLs in the format platform:url" var=#true {
-            long_help "Platform-specific URLs in the format platform:url\n\nWhen the output file already exists, new platforms will be appended to the existing platforms table. Existing platform URLs will be updated if specified again.\n\nExamples: --platform-url linux-x64:https://... --platform-url darwin-arm64:https://..."
+        flag --platform-url help="Platform-specific URLs in the format platform:url or just url (auto-detect platform)" var=#true {
+            long_help "Platform-specific URLs in the format platform:url or just url (auto-detect platform)\n\nWhen the output file already exists, new platforms will be appended to the existing platforms table. Existing platform URLs will be updated if specified again.\n\nIf only a URL is provided (without platform:), the platform will be automatically detected from the URL filename.\n\nExamples: --platform-url linux-x64:https://... --platform-url https://nodejs.org/dist/v22.17.1/node-v22.17.1-darwin-arm64.tar.gz"
             arg <PLATFORM_URL>
         }
         flag --platform-bin help="Platform-specific binary paths in the format platform:path" var=#true {
---FILE---
@@ -60,6 +60,34 @@ impl AssetLibc {
     }
 }
 
+/// Detected platform information from a URL
+#[derive(Debug, Clone)]
+pub struct DetectedPlatform {
+    pub os: AssetOs,
+    pub arch: AssetArch,
+    pub libc: Option<AssetLibc>,
+}
+
+impl DetectedPlatform {
+    /// Convert to mise's platform string format (e.g., "linux-x64", "macos-arm64")
+    pub fn to_platform_string(&self) -> String {
+        let os_str = match self.os {
+            AssetOs::Linux => "linux",
+            AssetOs::Macos => "macos",
+            AssetOs::Windows => "windows",
+        };
+
+        let arch_str = match self.arch {
+            AssetArch::X64 => "x64",
+            AssetArch::Arm64 => "arm64",
+            AssetArch::X86 => "x86",
+            AssetArch::Arm => "arm",
+        };
+
+        format!("{}-{}", os_str, arch_str)
+    }
+}
+
 static OS_PATTERNS: LazyLock<Vec<(AssetOs, Regex)>> = LazyLock::new(|| {
     vec![
         (
@@ -273,6 +301,53 @@ impl AssetPicker {
     }
 }
 
+/// Detects platform information from a URL
+pub fn detect_platform_from_url(url: &str) -> Option<DetectedPlatform> {
+    let mut detected_os = None;
+    let mut detected_arch = None;
+    let mut detected_libc = None;
+
+    // Extract filename from URL for analysis
+    let filename = url.split('/').last().unwrap_or(url);
+
+    // Try to detect OS
+    for (os, pattern) in PLATFORM_PATTERNS.os_patterns.iter() {
+        if pattern.is_match(filename) {
+            detected_os = Some(*os);
+            break;
+        }
+    }
+
+    // Try to detect architecture
+    for (arch, pattern) in PLATFORM_PATTERNS.arch_patterns.iter() {
+        if pattern.is_match(filename) {
+            detected_arch = Some(*arch);
+            break;
+        }
+    }
+
+    // Try to detect libc (only relevant for Linux)
+    if detected_os == Some(AssetOs::Linux) {
+        for (libc, pattern) in PLATFORM_PATTERNS.libc_patterns.iter() {
+            if pattern.is_match(filename) {
+                detected_libc = Some(*libc);
+                break;
+            }
+        }
+    }
+
+    // Return detected platform if we have at least OS and architecture
+    if let (Some(os), Some(arch)) = (detected_os, detected_arch) {
+        Some(DetectedPlatform {
+            os,
+            arch,
+            libc: detected_libc,
+        })
+    } else {
+        None
+    }
+}
+
 #[cfg(test)]
 mod tests {
     use super::*;
@@ -384,6 +459,61 @@ mod tests {
         );
     }
 
+    #[test]
+    fn test_platform_detection_from_url() {
+        // Test Node.js URL
+        let url = "https://nodejs.org/dist/v22.17.1/node-v22.17.1-darwin-arm64.tar.gz";
+        let platform = detect_platform_from_url(url).unwrap();
+        assert_eq!(platform.os, AssetOs::Macos);
+        assert_eq!(platform.arch, AssetArch::Arm64);
+        assert_eq!(platform.to_platform_string(), "macos-arm64");
+
+        // Test Linux x64 URL
+        let url = "https://github.com/BurntSushi/ripgrep/releases/download/14.0.3/ripgrep-14.0.3-x86_64-unknown-linux-musl.tar.gz";
+        let platform = detect_platform_from_url(url).unwrap();
+        assert_eq!(platform.os, AssetOs::Linux);
+        assert_eq!(platform.arch, AssetArch::X64);
+        assert_eq!(platform.libc, Some(AssetLibc::Musl));
+        assert_eq!(platform.to_platform_string(), "linux-x64");
+
+        // Test Windows URL
+        let url =
+            "https://github.com/cli/cli/releases/download/v2.336.0/gh_2.336.0_windows_amd64.zip";
+        let platform = detect_platform_from_url(url).unwrap();
+        assert_eq!(platform.os, AssetOs::Windows);
+        assert_eq!(platform.arch, AssetArch::X64);
+        assert_eq!(platform.to_platform_string(), "windows-x64");
+
+        // Test URL without platform info
+        let url = "https://example.com/generic-tool.tar.gz";
+        let platform = detect_platform_from_url(url);
+        assert!(platform.is_none());
+    }
+
+    #[test]
+    fn test_platform_string_conversion() {
+        let platform = DetectedPlatform {
+            os: AssetOs::Linux,
+            arch: AssetArch::X64,
+            libc: Some(AssetLibc::Gnu),
+        };
+        assert_eq!(platform.to_platform_string(), "linux-x64");
+
+        let platform = DetectedPlatform {
+            os: AssetOs::Macos,
+            arch: AssetArch::Arm64,
+            libc: None,
+        };
+        assert_eq!(platform.to_platform_string(), "macos-arm64");
+
+        let platform = DetectedPlatform {
+            os: AssetOs::Windows,
+            arch: AssetArch::X86,
+            libc: None,
+        };
+        assert_eq!(platform.to_platform_string(), "windows-x86");
+    }
+
     #[test]
     fn test_ripgrep_real_assets() {
         // Real ripgrep assets from the example
@@ -424,4 +554,39 @@ mod tests {
         let picked = picker.pick_best_asset(&ripgrep_assets).unwrap();
         assert_eq!(picked, "ripgrep-14.1.1-aarch64-apple-darwin.tar.gz");
     }
+
+    #[test]
+    fn test_various_url_formats() {
+        // Test different URL formats to ensure robustness
+        let test_cases = vec![
+            (
+                "https://releases.example.com/tool-v1.0.0-linux-amd64.tar.gz",
+                "linux-x64",
+            ),
+            (
+                "https://github.com/owner/repo/releases/download/v1.0.0/tool_darwin_arm64.zip",
+                "macos-arm64",
+            ),
+            (
+                "https://example.com/downloads/tool-windows-x86_64.exe",
+                "windows-x64",
+            ),
+            (
+                "https://cdn.example.com/tool.1.0.0.linux.x86_64.tar.xz",
+                "linux-x64",
+            ),
+            ("tool-macos-aarch64.tar.gz", "macos-arm64"),
+        ];
+
+        for (url, expected_platform) in test_cases {
+            let platform = detect_platform_from_url(url)
+                .unwrap_or_else(|| panic!("Failed to detect platform from URL: {}", url));
+            assert_eq!(
+                platform.to_platform_string(),
+                expected_platform,
+                "URL: {}",
+                url
+            );
+        }
+    }
 }
---FILE---
@@ -36,7 +36,7 @@ use std::sync::LazyLock as Lazy;
 
 pub mod aqua;
 pub mod asdf;
-mod asset_detector;
+pub mod asset_detector;
 pub mod backend_type;
 pub mod cargo;
 pub mod dotnet;
---FILE---
@@ -1,4 +1,5 @@
 use crate::Result;
+use crate::backend::asset_detector::detect_platform_from_url;
 use crate::backend::static_helpers::get_filename_from_url;
 use crate::config::Settings;
 use crate::file::{self, TarFormat, TarOptions};
@@ -38,12 +39,17 @@ pub struct ToolStub {
     #[clap(long, short)]
     pub url: Option<String>,
 
-    /// Platform-specific URLs in the format platform:url
+    /// Platform-specific URLs in the format platform:url or just url (auto-detect platform)
     ///
     /// When the output file already exists, new platforms will be appended to the existing
     /// platforms table. Existing platform URLs will be updated if specified again.
     ///
-    /// Examples: --platform-url linux-x64:https://... --platform-url darwin-arm64:https://...
+    /// If only a URL is provided (without platform:), the platform will be automatically
+    /// detected from the URL filename.
+    ///
+    /// Examples:
+    /// --platform-url linux-x64:https://...
+    /// --platform-url https://nodejs.org/dist/v22.17.1/node-v22.17.1-darwin-arm64.tar.gz
     #[clap(long)]
     pub platform_url: Vec<String>,
 
@@ -211,18 +217,35 @@ impl ToolStub {
     }
 
     fn parse_platform_spec(&self, spec: &str) -> Result<(String, String)> {
-        let parts: Vec<&str> = spec.splitn(2, ':').collect();
-        if parts.len() != 2 {
-            bail!(
-                "Platform spec must be in format 'platform:url', got: {}",
-                spec
-            );
-        }
-
-        let platform = parts[0].to_string();
-        let url = parts[1].to_string();
+        // Check if this is a URL first (auto-detect case)
+        if spec.starts_with("http://") || spec.starts_with("https://") {
+            // Format: url (auto-detect platform)
+            let url = spec.to_string();
+
+            if let Some(detected_platform) = detect_platform_from_url(&url) {
+                let platform = detected_platform.to_platform_string();
+                miseprintln!("Auto-detected platform '{}' from URL: {}", platform, url);
+                Ok((platform, url))
+            } else {
+                bail!(
+                    "Could not auto-detect platform from URL: {}. Please specify explicitly using 'platform:url' format.",
+                    url
+                );
+            }
+        } else {
+            // Format: platform:url
+            let parts: Vec<&str> = spec.splitn(2, ':').collect();
+            if parts.len() != 2 {
+                bail!(
+                    "Platform spec must be in format 'platform:url' or just 'url' (for auto-detection). Got: {}",
+                    spec
+                );
+            }
 
-        Ok((platform, url))
+            let platform = parts[0].to_string();
+            let url = parts[1].to_string();
+            Ok((platform, url))
+        }
     }
 
     fn parse_platform_bin_spec(&self, spec: &str) -> Result<(String, String)> {
@@ -422,6 +445,11 @@ static AFTER_LONG_HELP: &str = color_print::cstr!(
         --platform-url darwin-arm64:https://example.com/rg-darwin.tar.gz</bold>
     # The stub now contains both platforms
 
+    Use auto-detection for platform from URL:
+    $ <bold>mise generate tool-stub ./bin/node \
+        --platform-url https://nodejs.org/dist/v22.17.1/node-v22.17.1-darwin-arm64.tar.gz</bold>
+    # Platform 'macos-arm64' will be auto-detected from the URL
+
     Generate with platform-specific binary paths:
     $ <bold>mise generate tool-stub ./bin/tool \
         --platform-url linux-x64:https://example.com/tool-linux.tar.gz \
---FILE---
@@ -124,6 +124,14 @@ assert_contains "cat mixed-test" "[platforms.macos-arm64]"
 # Test 17: Test error when platform cannot be auto-detected
 assert_fail "mise generate tool-stub bad-auto-test --platform-url 'https://example.com/generic-tool.tar.gz' --skip-download"
 
+# Test 18: Test auto-detection with URL query parameters
+assert_succeed "mise generate tool-stub query-param-test --platform-url 'https://releases.example.com/tool-linux-x64.tar.gz?token=abc123&version=1.0' --skip-download"
+assert_contains "cat query-param-test" "[platforms.linux-x64]"
+
+# Test 19: Test auto-detection with URL fragments
+assert_succeed "mise generate tool-stub fragment-test --platform-url 'https://cdn.example.com/releases/tool-darwin-arm64.zip#main' --skip-download"
+assert_contains "cat fragment-test" "[platforms.macos-arm64]"
+
 echo "All tool-stub generation tests passed!"
 
 #!/usr/bin/env bash
---FILE---
@@ -65,6 +65,7 @@ impl AssetLibc {
 pub struct DetectedPlatform {
     pub os: AssetOs,
     pub arch: AssetArch,
+    #[allow(unused)]
     pub libc: Option<AssetLibc>,
 }
 
@@ -302,25 +303,34 @@ impl AssetPicker {
 }
 
 /// Detects platform information from a URL
-pub fn detect_platform_from_url(url: &str) -> Option<DetectedPlatform> {
+pub fn detect_platform_from_url(url_str: &str) -> Option<DetectedPlatform> {
     let mut detected_os = None;
     let mut detected_arch = None;
     let mut detected_libc = None;
 
-    // Extract filename from URL for analysis
-    let filename = url.split('/').last().unwrap_or(url);
+    // Extract filename from URL for analysis using proper URL parsing
+    let filename = if let Ok(url) = url::Url::parse(url_str) {
+        // Use proper URL parsing to get the path and extract filename
+        url.path_segments()
+            .and_then(|segments| segments.last())
+            .map(|s| s.to_string())
+            .unwrap_or_else(|| url_str.to_string())
+    } else {
+        // Fallback to simple parsing for non-URL strings or malformed URLs
+        url_str.split('/').last().unwrap_or(url_str).to_string()
+    };
 
     // Try to detect OS
     for (os, pattern) in PLATFORM_PATTERNS.os_patterns.iter() {
-        if pattern.is_match(filename) {
+        if pattern.is_match(&filename) {
             detected_os = Some(*os);
             break;
         }
     }
 
     // Try to detect architecture
     for (arch, pattern) in PLATFORM_PATTERNS.arch_patterns.iter() {
-        if pattern.is_match(filename) {
+        if pattern.is_match(&filename) {
             detected_arch = Some(*arch);
             break;
         }
@@ -329,7 +339,7 @@ pub fn detect_platform_from_url(url: &str) -> Option<DetectedPlatform> {
     // Try to detect libc (only relevant for Linux)
     if detected_os == Some(AssetOs::Linux) {
         for (libc, pattern) in PLATFORM_PATTERNS.libc_patterns.iter() {
-            if pattern.is_match(filename) {
+            if pattern.is_match(&filename) {
                 detected_libc = Some(*libc);
                 break;
             }
@@ -484,10 +494,31 @@ mod tests {
         assert_eq!(platform.arch, AssetArch::X64);
         assert_eq!(platform.to_platform_string(), "windows-x64");
 
+        // Test URL with query parameters
+        let url = "https://releases.example.com/tool-linux-x64.tar.gz?token=abc123&version=1.0";
+        let platform = detect_platform_from_url(url).unwrap();
+        assert_eq!(platform.os, AssetOs::Linux);
+        assert_eq!(platform.arch, AssetArch::X64);
+        assert_eq!(platform.to_platform_string(), "linux-x64");
+
+        // Test URL with fragment
+        let url = "https://cdn.example.com/releases/tool-darwin-arm64.zip#main";
+        let platform = detect_platform_from_url(url).unwrap();
+        assert_eq!(platform.os, AssetOs::Macos);
+        assert_eq!(platform.arch, AssetArch::Arm64);
+        assert_eq!(platform.to_platform_string(), "macos-arm64");
+
         // Test URL without platform info
         let url = "https://example.com/generic-tool.tar.gz";
         let platform = detect_platform_from_url(url);
         assert!(platform.is_none());
+
+        // Test malformed URL (should still work with fallback)
+        let filename = "tool-windows-x86_64.exe";
+        let platform = detect_platform_from_url(filename).unwrap();
+        assert_eq!(platform.os, AssetOs::Windows);
+        assert_eq!(platform.arch, AssetArch::X64);
+        assert_eq!(platform.to_platform_string(), "windows-x64");
     }
 
     #[test]
@@ -576,6 +607,20 @@ mod tests {
                 "linux-x64",
             ),
             ("tool-macos-aarch64.tar.gz", "macos-arm64"),
+            // Test URLs with query parameters and fragments
+            (
+                "https://releases.example.com/tool-linux-arm64.tar.gz?token=abc123&version=1.0",
+                "linux-arm64",
+            ),
+            (
+                "https://releases.example.com/tool-darwin-x64.zip?v=1.0&format=zip#download",
+                "macos-x64",
+            ),
+            // Test encoded URLs
+            (
+                "https://example.com/path%20with%20spaces/tool-windows-amd64.exe",
+                "windows-x64",
+            ),
         ];
 
         for (url, expected_platform) in test_cases {
---FILE---
@@ -85,7 +85,7 @@ impl DetectedPlatform {
             AssetArch::Arm => "arm",
         };
 
-        format!("{}-{}", os_str, arch_str)
+        format!("{os_str}-{arch_str}")
     }
 }
 
@@ -312,12 +312,12 @@ pub fn detect_platform_from_url(url_str: &str) -> Option<DetectedPlatform> {
     let filename = if let Ok(url) = url::Url::parse(url_str) {
         // Use proper URL parsing to get the path and extract filename
         url.path_segments()
-            .and_then(|segments| segments.last())
+            .and_then(|mut segments| segments.next_back())
             .map(|s| s.to_string())
             .unwrap_or_else(|| url_str.to_string())
     } else {
         // Fallback to simple parsing for non-URL strings or malformed URLs
-        url_str.split('/').last().unwrap_or(url_str).to_string()
+        url_str.split('/').next_back().unwrap_or(url_str).to_string()
     };
 
     // Try to detect OS
@@ -625,12 +625,11 @@ mod tests {
 
         for (url, expected_platform) in test_cases {
             let platform = detect_platform_from_url(url)
-                .unwrap_or_else(|| panic!("Failed to detect platform from URL: {}", url));
+                .unwrap_or_else(|| panic!("Failed to detect platform from URL: {url}"));
             assert_eq!(
                 platform.to_platform_string(),
                 expected_platform,
-                "URL: {}",
-                url
+                "URL: {url}"
             );
         }
     }
---FILE---
@@ -1259,7 +1259,8 @@ const completionSpec: Fig.Spec = {
             },
             {
               name: "--platform-url",
-              description: "Platform-specific URLs in the format platform:url",
+              description:
+                "Platform-specific URLs in the format platform:url or just url (auto-detect platform)",
               isRepeatable: true,
               args: {
                 name: "platform_url",
---FILE---
@@ -317,7 +317,11 @@ pub fn detect_platform_from_url(url_str: &str) -> Option<DetectedPlatform> {
             .unwrap_or_else(|| url_str.to_string())
     } else {
         // Fallback to simple parsing for non-URL strings or malformed URLs
-        url_str.split('/').next_back().unwrap_or(url_str).to_string()
+        url_str
+            .split('/')
+            .next_back()
+            .unwrap_or(url_str)
+            .to_string()
     };
 
     // Try to detect OS

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR description lists all key changes and the code implements them: DetectedPlatform struct, platform detection function, URL-first parsing logic, comprehensive tests, and documentation updates.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR description accurately describes the feature implementation and all mentioned components are present in the code with proper functionality including error handling and test coverage.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR description comprehensively documents the feature and the code changes match all described components including the detection logic, parsing modifications, tests, and documentation updates.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
