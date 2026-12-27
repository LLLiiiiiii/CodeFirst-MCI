# PR Annotation: 3152317896

## 📊 PR Metadata

- **PR ID:** 3152317896
- **PR Number:** #470
- **Agent:** Claude Code
- **Task Type:** Feature
- **GitHub URL:** https://github.com/ithacaxyz/porto/pull/470

## 📈 Code Change Statistics

- **Files Changed:** 15
  - Source files: 6
  - Test files: 0
  - Doc files: 0
  - Config files: 9
- **Lines:** +664 / -129 (total churn: 793)
- **File types:** .json:6|.ts:6|.yaml:2|.gitignore:1

---

## 📝 PR Title

```
feat: initial CLI setup
```

## 📄 PR Description (Body)

```
### Summary



Sets up an initial CLI for Porto with the ability to up a merchant account as outlined in https://github.com/ithacaxyz/porto/discussions/469.



### Details



- Added `@porto/cli` package with CLI entry point (`src/cli/index.ts`)

- Implemented `porto create-merchant` command for creating merchant accounts with secp256k1 keys

- Added build configuration using `tsdown` for CLI compilation

- Updated root package.json to include CLI build step and dev command

- Added CLI binary export in main package.json

- Integrated with existing Porto infrastructure (Chains, ServerActions, Key management)



Addresses: https://github.com/ithacaxyz/porto/discussions/469



### Areas Touched



- CLI Package (`src/cli/`)

- Build System (package.json, pnpm-workspace.yaml)

- `porto` Library (`src/`)



🤖 Generated with [Claude Code](https://claude.ai/code)



Co-Authored-By: Claude <noreply@anthropic.com>
```

---

## 📁 Files Changed

.gitignore|package.json|pnpm-lock.yaml|pnpm-workspace.yaml|src/cli/index.ts|src/cli/package.json|src/cli/tsconfig.json|src/cli/tsdown.config.ts|src/package.json|tsconfig.build.json|src/cli/internal/commands.ts|src/cli/internal/context.ts|src/cli/internal/utils.ts|src/tsconfig.json|scripts/utils/exports.ts

---

## 🔧 Code Patches (Full Diffs)

@@ -52,3 +52,5 @@ build
 
 .opencode
 OpenCode.md
+
+.claude
---FILE---
@@ -3,8 +3,9 @@
   "private": true,
   "type": "module",
   "scripts": {
-    "build": "pnpm clean && tsc --project ./tsconfig.build.json",
+    "build": "pnpm clean && tsc --project ./tsconfig.build.json && pnpm build:cli",
     "build:anvil-state": "tsx scripts/build:anvil-state.ts",
+    "build:cli": "tsdown --config ./src/cli/tsdown.config.ts",
     "build:contracts": "tsx scripts/prebuild:contracts.ts && forge build --config-path ./contracts/account/foundry.toml && forge build --config-path ./contracts/demo/foundry.toml && tsx scripts/postbuild:contracts.ts && pnpm wagmi generate",
     "changeset:prepublish": "pnpm build && tsx ./scripts/prepublish.ts",
     "changeset:publish": "pnpm changeset:prepublish && changeset publish",
@@ -20,6 +21,7 @@
     "deps": "pnpx taze -r",
     "dev": "pnpm preconstruct && pnpm --filter playground --filter dialog --filter id dev",
     "dev:anvil": "pnpm preconstruct && ANVIL=true pnpm --filter playground --filter dialog --filter id dev",
+    "dev:cli": "tsx src/cli/index.ts",
     "dev:wagmi": "pnpm preconstruct && pnpm --filter wagmi-example --filter dialog --filter id dev",
     "docs:build": "pnpm --filter docs build",
     "docs:dev": "pnpm --filter docs --filter dialog --filter id dev",
@@ -56,6 +58,7 @@
     "sherif": "1.5.0",
     "simple-git-hooks": "^2.11.1",
     "size-limit": "^11.1.6",
+    "tsdown": "^0.12.8",
     "tsx": "^4.19.4",
     "typed-query-selector": "^2.12.0",
     "typescript": "catalog:",
---FILE---
@@ -208,6 +208,9 @@ importers:
       size-limit:
         specifier: ^11.1.6
         version: 11.2.0
+      tsdown:
+        specifier: ^0.12.8
+        version: 0.12.8(publint@0.2.12)(typescript@5.8.3)
       tsx:
         specifier: ^4.19.4
         version: 4.19.4
@@ -761,7 +764,7 @@ importers:
     devDependencies:
       '@types/bun':
         specifier: latest
-        version: 1.2.15
+        version: 1.2.16
 
   examples/next.js:
     dependencies:
@@ -947,6 +950,15 @@ importers:
         specifier: ^5.0.1
         version: 5.0.5(@types/react@19.1.5)(react@19.1.0)(use-sync-external-store@1.5.0(react@19.1.0))
 
+  src/cli:
+    dependencies:
+      '@clack/prompts':
+        specifier: ~0.11.0
+        version: 0.11.0
+      cac:
+        specifier: ^6
+        version: 6.7.14
+
 packages:
 
   '@1natsu/wait-element@4.1.2':
@@ -1023,6 +1035,10 @@ packages:
     resolution: {integrity: sha512-UnJfnIpc/+JO0/+KRVQNGU+y5taA5vCbwN8+azkX6beii/ZF+enZJSOKo11ZSzGJjlNfJHfQtmQT8H+9TXPG2w==}
     engines: {node: '>=6.9.0'}
 
+  '@babel/generator@7.27.5':
+    resolution: {integrity: sha512-ZGhA37l0e/g2s1Cnzdix0O3aLYm66eF8aufiVteOgnwxgnRP8GoyMj7VWsgWnQbVKXyge7hqrFh2K2TQM6t1Hw==}
+    engines: {node: '>=6.9.0'}
+
   '@babel/helper-compilation-targets@7.27.2':
     resolution: {integrity: sha512-2+1thGUUWWjLTYTHZWK1n8Yga0ijBz1XAhUXcKy81rd5g6yh7hGqMp45v7cadSbEHc9G3OTv45SyneRN3ps4DQ==}
     engines: {node: '>=6.9.0'}
@@ -1062,6 +1078,11 @@ packages:
     engines: {node: '>=6.0.0'}
     hasBin: true
 
+  '@babel/parser@7.27.5':
+    resolution: {integrity: sha512-OsQd175SxWkGlzbny8J3K8TnnDD0N3lrIUtB92xwyRpzaenGZhxDvxN/JgU00U3CDZNj9tPuDJ5H0WS4Nt3vKg==}
+    engines: {node: '>=6.0.0'}
+    hasBin: true
+
   '@babel/plugin-syntax-jsx@7.27.1':
     resolution: {integrity: sha512-y8YTNIeKoyhGd9O0Jiyzyyqk8gdjnumGTQPsz0xOZOQ2RmkVJeZ1vmmfIvFEKqucBG6axJGBZDE/7iI5suUI/w==}
     engines: {node: '>=6.9.0'}
@@ -1106,6 +1127,10 @@ packages:
     resolution: {integrity: sha512-+EzkxvLNfiUeKMgy/3luqfsCWFRXLb7U6wNQTk60tovuckwB15B191tJWvpp4HjiQWdJkCxO3Wbvc6jlk3Xb2Q==}
     engines: {node: '>=6.9.0'}
 
+  '@babel/types@7.27.6':
+    resolution: {integrity: sha512-ETyHEk2VHHvl9b9jZP5IHPavHYk57EhanlRRuae9XCpb/j5bDCbPPMOBfCWhnl/7EDJz0jEMCi/RhccCE8r1+Q==}
+    engines: {node: '>=6.9.0'}
+
   '@bcoe/v8-coverage@1.0.2':
     resolution: {integrity: sha512-6zABk/ECA/QYSCQ1NGiVwwbQerUCZ+TQbp64Q3AgmfNvurHH0j8TtXa1qbShXA6qqkpAj4V5W8pP6mLe1mcMqA==}
     engines: {node: '>=18'}
@@ -1248,6 +1273,12 @@ packages:
   '@clack/core@0.3.5':
     resolution: {integrity: sha512-5cfhQNH+1VQ2xLQlmzXMqUoiaH0lRBq9/CLW9lTyMbuKLC3+xEK01tHVvyut++mLOn5urSHmkm6I0Lg9MaJSTQ==}
 
+  '@clack/core@0.5.0':
+    resolution: {integrity: sha512-p3y0FIOwaYRUPRcMO7+dlmLh8PSRcrjuTndsiA0WAFbWES0mLZlrjVoBRZ9DzkPFJZG6KGkJmoEAY0ZcVWTkow==}
+
+  '@clack/prompts@0.11.0':
+    resolution: {integrity: sha512-pMN5FcrEw9hUkZA4f+zLlzivQSeQf5dRGJjSUbvVYDLvpKCdQx5OaknvKzgbtXOizhP+SJJJjqEbOe55uKKfAw==}
+
   '@clack/prompts@0.7.0':
     resolution: {integrity: sha512-0MhX9/B4iL6Re04jPrttDm+BsP8y6mS7byuv0BvXgdXhbV5PdlsHt55dvNsuBCPZ7xq1oTAOOuotR9NFbQyMSA==}
     bundledDependencies:
@@ -2020,6 +2051,13 @@ packages:
     resolution: {integrity: sha512-oGB+UxlgWcgQkgwo8GcEGwemoTFt3FIO9ababBmaGwXIoBKZ+GTy0pP185beGg7Llih/NSHSV2XAs1lnznocSg==}
     engines: {node: '>= 8'}
 
+  '@oxc-project/runtime@0.72.3':
+    resolution: {integrity: sha512-FtOS+0v7rZcnjXzYTTqv1vu/KDptD1UztFgoZkYBGe/6TcNFm+SP/jQoLvzau1SPir95WgDOBOUm2Gmsm+bQag==}
+    engines: {node: '>=6.9.0'}
+
+  '@oxc-project/types@0.72.3':
+    resolution: {integrity: sha512-CfAC4wrmMkUoISpQkFAIfMVvlPfQV3xg7ZlcqPXPOIMQhdKIId44G8W0mCPgtpWdFFAyJ+SFtiM+9vbyCkoVng==}
+
   '@oxc-resolver/binding-darwin-arm64@9.0.2':
     resolution: {integrity: sha512-MVyRgP2gzJJtAowjG/cHN3VQXwNLWnY+FpOEsyvDepJki1SdAX/8XDijM1yN6ESD1kr9uhBKjGelC6h3qtT+rA==}
     cpu: [arm64]
@@ -2118,6 +2156,10 @@ packages:
     engines: {node: '>=18'}
     hasBin: true
 
+  '@quansync/fs@0.1.3':
+    resolution: {integrity: sha512-G0OnZbMWEs5LhDyqy2UL17vGhSVHkQIfVojMtEWVenvj0V5S84VBgy86kJIuNsGDp2p7sTKlpSIpBUWdC35OKg==}
+    engines: {node: '>=20.0.0'}
+
   '@radix-ui/colors@3.0.0':
     resolution: {integrity: sha512-FUOsGBkHrYJwCSEtWRCIfQbZG7q1e6DgxCIOe1SUQzDe/7rXXeA47s8yCn6fuTNQAj1Zq4oTFi9Yjp3wzElcxg==}
 
@@ -2840,6 +2882,69 @@ packages:
   '@reown/appkit@1.7.3':
     resolution: {integrity: sha512-aA/UIwi/dVzxEB62xlw3qxHa3RK1YcPMjNxoGj/fHNCqL2qWmbcOXT7coCUa9RG7/Bh26FZ3vdVT2v71j6hebQ==}
 
+  '@rolldown/binding-darwin-arm64@1.0.0-beta.15':
+    resolution: {integrity: sha512-YInZppDBLp5DadbJZGc7xBfDrMCSj3P6i2rPlvOCMlvjBQxJi2kX8Jquh+LufsWUiHD3JsvvH5EuUUc/tF5fkA==}
+    cpu: [arm64]
+    os: [darwin]
+
+  '@rolldown/binding-darwin-x64@1.0.0-beta.15':
+    resolution: {integrity: sha512-Zwv8KHU/XdVwLseHG6slJ0FAFklPpiO0sjNvhrcMp1X3F2ajPzUdIO8Cnu3KLmX1GWVSvu6q1kyARLUqPvlh7Q==}
+    cpu: [x64]
+    os: [darwin]
+
+  '@rolldown/binding-freebsd-x64@1.0.0-beta.15':
+    resolution: {integrity: sha512-FwhNC23Fz9ldHW1/rX4QaoQe4kyOybCgxO9eglue3cbb3ol28KWpQl3xJfvXc9+O6PDefAs4oFBCbtTh8seiUw==}
+    cpu: [x64]
+    os: [freebsd]
+
+  '@rolldown/binding-linux-arm-gnueabihf@1.0.0-beta.15':
+    resolution: {integrity: sha512-E60pNliWl4j7EFEVX2oeJZ5VzR+NG6fvDJoqfqRfCl8wtKIf9E1WPWVQIrT+zkz+Fhc5op8g7h25z6rtxsDy9g==}
+    cpu: [arm]
+    os: [linux]
+
+  '@rolldown/binding-linux-arm64-gnu@1.0.0-beta.15':
+    resolution: {integrity: sha512-d+qo1LZ/a3EcQW08byIIZy0PBthmG/7dr69pifmNIet/azWR8jbceQaRFFczVc/NwVV3fsZDCmjG8mgJzsNEAg==}
+    cpu: [arm64]
+    os: [linux]
+
+  '@rolldown/binding-linux-arm64-musl@1.0.0-beta.15':
+    resolution: {integrity: sha512-P1hbtYF+5ftJI2Ergs4iARbAk6Xd6WnTQb3CF9kjN3KfJTsRYdo5/fvU8Lz/gzhZVvkCXXH3NxDd9308UBO8cw==}
+    cpu: [arm64]
+    os: [linux]
+
+  '@rolldown/binding-linux-x64-gnu@1.0.0-beta.15':
+    resolution: {integrity: sha512-Q9NM9uMFN9cjcrW7gd9U087B5WzkEj9dQQHOgoENZSy+vYJYS2fINCIG40ljEVC6jXmVrJgUhJKv7elRZM1nng==}
+    cpu: [x64]
+    os: [linux]
+
+  '@rolldown/binding-linux-x64-musl@1.0.0-beta.15':
+    resolution: {integrity: sha512-1tuCWuR8gx9PyW2pxAx2ZqnOnwhoY6NWBVP6ZmrjCKQ16NclYc61BzegFXSdugCy8w1QpBPT8/c5oh2W4E5aeA==}
+    cpu: [x64]
+    os: [linux]
+
+  '@rolldown/binding-wasm32-wasi@1.0.0-beta.15':
+    resolution: {integrity: sha512-zrSeYrpTf27hRxMLh0qpkCoWgzRKG8EyR6o09Zt9xkqCOeE5tEK/S3jV1Nii9WSqVCWFRA+OYxKzMNoykV590g==}
+    engines: {node: '>=14.21.3'}
+    cpu: [wasm32]
+
+  '@rolldown/binding-win32-arm64-msvc@1.0.0-beta.15':
+    resolution: {integrity: sha512-diR41DsMUnkvb9hvW8vuIrA0WaacAN1fu6lPseXhYifAOZN6kvxEwKn7Xib8i0zjdrYErLv7GNSQ48W+xiNOnA==}
+    cpu: [arm64]
+    os: [win32]
+
+  '@rolldown/binding-win32-ia32-msvc@1.0.0-beta.15':
+    resolution: {integrity: sha512-oCbbcDC3Lk8YgdxCkG23UqVrvXVvllIBgmmwq89bhq5okPP899OI/P+oTTDsUTbhljzNq1pH8a+mR6YBxAFfvw==}
+    cpu: [ia32]
+    os: [win32]
+
+  '@rolldown/binding-win32-x64-msvc@1.0.0-beta.15':
+    resolution: {integrity: sha512-w5hVsOv3dzKo10wAXizmnDvUo1yasn/ps+mcn9H9TiJ/GeRE5/15Y6hG6vUQYRQNLVbYRHUt2qG0MyOoasPcHg==}
+    cpu: [x64]
+    os: [win32]
+
+  '@rolldown/pluginutils@1.0.0-beta.15':
+    resolution: {integrity: sha512-lvFtIbidq5EqyAAeiVk41ZNjGRgUoGRBIuqpe1VRJ7R8Av7TLAgGWAwGlHNhO7MFkl7MNRX350CsTtIWIYkNIQ==}
+
   '@rolldown/pluginutils@1.0.0-beta.9':
     resolution: {integrity: sha512-e9MeMtVWo186sgvFFJOPGy7/d2j2mZhLJIdVW0C/xDluuOvymEATqz6zKsP0ZmXGzQtqlyjz5sC1sYQUoJG98w==}
 
@@ -3536,8 +3641,8 @@ packages:
   '@types/babel__traverse@7.20.7':
     resolution: {integrity: sha512-dkO5fhS7+/oos4ciWxyEyjWe48zmG6wbCheo/G2ZnHx4fs3EU6YC6UM8rk56gAjNJ9P3MTH2jo5jb92/K6wbng==}
 
-  '@types/bun@1.2.15':
-    resolution: {integrity: sha512-U1ljPdBEphF0nw1MIk0hI7kPg7dFdPyM7EenHsp6W5loNHl7zqy6JQf/RKCgnUn2KDzUpkBwHPnEJEjII594bA==}
+  '@types/bun@1.2.16':
+    resolution: {integrity: sha512-1aCZJ/6nSiViw339RsaNhkNoEloLaPzZhxMOYEa7OzRzO41IGg5n/7I43/ZIAW/c+Q6cT12Vf7fOZOoVIzb5BQ==}
 
   '@types/chrome@0.0.280':
     resolution: {integrity: sha512-AotSmZrL9bcZDDmSI1D9dE7PGbhOur5L0cKxXd7IqbVizQWCY4gcvupPUVsQ4FfDj3V2tt/iOpomT9EY0s+w1g==}
@@ -4080,6 +4185,10 @@ packages:
     resolution: {integrity: sha512-0qWUglt9JEqLFr3w1I1pbrChn1grhaiAR2ocX1PP/flRmxgtwTzPFFFnfIlD6aMOLQZgSuCRlidD70lvx8yhzg==}
     engines: {node: '>=14'}
 
+  ansis@4.1.0:
+    resolution: {integrity: sha512-BGcItUBWSMRgOCe+SVZJ+S7yTRG0eGt9cXAHev72yuGcY23hnLA7Bky5L/xLyPINoSN95geovfBkqoTlNZYa7w==}
+    engines: {node: '>=14'}
+
   any-promise@1.3.0:
     resolution: {integrity: sha512-7UvmKalWRt1wgjL1RrGxoSJW/0QZFIegpeGvZG9kjp8vrRu55XTHbwnqq2GpXm9uLbcuhxm3IqX9OB4MZR1b2A==}
 
@@ -4119,6 +4228,10 @@ packages:
     resolution: {integrity: sha512-Izi8RQcffqCeNVgFigKli1ssklIbpHnCYc6AknXGYoB6grJqyeby7jv12JUQgmTAnIDnbck1uxksT4dzN3PWBA==}
     engines: {node: '>=12'}
 
+  ast-kit@2.1.0:
+    resolution: {integrity: sha512-ROM2LlXbZBZVk97crfw8PGDOBzzsJvN2uJCmwswvPUNyfH14eg90mSN3xNqsri1JS1G9cz0VzeDUhxJkTrr4Ew==}
+    engines: {node: '>=20.18.0'}
+
   ast-types@0.13.4:
     resolution: {integrity: sha512-x1FCFnFifvYDDzTaLII71vG5uvDwgtmDTEVWAxrgeiR8VjMONcCXJx7E+USjDtHlwFmt9MysbqgF9b9Vjr6w+w==}
     engines: {node: '>=4'}
@@ -4239,6 +4352,9 @@ packages:
     resolution: {integrity: sha512-Ceh+7ox5qe7LJuLHoY0feh3pHuUDHAcRUeyL2VYghZwfpkNIy/+8Ocg0a3UuSoYzavmylwuLWQOf3hl0jjMMIw==}
     engines: {node: '>=8'}
 
+  birpc@2.4.0:
+    resolution: {integrity: sha512-5IdNxTyhXHv2UlgnPHQ0h+5ypVmkrYHzL8QT+DwFZ//2N/oNV8Ch+BCRmTJ3x6/z9Axo/cXYBc9eprsUVK/Jsg==}
+
   bl@5.1.0:
     resolution: {integrity: sha512-tv1ZJHLfTDnXE6tMHv73YgSJaWR2AFuPwMntBe7XL/GBFHnT0CLnsHMogfk5+GzCDC5ZWarSCYaIGATZt9dNsQ==}
 
@@ -4299,8 +4415,8 @@ packages:
     resolution: {integrity: sha512-WDtdLmJvAuNNPzByAYpRo2rF1Mmradw6gvWsQKf63476DDXmomT9zUiGypLcG4ibIM67vhAj8jJRdbmEws2Aqw==}
     engines: {node: '>=6.14.2'}
 
-  bun-types@1.2.15:
-    resolution: {integrity: sha512-NarRIaS+iOaQU1JPfyKhZm4AsUOrwUOqRNHY0XxI8GI8jYxiLXLcdjYMG9UKS+fwWasc1uw1htV9AX24dD+p4w==}
+  bun-types@1.2.16:
+    resolution: {integrity: sha512-ciXLrHV4PXax9vHvUrkvun9VPVGOVwbbbBF/Ev1cXz12lyEZMoJpIJABOfPcN9gDJRaiKF9MVbSygLg4NXu3/A==}
 
   bundle-name@3.0.0:
     resolution: {integrity: sha512-PKA4BeSvBpQKQ8iPOGCSiell+N8P+Tf1DlwqmYhpe2gAhKPHn8EYOxVT+ShuGmhg8lN8XiSlS80yiExKXrURlw==}
@@ -5048,6 +5164,10 @@ packages:
     resolution: {integrity: sha512-PJWHUb1RFevKCwaFA9RlG5tCd+FO5iRh9A8HEtkmBH2Li03iJriB6m6JIN4rGz3K3JLawI7/veA1xzRKP6ISBw==}
     engines: {node: '>=0.3.1'}
 
+  diff@8.0.2:
+    resolution: {integrity: sha512-sSuxWU5j5SR9QQji/o2qMvqRNYRDOcBTgsJ/DeCf4iSN4gW+gNMXM7wFIP+fdXZxoNiAnHUTGjCr+TSWXdRDKg==}
+    engines: {node: '>=0.3.1'}
+
   dijkstrajs@1.0.3:
     resolution: {integrity: sha512-qiSlmBq9+BCdCA/L46dw8Uy93mloxsPSbwnm5yrKn2vMPiy8KyAskTF6zuV/j5BMsmOGZDPs7KjU+mjb670kfA==}
 
@@ -5101,6 +5221,15 @@ packages:
     resolution: {integrity: sha512-IrPdXQsk2BbzvCBGBOTmmSH5SodmqZNt4ERAZDmW4CT+tL8VtvinqywuANaFu4bOMWki16nqf0e4oC0QIaDr/g==}
     engines: {node: '>=10'}
 
+  dts-resolver@2.1.1:
+    resolution: {integrity: sha512-3BiGFhB6mj5Kv+W2vdJseQUYW+SKVzAFJL6YNP6ursbrwy1fXHRotfHi3xLNxe4wZl/K8qbAFeCDjZLjzqxxRw==}
+    engines: {node: '>=20.18.0'}
+    peerDependencies:
+      oxc-resolver: '>=11.0.0'
+    peerDependenciesMeta:
+      oxc-resolver:
+        optional: true
+
   dunder-proto@1.0.1:
     resolution: {integrity: sha512-KIN/nDJBQRcXw0MLVhZE9iQHmG68qAVIBg9CqmUYjmQIhgij9U5MFvrqkUL5FbtyyzZuOeOt0zdeRe4UY7ct+A==}
     engines: {node: '>= 0.4'}
@@ -5136,6 +5265,10 @@ packages:
   emojilib@2.4.0:
     resolution: {integrity: sha512-5U0rVMU5Y2n2+ykNLQqMoqklN9ICBT/KsvC1Gz6vqHbz2AXXGkG+Pm5rMWk/8Vjrr/mY9985Hi8DYzn1F09Nyw==}
 
+  empathic@1.1.0:
+    resolution: {integrity: sha512-rsPft6CK3eHtrlp9Y5ALBb+hfK+DWnA4WFebbazxjWyx8vSm3rZeoM3z9irsjcqO3PYRzlfv27XIB4tz2DV7RA==}
+    engines: {node: '>=14'}
+
   encode-utf8@1.0.3:
     resolution: {integrity: sha512-ucAnuBEhUK4boH2HjVYG5Q2mQyPorvv0u/ocS+zhdw0S8AlHYY+GOFhP1Gio5z4icpP2ivFSvhtFjQi8+T9ppw==}
 
@@ -7685,6 +7818,26 @@ packages:
   robust-predicates@3.0.2:
     resolution: {integrity: sha512-IXgzBWvWQwE6PrDI05OvmXUIruQTcoMDzRsOd5CDvHCVLcLHMTSYvOK5Cm46kWqlV3yAbuSpBZdJ5oP5OUoStg==}
 
+  rolldown-plugin-dts@0.13.11:
+    resolution: {integrity: sha512-1TScN31JImk8xcq9kdm52z2W8/QX3zeDpEjFkyZmK+GcD0u8QqSWWARBsCEdfS99NyI6D9NIbUpsABXlcpZhig==}
+    engines: {node: '>=20.18.0'}
+    peerDependencies:
+      '@typescript/native-preview': '>=7.0.0-dev.20250601.1'
+      rolldown: ^1.0.0-beta.9
+      typescript: ^5.0.0
+      vue-tsc: ~2.2.0
+    peerDependenciesMeta:
+      '@typescript/native-preview':
+        optional: true
+      typescript:
+        optional: true
+      vue-tsc:
+        optional: true
+
+  rolldown@1.0.0-beta.15:
+    resolution: {integrity: sha512-ep788NsIGl0W5gT+99hBrSGe4Hdhcwc55PqM3O0mR5H0C4ZpGpDGgu9YzTJ8a6mFDLnFnc/LYC+Dszb7oWK/dg==}
+    hasBin: true
+
   rollup@4.41.1:
     resolution: {integrity: sha512-cPmwD3FnFv8rKMBc1MxWCwVQFxwf1JEmSX3iQXrRVVG15zerAIXRjMFVWnd5Q5QvgKF7Aj+5ykXFhUl+QGnyOw==}
     engines: {node: '>=18.0.0', npm: '>=8.0.0'}
@@ -8301,6 +8454,28 @@ packages:
       typescript:
         optional: true
 
+  tsdown@0.12.8:
+    resolution: {integrity: sha512-niHeVcFCNjvVZYVGTeoM4BF+/DWxP8pFH2tUs71sEKYdcKtJIbkSdEmtxByaRZeMgwVbVgPb8nv9i9okVwFLAA==}
+    engines: {node: '>=18.0.0'}
+    hasBin: true
+    peerDependencies:
+      '@arethetypeswrong/core': ^0.18.1
+      publint: ^0.3.0
+      typescript: ^5.0.0
+      unplugin-lightningcss: ^0.4.0
+      unplugin-unused: ^0.5.0
+    peerDependenciesMeta:
+      '@arethetypeswrong/core':
+        optional: true
+      publint:
+        optional: true
+      typescript:
+        optional: true
+      unplugin-lightningcss:
+        optional: true
+      unplugin-unused:
+        optional: true
+
   tslib@1.14.1:
     resolution: {integrity: sha512-Xni35NKzjgMrwevysHTCArtLDpPvye8zV/0E4EyYn43P7/7qvQwPh9BGkHewbMulVntbigmcT7rdX3BNo9wRJg==}
 
@@ -8366,6 +8541,9 @@ packages:
   unbzip2-stream@1.4.3:
     resolution: {integrity: sha512-mlExGW4w71ebDJviH16lQLtZS32VKqsSfk80GCfUlwT/4/hNRFsoscrF/c++9xinkMzECL1uL9DDwXqFWkruPg==}
 
+  unconfig@7.3.2:
+    resolution: {integrity: sha512-nqG5NNL2wFVGZ0NA/aCFw0oJ2pxSf1lwg4Z5ill8wd7K4KX/rQbHlwbh+bjctXL5Ly1xtzHenHGOK0b+lG6JVg==}
+
   uncrypto@0.1.3:
     resolution: {integrity: sha512-Ql87qFHB3s/De2ClA9e0gsnS6zXG27SkTiSJwjCc9MebbfapQfuPzumMIUMi38ezPZVNFcHI9sUIepeQfw8J8Q==}
 
@@ -9221,6 +9399,14 @@ snapshots:
       '@jridgewell/trace-mapping': 0.3.25
       jsesc: 3.1.0
 
+  '@babel/generator@7.27.5':
+    dependencies:
+      '@babel/parser': 7.27.5
+      '@babel/types': 7.27.6
+      '@jridgewell/gen-mapping': 0.3.8
+      '@jridgewell/trace-mapping': 0.3.25
+      jsesc: 3.1.0
+
   '@babel/helper-compilation-targets@7.27.2':
     dependencies:
       '@babel/compat-data': 7.27.2
@@ -9262,6 +9448,10 @@ snapshots:
     dependencies:
       '@babel/types': 7.27.1
 
+  '@babel/parser@7.27.5':
+    dependencies:
+      '@babel/types': 7.27.6
+
   '@babel/plugin-syntax-jsx@7.27.1(@babel/core@7.27.1)':
     dependencies:
       '@babel/core': 7.27.1
@@ -9311,6 +9501,11 @@ snapshots:
       '@babel/helper-string-parser': 7.27.1
       '@babel/helper-validator-identifier': 7.27.1
 
+  '@babel/types@7.27.6':
+    dependencies:
+      '@babel/helper-string-parser': 7.27.1
+      '@babel/helper-validator-identifier': 7.27.1
+
   '@bcoe/v8-coverage@1.0.2': {}
 
   '@biomejs/biome@2.0.0-beta.1':
@@ -9531,6 +9726,17 @@ snapshots:
       picocolors: 1.1.1
       sisteransi: 1.0.5
 
+  '@clack/core@0.5.0':
+    dependencies:
+      picocolors: 1.1.1
+      sisteransi: 1.0.5
+
+  '@clack/prompts@0.11.0':
+    dependencies:
+      '@clack/core': 0.5.0
+      picocolors: 1.1.1
+      sisteransi: 1.0.5
+
   '@clack/prompts@0.7.0':
     dependencies:
       '@clack/core': 0.3.5
@@ -10284,6 +10490,10 @@ snapshots:
       '@nodelib/fs.scandir': 2.1.5
       fastq: 1.19.1
 
+  '@oxc-project/runtime@0.72.3': {}
+
+  '@oxc-project/types@0.72.3': {}
+
   '@oxc-resolver/binding-darwin-arm64@9.0.2':
     optional: true
 
@@ -10371,6 +10581,10 @@ snapshots:
       - bare-buffer
       - supports-color
 
+  '@quansync/fs@0.1.3':
+    dependencies:
+      quansync: 0.2.10
+
   '@radix-ui/colors@3.0.0': {}
 
   '@radix-ui/number@1.1.1': {}
@@ -11342,6 +11556,46 @@ snapshots:
       - utf-8-validate
       - zod
 
+  '@rolldown/binding-darwin-arm64@1.0.0-beta.15':
+    optional: true
+
+  '@rolldown/binding-darwin-x64@1.0.0-beta.15':
+    optional: true
+
+  '@rolldown/binding-freebsd-x64@1.0.0-beta.15':
+    optional: true
+
+  '@rolldown/binding-linux-arm-gnueabihf@1.0.0-beta.15':
+    optional: true
+
+  '@rolldown/binding-linux-arm64-gnu@1.0.0-beta.15':
+    optional: true
+
+  '@rolldown/binding-linux-arm64-musl@1.0.0-beta.15':
+    optional: true
+
+  '@rolldown/binding-linux-x64-gnu@1.0.0-beta.15':
+    optional: true
+
+  '@rolldown/binding-linux-x64-musl@1.0.0-beta.15':
+    optional: true
+
+  '@rolldown/binding-wasm32-wasi@1.0.0-beta.15':
+    dependencies:
+      '@napi-rs/wasm-runtime': 0.2.10
+    optional: true
+
+  '@rolldown/binding-win32-arm64-msvc@1.0.0-beta.15':
+    optional: true
+
+  '@rolldown/binding-win32-ia32-msvc@1.0.0-beta.15':
+    optional: true
+
+  '@rolldown/binding-win32-x64-msvc@1.0.0-beta.15':
+    optional: true
+
+  '@rolldown/pluginutils@1.0.0-beta.15': {}
+
   '@rolldown/pluginutils@1.0.0-beta.9': {}
 
   '@rollup/pluginutils@5.1.4(rollup@4.41.1)':
@@ -12064,9 +12318,9 @@ snapshots:
     dependencies:
       '@babel/types': 7.27.1
 
-  '@types/bun@1.2.15':
+  '@types/bun@1.2.16':
     dependencies:
-      bun-types: 1.2.15
+      bun-types: 1.2.16
 
   '@types/chrome@0.0.280':
     dependencies:
@@ -13248,6 +13502,8 @@ snapshots:
 
   ansis@3.17.0: {}
 
+  ansis@4.1.0: {}
+
   any-promise@1.3.0: {}
 
   anymatch@3.1.3:
@@ -13281,6 +13537,11 @@ snapshots:
 
   assertion-error@2.0.1: {}
 
+  ast-kit@2.1.0:
+    dependencies:
+      '@babel/parser': 7.27.5
+      pathe: 2.0.3
+
   ast-types@0.13.4:
     dependencies:
       tslib: 2.8.1
@@ -13403,6 +13664,8 @@ snapshots:
 
   binary-extensions@2.3.0: {}
 
+  birpc@2.4.0: {}
+
   bl@5.1.0:
     dependencies:
       buffer: 6.0.3
@@ -13476,7 +13739,7 @@ snapshots:
     dependencies:
       node-gyp-build: 4.8.4
 
-  bun-types@1.2.15:
+  bun-types@1.2.16:
     dependencies:
       '@types/node': 22.15.21
 
@@ -14199,6 +14462,8 @@ snapshots:
 
   diff@7.0.0: {}
 
+  diff@8.0.2: {}
+
   dijkstrajs@1.0.3: {}
 
   dir-glob@3.0.1:
@@ -14250,6 +14515,8 @@ snapshots:
 
   dotenv@8.6.0: {}
 
+  dts-resolver@2.1.1: {}
+
   dunder-proto@1.0.1:
     dependencies:
       call-bind-apply-helpers: 1.0.2
@@ -14286,6 +14553,8 @@ snapshots:
 
   emojilib@2.4.0: {}
 
+  empathic@1.1.0: {}
+
   encode-utf8@1.0.3: {}
 
   encodeurl@1.0.2: {}
@@ -17081,7 +17350,7 @@ snapshots:
   proxy-agent@6.4.0:
     dependencies:
       agent-base: 7.1.3
-      debug: 4.3.4
+      debug: 4.4.1
       http-proxy-agent: 7.0.2
       https-proxy-agent: 7.0.6
       lru-cache: 7.18.3
@@ -17549,6 +17818,43 @@ snapshots:
 
   robust-predicates@3.0.2: {}
 
+  rolldown-plugin-dts@0.13.11(rolldown@1.0.0-beta.15)(typescript@5.8.3):
+    dependencies:
+      '@babel/generator': 7.27.5
+      '@babel/parser': 7.27.5
+      '@babel/types': 7.27.6
+      ast-kit: 2.1.0
+      birpc: 2.4.0
+      debug: 4.4.1
+      dts-resolver: 2.1.1
+      get-tsconfig: 4.10.1
+      rolldown: 1.0.0-beta.15
+    optionalDependencies:
+      typescript: 5.8.3
+    transitivePeerDependencies:
+      - oxc-resolver
+      - supports-color
+
+  rolldown@1.0.0-beta.15:
+    dependencies:
+      '@oxc-project/runtime': 0.72.3
+      '@oxc-project/types': 0.72.3
+      '@rolldown/pluginutils': 1.0.0-beta.15
+      ansis: 4.1.0
+    optionalDependencies:
+      '@rolldown/binding-darwin-arm64': 1.0.0-beta.15
+      '@rolldown/binding-darwin-x64': 1.0.0-beta.15
+      '@rolldown/binding-freebsd-x64': 1.0.0-beta.15
+      '@rolldown/binding-linux-arm-gnueabihf': 1.0.0-beta.15
+      '@rolldown/binding-linux-arm64-gnu': 1.0.0-beta.15
+      '@rolldown/binding-linux-arm64-musl': 1.0.0-beta.15
+      '@rolldown/binding-linux-x64-gnu': 1.0.0-beta.15
+      '@rolldown/binding-linux-x64-musl': 1.0.0-beta.15
+      '@rolldown/binding-wasm32-wasi': 1.0.0-beta.15
+      '@rolldown/binding-win32-arm64-msvc': 1.0.0-beta.15
+      '@rolldown/binding-win32-ia32-msvc': 1.0.0-beta.15
+      '@rolldown/binding-win32-x64-msvc': 1.0.0-beta.15
+
   rollup@4.41.1:
     dependencies:
       '@types/estree': 1.0.7
@@ -18229,6 +18535,30 @@ snapshots:
     optionalDependencies:
       typescript: 5.8.3
 
+  tsdown@0.12.8(publint@0.2.12)(typescript@5.8.3):
+    dependencies:
+      ansis: 4.1.0
+      cac: 6.7.14
+      chokidar: 4.0.3
+      debug: 4.4.1
+      diff: 8.0.2
+      empathic: 1.1.0
+      hookable: 5.5.3
+      rolldown: 1.0.0-beta.15
+      rolldown-plugin-dts: 0.13.11(rolldown@1.0.0-beta.15)(typescript@5.8.3)
+      semver: 7.7.2
+      tinyexec: 1.0.1
+      tinyglobby: 0.2.14
+      unconfig: 7.3.2
+    optionalDependencies:
+      publint: 0.2.12
+      typescript: 5.8.3
+    transitivePeerDependencies:
+      - '@typescript/native-preview'
+      - oxc-resolver
+      - supports-color
+      - vue-tsc
+
   tslib@1.14.1: {}
 
   tslib@2.8.1: {}
@@ -18281,6 +18611,13 @@ snapshots:
       buffer: 5.7.1
       through: 2.3.8
 
+  unconfig@7.3.2:
+    dependencies:
+      '@quansync/fs': 0.1.3
+      defu: 6.1.4
+      jiti: 2.4.2
+      quansync: 0.2.10
+
   uncrypto@0.1.3: {}
 
   undici-types@6.21.0: {}
---FILE---
@@ -3,6 +3,7 @@ packages:
   - "docker/*"
   - "examples/*"
   - "src"
+  - "src/cli"
   - "test/e2e"
 
 catalog:
---FILE---
@@ -0,0 +1,120 @@
+#!/usr/bin/env node
+import * as prompts from '@clack/prompts'
+import { cac } from 'cac'
+import { createClient, http } from 'viem'
+import { getChainId } from 'viem/actions'
+
+import * as Chains from '../core/Chains.js'
+import * as Key from '../viem/Key.js'
+import * as ServerActions from '../viem/ServerActions.js'
+import pkgJson from '../package.json' with { type: 'json' }
+
+const cli = cac('porto')
+
+cli.command('[root]', 'Display usage').action(cli.outputHelp)
+
+cli
+  .command('create-merchant [alias: cm]', 'Create a merchant account')
+  .alias('cm')
+  .option(
+    '-c, --chain <chain>',
+    `Chain name (available: ${Utils.getChainNames().join(', ')})`,
+    { default: 'base-sepolia' },
+  )
+  .option('-r, --rpc <rpc_url>', 'RPC server URL')
+  .action(Commands.createMerchant)
+
+cli.help()
+cli.version(pkgJson.version)
+
+cli.parse()
+
+namespace Commands {
+  /** Creates a merchant account. */
+  export async function createMerchant(
+    _: unknown,
+    args: createMerchant.Arguments,
+  ) {
+    const client = await Context.getClient(args)
+
+    prompts.intro('Create Merchant Account')
+
+    const key = Key.createSecp256k1()
+
+    const s = prompts.spinner()
+    s.start('Creating...')
+    const account = await ServerActions.createAccount(client, {
+      authorizeKeys: [key],
+    }).catch((error) => {
+      s.stop('Failed. ')
+      throw error
+    })
+    s.stop('Created. ')
+
+    prompts.log.info('Address:     ' + account.address)
+    prompts.log.info('Private key: ' + key.privateKey!()!)
+  }
+
+  export declare namespace createMerchant {
+    type Arguments = {
+      /** Chain name. */
+      chain?: string | undefined
+      /** RPC Server URL. */
+      rpc?: string | undefined
+    }
+  }
+}
+
+namespace Context {
+  /** Gets a Viem client for RPC Server. */
+  export async function getClient(options: getPorto.Options = {}) {
+    const chain = Utils.kebabToCamel(options.chain!) as keyof typeof Chains
+    const client = createClient({
+      chain: Chains[chain] as Chains.Chain,
+      transport: http(options.rpc),
+    })
+    client.chain = {
+      ...client.chain,
+      id: (await getChainId(client)) as never,
+    }
+    return client
+  }
+
+  export declare namespace getPorto {
+    type Options = {
+      /** Chain name. */
+      chain?: string | undefined
+      /** RPC Server URL. */
+      rpc?: string | undefined
+    }
+  }
+}
+
+namespace Utils {
+  /** Gets all chain names. */
+  export function getChainNames() {
+    return Object.entries(Chains)
+      .filter(([_, chain]) => typeof chain === 'object' && 'id' in chain)
+      .map(([key]) => camelToKebab(key))
+  }
+
+  /** Converts kebab-case string to camelCase. */
+  export function kebabToCamel(str: string): string {
+    return str
+      .split('-')
+      .map((word, index) =>
+        index === 0
+          ? word.toLowerCase()
+          : word.charAt(0).toUpperCase() + word.slice(1).toLowerCase(),
+      )
+      .join('')
+  }
+
+  /** Converts camelCase string to kebab-case. */
+  export function camelToKebab(str: string): string {
+    return str
+      .split(/(?=[A-Z])/)
+      .map((word) => word.toLowerCase())
+      .join('-')
+  }
+}
---FILE---
@@ -0,0 +1,9 @@
+{
+  "name": "@porto/cli",
+  "private": true,
+  "type": "module",
+  "dependencies": {
+    "@clack/prompts": "~0.11.0",
+    "cac": "^6"
+  }
+}
---FILE---
@@ -0,0 +1,9 @@
+{
+  "extends": "../../tsconfig.base.json",
+  "include": ["."],
+  "compilerOptions": {
+    "noEmit": true,
+    "resolveJsonModule": true,
+    "types": ["node"]
+  }
+}
---FILE---
@@ -0,0 +1,35 @@
+import { resolve } from 'node:path'
+import { readFileSync } from 'node:fs'
+import { defineConfig } from 'tsdown'
+
+export default defineConfig({
+  entry: [resolve(import.meta.dirname, 'index.ts')],
+  external: getExternals(),
+  format: ['esm'],
+  target: 'node22',
+  outDir: resolve(import.meta.dirname, '../_dist/cli'),
+  clean: true,
+  minify: true,
+  dts: false,
+})
+
+////////////////////////////////////////////////////////////////////////
+// Utilities
+
+function getExternals() {
+  const pkgJson = JSON.parse(
+    readFileSync(resolve(import.meta.dirname, '../package.json'), 'utf-8'),
+  )
+
+  const externals: (string | RegExp)[] = []
+  const dependencies = pkgJson.dependencies || {}
+
+  for (const [depName] of Object.entries(dependencies)) {
+    // Add a regex pattern for the package and all its subpaths
+    externals.push(
+      new RegExp(`^${depName.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}(\\/.*)?$`),
+    )
+  }
+
+  return externals
+}
---FILE---
@@ -3,6 +3,9 @@
   "description": "Next-gen Account for Ethereum",
   "version": "0.0.29",
   "type": "module",
+  "bin": {
+    "porto": "./_dist/cli/index.js"
+  },
   "main": "./_dist/index.js",
   "types": "./_dist/index.d.ts",
   "typings": "./_dist/index.d.ts",
---FILE---
@@ -5,9 +5,9 @@ import { createClient, http } from 'viem'
 import { getChainId } from 'viem/actions'
 
 import * as Chains from '../core/Chains.js'
+import pkgJson from '../package.json' with { type: 'json' }
 import * as Key from '../viem/Key.js'
 import * as ServerActions from '../viem/ServerActions.js'
-import pkgJson from '../package.json' with { type: 'json' }
 
 const cli = cac('porto')
 
---FILE---
@@ -1,16 +1,16 @@
-import { resolve } from 'node:path'
 import { readFileSync } from 'node:fs'
+import { resolve } from 'node:path'
 import { defineConfig } from 'tsdown'
 
 export default defineConfig({
+  clean: true,
+  dts: false,
   entry: [resolve(import.meta.dirname, 'index.ts')],
   external: getExternals(),
   format: ['esm'],
-  target: 'node22',
-  outDir: resolve(import.meta.dirname, '../_dist/cli'),
-  clean: true,
   minify: true,
-  dts: false,
+  outDir: resolve(import.meta.dirname, '../_dist/cli'),
+  target: 'node22',
 })
 
 ////////////////////////////////////////////////////////////////////////
---FILE---
@@ -14,30 +14,30 @@ const cli = cac('porto')
 cli.command('[root]', 'Display usage').action(cli.outputHelp)
 
 cli
-  .command('create-merchant [alias: cm]', 'Create a merchant account')
-  .alias('cm')
+  .command('create-account [alias: ca]', 'Create a Porto Account')
+  .alias('ca')
   .option(
     '-c, --chain <chain>',
     `Chain name (available: ${Utils.getChainNames().join(', ')})`,
     { default: 'base-sepolia' },
   )
   .option('-r, --rpc <rpc_url>', 'RPC server URL')
-  .action(Commands.createMerchant)
+  .action(Commands.createAccount)
 
 cli.help()
 cli.version(pkgJson.version)
 
 cli.parse()
 
 namespace Commands {
-  /** Creates a merchant account. */
-  export async function createMerchant(
+  /** Creates a Porto account. */
+  export async function createAccount(
     _: unknown,
-    args: createMerchant.Arguments,
+    args: createAccount.Arguments,
   ) {
     const client = await Context.getClient(args)
 
-    prompts.intro('Create Merchant Account')
+    prompts.intro('Create Account')
 
     const key = Key.createSecp256k1()
 
@@ -55,7 +55,7 @@ namespace Commands {
     prompts.log.info('Private key: ' + key.privateKey!()!)
   }
 
-  export declare namespace createMerchant {
+  export declare namespace createAccount {
     type Arguments = {
       /** Chain name. */
       chain?: string | undefined
---FILE---
@@ -3,6 +3,7 @@
   "extends": "./tsconfig.base.json",
   "include": ["src"],
   "exclude": [
+    "src/cli/**/*",
     "src/**/*.bench.ts",
     "src/**/*.bench-d.ts",
     "src/**/*.snap-d.ts",
---FILE---
@@ -1,13 +1,9 @@
 #!/usr/bin/env node
-import * as prompts from '@clack/prompts'
 import { cac } from 'cac'
-import { createClient, http } from 'viem'
-import { getChainId } from 'viem/actions'
 
-import * as Chains from '../core/Chains.js'
 import pkgJson from '../package.json' with { type: 'json' }
-import * as Key from '../viem/Key.js'
-import * as ServerActions from '../viem/ServerActions.js'
+import * as Commands from './internal/commands.js'
+import * as Utils from './internal/utils.js'
 
 const cli = cac('porto')
 
@@ -28,93 +24,3 @@ cli.help()
 cli.version(pkgJson.version)
 
 cli.parse()
-
-namespace Commands {
-  /** Creates a Porto account. */
-  export async function createAccount(
-    _: unknown,
-    args: createAccount.Arguments,
-  ) {
-    const client = await Context.getClient(args)
-
-    prompts.intro('Create Account')
-
-    const key = Key.createSecp256k1()
-
-    const s = prompts.spinner()
-    s.start('Creating...')
-    const account = await ServerActions.createAccount(client, {
-      authorizeKeys: [key],
-    }).catch((error) => {
-      s.stop('Failed. ')
-      throw error
-    })
-    s.stop('Created. ')
-
-    prompts.log.info('Address:     ' + account.address)
-    prompts.log.info('Private key: ' + key.privateKey!()!)
-  }
-
-  export declare namespace createAccount {
-    type Arguments = {
-      /** Chain name. */
-      chain?: string | undefined
-      /** RPC Server URL. */
-      rpc?: string | undefined
-    }
-  }
-}
-
-namespace Context {
-  /** Gets a Viem client for RPC Server. */
-  export async function getClient(options: getPorto.Options = {}) {
-    const chain = Utils.kebabToCamel(options.chain!) as keyof typeof Chains
-    const client = createClient({
-      chain: Chains[chain] as Chains.Chain,
-      transport: http(options.rpc),
-    })
-    client.chain = {
-      ...client.chain,
-      id: (await getChainId(client)) as never,
-    }
-    return client
-  }
-
-  export declare namespace getPorto {
-    type Options = {
-      /** Chain name. */
-      chain?: string | undefined
-      /** RPC Server URL. */
-      rpc?: string | undefined
-    }
-  }
-}
-
-namespace Utils {
-  /** Gets all chain names. */
-  export function getChainNames() {
-    return Object.entries(Chains)
-      .filter(([_, chain]) => typeof chain === 'object' && 'id' in chain)
-      .map(([key]) => camelToKebab(key))
-  }
-
-  /** Converts kebab-case string to camelCase. */
-  export function kebabToCamel(str: string): string {
-    return str
-      .split('-')
-      .map((word, index) =>
-        index === 0
-          ? word.toLowerCase()
-          : word.charAt(0).toUpperCase() + word.slice(1).toLowerCase(),
-      )
-      .join('')
-  }
-
-  /** Converts camelCase string to kebab-case. */
-  export function camelToKebab(str: string): string {
-    return str
-      .split(/(?=[A-Z])/)
-      .map((word) => word.toLowerCase())
-      .join('-')
-  }
-}
---FILE---
@@ -0,0 +1,50 @@
+import * as prompts from '@clack/prompts'
+import * as fs from 'fs'
+import * as path from 'path'
+import * as Key from '../../viem/Key.js'
+import * as ServerActions from '../../viem/ServerActions.js'
+import * as Context from './context.js'
+
+/** Creates a Porto account. */
+export async function createAccount(_: unknown, args: createAccount.Arguments) {
+  const client = await Context.getClient(args)
+
+  prompts.intro('Create Account')
+
+  const key = Key.createSecp256k1()
+
+  const s = prompts.spinner()
+  s.start('Creating...')
+  const account = await ServerActions.createAccount(client, {
+    authorizeKeys: [key],
+  }).catch((error) => {
+    s.stop('Failed. ')
+    throw error
+  })
+  s.stop('Created. ')
+
+  prompts.log.info('Address: ' + account.address)
+
+  const reveal = await prompts.confirm({
+    initialValue: false,
+    message: 'Reveal private key? (This will be visible in terminal history)',
+  })
+
+  if (reveal) prompts.log.warn('Private key: ' + key.privateKey!()!)
+  else {
+    // Write to secure file
+    const keyFile = path.join(import.meta.dirname, `${account.address}.key`)
+    fs.writeFileSync(keyFile, key.privateKey!()!, { mode: 0o600 })
+    fs.chmodSync(keyFile, 0o600)
+    prompts.log.info(`Private key saved securely to: ${keyFile}`)
+  }
+}
+
+export declare namespace createAccount {
+  type Arguments = {
+    /** Chain name. */
+    chain?: string | undefined
+    /** RPC Server URL. */
+    rpc?: string | undefined
+  }
+}
---FILE---
@@ -0,0 +1,28 @@
+import { createClient, http } from 'viem'
+import { getChainId } from 'viem/actions'
+
+import * as Chains from '../../core/Chains.js'
+import * as Utils from './utils.js'
+
+/** Gets a Viem client for RPC Server. */
+export async function getClient(options: getPorto.Options = {}) {
+  const chain = Utils.kebabToCamel(options.chain!) as keyof typeof Chains
+  const client = createClient({
+    chain: Chains[chain] as Chains.Chain,
+    transport: http(options.rpc),
+  })
+  client.chain = {
+    ...client.chain,
+    id: (await getChainId(client)) as never,
+  }
+  return client
+}
+
+export declare namespace getPorto {
+  type Options = {
+    /** Chain name. */
+    chain?: string | undefined
+    /** RPC Server URL. */
+    rpc?: string | undefined
+  }
+}
---FILE---
@@ -0,0 +1,28 @@
+import * as Chains from '../../core/Chains.js'
+
+/** Gets all chain names. */
+export function getChainNames() {
+  return Object.entries(Chains)
+    .filter(([_, chain]) => typeof chain === 'object' && 'id' in chain)
+    .map(([key]) => camelToKebab(key))
+}
+
+/** Converts kebab-case string to camelCase. */
+export function kebabToCamel(str: string): string {
+  return str
+    .split('-')
+    .map((word, index) =>
+      index === 0
+        ? word.toLowerCase()
+        : word.charAt(0).toUpperCase() + word.slice(1).toLowerCase(),
+    )
+    .join('')
+}
+
+/** Converts camelCase string to kebab-case. */
+export function camelToKebab(str: string): string {
+  return str
+    .split(/(?=[A-Z])/)
+    .map((word) => word.toLowerCase())
+    .join('-')
+}
---FILE---
@@ -1,6 +1,6 @@
+import * as fs from 'node:fs'
+import * as path from 'node:path'
 import * as prompts from '@clack/prompts'
-import * as fs from 'fs'
-import * as path from 'path'
 import * as Key from '../../viem/Key.js'
 import * as ServerActions from '../../viem/ServerActions.js'
 import * as Context from './context.js'
---FILE---
@@ -1,7 +1,7 @@
 {
   "extends": "../tsconfig.base.json",
   "include": ["."],
-  "exclude": ["**/*.test.ts", "**/*.test.tsx"],
+  "exclude": ["**/*.test.ts", "**/*.test.tsx", "cli/**/*"],
   "compilerOptions": {
     "noEmit": true,
     "jsx": "react-jsx"
---FILE---
@@ -28,6 +28,8 @@ export function getExports({
     .filter((entry) => !exclude.some((x) => matchesGlob(entry.name, x)))
 
   for (const parentEntry of entries) {
+    if (parentEntry.name === 'cli') continue
+
     if (!parentEntry.isDirectory()) {
       if (parentEntry.name.endsWith('test.ts')) continue
       if (
---FILE---
@@ -79,11 +79,12 @@
       "src/{index,remote/index,server/index,viem/index,wagmi/index}.ts!"
     ],
     "ignore": [
+      "**/_generated/**",
+      "**/internal/**",
       "**/test/**",
-      "scripts/**",
       "contracts/**",
-      "**/internal/**",
-      "**/_generated/**",
+      "scripts/**",
+      "src/cli/**",
       "wagmi.config.ts"
     ],
     "ignoreBinaries": [
---FILE---
@@ -5,7 +5,7 @@ import * as Chains from '../../core/Chains.js'
 import * as Utils from './utils.js'
 
 /** Gets a Viem client for RPC Server. */
-export async function getClient(options: getPorto.Options = {}) {
+export async function getClient(options: getClient.Options = {}) {
   const chain = Utils.kebabToCamel(options.chain!) as keyof typeof Chains
   const client = createClient({
     chain: Chains[chain] as Chains.Chain,
@@ -18,7 +18,7 @@ export async function getClient(options: getPorto.Options = {}) {
   return client
 }
 
-export declare namespace getPorto {
+export declare namespace getClient {
   type Options = {
     /** Chain name. */
     chain?: string | undefined
---FILE---
@@ -10,7 +10,7 @@ export default defineConfig({
   format: ['esm'],
   minify: true,
   outDir: resolve(import.meta.dirname, '../_dist/cli'),
-  target: 'node22',
+  target: 'node20',
 })
 
 ////////////////////////////////////////////////////////////////////////

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR description mentions "porto create-merchant" command, but the actual implementation uses "create-account" instead, and the description doesn't mention the code organization into internal modules or the private key file saving feature.

---

### Annotator 2

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** Core functionality matches the description (CLI setup, command implementation, build config), but the command name differs (create-account vs create-merchant), and additional features like secure key file saving and code refactoring into internal modules are not mentioned.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** Both annotators agree the PR is partially aligned - the main described features are implemented, but the command name differs and some implementation details are not documented.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
