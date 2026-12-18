# PR Annotation: 3078006902

## 📊 PR Metadata

- **PR ID:** 3078006902
- **PR Number:** #324
- **Agent:** Claude Code
- **Task Type:** Feature
- **GitHub URL:** https://github.com/spacelift-io/spacectl/pull/324

## 📈 Code Change Statistics

- **Files Changed:** 98
  - Source files: 97
  - Test files: 0
  - Doc files: 1
  - Config files: 0
- **Lines:** +916 / -1018 (total churn: 1934)
- **File types:** .go:93|.mod:1|.sum:1|.md:1

---

## 📝 PR Title

```
migrate: Update CLI to urfave/cli v3
```

## 📄 PR Description (Body)

```
This commit updates all packages to use urfave/cli v3 with a focus on:



- Update import statements from github.com/urfave/cli/v2 to v3

  - Change Action function signatures from func(*cli.Context) -> func(context.Context, *cli.Command)

  - Update context access from cliCtx.Context to ctx directly

  - Update flag access patterns to use cliCmd methods

  - Update environment variables from EnvVars to Sources

- bump go packages 



🤖 Generated with [Claude Code](https://claude.ai/code)



Co-Authored-By: Claude <noreply@anthropic.com>
```

---

## 📁 Files Changed

client/session/defaults.go|go.mod|go.sum|internal/cmd/actions/multi.go|internal/cmd/audittrail/audit_trail.go|internal/cmd/audittrail/list.go|internal/cmd/authenticated/client.go|internal/cmd/blueprint/blueprint.go|internal/cmd/blueprint/deploy.go|internal/cmd/blueprint/flags.go|internal/cmd/blueprint/list.go|internal/cmd/blueprint/show.go|internal/cmd/cli.go|internal/cmd/cmd.go|internal/cmd/completion/completion.go|internal/cmd/flags.go|internal/cmd/mcp/mcp.go|internal/cmd/module/create_version.go|internal/cmd/module/delete_version.go|internal/cmd/module/flags.go|internal/cmd/module/list.go|internal/cmd/module/local_preview.go|internal/cmd/module/module.go|internal/cmd/module/search_version.go|internal/cmd/output_format.go|internal/cmd/policy/flags.go|internal/cmd/policy/list.go|internal/cmd/policy/policy.go|internal/cmd/policy/sample.go|internal/cmd/policy/samples.go|internal/cmd/policy/show.go|internal/cmd/policy/simulate.go|internal/cmd/profile/current_command.go|internal/cmd/profile/export_token.go|internal/cmd/profile/flags.go|internal/cmd/profile/get_alias.go|internal/cmd/profile/get_alias_with_profile.go|internal/cmd/profile/list_command.go|internal/cmd/profile/login_command.go|internal/cmd/profile/logout_command.go|internal/cmd/profile/profile.go|internal/cmd/profile/select_command.go|internal/cmd/profile/usage_view_csv_command.go|internal/cmd/provider/add_gpg_key.go|internal/cmd/provider/create_version.go|internal/cmd/provider/delete_version.go|internal/cmd/provider/flags.go|internal/cmd/provider/list_gpg_keys.go|internal/cmd/provider/list_versions.go|internal/cmd/provider/provider.go|internal/cmd/provider/publish_version.go|internal/cmd/provider/revoke_gpg_key.go|internal/cmd/provider/revoke_version.go|internal/cmd/run_external_dependency/flags.go|internal/cmd/run_external_dependency/mark_completed.go|internal/cmd/run_external_dependency/run_external_dependency.go|internal/cmd/stack/delete.go|internal/cmd/stack/dependencies.go|internal/cmd/stack/enable.go|internal/cmd/stack/environment.go|internal/cmd/stack/flags.go|internal/cmd/stack/list.go|internal/cmd/stack/local_preview.go|internal/cmd/stack/lock.go|internal/cmd/stack/mcp.go|internal/cmd/stack/open_command.go|internal/cmd/stack/outputs.go|internal/cmd/stack/resources.go|internal/cmd/stack/run_cancel.go|internal/cmd/stack/run_changes.go|internal/cmd/stack/run_confirm.go|internal/cmd/stack/run_deprioritize.go|internal/cmd/stack/run_discard.go|internal/cmd/stack/run_list.go|internal/cmd/stack/run_logs.go|internal/cmd/stack/run_prioritize.go|internal/cmd/stack/run_replan.go|internal/cmd/stack/run_retry.go|internal/cmd/stack/run_review.go|internal/cmd/stack/run_trigger.go|internal/cmd/stack/set_current_commit.go|internal/cmd/stack/show.go|internal/cmd/stack/stack.go|internal/cmd/stack/stack_selector.go|internal/cmd/stack/sync.go|internal/cmd/stack/task_command.go|internal/cmd/version/version.go|internal/cmd/whoami/whoami.go|internal/cmd/workerpools/cmd.go|internal/cmd/workerpools/flags.go|internal/cmd/workerpools/pool.go|internal/cmd/workerpools/watch.go|internal/cmd/workerpools/worker.go|main.go|README.md|client/httpclient.go|internal/cmd/completion/bash_autocomplete|internal/cmd/completion/zsh_autocomplete

---

## 🔧 Code Patches (Full Diffs)

@@ -1,12 +1,10 @@
 package session
 
 import (
-	"context"
 	"net/http"
 )
 
-// Defaults returns default context and HTTP client to use by clients that don't
-// need any further configuration.
-func Defaults() (context.Context, *http.Client) {
-	return context.Background(), http.DefaultClient
+// Defaults returns a HTTP client to use by clients that don't need any further configuration.
+func Defaults() *http.Client {
+	return http.DefaultClient
 }
---FILE---
@@ -1,6 +1,6 @@
 module github.com/spacelift-io/spacectl
 
-go 1.24.2
+go 1.24
 
 require (
 	github.com/Masterminds/semver/v3 v3.3.1
@@ -9,11 +9,11 @@ require (
 	github.com/charmbracelet/bubbletea v1.3.5
 	github.com/charmbracelet/lipgloss v1.1.1-0.20250319133953-166f707985bc
 	github.com/cheggaaa/pb/v3 v3.1.7
-	github.com/cli/cli/v2 v2.72.0
+	github.com/cli/cli/v2 v2.73.0
 	github.com/franela/goblin v0.0.0-20211003143422-0a4f594942bf
 	github.com/golang-jwt/jwt/v4 v4.5.2
 	github.com/manifoldco/promptui v0.9.0
-	github.com/mark3labs/mcp-go v0.25.0
+	github.com/mark3labs/mcp-go v0.29.0
 	github.com/mattn/go-isatty v0.0.20
 	github.com/mholt/archiver/v3 v3.5.1
 	github.com/onsi/gomega v1.37.0
@@ -23,7 +23,7 @@ require (
 	github.com/sabhiram/go-gitignore v0.0.0-20210923224102-525f6e181f06
 	github.com/shurcooL/graphql v0.0.0-20230722043721-ed46e5a46466
 	github.com/stretchr/testify v1.10.0
-	github.com/urfave/cli/v2 v2.27.6
+	github.com/urfave/cli/v3 v3.3.3
 	golang.org/x/oauth2 v0.30.0
 	golang.org/x/sync v0.14.0
 	golang.org/x/term v0.32.0
@@ -47,7 +47,6 @@ require (
 	github.com/cli/safeexec v1.0.1 // indirect
 	github.com/cloudflare/circl v1.3.7 // indirect
 	github.com/containerd/console v1.0.4-0.20230313162750-1ae8d489ac81 // indirect
-	github.com/cpuguy83/go-md2man/v2 v2.0.6 // indirect
 	github.com/davecgh/go-spew v1.1.2-0.20180830191138-d8f796af33cc // indirect
 	github.com/dsnet/compress v0.0.1 // indirect
 	github.com/erikgeiser/coninput v0.0.0-20211004153227-1c3628e74d0f // indirect
@@ -71,15 +70,13 @@ require (
 	github.com/pierrec/lz4 v2.0.5+incompatible // indirect
 	github.com/pmezard/go-difflib v1.0.1-0.20181226105442-5d4384ee4fb2 // indirect
 	github.com/rivo/uniseg v0.4.7 // indirect
-	github.com/russross/blackfriday/v2 v2.1.0 // indirect
 	github.com/spf13/cast v1.7.1 // indirect
-	github.com/ulikunitz/xz v0.5.6 // indirect
+	github.com/ulikunitz/xz v0.5.12 // indirect
 	github.com/xi2/xz v0.0.0-20171230120015-48954b6210f8 // indirect
 	github.com/xo/terminfo v0.0.0-20220910002029-abceb7e1c41e // indirect
-	github.com/xrash/smetrics v0.0.0-20240521201337-686a1a2994c1 // indirect
 	github.com/yosida95/uritemplate/v3 v3.0.2 // indirect
 	golang.org/x/crypto v0.38.0 // indirect
-	golang.org/x/exp v0.0.0-20240719175910-8a7402abbf56 // indirect
+	golang.org/x/exp v0.0.0-20250506013437-ce4c2cf36ca6 // indirect
 	golang.org/x/net v0.40.0 // indirect
 	golang.org/x/sys v0.33.0 // indirect
 	golang.org/x/text v0.25.0 // indirect
---FILE---
@@ -58,8 +58,8 @@ github.com/chzyer/readline v0.0.0-20180603132655-2972be24d48e h1:fY5BOSpyZCqRo5O
 github.com/chzyer/readline v0.0.0-20180603132655-2972be24d48e/go.mod h1:nSuG5e5PlCu98SY8svDHJxuZscDgtXS6KTTbou5AhLI=
 github.com/chzyer/test v0.0.0-20180213035817-a1ea475d72b1 h1:q763qf9huN11kDQavWsoZXJNW3xEE4JJyHa5Q25/sd8=
 github.com/chzyer/test v0.0.0-20180213035817-a1ea475d72b1/go.mod h1:Q3SI9o4m/ZMnBNeIyt5eFwwo7qiLfzFZmjNmxjkiQlU=
-github.com/cli/cli/v2 v2.72.0 h1:zVzsie8Fa6a4z+LpnHRMcmZPyNwvKo0WVxSAcIVeaec=
-github.com/cli/cli/v2 v2.72.0/go.mod h1:T4+Ac/DIF/H95otN0XV/mmjCyu4cAPMgOS7Q/MzzLMY=
+github.com/cli/cli/v2 v2.73.0 h1:T5qV8HaKpq0W/9qiufUC0gFZuinFK6q0WLBEdOOIAxE=
+github.com/cli/cli/v2 v2.73.0/go.mod h1:Xl7qFTqGVjvVtySbd7xj4FwA7tbP9jO2S1i32XlUr00=
 github.com/cli/go-gh/v2 v2.12.0 h1:PIurZ13fXbWDbr2//6ws4g4zDbryO+iDuTpiHgiV+6k=
 github.com/cli/go-gh/v2 v2.12.0/go.mod h1:+5aXmEOJsH9fc9mBHfincDwnS02j2AIA/DsTH0Bk5uw=
 github.com/cli/safeexec v1.0.1 h1:e/C79PbXF4yYTN/wauC4tviMxEV13BwljGj0N9j+N00=
@@ -69,8 +69,6 @@ github.com/cloudflare/circl v1.3.7/go.mod h1:sRTcRWXGLrKw6yIGJ+l7amYJFfAXbZG0kBS
 github.com/containerd/console v1.0.3/go.mod h1:7LqA/THxQ86k76b8c/EMSiaJ3h1eZkMkXar0TQ1gf3U=
 github.com/containerd/console v1.0.4-0.20230313162750-1ae8d489ac81 h1:q2hJAaP1k2wIvVRd/hEHD7lacgqrCPS+k8g1MndzfWY=
 github.com/containerd/console v1.0.4-0.20230313162750-1ae8d489ac81/go.mod h1:YynlIjWYF8myEu6sdkwKIvGQq+cOckRm6So2avqoYAk=
-github.com/cpuguy83/go-md2man/v2 v2.0.6 h1:XJtiaUW6dEEqVuZiMTn1ldk455QWwEIsMIJlo5vtkx0=
-github.com/cpuguy83/go-md2man/v2 v2.0.6/go.mod h1:oOW0eioCTA6cOiMLiUPZOpcVxMig6NIQQ7OS05n1F4g=
 github.com/davecgh/go-spew v1.1.0/go.mod h1:J7Y8YcW2NihsgmVo/mv3lAwl/skON4iLHjSsI+c5H38=
 github.com/davecgh/go-spew v1.1.1/go.mod h1:J7Y8YcW2NihsgmVo/mv3lAwl/skON4iLHjSsI+c5H38=
 github.com/davecgh/go-spew v1.1.2-0.20180830191138-d8f796af33cc h1:U9qPSI2PIWSS1VwoXQT9A3Wy9MM3WgvqSxFWenqJduM=
@@ -134,8 +132,8 @@ github.com/lucasb-eyer/go-colorful v1.2.0 h1:1nnpGOrhyZZuNyfu1QjKiUICQ74+3FNCN69
 github.com/lucasb-eyer/go-colorful v1.2.0/go.mod h1:R4dSotOR9KMtayYi1e77YzuveK+i7ruzyGqttikkLy0=
 github.com/manifoldco/promptui v0.9.0 h1:3V4HzJk1TtXW1MTZMP7mdlwbBpIinw3HztaIlYthEiA=
 github.com/manifoldco/promptui v0.9.0/go.mod h1:ka04sppxSGFAtxX0qhlYQjISsg9mR4GWtQEhdbn6Pgg=
-github.com/mark3labs/mcp-go v0.25.0 h1:UUpcMT3L5hIhuDy7aifj4Bphw4Pfx1Rf8mzMXDe8RQw=
-github.com/mark3labs/mcp-go v0.25.0/go.mod h1:rXqOudj/djTORU/ThxYx8fqEVj/5pvTuuebQ2RC7uk4=
+github.com/mark3labs/mcp-go v0.29.0 h1:sH1NBcumKskhxqYzhXfGc201D7P76TVXiT0fGVhabeI=
+github.com/mark3labs/mcp-go v0.29.0/go.mod h1:rXqOudj/djTORU/ThxYx8fqEVj/5pvTuuebQ2RC7uk4=
 github.com/mattn/go-colorable v0.1.14 h1:9A9LHSqF/7dyVVX6g0U9cwm9pG3kP9gSzcuIPHPsaIE=
 github.com/mattn/go-colorable v0.1.14/go.mod h1:6LmQG8QLFO4G5z1gPvYEzlUgJ2wF+stgPZH1UqBm1s8=
 github.com/mattn/go-isatty v0.0.20 h1:xfD0iDuEKnDkl03q4limB+vH+GxLEtL/jb4xVJSWWEY=
@@ -180,8 +178,6 @@ github.com/rivo/uniseg v0.4.7 h1:WUdvkW8uEhrYfLC4ZzdpI2ztxP1I582+49Oc5Mq64VQ=
 github.com/rivo/uniseg v0.4.7/go.mod h1:FN3SvrM+Zdj16jyLfmOkMNblXMcoc8DfTHruCPUcx88=
 github.com/rogpeppe/go-internal v1.9.0 h1:73kH8U+JUqXU8lRuOHeVHaa/SZPifC7BkcraZVejAe8=
 github.com/rogpeppe/go-internal v1.9.0/go.mod h1:WtVeX8xhTBvf0smdhujwtBcq4Qrzq/fJaraNFVN+nFs=
-github.com/russross/blackfriday/v2 v2.1.0 h1:JIOH55/0cWyOuilr9/qlrm0BSXldqnqwMsf35Ld67mk=
-github.com/russross/blackfriday/v2 v2.1.0/go.mod h1:+Rmxgy9KzJVeS9/2gXHxylqXiyQDYRxCVz55jmeOWTM=
 github.com/sabhiram/go-gitignore v0.0.0-20210923224102-525f6e181f06 h1:OkMGxebDjyw0ULyrTYWeN0UNCCkmCWfjPnIA2W6oviI=
 github.com/sabhiram/go-gitignore v0.0.0-20210923224102-525f6e181f06/go.mod h1:+ePHsJ1keEjQtpvf9HHw0f4ZeJ0TLRsxhunSI2hYJSs=
 github.com/sergi/go-diff v1.2.0 h1:XU+rvMAioB0UC3q1MFrIQy4Vo5/4VsRDQQXHsEya6xQ=
@@ -198,26 +194,25 @@ github.com/stretchr/testify v1.6.1/go.mod h1:6Fq8oRcR53rry900zMqJjRRixrwX3KX962/
 github.com/stretchr/testify v1.7.0/go.mod h1:6Fq8oRcR53rry900zMqJjRRixrwX3KX962/h/Wwjteg=
 github.com/stretchr/testify v1.10.0 h1:Xv5erBjTwe/5IxqUQTdXv5kgmIvbHo3QQyRwhJsOfJA=
 github.com/stretchr/testify v1.10.0/go.mod h1:r2ic/lqez/lEtzL7wO/rwa5dbSLXVDPFyf8C91i36aY=
-github.com/ulikunitz/xz v0.5.6 h1:jGHAfXawEGZQ3blwU5wnWKQJvAraT7Ftq9EXjnXYgt8=
 github.com/ulikunitz/xz v0.5.6/go.mod h1:2bypXElzHzzJZwzH67Y6wb67pO62Rzfn7BSiF4ABRW8=
-github.com/urfave/cli/v2 v2.27.6 h1:VdRdS98FNhKZ8/Az8B7MTyGQmpIr36O1EHybx/LaZ4g=
-github.com/urfave/cli/v2 v2.27.6/go.mod h1:3Sevf16NykTbInEnD0yKkjDAeZDS0A6bzhBH5hrMvTQ=
+github.com/ulikunitz/xz v0.5.12 h1:37Nm15o69RwBkXM0J6A5OlE67RZTfzUxTj8fB3dfcsc=
+github.com/ulikunitz/xz v0.5.12/go.mod h1:nbz6k7qbPmH4IRqmfOplQw/tblSgqTqBwxkY0oWt/14=
+github.com/urfave/cli/v3 v3.3.3 h1:byCBaVdIXuLPIDm5CYZRVG6NvT7tv1ECqdU4YzlEa3I=
+github.com/urfave/cli/v3 v3.3.3/go.mod h1:FJSKtM/9AiiTOJL4fJ6TbMUkxBXn7GO9guZqoZtpYpo=
 github.com/xi2/xz v0.0.0-20171230120015-48954b6210f8 h1:nIPpBwaJSVYIxUFsDv3M8ofmx9yWTog9BfvIu0q41lo=
 github.com/xi2/xz v0.0.0-20171230120015-48954b6210f8/go.mod h1:HUYIGzjTL3rfEspMxjDjgmT5uz5wzYJKVo23qUhYTos=
 github.com/xo/terminfo v0.0.0-20210125001918-ca9a967f8778/go.mod h1:2MuV+tbUrU1zIOPMxZ5EncGwgmMJsa+9ucAQZXxsObs=
 github.com/xo/terminfo v0.0.0-20220910002029-abceb7e1c41e h1:JVG44RsyaB9T2KIHavMF/ppJZNG9ZpyihvCd0w101no=
 github.com/xo/terminfo v0.0.0-20220910002029-abceb7e1c41e/go.mod h1:RbqR21r5mrJuqunuUZ/Dhy/avygyECGrLceyNeo4LiM=
-github.com/xrash/smetrics v0.0.0-20240521201337-686a1a2994c1 h1:gEOO8jv9F4OT7lGCjxCBTO/36wtF6j2nSip77qHd4x4=
-github.com/xrash/smetrics v0.0.0-20240521201337-686a1a2994c1/go.mod h1:Ohn+xnUBiLI6FVj/9LpzZWtj1/D6lUovWYBkxHVV3aM=
 github.com/yosida95/uritemplate/v3 v3.0.2 h1:Ed3Oyj9yrmi9087+NczuL5BwkIc4wvTb5zIM+UJPGz4=
 github.com/yosida95/uritemplate/v3 v3.0.2/go.mod h1:ILOh0sOhIJR3+L/8afwt/kE++YT040gmv5BQTMR2HP4=
 github.com/yuin/goldmark v1.4.13/go.mod h1:6yULJ656Px+3vBD8DxQVa3kxgyrAnzto9xy5taEt/CY=
 golang.org/x/crypto v0.0.0-20190308221718-c2843e01d9a2/go.mod h1:djNgcEr1/C05ACkg1iLfiJU5Ep61QUkGW8qpdssI0+w=
 golang.org/x/crypto v0.0.0-20210921155107-089bfa567519/go.mod h1:GvvjBRRGRdwPK5ydBHafDWAxML/pGHZbMvKqRZ5+Abc=
 golang.org/x/crypto v0.38.0 h1:jt+WWG8IZlBnVbomuhg2Mdq0+BBQaHbtqHEFEigjUV8=
 golang.org/x/crypto v0.38.0/go.mod h1:MvrbAqul58NNYPKnOra203SB9vpuZW0e+RRZV+Ggqjw=
-golang.org/x/exp v0.0.0-20240719175910-8a7402abbf56 h1:2dVuKD2vS7b0QIHQbpyTISPd0LeHDbnYEryqj5Q1ug8=
-golang.org/x/exp v0.0.0-20240719175910-8a7402abbf56/go.mod h1:M4RDyNAINzryxdtnbRXRL/OHtkFuWGRjvuhBJpk2IlY=
+golang.org/x/exp v0.0.0-20250506013437-ce4c2cf36ca6 h1:y5zboxd6LQAqYIhHnB48p0ByQ/GnQx2BE33L8BOHQkI=
+golang.org/x/exp v0.0.0-20250506013437-ce4c2cf36ca6/go.mod h1:U6Lno4MTRCDY+Ba7aCcauB9T60gsv5s4ralQzP72ZoQ=
 golang.org/x/mod v0.6.0-dev.0.20220419223038-86c51ed26bb4/go.mod h1:jJ57K6gSWd91VN4djpZkiMVwK6gcyfeH4XE8wZrZaV4=
 golang.org/x/mod v0.8.0/go.mod h1:iBbtSCu2XBx23ZKBPSOrRkjjQPZFPuis4dIYUhu/chs=
 golang.org/x/net v0.0.0-20190620200207-3b0461eec859/go.mod h1:z5CRVTTTmAJ677TzLLGU+0bjPO0LkuOLi4/5GtJWs/s=
@@ -268,8 +263,8 @@ golang.org/x/tools v0.0.0-20180917221912-90fa682c2a6e/go.mod h1:n7NCudcB/nEzxVGm
 golang.org/x/tools v0.0.0-20191119224855-298f0cb1881e/go.mod h1:b+2E5dAYhXwXZwtnZ6UAqBI28+e2cm9otk0dWdXHAEo=
 golang.org/x/tools v0.1.12/go.mod h1:hNGJHUnrk76NpqgfD5Aqm5Crs+Hm0VOH/i9J2+nxYbc=
 golang.org/x/tools v0.6.0/go.mod h1:Xwgl3UAJ/d3gWutnCtw505GrjyAbvKui8lOU390QaIU=
-golang.org/x/tools v0.30.0 h1:BgcpHewrV5AUp2G9MebG4XPFI1E2W41zU1SaqVA9vJY=
-golang.org/x/tools v0.30.0/go.mod h1:c347cR/OJfw5TI+GfX7RUPNMdDRRbjvYTS0jPyvsVtY=
+golang.org/x/tools v0.33.0 h1:4qz2S3zmRxbGIhDIAgjxvFutSvH5EfnsYrRBj0UI0bc=
+golang.org/x/tools v0.33.0/go.mod h1:CIJMaWEY88juyUfo7UbgPqbC8rU2OqfAV1h2Qp0oMYI=
 golang.org/x/xerrors v0.0.0-20190717185122-a985d3407aa7/go.mod h1:I/5z698sn9Ka8TeJc9MKroUUfqBBauWjQqLJ2OPfmY0=
 gopkg.in/check.v1 v0.0.0-20161208181325-20d25e280405/go.mod h1:Co6ibVJAznAaIkqp8huTwlJQCZ016jof/cbN4VW5Yz0=
 gopkg.in/check.v1 v1.0.0-20190902080502-41f04d3bba15 h1:YR8cESwS4TdDjEe65xsg0ogRM/Nc3DYOhEAlW+xobZo=
---FILE---
@@ -1,16 +0,0 @@
-package actions
-
-import "github.com/urfave/cli/v2"
-
-// Multi combines multiple CLI actions.
-func Multi(steps ...cli.BeforeFunc) cli.BeforeFunc {
-	return func(ctx *cli.Context) error {
-		for _, step := range steps {
-			if err := step(ctx); err != nil {
-				return err
-			}
-		}
-
-		return nil
-	}
-}
---FILE---
@@ -1,7 +1,7 @@
 package audittrail
 
 import (
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/internal/cmd"
 	"github.com/spacelift-io/spacectl/internal/cmd/authenticated"
---FILE---
@@ -8,7 +8,7 @@ import (
 
 	"github.com/pkg/errors"
 	"github.com/shurcooL/graphql"
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/client/structs"
 	"github.com/spacelift-io/spacectl/internal"
@@ -22,43 +22,43 @@ var defaultOrder = structs.QueryOrder{
 }
 
 func listAuditTrails() cli.ActionFunc {
-	return func(cliCtx *cli.Context) error {
-		outputFormat, err := cmd.GetOutputFormat(cliCtx)
+	return func(ctx context.Context, cliCmd *cli.Command) error {
+		outputFormat, err := cmd.GetOutputFormat(cliCmd)
 		if err != nil {
 			return err
 		}
 
 		var limit *uint
-		if cliCtx.IsSet(cmd.FlagLimit.Name) {
-			if cliCtx.Uint(cmd.FlagLimit.Name) >= math.MaxInt32 {
+		if cliCmd.IsSet(cmd.FlagLimit.Name) {
+			if cliCmd.Uint(cmd.FlagLimit.Name) >= math.MaxInt32 {
 				return fmt.Errorf("limit must be less than %d", math.MaxInt32)
 			}
 
-			limit = internal.Ptr(cliCtx.Uint(cmd.FlagLimit.Name))
+			limit = internal.Ptr(cliCmd.Uint(cmd.FlagLimit.Name))
 		}
 
 		var search *string
-		if cliCtx.IsSet(cmd.FlagSearch.Name) {
-			if cliCtx.String(cmd.FlagSearch.Name) == "" {
+		if cliCmd.IsSet(cmd.FlagSearch.Name) {
+			if cliCmd.String(cmd.FlagSearch.Name) == "" {
 				return fmt.Errorf("search must be non-empty")
 			}
 
-			search = internal.Ptr(cliCtx.String(cmd.FlagSearch.Name))
+			search = internal.Ptr(cliCmd.String(cmd.FlagSearch.Name))
 		}
 
 		switch outputFormat {
 		case cmd.OutputFormatTable:
-			return listAuditTrailEntriesTable(cliCtx, search, limit)
+			return listAuditTrailEntriesTable(ctx, search, limit)
 		case cmd.OutputFormatJSON:
-			return listAuditTrailEntriesJSON(cliCtx, search, limit)
+			return listAuditTrailEntriesJSON(ctx, search, limit)
 		}
 
 		return fmt.Errorf("unknown output format: %v", outputFormat)
 	}
 }
 
 func listAuditTrailEntriesTable(
-	ctx *cli.Context,
+	ctx context.Context,
 	search *string,
 	limit *uint,
 ) error {
@@ -78,7 +78,7 @@ func listAuditTrailEntriesTable(
 		OrderBy:        &defaultOrder,
 	}
 
-	entries, err := searchAllAuditTrailEntries(ctx.Context, input)
+	entries, err := searchAllAuditTrailEntries(ctx, input)
 	if err != nil {
 		return err
 	}
@@ -103,7 +103,7 @@ func listAuditTrailEntriesTable(
 }
 
 func listAuditTrailEntriesJSON(
-	ctx *cli.Context,
+	ctx context.Context,
 	search *string,
 	limit *uint,
 ) error {
@@ -118,7 +118,7 @@ func listAuditTrailEntriesJSON(
 		fullTextSearch = graphql.NewString(graphql.String(*search))
 	}
 
-	auditTrailEntries, err := searchAllAuditTrailEntries(ctx.Context, structs.SearchInput{
+	auditTrailEntries, err := searchAllAuditTrailEntries(ctx, structs.SearchInput{
 		First:          first,
 		FullTextSearch: fullTextSearch,
 		OrderBy:        &defaultOrder,
---FILE---
@@ -1,13 +1,14 @@
 package authenticated
 
 import (
+	"context"
 	"crypto/tls"
 	"crypto/x509"
 	"fmt"
 	"net/http"
 	"os"
 
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/client"
 	"github.com/spacelift-io/spacectl/client/session"
@@ -36,21 +37,21 @@ var Client client.Client
 
 // Ensure is a way of ensuring that the Client exists, and it meant to be used
 // as a Before action for commands that need it.
-func Ensure(_ *cli.Context) error {
-	ctx, httpClient := session.Defaults()
+func Ensure(ctx context.Context, _ *cli.Command) (context.Context, error) {
+	httpClient := session.Defaults()
 
 	if err := configureTLS(httpClient); err != nil {
-		return err
+		return ctx, err
 	}
 
 	session, err := session.New(ctx, httpClient)
 	if err != nil {
-		return err
+		return ctx, err
 	}
 
 	Client = client.New(httpClient, session)
 
-	return nil
+	return ctx, nil
 }
 
 // configureTLS configures client TLS from the environment.
---FILE---
@@ -1,10 +1,11 @@
 package blueprint
 
 import (
+	"context"
 	"fmt"
 	"math"
 
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/internal/cmd"
 	"github.com/spacelift-io/spacectl/internal/cmd/authenticated"
@@ -89,27 +90,27 @@ func Command() cmd.Command {
 	}
 }
 
-func validateLimit(cliCtx *cli.Context) error {
-	if cliCtx.IsSet(cmd.FlagLimit.Name) {
-		if cliCtx.Uint(cmd.FlagLimit.Name) == 0 {
-			return fmt.Errorf("limit must be greater than 0")
+func validateLimit(ctx context.Context, cliCmd *cli.Command) (context.Context, error) {
+	if cliCmd.IsSet(cmd.FlagLimit.Name) {
+		if cliCmd.Uint(cmd.FlagLimit.Name) == 0 {
+			return ctx, fmt.Errorf("limit must be greater than 0")
 		}
 
-		if cliCtx.Uint(cmd.FlagLimit.Name) >= math.MaxInt32 {
-			return fmt.Errorf("limit must be less than %d", math.MaxInt32)
+		if cliCmd.Uint(cmd.FlagLimit.Name) >= math.MaxInt32 {
+			return ctx, fmt.Errorf("limit must be less than %d", math.MaxInt32)
 		}
 	}
 
-	return nil
+	return ctx, nil
 }
 
-func validateSearch(cliCtx *cli.Context) error {
-	if cliCtx.IsSet(cmd.FlagSearch.Name) {
-		if cliCtx.String(cmd.FlagSearch.Name) == "" {
-			return fmt.Errorf("search must be non-empty")
+func validateSearch(ctx context.Context, cliCmd *cli.Command) (context.Context, error) {
+	if cliCmd.IsSet(cmd.FlagSearch.Name) {
+		if cliCmd.String(cmd.FlagSearch.Name) == "" {
+			return ctx, fmt.Errorf("search must be non-empty")
 		}
 
 	}
 
-	return nil
+	return ctx, nil
 }
---FILE---
@@ -1,24 +1,25 @@
 package blueprint
 
 import (
+	"context"
 	"fmt"
 	"slices"
 	"strconv"
 	"strings"
 
 	"github.com/manifoldco/promptui"
 	"github.com/pkg/errors"
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/internal/cmd/authenticated"
 )
 
 type deployCommand struct{}
 
-func (c *deployCommand) deploy(cliCtx *cli.Context) error {
-	blueprintID := cliCtx.String(flagRequiredBlueprintID.Name)
+func (c *deployCommand) deploy(ctx context.Context, cliCmd *cli.Command) error {
+	blueprintID := cliCmd.String(flagRequiredBlueprintID.Name)
 
-	b, found, err := getBlueprintByID(cliCtx.Context, blueprintID)
+	b, found, err := getBlueprintByID(ctx, blueprintID)
 	if err != nil {
 		return errors.Wrapf(err, "failed to query for blueprint ID %q", blueprintID)
 	}
@@ -77,7 +78,7 @@ func (c *deployCommand) deploy(cliCtx *cli.Context) error {
 	}
 
 	err = authenticated.Client.Mutate(
-		cliCtx.Context,
+		ctx,
 		&mutation,
 		map[string]any{
 			"id": blueprintID,
---FILE---
@@ -1,6 +1,6 @@
 package blueprint
 
-import "github.com/urfave/cli/v2"
+import "github.com/urfave/cli/v3"
 
 var flagRequiredBlueprintID = &cli.StringFlag{
 	Name:     "blueprint-id",
---FILE---
@@ -8,7 +8,7 @@ import (
 
 	"github.com/pkg/errors"
 	"github.com/shurcooL/graphql"
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/client/structs"
 	"github.com/spacelift-io/spacectl/internal"
@@ -17,35 +17,35 @@ import (
 )
 
 func listBlueprints() cli.ActionFunc {
-	return func(cliCtx *cli.Context) error {
-		outputFormat, err := cmd.GetOutputFormat(cliCtx)
+	return func(ctx context.Context, cliCmd *cli.Command) error {
+		outputFormat, err := cmd.GetOutputFormat(cliCmd)
 		if err != nil {
 			return err
 		}
 
 		var limit *uint
-		if cliCtx.IsSet(cmd.FlagLimit.Name) {
-			limit = internal.Ptr(cliCtx.Uint(cmd.FlagLimit.Name))
+		if cliCmd.IsSet(cmd.FlagLimit.Name) {
+			limit = internal.Ptr(cliCmd.Uint(cmd.FlagLimit.Name))
 		}
 
 		var search *string
-		if cliCtx.IsSet(cmd.FlagSearch.Name) {
-			search = internal.Ptr(cliCtx.String(cmd.FlagSearch.Name))
+		if cliCmd.IsSet(cmd.FlagSearch.Name) {
+			search = internal.Ptr(cliCmd.String(cmd.FlagSearch.Name))
 		}
 
 		switch outputFormat {
 		case cmd.OutputFormatTable:
-			return listBlueprintsTable(cliCtx, search, limit)
+			return listBlueprintsTable(ctx, cliCmd, search, limit)
 		case cmd.OutputFormatJSON:
-			return listBlueprintsJSON(cliCtx, search, limit)
+			return listBlueprintsJSON(ctx, search, limit)
 		}
 
 		return fmt.Errorf("unknown output format: %v", outputFormat)
 	}
 }
 
 func listBlueprintsJSON(
-	ctx *cli.Context,
+	ctx context.Context,
 	search *string,
 	limit *uint,
 ) error {
@@ -59,7 +59,7 @@ func listBlueprintsJSON(
 		fullTextSearch = graphql.NewString(graphql.String(*search))
 	}
 
-	blueprints, err := searchAllBlueprints(ctx.Context, structs.SearchInput{
+	blueprints, err := searchAllBlueprints(ctx, structs.SearchInput{
 		First:          first,
 		FullTextSearch: fullTextSearch,
 	})
@@ -71,7 +71,8 @@ func listBlueprintsJSON(
 }
 
 func listBlueprintsTable(
-	ctx *cli.Context,
+	ctx context.Context,
+	cliCmd *cli.Command,
 	search *string,
 	limit *uint,
 ) error {
@@ -94,13 +95,13 @@ func listBlueprintsTable(
 		},
 	}
 
-	blueprints, err := searchAllBlueprints(ctx.Context, input)
+	blueprints, err := searchAllBlueprints(ctx, input)
 	if err != nil {
 		return err
 	}
 
 	columns := []string{"Name", "ID", "Description", "State", "Space", "Updated At"}
-	if ctx.Bool(cmd.FlagShowLabels.Name) {
+	if cliCmd.Bool(cmd.FlagShowLabels.Name) {
 		columns = append(columns, "Labels")
 	}
 
@@ -114,7 +115,7 @@ func listBlueprintsTable(
 			b.Space.Name,
 			cmd.HumanizeUnixSeconds(b.UpdatedAt),
 		}
-		if ctx.Bool(cmd.FlagShowLabels.Name) {
+		if cliCmd.Bool(cmd.FlagShowLabels.Name) {
 			row = append(row, strings.Join(b.Labels, ", "))
 		}
 
---FILE---
@@ -8,7 +8,7 @@ import (
 	"github.com/pkg/errors"
 	"github.com/pterm/pterm"
 	"github.com/shurcooL/graphql"
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/internal/cmd"
 	"github.com/spacelift-io/spacectl/internal/cmd/authenticated"
@@ -43,15 +43,15 @@ type blueprint struct {
 
 type showCommand struct{}
 
-func (c *showCommand) show(cliCtx *cli.Context) error {
-	blueprintID := cliCtx.String(flagRequiredBlueprintID.Name)
+func (c *showCommand) show(ctx context.Context, cliCmd *cli.Command) error {
+	blueprintID := cliCmd.String(flagRequiredBlueprintID.Name)
 
-	outputFormat, err := cmd.GetOutputFormat(cliCtx)
+	outputFormat, err := cmd.GetOutputFormat(cliCmd)
 	if err != nil {
 		return err
 	}
 
-	b, found, err := getBlueprintByID(cliCtx.Context, blueprintID)
+	b, found, err := getBlueprintByID(ctx, blueprintID)
 	if err != nil {
 		return errors.Wrapf(err, "failed to query for blueprint ID %q", blueprintID)
 	}
---FILE---
@@ -1,35 +1,36 @@
 package cmd
 
 import (
+	"context"
 	"os"
 
 	"github.com/mattn/go-isatty"
 	"github.com/pterm/pterm"
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 )
 
 // PerformAllBefore wraps all the specified BeforeFuncs into a single BeforeFunc.
 func PerformAllBefore(actions ...cli.BeforeFunc) cli.BeforeFunc {
-	return func(ctx *cli.Context) error {
+	return func(ctx context.Context, cmd *cli.Command) (context.Context, error) {
 		for i := range actions {
 			action := actions[i]
-			if err := action(ctx); err != nil {
-				return err
+			if _, err := action(ctx, cmd); err != nil {
+				return ctx, err
 			}
 		}
 
-		return nil
+		return ctx, nil
 	}
 }
 
 // HandleNoColor handles FlagNoColor to disable console coloring.
-func HandleNoColor(ctx *cli.Context) error {
-	noColor := ctx.Bool(FlagNoColor.Name)
+func HandleNoColor(ctx context.Context, cmd *cli.Command) (context.Context, error) {
+	noColor := cmd.Bool(FlagNoColor.Name)
 	isTerminal := isatty.IsTerminal(os.Stdout.Fd())
 
 	if noColor || !isTerminal {
 		pterm.DisableColor()
 	}
 
-	return nil
+	return ctx, nil
 }
---FILE---
@@ -4,7 +4,7 @@ import (
 	"slices"
 
 	"github.com/Masterminds/semver/v3"
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	spslices "github.com/spacelift-io/spacectl/internal/slices"
 )
@@ -107,7 +107,7 @@ func ResolveCommands(instanceVersion SpaceliftInstanceVersion, allCommands []Com
 			latestVersion.Command.Category = command.Category
 
 			// Recursively resolve subcommands
-			latestVersion.Command.Subcommands = resolveSubcommands(instanceVersion, command.Subcommands)
+			latestVersion.Command.Commands = resolveSubcommands(instanceVersion, command.Subcommands)
 
 			availableCommands = append(availableCommands, latestVersion.Command)
 		}
@@ -129,7 +129,7 @@ func resolveSubcommands(instanceVersion SpaceliftInstanceVersion, subcommands []
 
 			// Recursively process this subcommand's subcommands
 			if len(subcommand.Subcommands) > 0 {
-				latestVersion.Command.Subcommands = resolveSubcommands(instanceVersion, subcommand.Subcommands)
+				latestVersion.Command.Commands = resolveSubcommands(instanceVersion, subcommand.Subcommands)
 			}
 
 			resolvedSubcommands = append(resolvedSubcommands, latestVersion.Command)
---FILE---
@@ -2,12 +2,13 @@ package completion
 
 import (
 	"bytes"
+	"context"
 	_ "embed"
 	"io"
 	"os"
 	"strings"
 
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 )
 
 var (
@@ -22,28 +23,28 @@ func Command() *cli.Command {
 	return &cli.Command{
 		Name:  "completion",
 		Usage: "Print out shell completion script",
-		Subcommands: []*cli.Command{
+		Commands: []*cli.Command{
 			{
 				Name:  "bash",
 				Usage: "Print out bash shell completion script",
-				Action: func(cliCtx *cli.Context) error {
+				Action: func(_ context.Context, _ *cli.Command) error {
 					_, err := io.Copy(os.Stdout, bytes.NewReader(bashAutocomplete))
 					return err
 				},
 			},
 			{
 				Name:  "zsh",
 				Usage: "Print out zsh shell completion script",
-				Action: func(cliCtx *cli.Context) error {
+				Action: func(_ context.Context, _ *cli.Command) error {
 					_, err := io.Copy(os.Stdout, bytes.NewReader(zshAutocomplete))
 					return err
 				},
 			},
 			{
 				Name:  "fish",
 				Usage: "Print out fish shell completion script",
-				Action: func(cliCtx *cli.Context) error {
-					s, err := cliCtx.App.ToFishCompletion()
+				Action: func(_ context.Context, cliCmd *cli.Command) error {
+					s, err := cliCmd.Root().ToFishCompletion()
 					if err != nil {
 						return err
 					}
---FILE---
@@ -4,7 +4,7 @@ import (
 	"fmt"
 	"strings"
 
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 )
 
 // FlagOutputFormat allows users to change the output format of commands that support it.
---FILE---
@@ -1,8 +1,10 @@
 package mcp
 
 import (
+	"context"
+
 	"github.com/mark3labs/mcp-go/server"
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/internal/cmd"
 	"github.com/spacelift-io/spacectl/internal/cmd/authenticated"
@@ -29,7 +31,7 @@ func Command() cmd.Command {
 						EarliestVersion: cmd.SupportedVersionAll,
 						Command: &cli.Command{
 							ArgsUsage: cmd.EmptyArgsUsage,
-							Action: func(cliCtx *cli.Context) error {
+							Action: func(ctx context.Context, cliCmd *cli.Command) error {
 								s := mcpServer()
 
 								stack.RegisterMCPTools(s, stack.McpOptions{
@@ -45,7 +47,7 @@ func Command() cmd.Command {
 						EarliestVersion: cmd.SupportedVersion("2.5.0"),
 						Command: &cli.Command{
 							ArgsUsage: cmd.EmptyArgsUsage,
-							Action: func(cliCtx *cli.Context) error {
+							Action: func(ctx context.Context, cliCmd *cli.Command) error {
 								s := mcpServer()
 
 								stack.RegisterMCPTools(s, stack.McpOptions{
---FILE---
@@ -1,46 +1,49 @@
 package module
 
 import (
+	"context"
 	"fmt"
 
 	"github.com/shurcooL/graphql"
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/internal/cmd/authenticated"
 )
 
-func createVersion(cliCtx *cli.Context) error {
-	moduleID := cliCtx.String(flagModuleID.Name)
-	forcedCommitSHA := cliCtx.String(flagCommitSHA.Name)
-	forcedVersion := cliCtx.String(flagVersion.Name)
-
-	var mutation struct {
-		CreateModuleVersion struct {
-			ID     string `graphql:"id"`
-			Number string `graphql:"number"`
-		} `graphql:"versionCreate(module: $module, commitSha: $commitSha, version: $version)"`
-	}
-
-	var version *graphql.String
-	if forcedVersion != "" {
-		version = graphql.NewString(graphql.String(forcedVersion))
-	}
-	var commitSha *graphql.String
-	if forcedCommitSHA != "" {
-		commitSha = graphql.NewString(graphql.String(forcedCommitSHA))
-	}
-
-	variables := map[string]interface{}{
-		"module":    graphql.ID(moduleID),
-		"commitSha": commitSha,
-		"version":   version,
-	}
-
-	if err := authenticated.Client.Mutate(cliCtx.Context, &mutation, variables); err != nil {
-		return err
+func createVersionFunc() cli.ActionFunc {
+	return func(ctx context.Context, cliCmd *cli.Command) error {
+		moduleID := cliCmd.String(flagModuleID.Name)
+		forcedCommitSHA := cliCmd.String(flagCommitSHA.Name)
+		forcedVersion := cliCmd.String(flagVersion.Name)
+
+		var mutation struct {
+			CreateModuleVersion struct {
+				ID     string `graphql:"id"`
+				Number string `graphql:"number"`
+			} `graphql:"versionCreate(module: $module, commitSha: $commitSha, version: $version)"`
+		}
+
+		var version *graphql.String
+		if forcedVersion != "" {
+			version = graphql.NewString(graphql.String(forcedVersion))
+		}
+		var commitSha *graphql.String
+		if forcedCommitSHA != "" {
+			commitSha = graphql.NewString(graphql.String(forcedCommitSHA))
+		}
+
+		variables := map[string]interface{}{
+			"module":    graphql.ID(moduleID),
+			"commitSha": commitSha,
+			"version":   version,
+		}
+
+		if err := authenticated.Client.Mutate(ctx, &mutation, variables); err != nil {
+			return err
+		}
+
+		fmt.Printf("Module version %q has been successfully created\n", mutation.CreateModuleVersion.Number)
+
+		return nil
 	}
-
-	fmt.Printf("Module version %q has been successfully created\n", mutation.CreateModuleVersion.Number)
-
-	return nil
 }
---FILE---
@@ -1,33 +1,36 @@
 package module
 
 import (
+	"context"
 	"fmt"
 
 	"github.com/shurcooL/graphql"
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/internal/cmd/authenticated"
 )
 
-func deleteVersion(cliCtx *cli.Context) error {
-	moduleID := cliCtx.String(flagModuleID.Name)
-	versionID := cliCtx.String(flagVersionID.Name)
+func deleteVersionFunc() cli.ActionFunc {
+	return func(ctx context.Context, cliCmd *cli.Command) error {
+		moduleID := cliCmd.String(flagModuleID.Name)
+		versionID := cliCmd.String(flagVersionID.Name)
 
-	var mutation struct {
-		DeleteModuleVersion struct {
-			Number string `graphql:"number"`
-		} `graphql:"versionDelete(id: $id, module: $module)"`
-	}
+		var mutation struct {
+			DeleteModuleVersion struct {
+				Number string `graphql:"number"`
+			} `graphql:"versionDelete(id: $id, module: $module)"`
+		}
 
-	variables := map[string]interface{}{
-		"id":     graphql.ID(versionID),
-		"module": graphql.ID(moduleID),
-	}
+		variables := map[string]interface{}{
+			"id":     graphql.ID(versionID),
+			"module": graphql.ID(moduleID),
+		}
 
-	if err := authenticated.Client.Mutate(cliCtx.Context, &mutation, variables); err != nil {
-		return err
-	}
+		if err := authenticated.Client.Mutate(ctx, &mutation, variables); err != nil {
+			return err
+		}
 
-	fmt.Printf("Module version %q has been deleted\n", mutation.DeleteModuleVersion.Number)
-	return nil
+		fmt.Printf("Module version %q has been deleted\n", mutation.DeleteModuleVersion.Number)
+		return nil
+	}
 }
---FILE---
@@ -1,6 +1,6 @@
 package module
 
-import "github.com/urfave/cli/v2"
+import "github.com/urfave/cli/v3"
 
 var flagModuleID = &cli.StringFlag{
 	Name:     "id",
---FILE---
@@ -7,7 +7,7 @@ import (
 
 	"github.com/pkg/errors"
 	"github.com/shurcooL/graphql"
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/client/structs"
 	"github.com/spacelift-io/spacectl/internal"
@@ -16,34 +16,34 @@ import (
 )
 
 func listModules() cli.ActionFunc {
-	return func(cliCtx *cli.Context) error {
-		outputFormat, err := cmd.GetOutputFormat(cliCtx)
+	return func(ctx context.Context, cliCmd *cli.Command) error {
+		outputFormat, err := cmd.GetOutputFormat(cliCmd)
 		if err != nil {
 			return err
 		}
 
 		var limit *uint
-		if cliCtx.IsSet(cmd.FlagLimit.Name) {
-			limit = internal.Ptr(cliCtx.Uint(cmd.FlagLimit.Name))
+		if cliCmd.IsSet(cmd.FlagLimit.Name) {
+			limit = internal.Ptr(cliCmd.Uint(cmd.FlagLimit.Name))
 		}
 
 		var search *string
-		if cliCtx.IsSet(cmd.FlagSearch.Name) {
-			search = internal.Ptr(cliCtx.String(cmd.FlagSearch.Name))
+		if cliCmd.IsSet(cmd.FlagSearch.Name) {
+			search = internal.Ptr(cliCmd.String(cmd.FlagSearch.Name))
 		}
 
 		switch outputFormat {
 		case cmd.OutputFormatTable:
-			return listModulesTable(cliCtx, search, limit)
+			return listModulesTable(ctx, search, limit)
 		case cmd.OutputFormatJSON:
-			return listModulesJSON(cliCtx, search, limit)
+			return listModulesJSON(ctx, search, limit)
 		}
 
 		return fmt.Errorf("unknown output format: %v", outputFormat)
 	}
 }
 
-func listModulesJSON(ctx *cli.Context, search *string, limit *uint) error {
+func listModulesJSON(ctx context.Context, search *string, limit *uint) error {
 	var first *graphql.Int
 	if limit != nil {
 		first = graphql.NewInt(graphql.Int(*limit)) //nolint: gosec
@@ -54,7 +54,7 @@ func listModulesJSON(ctx *cli.Context, search *string, limit *uint) error {
 		fullTextSearch = graphql.NewString(graphql.String(*search))
 	}
 
-	modules, err := searchAllModules(ctx.Context, structs.SearchInput{
+	modules, err := searchAllModules(ctx, structs.SearchInput{
 		First:          first,
 		FullTextSearch: fullTextSearch,
 	})
@@ -65,7 +65,7 @@ func listModulesJSON(ctx *cli.Context, search *string, limit *uint) error {
 	return cmd.OutputJSON(modules)
 }
 
-func listModulesTable(ctx *cli.Context, search *string, limit *uint) error {
+func listModulesTable(ctx context.Context, search *string, limit *uint) error {
 	const defaultLimit = 20
 
 	var first *graphql.Int
@@ -89,7 +89,7 @@ func listModulesTable(ctx *cli.Context, search *string, limit *uint) error {
 		},
 	}
 
-	modules, err := searchAllModules(ctx.Context, input)
+	modules, err := searchAllModules(ctx, input)
 	if err != nil {
 		return err
 	}
---FILE---
@@ -14,20 +14,19 @@ import (
 	"github.com/charmbracelet/lipgloss"
 	"github.com/mholt/archiver/v3"
 	"github.com/shurcooL/graphql"
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 	"golang.org/x/sync/errgroup"
 
 	"github.com/spacelift-io/spacectl/client/structs"
 	"github.com/spacelift-io/spacectl/internal"
 	"github.com/spacelift-io/spacectl/internal/cmd/authenticated"
 )
 
-func localPreview(useHeaders bool) cli.ActionFunc {
-	return func(cliCtx *cli.Context) error {
-		moduleID := cliCtx.String(flagModuleID.Name)
-		ctx := context.Background()
+func localPreviewFunc(useHeaders bool) cli.ActionFunc {
+	return func(ctx context.Context, cliCmd *cli.Command) error {
+		moduleID := cliCmd.String(flagModuleID.Name)
 
-		if !cliCtx.Bool(flagNoFindRepositoryRoot.Name) {
+		if !cliCmd.Bool(flagNoFindRepositoryRoot.Name) {
 			if err := internal.MoveToRepositoryRoot(); err != nil {
 				return fmt.Errorf("couldn't move to repository root: %w", err)
 			}
@@ -88,7 +87,7 @@ func localPreview(useHeaders bool) cli.ActionFunc {
 		fp := filepath.Join(os.TempDir(), "spacectl", "local-workspace", fmt.Sprintf("%s.tar.gz", workspaceID))
 
 		ignoreFiles := []string{".terraformignore"}
-		if !cliCtx.IsSet(flagDisregardGitignore.Name) {
+		if !cliCmd.IsSet(flagDisregardGitignore.Name) {
 			ignoreFiles = append(ignoreFiles, ".gitignore")
 		}
 
@@ -105,7 +104,7 @@ func localPreview(useHeaders bool) cli.ActionFunc {
 			return fmt.Errorf("couldn't archive local directory: %w", err)
 		}
 
-		if cliCtx.Bool(flagNoUpload.Name) {
+		if cliCmd.Bool(flagNoUpload.Name) {
 			fmt.Println("No upload flag was provided, will not create run, saved archive at:", fp)
 			return nil
 		}
@@ -123,7 +122,7 @@ func localPreview(useHeaders bool) cli.ActionFunc {
 		}
 
 		tests := []graphql.String{}
-		for _, test := range cliCtx.StringSlice(flagTests.Name) {
+		for _, test := range cliCmd.StringSlice(flagTests.Name) {
 			tests = append(tests, graphql.String(test))
 		}
 		triggerVariables := map[string]interface{}{
@@ -133,8 +132,8 @@ func localPreview(useHeaders bool) cli.ActionFunc {
 		}
 
 		var requestOpts []graphql.RequestOption
-		if cliCtx.IsSet(flagRunMetadata.Name) {
-			requestOpts = append(requestOpts, graphql.WithHeader(internal.UserProvidedRunMetadataHeader, cliCtx.String(flagRunMetadata.Name)))
+		if cliCmd.IsSet(flagRunMetadata.Name) {
+			requestOpts = append(requestOpts, graphql.WithHeader(internal.UserProvidedRunMetadataHeader, cliCmd.String(flagRunMetadata.Name)))
 		}
 
 		if err := authenticated.Client.Mutate(ctx, &triggerMutation, triggerVariables, requestOpts...); err != nil {
---FILE---
@@ -1,7 +1,7 @@
 package module
 
 import (
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/internal/cmd"
 	"github.com/spacelift-io/spacectl/internal/cmd/authenticated"
@@ -31,7 +31,7 @@ func Command() cmd.Command {
 								flagCommitSHA,
 								flagVersion,
 							},
-							Action:    createVersion,
+							Action:    createVersionFunc(),
 							Before:    authenticated.Ensure,
 							ArgsUsage: cmd.EmptyArgsUsage,
 						},
@@ -50,7 +50,7 @@ func Command() cmd.Command {
 								flagModuleID,
 								flagVersionID,
 							},
-							Action:    deleteVersion,
+							Action:    deleteVersionFunc(),
 							Before:    authenticated.Ensure,
 							ArgsUsage: cmd.EmptyArgsUsage,
 						},
@@ -73,7 +73,7 @@ func Command() cmd.Command {
 								flagDisregardGitignore,
 								flagTests,
 							},
-							Action:    localPreview(false),
+							Action:    localPreviewFunc(false),
 							Before:    authenticated.Ensure,
 							ArgsUsage: cmd.EmptyArgsUsage,
 						},
@@ -89,7 +89,7 @@ func Command() cmd.Command {
 								flagDisregardGitignore,
 								flagTests,
 							},
-							Action:    localPreview(true),
+							Action:    localPreviewFunc(true),
 							Before:    authenticated.Ensure,
 							ArgsUsage: cmd.EmptyArgsUsage,
 						},
---FILE---
@@ -1,12 +1,13 @@
 package module
 
 import (
+	"context"
 	"fmt"
 	"slices"
 
 	"github.com/pkg/errors"
 	"github.com/shurcooL/graphql"
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/client/structs"
 	"github.com/spacelift-io/spacectl/internal/cmd"
@@ -20,22 +21,22 @@ const (
 )
 
 func listVersions() cli.ActionFunc {
-	return func(cliCtx *cli.Context) error {
-		outputFormat, err := cmd.GetOutputFormat(cliCtx)
+	return func(ctx context.Context, cliCmd *cli.Command) error {
+		outputFormat, err := cmd.GetOutputFormat(cliCmd)
 		if err != nil {
 			return err
 		}
 
 		switch outputFormat {
 		case cmd.OutputFormatTable:
-			versions, err := getModuleVersions(cliCtx, moduleVersionsTableLimit)
+			versions, err := getModuleVersions(ctx, cliCmd, moduleVersionsTableLimit)
 			if err != nil {
 				return err
 			}
 
 			return formatModuleVersionsTable(versions)
 		case cmd.OutputFormatJSON:
-			versions, err := getModuleVersions(cliCtx, moduleVersionsJSONLimit)
+			versions, err := getModuleVersions(ctx, cliCmd, moduleVersionsJSONLimit)
 			if err != nil {
 				return err
 			}
@@ -47,7 +48,7 @@ func listVersions() cli.ActionFunc {
 	}
 }
 
-func getModuleVersions(cliCtx *cli.Context, limit int) ([]version, error) {
+func getModuleVersions(ctx context.Context, cliCmd *cli.Command, limit int) ([]version, error) {
 	if limit < 0 {
 		return nil, errors.New("limit must be greater or equal to 0")
 	}
@@ -66,7 +67,7 @@ func getModuleVersions(cliCtx *cli.Context, limit int) ([]version, error) {
 			pageSize = slices.Min([]int{maxSearchModuleVersionsPageSize, limit - len(versions)})
 		}
 
-		result, err := getSearchModuleVersions(cliCtx, cursor, pageSize)
+		result, err := getSearchModuleVersions(ctx, cliCmd, cursor, pageSize)
 		if err != nil {
 			return nil, err
 		}
@@ -85,7 +86,7 @@ func getModuleVersions(cliCtx *cli.Context, limit int) ([]version, error) {
 	return versions, nil
 }
 
-func getSearchModuleVersions(cliCtx *cli.Context, cursor string, limit int) (searchModuleVersions, error) {
+func getSearchModuleVersions(ctx context.Context, cliCmd *cli.Command, cursor string, limit int) (searchModuleVersions, error) {
 	if limit <= 0 || limit > maxSearchModuleVersionsPageSize {
 		return searchModuleVersions{}, errors.New("limit must be between 1 and 50")
 	}
@@ -101,8 +102,8 @@ func getSearchModuleVersions(cliCtx *cli.Context, cursor string, limit int) (sea
 		after = graphql.NewString(graphql.String(cursor))
 	}
 
-	if err := authenticated.Client.Query(cliCtx.Context, &query, map[string]interface{}{
-		"id": cliCtx.String(flagModuleID.Name),
+	if err := authenticated.Client.Query(ctx, &query, map[string]interface{}{
+		"id": cliCmd.String(flagModuleID.Name),
 		"input": structs.SearchInput{
 			First: graphql.NewInt(graphql.Int(int32(limit))), //nolint: gosec
 			After: after,
---FILE---
@@ -7,7 +7,7 @@ import (
 	"strings"
 
 	"github.com/pterm/pterm"
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 )
 
 // OutputFormat defines the way that the results of a command are output to the user.
@@ -25,8 +25,8 @@ const (
 var AvailableOutputFormatStrings = []string{string(OutputFormatTable), string(OutputFormatJSON)}
 
 // GetOutputFormat gets the selected output format based on the CLI args.
-func GetOutputFormat(cliContext *cli.Context) (OutputFormat, error) {
-	format := cliContext.String(FlagOutputFormat.Name)
+func GetOutputFormat(cliCmd *cli.Command) (OutputFormat, error) {
+	format := cliCmd.String(FlagOutputFormat.Name)
 	if format == "" || strings.EqualFold(format, string(OutputFormatTable)) {
 		return OutputFormatTable, nil
 	}
---FILE---
@@ -1,6 +1,6 @@
 package policy
 
-import "github.com/urfave/cli/v2"
+import "github.com/urfave/cli/v3"
 
 var flagRequiredPolicyID = &cli.StringFlag{
 	Name:     "id",
---FILE---
@@ -8,7 +8,7 @@ import (
 
 	"github.com/pkg/errors"
 	"github.com/shurcooL/graphql"
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/client/structs"
 	"github.com/spacelift-io/spacectl/internal"
@@ -18,33 +18,33 @@ import (
 
 type listCommand struct{}
 
-func (c *listCommand) list(cliCtx *cli.Context) error {
-	outputFormat, err := cmd.GetOutputFormat(cliCtx)
+func (c *listCommand) list(ctx context.Context, cliCmd *cli.Command) error {
+	outputFormat, err := cmd.GetOutputFormat(cliCmd)
 	if err != nil {
 		return err
 	}
 
 	var limit *uint
-	if cliCtx.IsSet(cmd.FlagLimit.Name) {
-		limit = internal.Ptr(cliCtx.Uint(cmd.FlagLimit.Name))
+	if cliCmd.IsSet(cmd.FlagLimit.Name) {
+		limit = internal.Ptr(cliCmd.Uint(cmd.FlagLimit.Name))
 	}
 
 	var search *string
-	if cliCtx.IsSet(cmd.FlagSearch.Name) {
-		search = internal.Ptr(cliCtx.String(cmd.FlagSearch.Name))
+	if cliCmd.IsSet(cmd.FlagSearch.Name) {
+		search = internal.Ptr(cliCmd.String(cmd.FlagSearch.Name))
 	}
 
 	switch outputFormat {
 	case cmd.OutputFormatTable:
-		return c.listTable(cliCtx, search, limit)
+		return c.listTable(ctx, cliCmd, search, limit)
 	case cmd.OutputFormatJSON:
-		return c.listJSON(cliCtx, search, limit)
+		return c.listJSON(ctx, search, limit)
 	}
 
 	return fmt.Errorf("unknown output format: %v", outputFormat)
 }
 
-func (c *listCommand) listTable(ctx *cli.Context, search *string, limit *uint) error {
+func (c *listCommand) listTable(ctx context.Context, cliCmd *cli.Command, search *string, limit *uint) error {
 	var first *graphql.Int
 	if limit != nil {
 		first = graphql.NewInt(graphql.Int(*limit)) //nolint: gosec
@@ -64,7 +64,7 @@ func (c *listCommand) listTable(ctx *cli.Context, search *string, limit *uint) e
 		},
 	}
 
-	policies, err := c.searchAllPolicies(ctx.Context, input)
+	policies, err := c.searchAllPolicies(ctx, input)
 	if err != nil {
 		return err
 	}
@@ -82,7 +82,7 @@ func (c *listCommand) listTable(ctx *cli.Context, search *string, limit *uint) e
 			cmd.HumanizeUnixSeconds(b.UpdatedAt),
 			strings.Join(b.Labels, ", "),
 		}
-		if ctx.Bool(cmd.FlagShowLabels.Name) {
+		if cliCmd.Bool(cmd.FlagShowLabels.Name) {
 			row = append(row, strings.Join(b.Labels, ", "))
 		}
 
@@ -92,7 +92,7 @@ func (c *listCommand) listTable(ctx *cli.Context, search *string, limit *uint) e
 	return cmd.OutputTable(tableData, true)
 }
 
-func (c *listCommand) listJSON(ctx *cli.Context, search *string, limit *uint) error {
+func (c *listCommand) listJSON(ctx context.Context, search *string, limit *uint) error {
 	var first *graphql.Int
 	if limit != nil {
 		first = graphql.NewInt(graphql.Int(*limit)) //nolint: gosec
@@ -103,7 +103,7 @@ func (c *listCommand) listJSON(ctx *cli.Context, search *string, limit *uint) er
 		fullTextSearch = graphql.NewString(graphql.String(*search))
 	}
 
-	policies, err := c.searchAllPolicies(ctx.Context, structs.SearchInput{
+	policies, err := c.searchAllPolicies(ctx, structs.SearchInput{
 		First:          first,
 		FullTextSearch: fullTextSearch,
 	})
---FILE---
@@ -1,7 +1,7 @@
 package policy
 
 import (
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/internal/cmd"
 	"github.com/spacelift-io/spacectl/internal/cmd/authenticated"
---FILE---
@@ -5,7 +5,7 @@ import (
 
 	"github.com/pkg/errors"
 	"github.com/shurcooL/graphql"
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/internal/cmd"
 	"github.com/spacelift-io/spacectl/internal/cmd/authenticated"
@@ -18,11 +18,11 @@ type policyEvaluationSample struct {
 
 type sampleCommand struct{}
 
-func (c *sampleCommand) show(cliCtx *cli.Context) error {
-	policyID := cliCtx.String(flagRequiredPolicyID.Name)
-	key := cliCtx.String(flagRequiredSampleKey.Name)
+func (c *sampleCommand) show(ctx context.Context, cliCmd *cli.Command) error {
+	policyID := cliCmd.String(flagRequiredPolicyID.Name)
+	key := cliCmd.String(flagRequiredSampleKey.Name)
 
-	b, err := c.getSamplesPolicyByID(cliCtx.Context, policyID, key)
+	b, err := c.getSamplesPolicyByID(ctx, policyID, key)
 	if err != nil {
 		return errors.Wrapf(err, "failed to query for policyEvaluation ID %q", policyID)
 	}
---FILE---
@@ -6,7 +6,7 @@ import (
 
 	"github.com/pkg/errors"
 	"github.com/shurcooL/graphql"
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/internal/cmd"
 	"github.com/spacelift-io/spacectl/internal/cmd/authenticated"
@@ -23,15 +23,15 @@ type policyEvaluation struct {
 
 type samplesCommand struct{}
 
-func (c *samplesCommand) list(cliCtx *cli.Context) error {
-	policyID := cliCtx.String(flagRequiredPolicyID.Name)
+func (c *samplesCommand) list(ctx context.Context, cliCmd *cli.Command) error {
+	policyID := cliCmd.String(flagRequiredPolicyID.Name)
 
-	outputFormat, err := cmd.GetOutputFormat(cliCtx)
+	outputFormat, err := cmd.GetOutputFormat(cliCmd)
 	if err != nil {
 		return err
 	}
 
-	b, found, err := c.getSamplesPolicyByID(cliCtx.Context, policyID)
+	b, found, err := c.getSamplesPolicyByID(ctx, policyID)
 	if err != nil {
 		return errors.Wrapf(err, "failed to query for policyEvaluation ID %q", policyID)
 	}
---FILE---
@@ -8,7 +8,7 @@ import (
 	"github.com/pkg/errors"
 	"github.com/pterm/pterm"
 	"github.com/shurcooL/graphql"
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/internal/cmd"
 	"github.com/spacelift-io/spacectl/internal/cmd/authenticated"
@@ -34,15 +34,15 @@ type policy struct {
 
 type showCommand struct{}
 
-func (c *showCommand) show(cliCtx *cli.Context) error {
-	policyID := cliCtx.String(flagRequiredPolicyID.Name)
+func (c *showCommand) show(ctx context.Context, cliCmd *cli.Command) error {
+	policyID := cliCmd.String(flagRequiredPolicyID.Name)
 
-	outputFormat, err := cmd.GetOutputFormat(cliCtx)
+	outputFormat, err := cmd.GetOutputFormat(cliCmd)
 	if err != nil {
 		return err
 	}
 
-	b, found, err := getPolicyByID(cliCtx.Context, policyID)
+	b, found, err := getPolicyByID(ctx, policyID)
 	if err != nil {
 		return errors.Wrapf(err, "failed to query for policy ID %q", policyID)
 	}
---FILE---
@@ -1,30 +1,31 @@
 package policy
 
 import (
+	"context"
 	"encoding/json"
 	"fmt"
 	"os"
 
 	"github.com/pkg/errors"
 	"github.com/shurcooL/graphql"
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/internal/cmd"
 	"github.com/spacelift-io/spacectl/internal/cmd/authenticated"
 )
 
 type simulateCommand struct{}
 
-func (c *simulateCommand) simulate(cliCtx *cli.Context) error {
-	policyID := cliCtx.String(flagRequiredPolicyID.Name)
-	input := cliCtx.String(flagSimulationInput.Name)
+func (c *simulateCommand) simulate(ctx context.Context, cliCmd *cli.Command) error {
+	policyID := cliCmd.String(flagRequiredPolicyID.Name)
+	input := cliCmd.String(flagSimulationInput.Name)
 
 	parsedInput, err := parseInput(input)
 	if err != nil {
 		return err
 	}
 
-	b, found, err := getPolicyByID(cliCtx.Context, policyID)
+	b, found, err := getPolicyByID(ctx, policyID)
 	if err != nil {
 		return errors.Wrapf(err, "failed to query for policy ID %q", policyID)
 	}
@@ -43,7 +44,7 @@ func (c *simulateCommand) simulate(cliCtx *cli.Context) error {
 		"type":  b.Type,
 	}
 
-	if err := authenticated.Client.Mutate(cliCtx.Context, &mutation, variables); err != nil {
+	if err := authenticated.Client.Mutate(ctx, &mutation, variables); err != nil {
 		return err
 	}
 
---FILE---
@@ -1,10 +1,11 @@
 package profile
 
 import (
+	"context"
 	"errors"
 	"fmt"
 
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/internal/cmd"
 )
@@ -14,7 +15,7 @@ func currentCommand() *cli.Command {
 		Name:      "current",
 		Usage:     "Outputs your currently selected profile",
 		ArgsUsage: cmd.EmptyArgsUsage,
-		Action: func(ctx *cli.Context) error {
+		Action: func(ctx context.Context, cliCmd *cli.Command) error {
 			currentProfile := manager.Current()
 
 			if currentProfile == nil {
---FILE---
@@ -1,11 +1,12 @@
 package profile
 
 import (
+	"context"
 	"errors"
 	"fmt"
 	"net/http"
 
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/internal/cmd"
 )
@@ -16,18 +17,18 @@ func exportTokenCommand() *cli.Command {
 		Usage: "Prints the current token to stdout. In order not to leak, " +
 			"we suggest piping it to your OS pastebin",
 		ArgsUsage: cmd.EmptyArgsUsage,
-		Action: func(ctx *cli.Context) error {
+		Action: func(ctx context.Context, cliCmd *cli.Command) error {
 			currentProfile := manager.Current()
 			if currentProfile == nil {
 				return errors.New("no account is currently selected")
 			}
 
-			session, err := currentProfile.Credentials.Session(ctx.Context, http.DefaultClient)
+			session, err := currentProfile.Credentials.Session(ctx, http.DefaultClient)
 			if err != nil {
 				return fmt.Errorf("could not get session: %w", err)
 			}
 
-			token, err := session.BearerToken(ctx.Context)
+			token, err := session.BearerToken(ctx)
 			if err != nil {
 				return fmt.Errorf("could not get bearer token: %w", err)
 			}
---FILE---
@@ -1,11 +1,12 @@
 package profile
 
 import (
+	"context"
 	"fmt"
 	"strings"
 	"time"
 
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/client/session"
 )
@@ -17,7 +18,7 @@ var flagBindHost = &cli.StringFlag{
 	Required:    false,
 	Value:       "localhost",
 	Destination: &bindHost,
-	EnvVars:     []string{"SPACECTL_BIND_HOST"},
+	Sources:     cli.EnvVars("SPACECTL_BIND_HOST"),
 }
 
 var bindPort int
@@ -27,7 +28,7 @@ var flagBindPort = &cli.IntFlag{
 	Required:    false,
 	Value:       0,
 	Destination: &bindPort,
-	EnvVars:     []string{"SPACECTL_BIND_PORT"},
+	Sources:     cli.EnvVars("SPACECTL_BIND_PORT"),
 }
 
 const (
@@ -46,8 +47,8 @@ var flagMethod = &cli.StringFlag{
 	Name:     "method",
 	Usage:    fmt.Sprintf("[Optional] the method to use for logging in to Spacelift: %s", strings.Join([]string{methodBrowser, methodAPI, methodGithub}, ", ")),
 	Required: false,
-	EnvVars:  []string{"SPACECTL_LOGIN_METHOD"},
-	Action: func(ctx *cli.Context, v string) error {
+	Sources:  cli.EnvVars("SPACECTL_LOGIN_METHOD"),
+	Action: func(ctx context.Context, cliCmd *cli.Command, v string) error {
 		if v == "" {
 			return nil
 		}
@@ -65,7 +66,7 @@ var flagEndpoint = &cli.StringFlag{
 	Name:     "endpoint",
 	Usage:    "[Optional] the endpoint to use for logging in to Spacelift",
 	Required: false,
-	EnvVars:  []string{"SPACECTL_LOGIN_ENDPOINT"},
+	Sources:  cli.EnvVars("SPACECTL_LOGIN_ENDPOINT"),
 }
 
 const (
@@ -77,9 +78,9 @@ var flagUsageViewCSVSince = &cli.StringFlag{
 	Name:     "since",
 	Usage:    "[Optional] the start of the time range to query for usage data in format YYYY-MM-DD",
 	Required: false,
-	EnvVars:  []string{"SPACECTL_USAGE_VIEW_CSV_SINCE"},
+	Sources:  cli.EnvVars("SPACECTL_USAGE_VIEW_CSV_SINCE"),
 	Value:    time.Now().Add(usageViewCSVDefaultRange).Format(usageViewCSVTimeFormat),
-	Action: func(context *cli.Context, s string) error {
+	Action: func(ctx context.Context, cliCmd *cli.Command, s string) error {
 		_, err := time.Parse(usageViewCSVTimeFormat, s)
 		if err != nil {
 			return err
@@ -92,9 +93,9 @@ var flagUsageViewCSVUntil = &cli.StringFlag{
 	Name:     "until",
 	Usage:    "[Optional] the end of the time range to query for usage data in format YYYY-MM-DD",
 	Required: false,
-	EnvVars:  []string{"SPACECTL_USAGE_VIEW_CSV_UNTIL"},
+	Sources:  cli.EnvVars("SPACECTL_USAGE_VIEW_CSV_UNTIL"),
 	Value:    time.Now().Format(usageViewCSVTimeFormat),
-	Action: func(context *cli.Context, s string) error {
+	Action: func(ctx context.Context, cliCmd *cli.Command, s string) error {
 		_, err := time.Parse(usageViewCSVTimeFormat, s)
 		if err != nil {
 			return err
@@ -117,9 +118,9 @@ var flagUsageViewCSVAspect = &cli.StringFlag{
 	Name:     "aspect",
 	Usage:    "[Optional] the aspect to query for usage data",
 	Required: false,
-	EnvVars:  []string{"SPACECTL_USAGE_VIEW_CSV_ASPECT"},
+	Sources:  cli.EnvVars("SPACECTL_USAGE_VIEW_CSV_ASPECT"),
 	Value:    aspectWorkerCount,
-	Action: func(context *cli.Context, s string) error {
+	Action: func(ctx context.Context, cliCmd *cli.Command, s string) error {
 		if _, isValidAspect := aspects[s]; !isValidAspect {
 			return fmt.Errorf("invalid aspect: %s", s)
 		}
@@ -141,9 +142,9 @@ var flagUsageViewCSVGroupBy = &cli.StringFlag{
 	Name:     "group-by",
 	Usage:    "[Optional] the aspect to group run minutes by",
 	Required: false,
-	EnvVars:  []string{"SPACECTL_USAGE_VIEW_CSV_GROUP_BY"},
+	Sources:  cli.EnvVars("SPACECTL_USAGE_VIEW_CSV_GROUP_BY"),
 	Value:    groupByRunType,
-	Action: func(context *cli.Context, s string) error {
+	Action: func(ctx context.Context, cliCmd *cli.Command, s string) error {
 		if _, isValidGroupBy := groupBys[s]; !isValidGroupBy {
 			return fmt.Errorf("invalid group-by: %s", s)
 		}
@@ -155,5 +156,5 @@ var flagUsageViewCSVFile = &cli.StringFlag{
 	Name:     "file",
 	Usage:    "[Optional] the file to save the CSV to",
 	Required: false,
-	EnvVars:  []string{"SPACECTL_USAGE_VIEW_CSV_FILE"},
+	Sources:  cli.EnvVars("SPACECTL_USAGE_VIEW_CSV_FILE"),
 }
---FILE---
@@ -3,7 +3,7 @@ package profile
 import (
 	"fmt"
 
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 )
 
 var profileAlias string
@@ -12,14 +12,14 @@ var profileAlias string
 // It returns false if no arguments were provided and error if there were more than one.
 //
 // If false is returned, the caller should attempt to get the profile alias on its own.
-func setGlobalProfileAlias(cliCtx *cli.Context) (bool, error) {
-	switch cliCtx.NArg() {
+func setGlobalProfileAlias(cliCmd *cli.Command) (bool, error) {
+	switch cliCmd.NArg() {
 	case 0:
 		return false, nil
 	case 1:
-		profileAlias = cliCtx.Args().Get(0)
+		profileAlias = cliCmd.Args().Get(0)
 		return true, nil
 	default:
-		return false, fmt.Errorf("expecting profile alias as the only argument, got %d instead", cliCtx.NArg())
+		return false, fmt.Errorf("expecting profile alias as the only argument, got %d instead", cliCmd.NArg())
 	}
 }
---FILE---
@@ -1,10 +1,11 @@
 package profile
 
 import (
+	"context"
 	"errors"
 	"fmt"
 
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/client/session"
 )
@@ -13,27 +14,27 @@ var (
 	apiTokenProfile *session.Profile
 )
 
-func getAliasWithAPITokenProfile(cliCtx *cli.Context) error {
-	ok, err := setGlobalProfileAlias(cliCtx)
+func getAliasWithAPITokenProfile(ctx context.Context, cliCmd *cli.Command) (context.Context, error) {
+	ok, err := setGlobalProfileAlias(cliCmd)
 	if err != nil {
-		return err
+		return ctx, err
 	}
 
 	if ok {
-		return nil
+		return ctx, nil
 	}
 
 	manager, err := session.UserProfileManager()
 	if err != nil {
-		return fmt.Errorf("could not accesss profile manager: %w", err)
+		return ctx, fmt.Errorf("could not accesss profile manager: %w", err)
 	}
 
 	profile := manager.Current()
 	if profile != nil && profile.Credentials.Type == session.CredentialsTypeAPIToken {
 		apiTokenProfile = profile
 	} else {
-		return errors.New("command is only supported when using an existing API Token profile. Please use `spacectl profile login <alias>` instead")
+		return ctx, errors.New("command is only supported when using an existing API Token profile. Please use `spacectl profile login <alias>` instead")
 	}
 
-	return nil
+	return ctx, nil
 }
---FILE---
@@ -1,10 +1,11 @@
 package profile
 
 import (
+	"context"
 	"fmt"
 	"sort"
 
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/client/session"
 	"github.com/spacelift-io/spacectl/internal/cmd"
@@ -27,7 +28,7 @@ func listCommand() *cli.Command {
 		},
 		ArgsUsage: cmd.EmptyArgsUsage,
 		Before:    cmd.HandleNoColor,
-		Action: func(ctx *cli.Context) error {
+		Action: func(ctx context.Context, cliCmd *cli.Command) error {
 			profiles := manager.GetAll()
 
 			currentProfile := manager.Current()
@@ -39,7 +40,7 @@ func listCommand() *cli.Command {
 
 			var outputFormat cmd.OutputFormat
 			var err error
-			if outputFormat, err = cmd.GetOutputFormat(ctx); err != nil {
+			if outputFormat, err = cmd.GetOutputFormat(cliCmd); err != nil {
 				return err
 			}
 
---FILE---
@@ -13,7 +13,7 @@ import (
 	"github.com/manifoldco/promptui"
 	"github.com/pkg/browser"
 	"github.com/pkg/errors"
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 	"golang.org/x/term"
 
 	"github.com/spacelift-io/spacectl/browserauth"
@@ -36,7 +36,7 @@ func loginCommand() *cli.Command {
 	}
 }
 
-func loginAction(ctx *cli.Context) error {
+func loginAction(ctx context.Context, cliCmd *cli.Command) error {
 	var storedCredentials session.StoredCredentials
 
 	// Let's try to re-authenticate user.
@@ -45,18 +45,18 @@ func loginAction(ctx *cli.Context) error {
 		storedCredentials.Type = apiTokenProfile.Credentials.Type
 		profileAlias = apiTokenProfile.Alias
 
-		return loginUsingWebBrowser(ctx, &storedCredentials)
+		return loginUsingWebBrowser(ctx, cliCmd, &storedCredentials)
 	}
 
 	reader := bufio.NewReader(os.Stdin)
 
-	endpoint, err := readEndpoint(ctx, reader)
+	endpoint, err := readEndpoint(cliCmd, reader)
 	if err != nil {
 		return err
 	}
 	storedCredentials.Endpoint = endpoint
 
-	credentialsType, err := getCredentialsType(ctx)
+	credentialsType, err := getCredentialsType(cliCmd)
 	if err != nil {
 		return err
 	}
@@ -72,22 +72,22 @@ func loginAction(ctx *cli.Context) error {
 			return err
 		}
 	case session.CredentialsTypeAPIToken:
-		return loginUsingWebBrowser(ctx, &storedCredentials)
+		return loginUsingWebBrowser(ctx, cliCmd, &storedCredentials)
 	default:
 		return fmt.Errorf("invalid selection (%s), please try again", storedCredentials.Type)
 	}
 
 	// Check if the credentials are valid before we try persisting them.
-	if _, err := storedCredentials.Session(session.Defaults()); err != nil {
+	if _, err := storedCredentials.Session(ctx, session.Defaults()); err != nil {
 		return fmt.Errorf("credentials look invalid: %w", err)
 	}
 
 	return persistAccessCredentials(&storedCredentials)
 }
 
-func getCredentialsType(ctx *cli.Context) (session.CredentialsType, error) {
-	if ctx.IsSet(flagMethod.Name) {
-		got := methodToCredentialsType[ctx.String(flagMethod.Name)]
+func getCredentialsType(cliCmd *cli.Command) (session.CredentialsType, error) {
+	if cliCmd.IsSet(flagMethod.Name) {
+		got := methodToCredentialsType[cliCmd.String(flagMethod.Name)]
 		return got, nil
 	}
 
@@ -104,10 +104,10 @@ func getCredentialsType(ctx *cli.Context) (session.CredentialsType, error) {
 	return session.CredentialsType(result + 1), nil //nolint: gosec
 }
 
-func readEndpoint(ctx *cli.Context, reader *bufio.Reader) (string, error) {
+func readEndpoint(cliCmd *cli.Command, reader *bufio.Reader) (string, error) {
 	var endpoint string
-	if ctx.IsSet(flagEndpoint.Name) {
-		endpoint = ctx.String(flagEndpoint.Name)
+	if cliCmd.IsSet(flagEndpoint.Name) {
+		endpoint = cliCmd.String(flagEndpoint.Name)
 	} else {
 		fmt.Print("Enter Spacelift endpoint (eg. https://unicorn.app.spacelift.io/): ")
 
@@ -168,7 +168,7 @@ func loginUsingGitHubAccessToken(creds *session.StoredCredentials) error {
 	return nil
 }
 
-func loginUsingWebBrowser(_ *cli.Context, creds *session.StoredCredentials) error {
+func loginUsingWebBrowser(ctx context.Context, _ *cli.Command, creds *session.StoredCredentials) error {
 	// Begin the interactive browser auth flow
 	handler, err := browserauth.BeginWithBindAddress(creds, bindHost, bindPort)
 	if err != nil {
@@ -186,7 +186,7 @@ func loginUsingWebBrowser(_ *cli.Context, creds *session.StoredCredentials) erro
 	fmt.Println("Waiting for login...")
 
 	// Create a context that will timeout after 2 minutes while we wait for auth completion
-	waitCtx, cancel := context.WithTimeout(context.Background(), 2*time.Minute)
+	waitCtx, cancel := context.WithTimeout(ctx, 2*time.Minute)
 	defer cancel()
 
 	// Wait for the timeout or an auth callback
---FILE---
@@ -1,19 +1,21 @@
 package profile
 
 import (
-	"github.com/urfave/cli/v2"
+	"context"
+
+	"github.com/urfave/cli/v3"
 )
 
 func logoutCommand() *cli.Command {
 	return &cli.Command{
 		Name:      "logout",
 		Usage:     "Remove Spacelift credentials for an existing profile",
 		ArgsUsage: "<account-alias>",
-		Before: func(cliCtx *cli.Context) error {
-			_, err := setGlobalProfileAlias(cliCtx)
-			return err
+		Before: func(ctx context.Context, cliCmd *cli.Command) (context.Context, error) {
+			_, err := setGlobalProfileAlias(cliCmd)
+			return ctx, err
 		},
-		Action: func(*cli.Context) error {
+		Action: func(ctx context.Context, cliCmd *cli.Command) error {
 			return manager.Delete(profileAlias)
 		},
 	}
---FILE---
@@ -1,9 +1,10 @@
 package profile
 
 import (
+	"context"
 	"fmt"
 
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/client/session"
 )
@@ -17,14 +18,14 @@ func Command() *cli.Command {
 	return &cli.Command{
 		Name:  "profile",
 		Usage: "Manage Spacelift profiles",
-		Before: func(cliCtx *cli.Context) error {
+		Before: func(ctx context.Context, cliCmd *cli.Command) (context.Context, error) {
 			var err error
 			if manager, err = session.UserProfileManager(); err != nil {
-				return fmt.Errorf("could not initialize profile manager: %w", err)
+				return ctx, fmt.Errorf("could not initialize profile manager: %w", err)
 			}
-			return nil
+			return ctx, nil
 		},
-		Subcommands: []*cli.Command{
+		Commands: []*cli.Command{
 			currentCommand(),
 			exportTokenCommand(),
 			usageViewCSVCommand(),
---FILE---
@@ -1,19 +1,21 @@
 package profile
 
 import (
-	"github.com/urfave/cli/v2"
+	"context"
+
+	"github.com/urfave/cli/v3"
 )
 
 func selectCommand() *cli.Command {
 	return &cli.Command{
 		Name:      "select",
 		Usage:     "Select one of your Spacelift account profiles",
 		ArgsUsage: "<account-alias>",
-		Before: func(cliCtx *cli.Context) error {
-			_, err := setGlobalProfileAlias(cliCtx)
-			return err
+		Before: func(ctx context.Context, cliCmd *cli.Command) (context.Context, error) {
+			_, err := setGlobalProfileAlias(cliCmd)
+			return ctx, err
 		},
-		Action: func(*cli.Context) error {
+		Action: func(ctx context.Context, cliCmd *cli.Command) error {
 			return manager.Select(profileAlias)
 		},
 	}
---FILE---
@@ -2,13 +2,14 @@ package profile
 
 import (
 	"bufio"
+	"context"
 	"fmt"
 	"io"
 	"net/http"
 	"os"
 	"path/filepath"
 
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/internal/cmd"
 	"github.com/spacelift-io/spacectl/internal/cmd/authenticated"
@@ -31,10 +32,10 @@ func usageViewCSVCommand() *cli.Command {
 	}
 }
 
-func usageViewCsv(ctx *cli.Context) error {
+func usageViewCsv(ctx context.Context, cliCmd *cli.Command) error {
 	// prep http query
-	params := buildQueryParams(ctx)
-	req, err := http.NewRequestWithContext(ctx.Context, http.MethodGet, "/usageanalytics/csv", nil)
+	params := buildQueryParams(cliCmd)
+	req, err := http.NewRequestWithContext(ctx, http.MethodGet, "/usageanalytics/csv", nil)
 	if err != nil {
 		return fmt.Errorf("failed to create an HTTP request: %w", err)
 	}
@@ -57,8 +58,8 @@ func usageViewCsv(ctx *cli.Context) error {
 
 	// process a response
 	var filePath string
-	if ctx.IsSet(flagUsageViewCSVFile.Name) {
-		filePath = ctx.String(flagUsageViewCSVFile.Name)
+	if cliCmd.IsSet(flagUsageViewCSVFile.Name) {
+		filePath = cliCmd.String(flagUsageViewCSVFile.Name)
 		fd, err := os.OpenFile(filepath.Clean(filePath), os.O_CREATE|os.O_WRONLY|os.O_EXCL, 0600)
 		if err != nil {
 			return fmt.Errorf("failed to open a file descriptor: %w", err)
@@ -81,15 +82,15 @@ func usageViewCsv(ctx *cli.Context) error {
 	return nil
 }
 
-func buildQueryParams(ctx *cli.Context) map[string]string {
+func buildQueryParams(cliCmd *cli.Command) map[string]string {
 	params := make(map[string]string)
 
-	params["since"] = ctx.String(flagUsageViewCSVSince.Name)
-	params["until"] = ctx.String(flagUsageViewCSVUntil.Name)
-	params["aspect"] = ctx.String(flagUsageViewCSVAspect.Name)
+	params["since"] = cliCmd.String(flagUsageViewCSVSince.Name)
+	params["until"] = cliCmd.String(flagUsageViewCSVUntil.Name)
+	params["aspect"] = cliCmd.String(flagUsageViewCSVAspect.Name)
 
-	if ctx.String(flagUsageViewCSVAspect.Name) == "run-minutes" {
-		params["groupBy"] = ctx.String(flagUsageViewCSVGroupBy.Name)
+	if cliCmd.String(flagUsageViewCSVAspect.Name) == "run-minutes" {
+		params["groupBy"] = cliCmd.String(flagUsageViewCSVGroupBy.Name)
 	}
 
 	return params
---FILE---
@@ -1,36 +1,37 @@
 package provider
 
 import (
+	"context"
 	"fmt"
 	"os"
 
 	"github.com/ProtonMail/gopenpgp/v2/crypto"
 	"github.com/shurcooL/graphql"
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/internal/cmd/authenticated"
 	"github.com/spacelift-io/spacectl/internal/cmd/provider/internal"
 )
 
 func addGPGKey() cli.ActionFunc {
-	return func(cliCtx *cli.Context) error {
-		keyGenerate := cliCtx.Bool(flagKeyGenerate.Name)
-		keyImport := cliCtx.Bool(flagKeyImport.Name)
+	return func(ctx context.Context, cliCmd *cli.Command) error {
+		keyGenerate := cliCmd.Bool(flagKeyGenerate.Name)
+		keyImport := cliCmd.Bool(flagKeyImport.Name)
 
 		if keyGenerate == keyImport {
 			return fmt.Errorf("either --%s or --%s must be specified", flagKeyGenerate.Name, flagKeyImport.Name)
 		}
 
-		keyName := cliCtx.String(flagKeyName.Name)
-		keyPath := cliCtx.String(flagKeyPath.Name)
+		keyName := cliCmd.String(flagKeyName.Name)
+		keyPath := cliCmd.String(flagKeyPath.Name)
 
 		var asciiArmor string
 		var err error
 
 		if keyGenerate {
-			asciiArmor, err = generateGPGKey(cliCtx, keyName, keyPath)
+			asciiArmor, err = generateGPGKey(cliCmd, keyName, keyPath)
 		} else {
-			asciiArmor, err = importGPGKey(cliCtx, keyPath)
+			asciiArmor, err = importGPGKey(cliCmd, keyPath)
 		}
 
 		if err != nil {
@@ -46,7 +47,7 @@ func addGPGKey() cli.ActionFunc {
 			"asciiArmor": graphql.String(asciiArmor),
 		}
 
-		if err := authenticated.Client.Mutate(cliCtx.Context, &mutation, variables); err != nil {
+		if err := authenticated.Client.Mutate(ctx, &mutation, variables); err != nil {
 			return err
 		}
 
@@ -56,8 +57,8 @@ func addGPGKey() cli.ActionFunc {
 	}
 }
 
-func generateGPGKey(cliCtx *cli.Context, keyName, keyPath string) (string, error) {
-	email := cliCtx.String(flagKeyEmail.Name)
+func generateGPGKey(cliCmd *cli.Command, keyName, keyPath string) (string, error) {
+	email := cliCmd.String(flagKeyEmail.Name)
 	if email == "" {
 		return "", fmt.Errorf("--%s must be specified", flagKeyEmail.Name)
 	}
@@ -81,7 +82,7 @@ func generateGPGKey(cliCtx *cli.Context, keyName, keyPath string) (string, error
 	return key.GetArmoredPublicKey()
 }
 
-func importGPGKey(_ *cli.Context, keyPath string) (string, error) {
+func importGPGKey(_ *cli.Command, keyPath string) (string, error) {
 	// #nosec G304
 	bytes, err := os.ReadFile(keyPath)
 	if err != nil {
---FILE---
@@ -7,20 +7,20 @@ import (
 
 	"github.com/pkg/errors"
 	"github.com/shurcooL/graphql"
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/client/structs"
 	"github.com/spacelift-io/spacectl/internal/cmd/authenticated"
 	"github.com/spacelift-io/spacectl/internal/cmd/provider/internal"
 )
 
 func createVersion(useHeadersFromAPI bool) cli.ActionFunc {
-	return func(cliCtx *cli.Context) error {
+	return func(ctx context.Context, cliCmd *cli.Command) error {
 		// Assuming that spacectl is ran from the root of the repository,
 		// containing the release artifacts in the "dist" directory.
-		dir := cliCtx.String(flagGoReleaserDir.Name)
+		dir := cliCmd.String(flagGoReleaserDir.Name)
 
-		providerType := cliCtx.String(flagProviderType.Name)
+		providerType := cliCmd.String(flagProviderType.Name)
 
 		fmt.Println("Retrieving release data from ", dir)
 		versionData, err := internal.BuildGoReleaserVersionData(dir)
@@ -54,10 +54,10 @@ func createVersion(useHeadersFromAPI bool) cli.ActionFunc {
 			"provider": graphql.ID(providerType),
 			"input": TerraformProviderVersionInput{
 				Number:           versionData.Metadata.Version,
-				ProtocolVersions: cliCtx.StringSlice(flagProviderVersionProtocols.Name),
+				ProtocolVersions: cliCmd.StringSlice(flagProviderVersionProtocols.Name),
 				SHASumsFileSHA:   checksumsFileChecksum,
 				SignatureFileSHA: signatureFileChecksum,
-				SigningKeyID:     cliCtx.String(flagGPGKeyID.Name),
+				SigningKeyID:     cliCmd.String(flagGPGKeyID.Name),
 			},
 		}
 
@@ -81,7 +81,7 @@ func createVersion(useHeadersFromAPI bool) cli.ActionFunc {
 				} `graphql:"terraformProviderVersionCreate(provider: $provider, input: $input)"`
 			}
 
-			if err := authenticated.Client.Mutate(cliCtx.Context, &createMutation, variables); err != nil {
+			if err := authenticated.Client.Mutate(ctx, &createMutation, variables); err != nil {
 				return err
 			}
 
@@ -103,7 +103,7 @@ func createVersion(useHeadersFromAPI bool) cli.ActionFunc {
 				} `graphql:"terraformProviderVersionCreate(provider: $provider, input: $input)"`
 			}
 
-			if err := authenticated.Client.Mutate(cliCtx.Context, &createMutation, variables); err != nil {
+			if err := authenticated.Client.Mutate(ctx, &createMutation, variables); err != nil {
 				return err
 			}
 
@@ -117,12 +117,12 @@ func createVersion(useHeadersFromAPI bool) cli.ActionFunc {
 		}
 
 		fmt.Println("Uploading the checksums file")
-		if err := checksumsFile.Upload(cliCtx.Context, dir, sha256SumsUploadURL, sha256SumsUploadHeaders); err != nil {
+		if err := checksumsFile.Upload(ctx, dir, sha256SumsUploadURL, sha256SumsUploadHeaders); err != nil {
 			return errors.Wrap(err, "could not upload checksums file")
 		}
 
 		fmt.Println("Uploading the signatures file")
-		if err := signatureFile.Upload(cliCtx.Context, dir, sha256SumsSigUploadURL, sha256SumsSigUploadHeaders); err != nil {
+		if err := signatureFile.Upload(ctx, dir, sha256SumsSigUploadURL, sha256SumsSigUploadHeaders); err != nil {
 			return errors.Wrap(err, "could not upload signature file")
 		}
 
@@ -133,11 +133,11 @@ func createVersion(useHeadersFromAPI bool) cli.ActionFunc {
 			}
 
 			if useHeadersFromAPI {
-				if err := registerPlatformV2(cliCtx.Context, dir, versionID, &archives[i]); err != nil {
+				if err := registerPlatformV2(ctx, dir, versionID, &archives[i]); err != nil {
 					return err
 				}
 			} else {
-				if err := registerPlatform(cliCtx.Context, dir, versionID, &archives[i]); err != nil {
+				if err := registerPlatform(ctx, dir, versionID, &archives[i]); err != nil {
 					return err
 				}
 			}
@@ -161,7 +161,7 @@ func createVersion(useHeadersFromAPI bool) cli.ActionFunc {
 
 		fmt.Println("Uploading the changelog")
 
-		if err := authenticated.Client.Mutate(cliCtx.Context, &changelogMutation, variables); err != nil {
+		if err := authenticated.Client.Mutate(ctx, &changelogMutation, variables); err != nil {
 			return errors.Wrap(err, "could not update changelog")
 		}
 
---FILE---
@@ -1,26 +1,27 @@
 package provider
 
 import (
+	"context"
 	"fmt"
 
 	"github.com/shurcooL/graphql"
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/internal/cmd/authenticated"
 	"github.com/spacelift-io/spacectl/internal/cmd/provider/internal"
 )
 
 func deleteVersion() cli.ActionFunc {
-	return func(cliCtx *cli.Context) (err error) {
-		versionID := cliCtx.String(flagRequiredVersionID.Name)
+	return func(ctx context.Context, cliCmd *cli.Command) (err error) {
+		versionID := cliCmd.String(flagRequiredVersionID.Name)
 
 		var deleteMutation struct {
 			DeleteVersion *internal.Version `graphql:"terraformProviderVersionDelete(version: $version)"`
 		}
 
 		variables := map[string]any{"version": graphql.ID(versionID)}
 
-		if err := authenticated.Client.Mutate(cliCtx.Context, &deleteMutation, variables); err != nil {
+		if err := authenticated.Client.Mutate(ctx, &deleteMutation, variables); err != nil {
 			return fmt.Errorf("could not delete Terraform provider version: %w", err)
 		}
 
---FILE---
@@ -1,6 +1,6 @@
 package provider
 
-import "github.com/urfave/cli/v2"
+import "github.com/urfave/cli/v3"
 
 var flagKeyGenerate = &cli.BoolFlag{
 	Name:  "generate",
@@ -45,7 +45,7 @@ var flagProviderType = &cli.StringFlag{
 var flagProviderVersionProtocols = &cli.StringSliceFlag{
 	Name:  "protocols",
 	Usage: "Terraform plugin protocols supported by the provider",
-	Value: cli.NewStringSlice("5.0"),
+	Value: []string{"5.0"},
 }
 
 var flagGoReleaserDir = &cli.StringFlag{
@@ -63,6 +63,6 @@ var flagRequiredVersionID = &cli.StringFlag{
 var flagGPGKeyID = &cli.StringFlag{
 	Name:     "gpg-key-id",
 	Usage:    "ID of the GPG key used to sign the provider version",
-	EnvVars:  []string{"GPG_KEY_ID"},
+	Sources:  cli.EnvVars("GPG_KEY_ID"),
 	Required: true,
 }
---FILE---
@@ -1,18 +1,19 @@
 package provider
 
 import (
+	"context"
 	"fmt"
 
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/internal/cmd"
 	"github.com/spacelift-io/spacectl/internal/cmd/authenticated"
 	"github.com/spacelift-io/spacectl/internal/cmd/provider/internal"
 )
 
 func listGPGKeys() cli.ActionFunc {
-	return func(cliCtx *cli.Context) error {
-		outputFormat, err := cmd.GetOutputFormat(cliCtx)
+	return func(ctx context.Context, cliCmd *cli.Command) error {
+		outputFormat, err := cmd.GetOutputFormat(cliCmd)
 		if err != nil {
 			return err
 		}
@@ -21,7 +22,7 @@ func listGPGKeys() cli.ActionFunc {
 			GPGKeys internal.GPGKeys `graphql:"gpgKeys"`
 		}
 
-		if err := authenticated.Client.Query(cliCtx.Context, &query, nil); err != nil {
+		if err := authenticated.Client.Query(ctx, &query, nil); err != nil {
 			return err
 		}
 
---FILE---
@@ -1,19 +1,20 @@
 package provider
 
 import (
+	"context"
 	"fmt"
 
 	"github.com/shurcooL/graphql"
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/internal/cmd"
 	"github.com/spacelift-io/spacectl/internal/cmd/authenticated"
 	"github.com/spacelift-io/spacectl/internal/cmd/provider/internal"
 )
 
 func listVersions() cli.ActionFunc {
-	return func(cliCtx *cli.Context) (err error) {
-		outputFormat, err := cmd.GetOutputFormat(cliCtx)
+	return func(ctx context.Context, cliCmd *cli.Command) (err error) {
+		outputFormat, err := cmd.GetOutputFormat(cliCmd)
 		if err != nil {
 			return err
 		}
@@ -24,10 +25,10 @@ func listVersions() cli.ActionFunc {
 			} `graphql:"terraformProvider(id: $id)"`
 		}
 
-		providerType := cliCtx.String(flagProviderType.Name)
+		providerType := cliCmd.String(flagProviderType.Name)
 
 		variables := map[string]any{"id": graphql.ID(providerType)}
-		if err := authenticated.Client.Query(cliCtx.Context, &query, variables); err != nil {
+		if err := authenticated.Client.Query(ctx, &query, variables); err != nil {
 			return fmt.Errorf("could not list Terraform provider versions: %w", err)
 		}
 
---FILE---
@@ -1,7 +1,7 @@
 package provider
 
 import (
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/internal/cmd"
 	"github.com/spacelift-io/spacectl/internal/cmd/authenticated"
---FILE---
@@ -1,26 +1,27 @@
 package provider
 
 import (
+	"context"
 	"fmt"
 
 	"github.com/shurcooL/graphql"
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/internal/cmd/authenticated"
 	"github.com/spacelift-io/spacectl/internal/cmd/provider/internal"
 )
 
 func publishVersion() cli.ActionFunc {
-	return func(cliCtx *cli.Context) (err error) {
-		versionID := cliCtx.String(flagRequiredVersionID.Name)
+	return func(ctx context.Context, cliCmd *cli.Command) (err error) {
+		versionID := cliCmd.String(flagRequiredVersionID.Name)
 
 		var publishMutation struct {
 			PublishVersion internal.Version `graphql:"terraformProviderVersionPublish(version: $version)"`
 		}
 
 		variables := map[string]any{"version": graphql.ID(versionID)}
 
-		if err := authenticated.Client.Mutate(cliCtx.Context, &publishMutation, variables); err != nil {
+		if err := authenticated.Client.Mutate(ctx, &publishMutation, variables); err != nil {
 			return fmt.Errorf("could not publish Terraform provider version: %w", err)
 		}
 
---FILE---
@@ -1,25 +1,26 @@
 package provider
 
 import (
+	"context"
 	"fmt"
 
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/internal/cmd/authenticated"
 	"github.com/spacelift-io/spacectl/internal/cmd/provider/internal"
 )
 
 func revokeGPGKey() cli.ActionFunc {
-	return func(cliCtx *cli.Context) error {
-		keyID := cliCtx.String(flagKeyID.Name)
+	return func(ctx context.Context, cliCmd *cli.Command) error {
+		keyID := cliCmd.String(flagKeyID.Name)
 
 		var mutation struct {
 			RevokeGPGKey internal.GPGKey `graphql:"gpgKeyRevoke(id: $id)"`
 		}
 
 		variables := map[string]any{"id": keyID}
 
-		if err := authenticated.Client.Mutate(cliCtx.Context, &mutation, variables); err != nil {
+		if err := authenticated.Client.Mutate(ctx, &mutation, variables); err != nil {
 			return err
 		}
 
---FILE---
@@ -1,26 +1,27 @@
 package provider
 
 import (
+	"context"
 	"fmt"
 
 	"github.com/shurcooL/graphql"
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/internal/cmd/authenticated"
 	"github.com/spacelift-io/spacectl/internal/cmd/provider/internal"
 )
 
 func revokeVersion() cli.ActionFunc {
-	return func(cliCtx *cli.Context) (err error) {
-		versionID := cliCtx.String(flagRequiredVersionID.Name)
+	return func(ctx context.Context, cliCmd *cli.Command) (err error) {
+		versionID := cliCmd.String(flagRequiredVersionID.Name)
 
 		var revokeMutation struct {
 			RevokeVersion internal.Version `graphql:"terraformProviderVersionRevoke(version: $version)"`
 		}
 
 		variables := map[string]any{"version": graphql.ID(versionID)}
 
-		if err := authenticated.Client.Mutate(cliCtx.Context, &revokeMutation, variables); err != nil {
+		if err := authenticated.Client.Mutate(ctx, &revokeMutation, variables); err != nil {
 			return fmt.Errorf("could not revoke Terraform provider version: %w", err)
 		}
 
---FILE---
@@ -1,6 +1,12 @@
 package runexternaldependency
 
-import "github.com/urfave/cli/v2"
+import "github.com/urfave/cli/v3"
+
+var flagRunID = &cli.StringFlag{
+	Name:     "run-id",
+	Usage:    "[Required] ID of the run",
+	Required: true,
+}
 
 var flagRunExternalDependencyID = &cli.StringFlag{
 	Name:     "id",
---FILE---
@@ -1,18 +1,19 @@
 package runexternaldependency
 
 import (
+	"context"
 	"fmt"
 	"slices"
 	"strings"
 
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/internal/cmd/authenticated"
 )
 
-func markRunExternalDependencyAsCompleted(cliCtx *cli.Context) error {
-	externalDependencyID := cliCtx.String(flagRunExternalDependencyID.Name)
-	status := cliCtx.String(flagStatus.Name)
+func markRunExternalDependencyAsCompleted(ctx context.Context, cliCmd *cli.Command) error {
+	externalDependencyID := cliCmd.String(flagRunExternalDependencyID.Name)
+	status := cliCmd.String(flagStatus.Name)
 
 	var mutation struct {
 		RunExternalDependencyMarkAsFinished struct {
@@ -30,7 +31,7 @@ func markRunExternalDependencyAsCompleted(cliCtx *cli.Context) error {
 		"status":     RunExternalDependencyStatus(strings.ToUpper(status)),
 	}
 
-	if err := authenticated.Client.Mutate(cliCtx.Context, &mutation, variables); err != nil {
+	if err := authenticated.Client.Mutate(ctx, &mutation, variables); err != nil {
 		return err
 	}
 
---FILE---
@@ -1,7 +1,7 @@
 package runexternaldependency
 
 import (
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/internal/cmd"
 	"github.com/spacelift-io/spacectl/internal/cmd/authenticated"
---FILE---
@@ -8,7 +8,7 @@ import (
 	"strings"
 
 	"github.com/shurcooL/graphql"
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/internal/cmd/authenticated"
 )
@@ -26,13 +26,13 @@ var flagSkipConfirmation = &cli.BoolFlag{
 }
 
 func deleteStack() cli.ActionFunc {
-	return func(cliCtx *cli.Context) error {
-		stackID, err := getStackID(cliCtx)
+	return func(ctx context.Context, cliCmd *cli.Command) error {
+		stackID, err := getStackID(cliCmd)
 		if err != nil {
 			return err
 		}
 
-		if !cliCtx.Bool(flagSkipConfirmation.Name) {
+		if !cliCmd.Bool(flagSkipConfirmation.Name) {
 			fmt.Print("Are you sure you want to delete this stack? (y/n): ")
 
 			reader := bufio.NewReader(os.Stdin)
@@ -47,7 +47,7 @@ func deleteStack() cli.ActionFunc {
 			}
 		}
 
-		destroyResources := cliCtx.Bool(flagDestroyResources.Name)
+		destroyResources := cliCmd.Bool(flagDestroyResources.Name)
 
 		fmt.Printf("Deleting stack %s\n", stackID)
 		if destroyResources {
@@ -65,8 +65,6 @@ func deleteStack() cli.ActionFunc {
 			"destroyResources": graphql.Boolean(destroyResources),
 		}
 
-		ctx := context.Background()
-
 		if err := authenticated.Client.Mutate(ctx, &mutation, variables); err != nil {
 			return err
 		}
---FILE---
@@ -1,23 +1,24 @@
 package stack
 
 import (
+	"context"
 	"fmt"
 
 	"github.com/pkg/errors"
 	"github.com/shurcooL/graphql"
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/internal/cmd"
 	"github.com/spacelift-io/spacectl/internal/cmd/authenticated"
 )
 
-func dependenciesOn(cliCtx *cli.Context) error {
-	outputFormat, err := cmd.GetOutputFormat(cliCtx)
+func dependenciesOn(ctx context.Context, cliCmd *cli.Command) error {
+	outputFormat, err := cmd.GetOutputFormat(cliCmd)
 	if err != nil {
 		return err
 	}
 
-	got, err := dependenciesListOneStack(cliCtx)
+	got, err := dependenciesListOneStack(ctx, cliCmd)
 	if err != nil {
 		return err
 	}
@@ -32,13 +33,13 @@ func dependenciesOn(cliCtx *cli.Context) error {
 	return fmt.Errorf("unknown output format: %v", outputFormat)
 }
 
-func dependenciesOff(cliCtx *cli.Context) error {
-	outputFormat, err := cmd.GetOutputFormat(cliCtx)
+func dependenciesOff(ctx context.Context, cliCmd *cli.Command) error {
+	outputFormat, err := cmd.GetOutputFormat(cliCmd)
 	if err != nil {
 		return err
 	}
 
-	got, err := dependenciesListOneStack(cliCtx)
+	got, err := dependenciesListOneStack(ctx, cliCmd)
 	if err != nil {
 		return err
 	}
@@ -53,8 +54,8 @@ func dependenciesOff(cliCtx *cli.Context) error {
 	return fmt.Errorf("unknown output format: %v", outputFormat)
 }
 
-func dependenciesListOneStack(cliCtx *cli.Context) (*stackWithDependencies, error) {
-	id, err := getStackID(cliCtx)
+func dependenciesListOneStack(ctx context.Context, cliCmd *cli.Command) (*stackWithDependencies, error) {
+	id, err := getStackID(cliCmd)
 	if err != nil {
 		return nil, err
 	}
@@ -64,7 +65,7 @@ func dependenciesListOneStack(cliCtx *cli.Context) (*stackWithDependencies, erro
 	}
 
 	variables := map[string]any{"id": graphql.ID(id)}
-	if err := authenticated.Client.Query(cliCtx.Context, &query, variables); err != nil {
+	if err := authenticated.Client.Query(ctx, &query, variables); err != nil {
 		return nil, errors.Wrap(err, "failed to query one stack")
 	}
 
---FILE---
@@ -1,10 +1,11 @@
 package stack
 
 import (
+	"context"
 	"fmt"
 
 	"github.com/shurcooL/graphql"
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/internal/cmd/authenticated"
 )
@@ -24,21 +25,21 @@ type (
 	}
 )
 
-func enable(cliCtx *cli.Context) error {
-	return enableDisable[stackEnableMutation](cliCtx)
+func enable(ctx context.Context, cliCmd *cli.Command) error {
+	return enableDisable[stackEnableMutation](ctx, cliCmd)
 }
 
-func disable(cliCtx *cli.Context) error {
-	return enableDisable[stackDisableMutation](cliCtx)
+func disable(ctx context.Context, cliCmd *cli.Command) error {
+	return enableDisable[stackDisableMutation](ctx, cliCmd)
 }
 
-func enableDisable[T any](cliCtx *cli.Context) error {
-	stackID, err := getStackID(cliCtx)
+func enableDisable[T any](ctx context.Context, cliCmd *cli.Command) error {
+	stackID, err := getStackID(cliCmd)
 	if err != nil {
 		return err
 	}
 
-	if nArgs := cliCtx.NArg(); nArgs != 0 {
+	if nArgs := cliCmd.NArg(); nArgs != 0 {
 		return fmt.Errorf("expected zero arguments but got %d", nArgs)
 	}
 
@@ -47,5 +48,5 @@ func enableDisable[T any](cliCtx *cli.Context) error {
 		"stack": graphql.ID(stackID),
 	}
 
-	return authenticated.Client.Mutate(cliCtx.Context, &mutation, variables)
+	return authenticated.Client.Mutate(ctx, &mutation, variables)
 }
---FILE---
@@ -1,6 +1,7 @@
 package stack
 
 import (
+	"context"
 	"encoding/base64"
 	"fmt"
 	"io"
@@ -10,7 +11,7 @@ import (
 
 	"github.com/pkg/errors"
 	"github.com/shurcooL/graphql"
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/internal/cmd"
 	"github.com/spacelift-io/spacectl/internal/cmd/authenticated"
@@ -81,15 +82,15 @@ type listEnvQuery struct {
 
 type listEnvCommand struct{}
 
-func setVar(cliCtx *cli.Context) error {
-	if nArgs := cliCtx.NArg(); nArgs != 2 {
+func setVar(ctx context.Context, cliCmd *cli.Command) error {
+	if nArgs := cliCmd.NArg(); nArgs != 2 {
 		return fmt.Errorf("expected two arguments to `environment setvar` but got %d", nArgs)
 	}
 
-	envName := cliCtx.Args().Get(0)
-	envValue := cliCtx.Args().Get(1)
+	envName := cliCmd.Args().Get(0)
+	envValue := cliCmd.Args().Get(1)
 
-	stackID, err := getStackID(cliCtx)
+	stackID, err := getStackID(cliCmd)
 	if err != nil {
 		return err
 	}
@@ -108,11 +109,11 @@ func setVar(cliCtx *cli.Context) error {
 			ID:        graphql.ID(envName),
 			Type:      envVarTypeConfig,
 			Value:     graphql.String(envValue),
-			WriteOnly: graphql.Boolean(cliCtx.Bool(flagEnvironmentWriteOnly.Name)),
+			WriteOnly: graphql.Boolean(cliCmd.Bool(flagEnvironmentWriteOnly.Name)),
 		},
 	}
 
-	if err := authenticated.Client.Mutate(cliCtx.Context, &mutation, variables); err != nil {
+	if err := authenticated.Client.Mutate(ctx, &mutation, variables); err != nil {
 		return err
 	}
 
@@ -127,13 +128,13 @@ func setVar(cliCtx *cli.Context) error {
 	return nil
 }
 
-func (e *listEnvCommand) listEnv(cliCtx *cli.Context) error {
-	outputFormat, err := cmd.GetOutputFormat(cliCtx)
+func (e *listEnvCommand) listEnv(ctx context.Context, cliCmd *cli.Command) error {
+	outputFormat, err := cmd.GetOutputFormat(cliCmd)
 	if err != nil {
 		return err
 	}
 
-	stackID, err := getStackID(cliCtx)
+	stackID, err := getStackID(cliCmd)
 	if err != nil {
 		return err
 	}
@@ -143,7 +144,7 @@ func (e *listEnvCommand) listEnv(cliCtx *cli.Context) error {
 		"stack": graphql.ID(stackID),
 	}
 
-	if err := authenticated.Client.Query(cliCtx.Context, &query, variables); err != nil {
+	if err := authenticated.Client.Query(ctx, &query, variables); err != nil {
 		return err
 	}
 
@@ -280,11 +281,11 @@ func (o *listEnvElementOutput) trimmedValue() string {
 	return valueNoNewlines
 }
 
-func mountFile(cliCtx *cli.Context) error {
-	nArgs := cliCtx.NArg()
+func mountFile(ctx context.Context, cliCmd *cli.Command) error {
+	nArgs := cliCmd.NArg()
 
-	envName := cliCtx.Args().Get(0)
-	stackID, err := getStackID(cliCtx)
+	envName := cliCmd.Args().Get(0)
+	stackID, err := getStackID(cliCmd)
 	if err != nil {
 		return err
 	}
@@ -299,7 +300,7 @@ func mountFile(cliCtx *cli.Context) error {
 			return fmt.Errorf("couldn't read from STDIN: %w", err)
 		}
 	case 2:
-		filePath := cliCtx.Args().Get(1)
+		filePath := cliCmd.Args().Get(1)
 
 		if fileContent, err = os.ReadFile(filePath); err != nil {
 			return fmt.Errorf("couldn't read file from %s: %w", filePath, err)
@@ -322,11 +323,11 @@ func mountFile(cliCtx *cli.Context) error {
 			ID:        graphql.ID(envName),
 			Type:      fileTypeConfig,
 			Value:     graphql.String(base64.StdEncoding.EncodeToString(fileContent)),
-			WriteOnly: graphql.Boolean(cliCtx.Bool(flagEnvironmentWriteOnly.Name)),
+			WriteOnly: graphql.Boolean(cliCmd.Bool(flagEnvironmentWriteOnly.Name)),
 		},
 	}
 
-	if err := authenticated.Client.Mutate(cliCtx.Context, &mutation, variables); err != nil {
+	if err := authenticated.Client.Mutate(ctx, &mutation, variables); err != nil {
 		return err
 	}
 
@@ -336,17 +337,17 @@ func mountFile(cliCtx *cli.Context) error {
 	return nil
 }
 
-func deleteEnvironment(cliCtx *cli.Context) error {
-	stackID, err := getStackID(cliCtx)
+func deleteEnvironment(ctx context.Context, cliCmd *cli.Command) error {
+	stackID, err := getStackID(cliCmd)
 	if err != nil {
 		return err
 	}
 
-	if nArgs := cliCtx.NArg(); nArgs != 1 {
+	if nArgs := cliCmd.NArg(); nArgs != 1 {
 		return fmt.Errorf("expecting environment delete as only one agument, got %d instead", nArgs)
 	}
 
-	envName := cliCtx.Args().Get(0)
+	envName := cliCmd.Args().Get(0)
 
 	var mutation struct {
 		ConfigElement *struct {
@@ -359,7 +360,7 @@ func deleteEnvironment(cliCtx *cli.Context) error {
 		"id":    graphql.ID(envName),
 	}
 
-	if err := authenticated.Client.Mutate(cliCtx.Context, &mutation, variables); err != nil {
+	if err := authenticated.Client.Mutate(ctx, &mutation, variables); err != nil {
 		return err
 	}
 
---FILE---
@@ -1,6 +1,6 @@
 package stack
 
-import "github.com/urfave/cli/v2"
+import "github.com/urfave/cli/v3"
 
 // flagStackID is flag used for passing the ID for a stack.
 //
---FILE---
@@ -8,55 +8,55 @@ import (
 	"strings"
 
 	"github.com/shurcooL/graphql"
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/client/structs"
 	"github.com/spacelift-io/spacectl/internal"
 	"github.com/spacelift-io/spacectl/internal/cmd"
 )
 
 func listStacks() cli.ActionFunc {
-	return func(cliCtx *cli.Context) error {
-		outputFormat, err := cmd.GetOutputFormat(cliCtx)
+	return func(ctx context.Context, cliCmd *cli.Command) error {
+		outputFormat, err := cmd.GetOutputFormat(cliCmd)
 		if err != nil {
 			return err
 		}
 
 		var limit *uint
-		if cliCtx.IsSet(cmd.FlagLimit.Name) {
-			if cliCtx.Uint(cmd.FlagLimit.Name) == 0 {
+		if cliCmd.IsSet(cmd.FlagLimit.Name) {
+			if cliCmd.Uint(cmd.FlagLimit.Name) == 0 {
 				return fmt.Errorf("limit must be greater than 0")
 			}
 
-			if cliCtx.Uint(cmd.FlagLimit.Name) >= math.MaxInt32 {
+			if cliCmd.Uint(cmd.FlagLimit.Name) >= math.MaxInt32 {
 				return fmt.Errorf("limit must be less than %d", math.MaxInt32)
 			}
 
-			limit = internal.Ptr(cliCtx.Uint(cmd.FlagLimit.Name))
+			limit = internal.Ptr(cliCmd.Uint(cmd.FlagLimit.Name))
 		}
 
 		var search *string
-		if cliCtx.IsSet(cmd.FlagSearch.Name) {
-			if cliCtx.String(cmd.FlagSearch.Name) == "" {
+		if cliCmd.IsSet(cmd.FlagSearch.Name) {
+			if cliCmd.String(cmd.FlagSearch.Name) == "" {
 				return fmt.Errorf("search must be non-empty")
 			}
 
-			search = internal.Ptr(cliCtx.String(cmd.FlagSearch.Name))
+			search = internal.Ptr(cliCmd.String(cmd.FlagSearch.Name))
 		}
 
 		switch outputFormat {
 		case cmd.OutputFormatTable:
-			return listStacksTable(cliCtx, search, limit)
+			return listStacksTable(ctx, cliCmd, search, limit)
 		case cmd.OutputFormatJSON:
-			return listStacksJSON(cliCtx, search, limit)
+			return listStacksJSON(ctx, search, limit)
 		}
 
 		return fmt.Errorf("unknown output format: %v", outputFormat)
 	}
 }
 
 func listStacksJSON(
-	ctx *cli.Context,
+	ctx context.Context,
 	search *string,
 	limit *uint,
 ) error {
@@ -70,7 +70,7 @@ func listStacksJSON(
 		fullTextSearch = graphql.NewString(graphql.String(*search))
 	}
 
-	stacks, err := searchAllStacks(ctx.Context, structs.SearchInput{
+	stacks, err := searchAllStacks(ctx, structs.SearchInput{
 		First:          first,
 		FullTextSearch: fullTextSearch,
 	})
@@ -82,7 +82,8 @@ func listStacksJSON(
 }
 
 func listStacksTable(
-	ctx *cli.Context,
+	ctx context.Context,
+	cliCmd *cli.Command,
 	search *string,
 	limit *uint,
 ) error {
@@ -105,13 +106,13 @@ func listStacksTable(
 		},
 	}
 
-	stacks, err := searchAllStacks(ctx.Context, input)
+	stacks, err := searchAllStacks(ctx, input)
 	if err != nil {
 		return err
 	}
 
 	columns := []string{"Name", "ID", "Commit", "Author", "State", "Worker Pool", "Locked By"}
-	if ctx.Bool(cmd.FlagShowLabels.Name) {
+	if cliCmd.Bool(cmd.FlagShowLabels.Name) {
 		columns = append(columns, "Labels")
 	}
 
@@ -126,7 +127,7 @@ func listStacksTable(
 			s.WorkerPool.Name,
 			s.LockedBy,
 		}
-		if ctx.Bool(cmd.FlagShowLabels.Name) {
+		if cliCmd.Bool(cmd.FlagShowLabels.Name) {
 			row = append(row, strings.Join(s.Labels, ", "))
 		}
 
---FILE---
@@ -10,7 +10,7 @@ import (
 
 	"github.com/mholt/archiver/v3"
 	"github.com/shurcooL/graphql"
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/client/structs"
 	"github.com/spacelift-io/spacectl/internal"
@@ -19,13 +19,13 @@ import (
 )
 
 func localPreview(useHeaders bool) cli.ActionFunc {
-	return func(cliCtx *cli.Context) error {
-		envVars, err := parseEnvVariablesForLocalPreview(cliCtx)
+	return func(ctx context.Context, cliCmd *cli.Command) error {
+		envVars, err := parseEnvVariablesForLocalPreview(cliCmd)
 		if err != nil {
 			return err
 		}
 
-		stack, err := getStack[stack](cliCtx)
+		stack, err := getStack[stack](cliCmd)
 		if err != nil {
 			return err
 		}
@@ -35,10 +35,8 @@ func localPreview(useHeaders bool) cli.ActionFunc {
 			return fmt.Errorf("local preview has not been enabled for this stack, please enable local preview in the stack settings: %s", linkToStack)
 		}
 
-		ctx := context.Background()
-
 		var packagePath *string
-		if cliCtx.Bool(flagProjectRootOnly.Name) {
+		if cliCmd.Bool(flagProjectRootOnly.Name) {
 			root, err := getGitRepositorySubdir()
 			if err != nil {
 				return fmt.Errorf("couldn't get the packagePath: %w", err)
@@ -47,21 +45,21 @@ func localPreview(useHeaders bool) cli.ActionFunc {
 		}
 
 		var runMetadata *string
-		if cliCtx.IsSet(flagRunMetadata.Name) {
-			runMetadata = nullable.OfValue(cliCtx.String(flagRunMetadata.Name))
+		if cliCmd.IsSet(flagRunMetadata.Name) {
+			runMetadata = nullable.OfValue(cliCmd.String(flagRunMetadata.Name))
 		}
 
 		runID, err := createLocalPreviewRun(
 			ctx,
 			LocalPreviewOptions{
 				StackID:            stack.ID,
 				EnvironmentVars:    envVars,
-				Targets:            cliCtx.StringSlice(flagTarget.Name),
+				Targets:            cliCmd.StringSlice(flagTarget.Name),
 				Path:               packagePath,
-				FindRepositoryRoot: !cliCtx.Bool(flagNoFindRepositoryRoot.Name),
-				DisregardGitignore: cliCtx.IsSet(flagDisregardGitignore.Name),
+				FindRepositoryRoot: !cliCmd.Bool(flagNoFindRepositoryRoot.Name),
+				DisregardGitignore: cliCmd.IsSet(flagDisregardGitignore.Name),
 				UseHeaders:         useHeaders,
-				NoUpload:           cliCtx.Bool(flagNoUpload.Name),
+				NoUpload:           cliCmd.Bool(flagNoUpload.Name),
 				RunMetadata:        runMetadata,
 				ShowUploadProgress: true,
 			},
@@ -79,7 +77,7 @@ func localPreview(useHeaders bool) cli.ActionFunc {
 		)
 		fmt.Println("The live run can be visited at", linkToRun)
 
-		if cliCtx.Bool(flagNoTail.Name) {
+		if cliCmd.Bool(flagNoTail.Name) {
 			return nil
 		}
 
@@ -116,17 +114,17 @@ func parseEnvVar(env string, envVars []EnvironmentVariable, mutateKey func(strin
 	}), nil
 }
 
-func parseEnvVariablesForLocalPreview(cliCtx *cli.Context) ([]EnvironmentVariable, error) {
+func parseEnvVariablesForLocalPreview(cliCmd *cli.Command) ([]EnvironmentVariable, error) {
 	envVars := make([]EnvironmentVariable, 0)
 
 	var err error
-	for _, ev := range cliCtx.StringSlice(flagOverrideEnvVars.Name) {
+	for _, ev := range cliCmd.StringSlice(flagOverrideEnvVars.Name) {
 		if envVars, err = parseEnvVar(ev, envVars, nil); err != nil {
 			return nil, err
 		}
 	}
 
-	for _, ev := range cliCtx.StringSlice(flagOverrideEnvVarsTF.Name) {
+	for _, ev := range cliCmd.StringSlice(flagOverrideEnvVarsTF.Name) {
 		if envVars, err = parseEnvVar(ev, envVars, func(s string) string {
 			return strings.Join([]string{"TF_", s}, "")
 		}); err != nil {
---FILE---
@@ -1,10 +1,11 @@
 package stack
 
 import (
+	"context"
 	"fmt"
 
 	"github.com/shurcooL/graphql"
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/internal/cmd/authenticated"
 )
@@ -26,14 +27,14 @@ var flagStackLockNote = &cli.StringFlag{
 	Required: false,
 }
 
-func lock(cliCtx *cli.Context) error {
-	stackID, err := getStackID(cliCtx)
+func lock(ctx context.Context, cliCmd *cli.Command) error {
+	stackID, err := getStackID(cliCmd)
 	if err != nil {
 		return err
 	}
-	note := cliCtx.String(flagStackLockNote.Name)
+	note := cliCmd.String(flagStackLockNote.Name)
 
-	if nArgs := cliCtx.NArg(); nArgs != 0 {
+	if nArgs := cliCmd.NArg(); nArgs != 0 {
 		return fmt.Errorf("expected zero arguments but got %d", nArgs)
 	}
 
@@ -43,16 +44,16 @@ func lock(cliCtx *cli.Context) error {
 		"note":  graphql.String(note),
 	}
 
-	return authenticated.Client.Mutate(cliCtx.Context, &mutation, variables)
+	return authenticated.Client.Mutate(ctx, &mutation, variables)
 }
 
-func unlock(cliCtx *cli.Context) error {
-	stackID, err := getStackID(cliCtx)
+func unlock(ctx context.Context, cliCmd *cli.Command) error {
+	stackID, err := getStackID(cliCmd)
 	if err != nil {
 		return err
 	}
 
-	if nArgs := cliCtx.NArg(); nArgs != 0 {
+	if nArgs := cliCmd.NArg(); nArgs != 0 {
 		return fmt.Errorf("expected zero arguments but got %d", nArgs)
 	}
 
@@ -61,5 +62,5 @@ func unlock(cliCtx *cli.Context) error {
 		"stack": graphql.ID(stackID),
 	}
 
-	return authenticated.Client.Mutate(cliCtx.Context, &mutation, variables)
+	return authenticated.Client.Mutate(ctx, &mutation, variables)
 }
---FILE---
@@ -40,7 +40,7 @@ func registerListStacksTool(s *server.MCPServer) {
 		mcp.WithDescription(`Retrieve a paginated list of Spacelift stacks. Use the pagination cursor to navigate through multiple pages of results.`),
 		mcp.WithToolAnnotation(mcp.ToolAnnotation{
 			Title:        "List Stacks",
-			ReadOnlyHint: true,
+			ReadOnlyHint: mcp.ToBoolPtr(true),
 		}),
 		mcp.WithNumber("limit", mcp.Description("The maximum number of stacks to return, default is 50")),
 		mcp.WithString("search", mcp.Description("Perform a full text search on stack name, description, and tags")),
@@ -49,18 +49,18 @@ func registerListStacksTool(s *server.MCPServer) {
 
 	s.AddTool(stacksTool, func(ctx context.Context, request mcp.CallToolRequest) (*mcp.CallToolResult, error) {
 		limit := 50
-		if request.Params.Arguments["limit"] != nil {
-			limit = int(request.Params.Arguments["limit"].(float64))
+		if request.GetArguments()["limit"] != nil {
+			limit = int(request.GetArguments()["limit"].(float64))
 		}
 		var fullTextSearch *graphql.String
-		if request.Params.Arguments["search"] != nil {
-			search := request.Params.Arguments["search"].(string)
+		if request.GetArguments()["search"] != nil {
+			search := request.GetArguments()["search"].(string)
 			fullTextSearch = graphql.NewString(graphql.String(search))
 		}
 
 		var nextPageCursor *graphql.String
-		if request.Params.Arguments["next_page_cursor"] != nil {
-			cursor := request.Params.Arguments["next_page_cursor"].(string)
+		if request.GetArguments()["next_page_cursor"] != nil {
+			cursor := request.GetArguments()["next_page_cursor"].(string)
 			nextPageCursor = graphql.NewString(graphql.String(cursor))
 		}
 
@@ -103,18 +103,18 @@ func registerListStackRunsTool(s *server.MCPServer) {
 		mcp.WithDescription(`Retrieve a paginated list of tracked runs (runs making changes in resources) for a specific Spacelift stack Use the pagination cursor to navigate through the run history. This tool does not include proposed (preview) runs`),
 		mcp.WithToolAnnotation(mcp.ToolAnnotation{
 			Title:        "List Stack Runs",
-			ReadOnlyHint: true,
+			ReadOnlyHint: mcp.ToBoolPtr(true),
 		}),
 		mcp.WithString("stack_id", mcp.Description("The ID of the stack to list runs for"), mcp.Required()),
 		mcp.WithString("next_page_cursor", mcp.Description("The pagination cursor to use for fetching the next page of results")),
 	)
 
 	s.AddTool(stackRunsTool, func(ctx context.Context, request mcp.CallToolRequest) (*mcp.CallToolResult, error) {
-		stackID := request.Params.Arguments["stack_id"].(string)
+		stackID := request.GetArguments()["stack_id"].(string)
 
 		var before *string
-		if request.Params.Arguments["next_page_cursor"] != nil {
-			cursor := request.Params.Arguments["next_page_cursor"].(string)
+		if request.GetArguments()["next_page_cursor"] != nil {
+			cursor := request.GetArguments()["next_page_cursor"].(string)
 			before = &cursor
 		}
 
@@ -160,18 +160,18 @@ func registerListStackProposedRunsTool(s *server.MCPServer) {
 		mcp.WithDescription(`Retrieve a paginated list of preview (including local preview) runs (runs showing preview of introduced changes) for a specific Spacelift stack Use the pagination cursor to navigate through the run history. This tools does not include tracked runs`),
 		mcp.WithToolAnnotation(mcp.ToolAnnotation{
 			Title:        "List Stack Runs",
-			ReadOnlyHint: true,
+			ReadOnlyHint: mcp.ToBoolPtr(true),
 		}),
 		mcp.WithString("stack_id", mcp.Description("The ID of the stack to list runs for"), mcp.Required()),
 		mcp.WithString("next_page_cursor", mcp.Description("The pagination cursor to use for fetching the next page of results")),
 	)
 
 	s.AddTool(stackRunsTool, func(ctx context.Context, request mcp.CallToolRequest) (*mcp.CallToolResult, error) {
-		stackID := request.Params.Arguments["stack_id"].(string)
+		stackID := request.GetArguments()["stack_id"].(string)
 
 		var before *string
-		if request.Params.Arguments["next_page_cursor"] != nil {
-			cursor := request.Params.Arguments["next_page_cursor"].(string)
+		if request.GetArguments()["next_page_cursor"] != nil {
+			cursor := request.GetArguments()["next_page_cursor"].(string)
 			before = &cursor
 		}
 
@@ -217,15 +217,15 @@ func registerGetStackRunTool(s *server.MCPServer) {
 		mcp.WithDescription(`Retrieve a specific run for a Spacelift stack. Use the pagination cursor to navigate through the run history.`),
 		mcp.WithToolAnnotation(mcp.ToolAnnotation{
 			Title:        "Get Stack Run",
-			ReadOnlyHint: true,
+			ReadOnlyHint: mcp.ToBoolPtr(true),
 		}),
 		mcp.WithString("stack_id", mcp.Description("The ID of the stack to list runs for"), mcp.Required()),
 		mcp.WithString("run_id", mcp.Description("The ID of the run to retrieve"), mcp.Required()),
 	)
 
 	s.AddTool(stackRunsTool, func(ctx context.Context, request mcp.CallToolRequest) (*mcp.CallToolResult, error) {
-		stackID := request.Params.Arguments["stack_id"].(string)
-		runID := request.Params.Arguments["run_id"].(string)
+		stackID := request.GetArguments()["stack_id"].(string)
+		runID := request.GetArguments()["run_id"].(string)
 
 		var query struct {
 			Stack *struct {
@@ -261,7 +261,7 @@ func registerGetStackRunLogsTool(s *server.MCPServer) {
 		mcp.WithDescription(`Retrieve logs for a specific run of a Spacelift stack. Shows output generated during the run execution, including commands, errors, and results. You can use skip and limit parameters to retrieve specific line ranges.`),
 		mcp.WithToolAnnotation(mcp.ToolAnnotation{
 			Title:        "Get Stack Run Logs",
-			ReadOnlyHint: true,
+			ReadOnlyHint: mcp.ToBoolPtr(true),
 		}),
 		mcp.WithString("stack_id", mcp.Description("The ID of the stack"), mcp.Required()),
 		mcp.WithString("run_id", mcp.Description("The ID of the run"), mcp.Required()),
@@ -270,19 +270,19 @@ func registerGetStackRunLogsTool(s *server.MCPServer) {
 	)
 
 	s.AddTool(stackRunLogsTool, func(ctx context.Context, request mcp.CallToolRequest) (*mcp.CallToolResult, error) {
-		stackID := request.Params.Arguments["stack_id"].(string)
-		runID := request.Params.Arguments["run_id"].(string)
+		stackID := request.GetArguments()["stack_id"].(string)
+		runID := request.GetArguments()["run_id"].(string)
 
 		var skip, limit *int
-		if request.Params.Arguments["skip"] != nil {
-			skipVal := int(request.Params.Arguments["skip"].(float64))
+		if request.GetArguments()["skip"] != nil {
+			skipVal := int(request.GetArguments()["skip"].(float64))
 			if skipVal >= 0 {
 				skip = &skipVal
 			}
 		}
 
-		if request.Params.Arguments["limit"] != nil {
-			limitVal := int(request.Params.Arguments["limit"].(float64))
+		if request.GetArguments()["limit"] != nil {
+			limitVal := int(request.GetArguments()["limit"].(float64))
 			if limitVal >= 0 {
 				limit = &limitVal
 			}
@@ -357,15 +357,15 @@ func registerGetStackRunChangesTool(s *server.MCPServer) {
 		mcp.WithDescription(`Retrieve the resource changes detected or applied during a specific Spacelift stack run.`),
 		mcp.WithToolAnnotation(mcp.ToolAnnotation{
 			Title:        "Get Stack Run Changes",
-			ReadOnlyHint: true,
+			ReadOnlyHint: mcp.ToBoolPtr(true),
 		}),
 		mcp.WithString("stack_id", mcp.Description("The ID of the stack"), mcp.Required()),
 		mcp.WithString("run_id", mcp.Description("The ID of the run"), mcp.Required()),
 	)
 
 	s.AddTool(stackRunChangesTool, func(ctx context.Context, request mcp.CallToolRequest) (*mcp.CallToolResult, error) {
-		stackID := request.Params.Arguments["stack_id"].(string)
-		runID := request.Params.Arguments["run_id"].(string)
+		stackID := request.GetArguments()["stack_id"].(string)
+		runID := request.GetArguments()["run_id"].(string)
 
 		changes, err := getRunChanges(ctx, stackID, runID)
 		if err != nil {
@@ -399,12 +399,12 @@ func registerTriggerStackRunTool(s *server.MCPServer) {
 	)
 
 	s.AddTool(stackRunTriggerTool, func(ctx context.Context, request mcp.CallToolRequest) (*mcp.CallToolResult, error) {
-		stackID := request.Params.Arguments["stack_id"].(string)
+		stackID := request.GetArguments()["stack_id"].(string)
 
 		// Default run type is TRACKED
 		runType := "TRACKED"
-		if request.Params.Arguments["run_type"] != nil {
-			runType = request.Params.Arguments["run_type"].(string)
+		if request.GetArguments()["run_type"] != nil {
+			runType = request.GetArguments()["run_type"].(string)
 		}
 
 		var mutation struct {
@@ -419,8 +419,8 @@ func registerTriggerStackRunTool(s *server.MCPServer) {
 			"type":  structs.NewRunType(runType),
 		}
 
-		if request.Params.Arguments["commit_sha"] != nil {
-			commitSha := request.Params.Arguments["commit_sha"].(string)
+		if request.GetArguments()["commit_sha"] != nil {
+			commitSha := request.GetArguments()["commit_sha"].(string)
 			variables["sha"] = graphql.NewString(graphql.String(commitSha))
 		}
 
@@ -450,8 +450,8 @@ func registerDiscardStackRunTool(s *server.MCPServer) {
 	)
 
 	s.AddTool(stackRunDiscardTool, func(ctx context.Context, request mcp.CallToolRequest) (*mcp.CallToolResult, error) {
-		stackID := request.Params.Arguments["stack_id"].(string)
-		runID := request.Params.Arguments["run_id"].(string)
+		stackID := request.GetArguments()["stack_id"].(string)
+		runID := request.GetArguments()["run_id"].(string)
 
 		var mutation struct {
 			RunDiscard struct {
@@ -490,8 +490,8 @@ func registerConfirmStackRunTool(s *server.MCPServer) {
 	)
 
 	s.AddTool(stackRunConfirmTool, func(ctx context.Context, request mcp.CallToolRequest) (*mcp.CallToolResult, error) {
-		stackID := request.Params.Arguments["stack_id"].(string)
-		runID := request.Params.Arguments["run_id"].(string)
+		stackID := request.GetArguments()["stack_id"].(string)
+		runID := request.GetArguments()["run_id"].(string)
 
 		var mutation struct {
 			RunConfirm struct {
@@ -524,13 +524,13 @@ func registerListResourcesTool(s *server.MCPServer) {
 		mcp.WithDescription(`Retrieve a list of infrastructure resources managed by all Spacelift stacks or a specific stack.`),
 		mcp.WithToolAnnotation(mcp.ToolAnnotation{
 			Title:        "List Resources",
-			ReadOnlyHint: true,
+			ReadOnlyHint: mcp.ToBoolPtr(true),
 		}),
 		mcp.WithString("stack_id", mcp.Description("The ID of the stack. If not provided, resources for all stacks will be listed")),
 	)
 
 	s.AddTool(resourcesTool, func(ctx context.Context, request mcp.CallToolRequest) (*mcp.CallToolResult, error) {
-		if stackID, ok := request.Params.Arguments["stack_id"].(string); ok && stackID != "" {
+		if stackID, ok := request.GetArguments()["stack_id"].(string); ok && stackID != "" {
 			return listResourcesForOneStack(ctx, stackID)
 		}
 
@@ -557,7 +557,7 @@ func registerLocalPreviewTool(s *server.MCPServer, options McpOptions) {
 	)
 
 	s.AddTool(localPreviewTool, func(ctx context.Context, request mcp.CallToolRequest) (*mcp.CallToolResult, error) {
-		stackID := request.Params.Arguments["stack_id"].(string)
+		stackID := request.GetArguments()["stack_id"].(string)
 
 		stack, err := stackGetByID[stack](ctx, stackID)
 		if errors.Is(err, errNoStackFound) {
@@ -573,8 +573,8 @@ func registerLocalPreviewTool(s *server.MCPServer, options McpOptions) {
 		}
 
 		var envVars []EnvironmentVariable
-		if request.Params.Arguments["environment_variables"] != nil {
-			v := request.Params.Arguments["environment_variables"].(map[string]any)
+		if request.GetArguments()["environment_variables"] != nil {
+			v := request.GetArguments()["environment_variables"].(map[string]any)
 			for k, v := range v {
 				if o, ok := v.(string); ok {
 					envVars = append(envVars, EnvironmentVariable{
@@ -586,8 +586,8 @@ func registerLocalPreviewTool(s *server.MCPServer, options McpOptions) {
 		}
 
 		var targets []string
-		if request.Params.Arguments["targets"] != nil {
-			v := request.Params.Arguments["targets"].([]any)
+		if request.GetArguments()["targets"] != nil {
+			v := request.GetArguments()["targets"].([]any)
 			for _, t := range v {
 				if o, ok := t.(string); ok {
 					targets = append(targets, o)
@@ -596,12 +596,12 @@ func registerLocalPreviewTool(s *server.MCPServer, options McpOptions) {
 		}
 
 		var path *string
-		if p, ok := request.Params.Arguments["path"].(string); ok && p != "" {
+		if p, ok := request.GetArguments()["path"].(string); ok && p != "" {
 			path = &p
 		}
 
 		awaitForCompletion := true
-		if a, ok := request.Params.Arguments["await_for_completion"].(string); ok && a != "" {
+		if a, ok := request.GetArguments()["await_for_completion"].(string); ok && a != "" {
 			awaitForCompletion = a == "true"
 		}
 
---FILE---
@@ -12,23 +12,23 @@ import (
 	"github.com/pkg/browser"
 	"github.com/pkg/errors"
 	"github.com/shurcooL/graphql"
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/client/structs"
 	"github.com/spacelift-io/spacectl/internal/cmd/authenticated"
 )
 
-func openCommandInBrowser(cliCtx *cli.Context) error {
-	if stackID := cliCtx.String(flagStackID.Name); stackID != "" {
+func openCommandInBrowser(ctx context.Context, cliCmd *cli.Command) error {
+	if stackID := cliCmd.String(flagStackID.Name); stackID != "" {
 		return browser.OpenURL(authenticated.Client.URL(
 			"/stack/%s",
 			stackID,
 		))
 	}
 
-	ignoreSubdir := cliCtx.Bool(flagIgnoreSubdir.Name)
-	getCurrentBranch := cliCtx.Bool(flagCurrentBranch.Name)
-	count := cliCtx.Int(flagSearchCount.Name)
+	ignoreSubdir := cliCmd.Bool(flagIgnoreSubdir.Name)
+	getCurrentBranch := cliCmd.Bool(flagCurrentBranch.Name)
+	count := cliCmd.Int(flagSearchCount.Name)
 
 	var subdir *string
 	if !ignoreSubdir {
@@ -53,7 +53,7 @@ func openCommandInBrowser(cliCtx *cli.Context) error {
 		return err
 	}
 
-	return findAndOpenStackInBrowser(cliCtx.Context, &stackSearchParams{
+	return findAndOpenStackInBrowser(ctx, &stackSearchParams{
 		count:          count,
 		projectRoot:    subdir,
 		repositoryName: name,
---FILE---
@@ -1,12 +1,13 @@
 package stack
 
 import (
+	"context"
 	"fmt"
 	"strconv"
 
 	"github.com/pkg/errors"
 	"github.com/shurcooL/graphql"
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/internal/cmd"
 	"github.com/spacelift-io/spacectl/internal/cmd/authenticated"
@@ -29,14 +30,14 @@ type showOutputsQuery struct {
 
 type showOutputsStackCommand struct{}
 
-func (c *showOutputsStackCommand) showOutputs(cliCtx *cli.Context) error {
-	stackID, err := getStackID(cliCtx)
+func (c *showOutputsStackCommand) showOutputs(ctx context.Context, cliCmd *cli.Command) error {
+	stackID, err := getStackID(cliCmd)
 	if err != nil {
 		return err
 	}
-	outputID := cliCtx.String(flagOutputID.Name)
+	outputID := cliCmd.String(flagOutputID.Name)
 
-	outputFormat, err := cmd.GetOutputFormat(cliCtx)
+	outputFormat, err := cmd.GetOutputFormat(cliCmd)
 	if err != nil {
 		return err
 	}
@@ -46,7 +47,7 @@ func (c *showOutputsStackCommand) showOutputs(cliCtx *cli.Context) error {
 		"stackId": graphql.ID(stackID),
 	}
 
-	if err := authenticated.Client.Query(cliCtx.Context, &query, variables); err != nil {
+	if err := authenticated.Client.Query(ctx, &query, variables); err != nil {
 		return errors.Wrapf(err, "failed to query for stack ID %q", stackID)
 	}
 
---FILE---
@@ -1,46 +1,48 @@
 package stack
 
 import (
+	"context"
+
 	"github.com/pkg/errors"
 	"github.com/shurcooL/graphql"
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/internal/cmd"
 	"github.com/spacelift-io/spacectl/internal/cmd/authenticated"
 )
 
-func resourcesList(cliCtx *cli.Context) error {
-	stackID, err := getStackID(cliCtx)
+func resourcesList(ctx context.Context, cliCmd *cli.Command) error {
+	stackID, err := getStackID(cliCmd)
 	if err != nil {
 		if !errors.Is(err, errNoStackFound) {
 			return err
 		}
 
-		return resourcesListAllStacks(cliCtx)
+		return resourcesListAllStacks(ctx)
 	}
 
-	return resourcesListOneStack(cliCtx, stackID)
+	return resourcesListOneStack(ctx, stackID)
 }
 
-func resourcesListOneStack(cliCtx *cli.Context, id string) error {
+func resourcesListOneStack(ctx context.Context, id string) error {
 	var query struct {
 		Stack stackWithResources `graphql:"stack(id: $id)"`
 	}
 
 	variables := map[string]any{"id": graphql.ID(id)}
-	if err := authenticated.Client.Query(cliCtx.Context, &query, variables); err != nil {
+	if err := authenticated.Client.Query(ctx, &query, variables); err != nil {
 		return errors.Wrap(err, "failed to query one stack")
 	}
 
 	return cmd.OutputJSON(query.Stack)
 }
 
-func resourcesListAllStacks(cliCtx *cli.Context) error {
+func resourcesListAllStacks(ctx context.Context) error {
 	var query struct {
 		Stacks []stackWithResources `graphql:"stacks" json:"stacks,omitempty"`
 	}
 
-	if err := authenticated.Client.Query(cliCtx.Context, &query, map[string]interface{}{}); err != nil {
+	if err := authenticated.Client.Query(ctx, &query, map[string]interface{}{}); err != nil {
 		return errors.Wrap(err, "failed to query list of stacks")
 	}
 
---FILE---
@@ -5,14 +5,14 @@ import (
 	"fmt"
 
 	"github.com/shurcooL/graphql"
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/internal/cmd/authenticated"
 )
 
 func runCancel() cli.ActionFunc {
-	return func(cliCtx *cli.Context) error {
-		stackID, err := getStackID(cliCtx)
+	return func(ctx context.Context, cliCmd *cli.Command) error {
+		stackID, err := getStackID(cliCmd)
 		if err != nil {
 			return err
 		}
@@ -25,11 +25,9 @@ func runCancel() cli.ActionFunc {
 
 		variables := map[string]interface{}{
 			"stack": graphql.ID(stackID),
-			"run":   graphql.ID(cliCtx.String(flagRequiredRun.Name)),
+			"run":   graphql.ID(cliCmd.String(flagRequiredRun.Name)),
 		}
 
-		ctx := context.Background()
-
 		if err := authenticated.Client.Mutate(ctx, &mutation, variables); err != nil {
 			return err
 		}
@@ -42,7 +40,7 @@ func runCancel() cli.ActionFunc {
 			mutation.RunDiscard.ID,
 		))
 
-		if !cliCtx.Bool(flagTail.Name) {
+		if !cliCmd.Bool(flagTail.Name) {
 			return nil
 		}
 
---FILE---
@@ -5,20 +5,20 @@ import (
 
 	"github.com/pkg/errors"
 	"github.com/shurcooL/graphql"
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/internal/cmd"
 	"github.com/spacelift-io/spacectl/internal/cmd/authenticated"
 )
 
-func runChanges(cliCtx *cli.Context) error {
-	stackID, err := getStackID(cliCtx)
+func runChanges(ctx context.Context, cliCmd *cli.Command) error {
+	stackID, err := getStackID(cliCmd)
 	if err != nil {
 		return err
 	}
-	run := cliCtx.String(flagRequiredRun.Name)
+	run := cliCmd.String(flagRequiredRun.Name)
 
-	result, err := getRunChanges(cliCtx.Context, stackID, run)
+	result, err := getRunChanges(ctx, stackID, run)
 	if err != nil {
 		return err
 	}
---FILE---
@@ -5,15 +5,15 @@ import (
 	"fmt"
 
 	"github.com/shurcooL/graphql"
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/internal"
 	"github.com/spacelift-io/spacectl/internal/cmd/authenticated"
 )
 
 func runConfirm() cli.ActionFunc {
-	return func(cliCtx *cli.Context) error {
-		stackID, err := getStackID(cliCtx)
+	return func(ctx context.Context, cliCmd *cli.Command) error {
+		stackID, err := getStackID(cliCmd)
 		if err != nil {
 			return err
 		}
@@ -26,14 +26,12 @@ func runConfirm() cli.ActionFunc {
 
 		variables := map[string]interface{}{
 			"stack": graphql.ID(stackID),
-			"run":   graphql.ID(cliCtx.String(flagRequiredRun.Name)),
+			"run":   graphql.ID(cliCmd.String(flagRequiredRun.Name)),
 		}
 
-		ctx := context.Background()
-
 		var requestOpts []graphql.RequestOption
-		if cliCtx.IsSet(flagRunMetadata.Name) {
-			requestOpts = append(requestOpts, graphql.WithHeader(internal.UserProvidedRunMetadataHeader, cliCtx.String(flagRunMetadata.Name)))
+		if cliCmd.IsSet(flagRunMetadata.Name) {
+			requestOpts = append(requestOpts, graphql.WithHeader(internal.UserProvidedRunMetadataHeader, cliCmd.String(flagRunMetadata.Name)))
 		}
 
 		if err := authenticated.Client.Mutate(ctx, &mutation, variables, requestOpts...); err != nil {
@@ -48,7 +46,7 @@ func runConfirm() cli.ActionFunc {
 			mutation.RunConfirm.ID,
 		))
 
-		if !cliCtx.Bool(flagTail.Name) {
+		if !cliCmd.Bool(flagTail.Name) {
 			return nil
 		}
 
---FILE---
@@ -1,21 +1,22 @@
 package stack
 
 import (
+	"context"
 	"fmt"
 
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/internal/cmd/authenticated"
 )
 
-func runDeprioritize(cliCtx *cli.Context) error {
-	stackID, err := getStackID(cliCtx)
+func runDeprioritize(ctx context.Context, cliCmd *cli.Command) error {
+	stackID, err := getStackID(cliCmd)
 	if err != nil {
 		return err
 	}
-	runID := cliCtx.String(flagRequiredRun.Name)
+	runID := cliCmd.String(flagRequiredRun.Name)
 
-	mutation, err := setRunPriority(cliCtx.Context, stackID, runID, false)
+	mutation, err := setRunPriority(ctx, stackID, runID, false)
 	if err != nil {
 		return err
 	}
@@ -27,11 +28,11 @@ func runDeprioritize(cliCtx *cli.Context) error {
 		mutation.SetRunPriority.ID,
 	))
 
-	if !cliCtx.Bool(flagTail.Name) {
+	if !cliCmd.Bool(flagTail.Name) {
 		return nil
 	}
 
-	terminal, err := runLogsWithAction(cliCtx.Context, stackID, mutation.SetRunPriority.ID, nil)
+	terminal, err := runLogsWithAction(ctx, stackID, mutation.SetRunPriority.ID, nil)
 	if err != nil {
 		return err
 	}
---FILE---
@@ -5,14 +5,14 @@ import (
 	"fmt"
 
 	"github.com/shurcooL/graphql"
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/internal/cmd/authenticated"
 )
 
 func runDiscard() cli.ActionFunc {
-	return func(cliCtx *cli.Context) error {
-		stackID, err := getStackID(cliCtx)
+	return func(ctx context.Context, cliCmd *cli.Command) error {
+		stackID, err := getStackID(cliCmd)
 		if err != nil {
 			return err
 		}
@@ -25,11 +25,9 @@ func runDiscard() cli.ActionFunc {
 
 		variables := map[string]interface{}{
 			"stack": graphql.ID(stackID),
-			"run":   graphql.ID(cliCtx.String(flagRequiredRun.Name)),
+			"run":   graphql.ID(cliCmd.String(flagRequiredRun.Name)),
 		}
 
-		ctx := context.Background()
-
 		if err := authenticated.Client.Mutate(ctx, &mutation, variables); err != nil {
 			return err
 		}
@@ -42,7 +40,7 @@ func runDiscard() cli.ActionFunc {
 			mutation.RunDiscard.ID,
 		))
 
-		if !cliCtx.Bool(flagTail.Name) {
+		if !cliCmd.Bool(flagTail.Name) {
 			return nil
 		}
 
---FILE---
@@ -7,36 +7,36 @@ import (
 	"time"
 
 	"github.com/pkg/errors"
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/internal/cmd"
 	"github.com/spacelift-io/spacectl/internal/cmd/authenticated"
 	"github.com/spacelift-io/spacectl/internal/nullable"
 )
 
-func runList(cliCtx *cli.Context) error {
-	outputFormat, err := cmd.GetOutputFormat(cliCtx)
+func runList(ctx context.Context, cliCmd *cli.Command) error {
+	outputFormat, err := cmd.GetOutputFormat(cliCmd)
 	if err != nil {
 		return err
 	}
 
-	stackID, err := getStackID(cliCtx)
+	stackID, err := getStackID(cliCmd)
 	if err != nil {
 		return err
 	}
-	maxResults := cliCtx.Int(flagMaxResults.Name)
-	showPreview := cliCtx.Bool(flagPreviewRuns.Name)
+	maxResults := cliCmd.Int(flagMaxResults.Name)
+	showPreview := cliCmd.Bool(flagPreviewRuns.Name)
 
 	switch outputFormat {
 	case cmd.OutputFormatTable:
-		return listRunsTable(cliCtx.Context, maxResults, func(ctx context.Context, before *string) ([]runsTableQuery, error) {
+		return listRunsTable(ctx, maxResults, func(ctx context.Context, before *string) ([]runsTableQuery, error) {
 			if showPreview {
 				return queryPreviewRuns[runsTableQuery](ctx, stackID, before)
 			}
 			return queryTrackedRuns[runsTableQuery](ctx, stackID, before)
 		})
 	case cmd.OutputFormatJSON:
-		return listRunsJSON(cliCtx.Context, maxResults, func(ctx context.Context, before *string) ([]runsJSONQuery, error) {
+		return listRunsJSON(ctx, maxResults, func(ctx context.Context, before *string) ([]runsJSONQuery, error) {
 			if showPreview {
 				return queryPreviewRuns[runsJSONQuery](ctx, stackID, before)
 			}
---FILE---
@@ -7,7 +7,7 @@ import (
 
 	"github.com/pkg/errors"
 	"github.com/shurcooL/graphql"
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/client/structs"
 	"github.com/spacelift-io/spacectl/internal/cmd/authenticated"
@@ -19,19 +19,19 @@ import (
 // for example to confirm a run.
 type actionOnRunState func(state structs.RunState, stackID, runID string) error
 
-func runLogs(cliCtx *cli.Context) error {
-	stackID, err := getStackID(cliCtx)
+func runLogs(ctx context.Context, cliCmd *cli.Command) error {
+	stackID, err := getStackID(cliCmd)
 	if err != nil {
 		return err
 	}
 
-	if (!cliCtx.IsSet(flagRun.Name) && !cliCtx.IsSet(flagRunLatest.Name)) ||
-		(cliCtx.IsSet(flagRun.Name) && cliCtx.IsSet(flagRunLatest.Name)) {
+	if (!cliCmd.IsSet(flagRun.Name) && !cliCmd.IsSet(flagRunLatest.Name)) ||
+		(cliCmd.IsSet(flagRun.Name) && cliCmd.IsSet(flagRunLatest.Name)) {
 		return errors.New("you must specify either --run or --run-latest")
 	}
 
-	runID := cliCtx.String(flagRun.Name)
-	if cliCtx.IsSet(flagRunLatest.Name) {
+	runID := cliCmd.String(flagRun.Name)
+	if cliCmd.IsSet(flagRunLatest.Name) {
 		type runsQuery struct {
 			ID string `graphql:"id"`
 		}
@@ -43,7 +43,7 @@ func runLogs(cliCtx *cli.Context) error {
 		}
 
 		var before *string
-		if err := authenticated.Client.Query(cliCtx.Context, &query, map[string]interface{}{"stackId": stackID, "before": before}); err != nil {
+		if err := authenticated.Client.Query(ctx, &query, map[string]interface{}{"stackId": stackID, "before": before}); err != nil {
 			return errors.Wrap(err, "failed to query run list")
 		}
 
@@ -60,7 +60,7 @@ func runLogs(cliCtx *cli.Context) error {
 		fmt.Println("Using latest run", runID)
 	}
 
-	_, err = runLogsWithAction(context.Background(), stackID, runID, nil)
+	_, err = runLogsWithAction(ctx, stackID, runID, nil)
 	return err
 }
 
---FILE---
@@ -5,19 +5,19 @@ import (
 	"fmt"
 
 	"github.com/shurcooL/graphql"
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/internal/cmd/authenticated"
 )
 
-func runPrioritize(cliCtx *cli.Context) error {
-	stackID, err := getStackID(cliCtx)
+func runPrioritize(ctx context.Context, cliCmd *cli.Command) error {
+	stackID, err := getStackID(cliCmd)
 	if err != nil {
 		return err
 	}
-	runID := cliCtx.String(flagRequiredRun.Name)
+	runID := cliCmd.String(flagRequiredRun.Name)
 
-	mutation, err := setRunPriority(cliCtx.Context, stackID, runID, true)
+	mutation, err := setRunPriority(ctx, stackID, runID, true)
 	if err != nil {
 		return err
 	}
@@ -29,11 +29,11 @@ func runPrioritize(cliCtx *cli.Context) error {
 		mutation.SetRunPriority.ID,
 	))
 
-	if !cliCtx.Bool(flagTail.Name) {
+	if !cliCmd.Bool(flagTail.Name) {
 		return nil
 	}
 
-	terminal, err := runLogsWithAction(cliCtx.Context, stackID, mutation.SetRunPriority.ID, nil)
+	terminal, err := runLogsWithAction(ctx, stackID, mutation.SetRunPriority.ID, nil)
 	if err != nil {
 		return err
 	}
---FILE---
@@ -1,35 +1,36 @@
 package stack
 
 import (
+	"context"
 	"fmt"
 	"strings"
 
 	"github.com/manifoldco/promptui"
 	"github.com/shurcooL/graphql"
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/internal/cmd/authenticated"
 )
 
 const rocketEmoji = "\U0001F680"
 
-func runReplan(cliCtx *cli.Context) error {
-	stackID, err := getStackID(cliCtx)
+func runReplan(ctx context.Context, cliCmd *cli.Command) error {
+	stackID, err := getStackID(cliCmd)
 	if err != nil {
 		return err
 	}
 
-	runID := cliCtx.String(flagRequiredRun.Name)
+	runID := cliCmd.String(flagRequiredRun.Name)
 
 	var resources []string
-	if cliCtx.Bool(flagInteractive.Name) {
+	if cliCmd.Bool(flagInteractive.Name) {
 		var err error
-		resources, err = interactiveResourceSelection(cliCtx, stackID, runID)
+		resources, err = interactiveResourceSelection(ctx, stackID, runID)
 		if err != nil {
 			return err
 		}
 	} else {
-		resources = cliCtx.StringSlice(flagResources.Name)
+		resources = cliCmd.StringSlice(flagResources.Name)
 	}
 
 	if len(resources) == 0 {
@@ -53,7 +54,7 @@ func runReplan(cliCtx *cli.Context) error {
 		"targets": targets,
 	}
 
-	if err := authenticated.Client.Mutate(cliCtx.Context, &mutation, variables); err != nil {
+	if err := authenticated.Client.Mutate(ctx, &mutation, variables); err != nil {
 		return err
 	}
 
@@ -64,20 +65,20 @@ func runReplan(cliCtx *cli.Context) error {
 		mutation.RunTargetedReplan.ID,
 	))
 
-	if !cliCtx.Bool(flagTail.Name) {
+	if !cliCmd.Bool(flagTail.Name) {
 		return nil
 	}
 
-	terminal, err := runLogsWithAction(cliCtx.Context, stackID, mutation.RunTargetedReplan.ID, nil)
+	terminal, err := runLogsWithAction(ctx, stackID, mutation.RunTargetedReplan.ID, nil)
 	if err != nil {
 		return err
 	}
 
 	return terminal.Error()
 }
 
-func interactiveResourceSelection(cliCtx *cli.Context, stackID, runID string) ([]string, error) {
-	resources, err := getRunChanges(cliCtx.Context, stackID, runID)
+func interactiveResourceSelection(ctx context.Context, stackID, runID string) ([]string, error) {
+	resources, err := getRunChanges(ctx, stackID, runID)
 	if err != nil {
 		return nil, err
 	}
---FILE---
@@ -1,20 +1,21 @@
 package stack
 
 import (
+	"context"
 	"fmt"
 
 	"github.com/shurcooL/graphql"
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/internal/cmd/authenticated"
 )
 
-func runRetry(cliCtx *cli.Context) error {
-	stackID, err := getStackID(cliCtx)
+func runRetry(ctx context.Context, cliCmd *cli.Command) error {
+	stackID, err := getStackID(cliCmd)
 	if err != nil {
 		return err
 	}
-	runID := cliCtx.String(flagRequiredRun.Name)
+	runID := cliCmd.String(flagRequiredRun.Name)
 
 	var mutation struct {
 		RunRetry struct {
@@ -27,7 +28,7 @@ func runRetry(cliCtx *cli.Context) error {
 		"run":   graphql.ID(runID),
 	}
 
-	if err := authenticated.Client.Mutate(cliCtx.Context, &mutation, variables); err != nil {
+	if err := authenticated.Client.Mutate(ctx, &mutation, variables); err != nil {
 		return err
 	}
 
@@ -38,11 +39,11 @@ func runRetry(cliCtx *cli.Context) error {
 		mutation.RunRetry.ID,
 	))
 
-	if !cliCtx.Bool(flagTail.Name) {
+	if !cliCmd.Bool(flagTail.Name) {
 		return nil
 	}
 
-	terminal, err := runLogsWithAction(cliCtx.Context, stackID, mutation.RunRetry.ID, nil)
+	terminal, err := runLogsWithAction(ctx, stackID, mutation.RunRetry.ID, nil)
 	if err != nil {
 		return err
 	}
---FILE---
@@ -5,7 +5,7 @@ import (
 	"fmt"
 
 	"github.com/shurcooL/graphql"
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/client/enums"
 	"github.com/spacelift-io/spacectl/internal/cmd/authenticated"
@@ -23,34 +23,34 @@ var flagRunReviewNote = &cli.StringFlag{
 	Required: false,
 }
 
-func runApprove(cliCtx *cli.Context) error {
-	stackID, err := getStackID(cliCtx)
+func runApprove(ctx context.Context, cliCmd *cli.Command) error {
+	stackID, err := getStackID(cliCmd)
 	if err != nil {
 		return err
 	}
-	runID := cliCtx.String(flagRequiredRun.Name)
-	note := cliCtx.String(flagRunReviewNote.Name)
+	runID := cliCmd.String(flagRequiredRun.Name)
+	note := cliCmd.String(flagRunReviewNote.Name)
 
-	if nArgs := cliCtx.NArg(); nArgs != 0 {
+	if nArgs := cliCmd.NArg(); nArgs != 0 {
 		return fmt.Errorf("expected zero arguments but got %d", nArgs)
 	}
 
-	return addRunReview(cliCtx.Context, stackID, runID, note, enums.RunReviewDecisionApprove)
+	return addRunReview(ctx, stackID, runID, note, enums.RunReviewDecisionApprove)
 }
 
-func runReject(cliCtx *cli.Context) error {
-	stackID, err := getStackID(cliCtx)
+func runReject(ctx context.Context, cliCmd *cli.Command) error {
+	stackID, err := getStackID(cliCmd)
 	if err != nil {
 		return err
 	}
-	runID := cliCtx.String(flagRequiredRun.Name)
-	note := cliCtx.String(flagRunReviewNote.Name)
+	runID := cliCmd.String(flagRequiredRun.Name)
+	note := cliCmd.String(flagRunReviewNote.Name)
 
-	if nArgs := cliCtx.NArg(); nArgs != 0 {
+	if nArgs := cliCmd.NArg(); nArgs != 0 {
 		return fmt.Errorf("expected zero arguments but got %d", nArgs)
 	}
 
-	return addRunReview(cliCtx.Context, stackID, runID, note, enums.RunReviewDecisionReject)
+	return addRunReview(ctx, stackID, runID, note, enums.RunReviewDecisionReject)
 }
 
 func addRunReview(ctx context.Context, stackID, runID, note string, decision enums.RunReviewDecision) error {
---FILE---
@@ -6,23 +6,23 @@ import (
 	"os"
 
 	"github.com/shurcooL/graphql"
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/client/structs"
 	"github.com/spacelift-io/spacectl/internal"
 	"github.com/spacelift-io/spacectl/internal/cmd/authenticated"
 )
 
 func runTrigger(spaceliftType, humanType string) cli.ActionFunc {
-	return func(cliCtx *cli.Context) error {
-		stackID, err := getStackID(cliCtx)
+	return func(ctx context.Context, cliCmd *cli.Command) error {
+		stackID, err := getStackID(cliCmd)
 		if err != nil {
 			return err
 		}
 
 		var runtimeConfigInput *RuntimeConfigInput
-		if cliCtx.IsSet(flagRuntimeConfig.Name) {
-			runtimeConfigFilePath := cliCtx.String(flagRuntimeConfig.Name)
+		if cliCmd.IsSet(flagRuntimeConfig.Name) {
+			runtimeConfigFilePath := cliCmd.String(flagRuntimeConfig.Name)
 
 			if _, err = os.Stat(runtimeConfigFilePath); err != nil {
 				return fmt.Errorf("runtime config file does not exist: %v", err)
@@ -53,15 +53,13 @@ func runTrigger(spaceliftType, humanType string) cli.ActionFunc {
 			"runtimeConfig": runtimeConfigInput,
 		}
 
-		if cliCtx.IsSet(flagCommitSHA.Name) {
-			variables["sha"] = graphql.NewString(graphql.String(cliCtx.String(flagCommitSHA.Name)))
+		if cliCmd.IsSet(flagCommitSHA.Name) {
+			variables["sha"] = graphql.NewString(graphql.String(cliCmd.String(flagCommitSHA.Name)))
 		}
 
-		ctx := context.Background()
-
 		var requestOpts []graphql.RequestOption
-		if cliCtx.IsSet(flagRunMetadata.Name) {
-			requestOpts = append(requestOpts, graphql.WithHeader(internal.UserProvidedRunMetadataHeader, cliCtx.String(flagRunMetadata.Name)))
+		if cliCmd.IsSet(flagRunMetadata.Name) {
+			requestOpts = append(requestOpts, graphql.WithHeader(internal.UserProvidedRunMetadataHeader, cliCmd.String(flagRunMetadata.Name)))
 		}
 
 		if err := authenticated.Client.Mutate(ctx, &mutation, variables, requestOpts...); err != nil {
@@ -76,7 +74,7 @@ func runTrigger(spaceliftType, humanType string) cli.ActionFunc {
 			mutation.RunTrigger.ID,
 		))
 
-		if !cliCtx.Bool(flagTail.Name) && !cliCtx.Bool(flagAutoConfirm.Name) {
+		if !cliCmd.Bool(flagTail.Name) && !cliCmd.Bool(flagAutoConfirm.Name) {
 			return nil
 		}
 
@@ -85,7 +83,7 @@ func runTrigger(spaceliftType, humanType string) cli.ActionFunc {
 				return nil
 			}
 
-			if !cliCtx.Bool(flagAutoConfirm.Name) {
+			if !cliCmd.Bool(flagAutoConfirm.Name) {
 				return nil
 			}
 
---FILE---
@@ -6,13 +6,13 @@ import (
 	"fmt"
 
 	"github.com/shurcooL/graphql"
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/internal/cmd/authenticated"
 )
 
-func setCurrentCommit(cliCtx *cli.Context) error {
-	stackID, err := getStackID(cliCtx)
+func setCurrentCommit(ctx context.Context, cliCmd *cli.Command) error {
+	stackID, err := getStackID(cliCmd)
 	if err != nil {
 		return err
 	}
@@ -27,12 +27,10 @@ func setCurrentCommit(cliCtx *cli.Context) error {
 	}
 
 	variables := map[string]interface{}{
-		"sha":   graphql.String(cliCtx.String(flagRequiredCommitSHA.Name)),
+		"sha":   graphql.String(cliCmd.String(flagRequiredCommitSHA.Name)),
 		"stack": graphql.ID(stackID),
 	}
 
-	ctx := context.Background()
-
 	if err := authenticated.Client.Mutate(ctx, &mutation, variables); err != nil {
 		return err
 	}
---FILE---
@@ -1,14 +1,15 @@
 package stack
 
 import (
+	"context"
 	"fmt"
 	"sort"
 	"strings"
 
 	"github.com/pkg/errors"
 	"github.com/pterm/pterm"
 	"github.com/shurcooL/graphql"
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/internal/cmd"
 	"github.com/spacelift-io/spacectl/internal/cmd/authenticated"
@@ -116,13 +117,13 @@ type showStackQuery struct {
 
 type showStackCommand struct{}
 
-func (c *showStackCommand) showStack(cliCtx *cli.Context) error {
-	stackID, err := getStackID(cliCtx)
+func (c *showStackCommand) showStack(ctx context.Context, cliCmd *cli.Command) error {
+	stackID, err := getStackID(cliCmd)
 	if err != nil {
 		return err
 	}
 
-	outputFormat, err := cmd.GetOutputFormat(cliCtx)
+	outputFormat, err := cmd.GetOutputFormat(cliCmd)
 	if err != nil {
 		return err
 	}
@@ -132,7 +133,7 @@ func (c *showStackCommand) showStack(cliCtx *cli.Context) error {
 		"stackId": graphql.ID(stackID),
 	}
 
-	if err := authenticated.Client.Query(cliCtx.Context, &query, variables); err != nil {
+	if err := authenticated.Client.Query(ctx, &query, variables); err != nil {
 		return errors.Wrapf(err, "failed to query for stack ID %q", stackID)
 	}
 
---FILE---
@@ -1,7 +1,7 @@
 package stack
 
 import (
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/internal/cmd"
 	"github.com/spacelift-io/spacectl/internal/cmd/authenticated"
---FILE---
@@ -9,7 +9,7 @@ import (
 	"github.com/manifoldco/promptui"
 	"github.com/pkg/errors"
 	"github.com/shurcooL/graphql"
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/client/structs"
 	"github.com/spacelift-io/spacectl/internal/cmd/authenticated"
@@ -28,19 +28,21 @@ const (
 // 1. Check the --id flag, if set, use that value.
 // 2. Check the --run flag, if set, try to get the stack associated with the run.
 // 2. Check the current directory to determine repository and subdirectory and search for a stack.
-func getStackID(cliCtx *cli.Context) (string, error) {
-	stack, err := getStack[stackID](cliCtx)
+func getStackID(cliCmd *cli.Command) (string, error) {
+	stack, err := getStack[stackID](cliCmd)
 	if err != nil {
 		return "", err
 	}
 
 	return stack.ID, nil
 }
 
-func getStack[T hasIDAndName](cliCtx *cli.Context) (*T, error) {
-	if cliCtx.IsSet(flagStackID.Name) {
-		stackID := cliCtx.String(flagStackID.Name)
-		stack, err := stackGetByID[T](cliCtx.Context, stackID)
+func getStack[T hasIDAndName](cliCmd *cli.Command) (*T, error) {
+	ctx := context.Background()
+
+	if cliCmd.IsSet(flagStackID.Name) {
+		stackID := cliCmd.String(flagStackID.Name)
+		stack, err := stackGetByID[T](ctx, stackID)
 		if errors.Is(err, errNoStackFound) {
 			return nil, fmt.Errorf("stack with id %q could not be found. Please check that the stack exists and that you have access to it. To list available stacks run: spacectl stack list", stackID)
 		}
@@ -49,9 +51,9 @@ func getStack[T hasIDAndName](cliCtx *cli.Context) (*T, error) {
 		}
 
 		return stack, nil
-	} else if cliCtx.IsSet(flagRun.Name) {
-		runID := cliCtx.String(flagRun.Name)
-		stack, err := stackGetByRunID[T](cliCtx.Context, runID)
+	} else if cliCmd.IsSet(flagRun.Name) {
+		runID := cliCmd.String(flagRun.Name)
+		stack, err := stackGetByRunID[T](ctx, runID)
 		if errors.Is(err, errNoStackFound) {
 			return nil, fmt.Errorf("run with id %q was not found. Please check that the run exists and that you have access to it. To list available stacks run: spacectl stack run list", runID)
 		}
@@ -74,7 +76,7 @@ func getStack[T hasIDAndName](cliCtx *cli.Context) (*T, error) {
 
 	skip := os.Getenv(envPromptSkipKey) == "true"
 
-	got, err := findAndSelectStack[T](cliCtx.Context, &stackSearchParams{
+	got, err := findAndSelectStack[T](ctx, &stackSearchParams{
 		count:          50,
 		projectRoot:    &subdir,
 		repositoryName: name,
---FILE---
@@ -1,21 +1,22 @@
 package stack
 
 import (
+	"context"
 	"fmt"
 
 	"github.com/shurcooL/graphql"
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/internal/cmd/authenticated"
 )
 
-func syncCommit(cliCtx *cli.Context) error {
-	stackID, err := getStackID(cliCtx)
+func syncCommit(ctx context.Context, cliCmd *cli.Command) error {
+	stackID, err := getStackID(cliCmd)
 	if err != nil {
 		return err
 	}
 
-	if nArgs := cliCtx.NArg(); nArgs != 0 {
+	if nArgs := cliCmd.NArg(); nArgs != 0 {
 		return fmt.Errorf("expected zero arguments but got %d", nArgs)
 	}
 
@@ -28,5 +29,5 @@ func syncCommit(cliCtx *cli.Context) error {
 		"stack": graphql.ID(stackID),
 	}
 
-	return authenticated.Client.Mutate(cliCtx.Context, &mutation, variables)
+	return authenticated.Client.Mutate(ctx, &mutation, variables)
 }
---FILE---
@@ -6,14 +6,14 @@ import (
 	"strings"
 
 	"github.com/shurcooL/graphql"
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/internal"
 	"github.com/spacelift-io/spacectl/internal/cmd/authenticated"
 )
 
-func taskCommand(cliCtx *cli.Context) error {
-	stackID, err := getStackID(cliCtx)
+func taskCommand(ctx context.Context, cliCmd *cli.Command) error {
+	stackID, err := getStackID(cliCmd)
 	if err != nil {
 		return err
 	}
@@ -26,15 +26,13 @@ func taskCommand(cliCtx *cli.Context) error {
 
 	variables := map[string]interface{}{
 		"stack":   graphql.ID(stackID),
-		"command": graphql.String(strings.Join(cliCtx.Args().Slice(), " ")),
-		"noinit":  graphql.NewBoolean(graphql.Boolean(cliCtx.Bool(flagNoInit.Name))),
+		"command": graphql.String(strings.Join(cliCmd.Args().Slice(), " ")),
+		"noinit":  graphql.NewBoolean(graphql.Boolean(cliCmd.Bool(flagNoInit.Name))),
 	}
 
-	ctx := context.Background()
-
 	var requestOpts []graphql.RequestOption
-	if cliCtx.IsSet(flagRunMetadata.Name) {
-		requestOpts = append(requestOpts, graphql.WithHeader(internal.UserProvidedRunMetadataHeader, cliCtx.String(flagRunMetadata.Name)))
+	if cliCmd.IsSet(flagRunMetadata.Name) {
+		requestOpts = append(requestOpts, graphql.WithHeader(internal.UserProvidedRunMetadataHeader, cliCmd.String(flagRunMetadata.Name)))
 	}
 
 	if err := authenticated.Client.Mutate(ctx, &mutation, variables, requestOpts...); err != nil {
@@ -49,7 +47,7 @@ func taskCommand(cliCtx *cli.Context) error {
 		mutation.TaskCreate.ID,
 	))
 
-	if !cliCtx.Bool(flagTail.Name) {
+	if !cliCmd.Bool(flagTail.Name) {
 		return nil
 	}
 
---FILE---
@@ -1,10 +1,11 @@
 package version
 
 import (
+	"context"
 	"fmt"
 	"os"
 
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/internal/cmd"
 )
@@ -14,7 +15,7 @@ func Command(spacectlVersion string, spaceliftVersion cmd.SpaceliftInstanceVersi
 	return &cli.Command{
 		Name:  "version",
 		Usage: "Print out CLI version",
-		Action: func(*cli.Context) error {
+		Action: func(ctx context.Context, _ *cli.Command) error {
 			_, err := fmt.Fprintf(os.Stdout, "spacectl version: %s, Spacelift version: %s\n", spacectlVersion, spaceliftVersion.String())
 			return err
 		},
---FILE---
@@ -1,12 +1,13 @@
 package whoami
 
 import (
+	"context"
 	"encoding/json"
 	"fmt"
 	"os"
 
 	"github.com/pkg/errors"
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/client/session"
 	"github.com/spacelift-io/spacectl/internal/cmd"
@@ -18,7 +19,7 @@ func Command() *cli.Command {
 	return &cli.Command{
 		Name:  "whoami",
 		Usage: "Print out logged-in user's information",
-		Action: func(cliCtx *cli.Context) error {
+		Action: func(ctx context.Context, _ *cli.Command) error {
 			manager, err := session.UserProfileManager()
 			if err != nil {
 				return fmt.Errorf("could not access profile manager: %w", err)
@@ -34,7 +35,7 @@ func Command() *cli.Command {
 					Name string `graphql:"name" json:"name"`
 				}
 			}
-			if err := authenticated.Client.Query(cliCtx.Context, &query, map[string]interface{}{}); err != nil {
+			if err := authenticated.Client.Query(ctx, &query, map[string]interface{}{}); err != nil {
 				return errors.Wrap(err, "failed to query user information")
 			}
 			if query.Viewer == nil {
---FILE---
@@ -1,7 +1,7 @@
 package workerpools
 
 import (
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/internal/cmd"
 	"github.com/spacelift-io/spacectl/internal/cmd/authenticated"
---FILE---
@@ -1,6 +1,6 @@
 package workerpools
 
-import "github.com/urfave/cli/v2"
+import "github.com/urfave/cli/v3"
 
 var flagPoolIDNamed = &cli.StringFlag{
 	Name:     "pool-id",
---FILE---
@@ -1,11 +1,12 @@
 package workerpools
 
 import (
+	"context"
 	"fmt"
 	"sort"
 	"strings"
 
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/internal/cmd"
 	"github.com/spacelift-io/spacectl/internal/cmd/authenticated"
@@ -37,16 +38,16 @@ type listPoolsQuery struct {
 
 type listPoolsCommand struct{}
 
-func (c *listPoolsCommand) listPools(cliCtx *cli.Context) error {
-	outputFormat, err := cmd.GetOutputFormat(cliCtx)
+func (c *listPoolsCommand) listPools(ctx context.Context, cliCmd *cli.Command) error {
+	outputFormat, err := cmd.GetOutputFormat(cliCmd)
 
 	if err != nil {
 		return err
 	}
 
 	var query listPoolsQuery
 
-	if err := authenticated.Client.Query(cliCtx.Context, &query, map[string]interface{}{}); err != nil {
+	if err := authenticated.Client.Query(ctx, &query, map[string]interface{}{}); err != nil {
 		return err
 	}
 
---FILE---
@@ -1,25 +1,26 @@
 package workerpools
 
 import (
+	"context"
 	"fmt"
 	"strings"
 
 	"github.com/manifoldco/promptui"
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/internal/cmd/authenticated"
 	"github.com/spacelift-io/spacectl/internal/cmd/draw"
 	"github.com/spacelift-io/spacectl/internal/cmd/draw/data"
 )
 
-func watch(cliCtx *cli.Context) error {
-	got, err := findAndSelectWorkerPool(cliCtx)
+func watch(ctx context.Context, _ *cli.Command) error {
+	got, err := findAndSelectWorkerPool(ctx)
 	if err != nil {
 		return err
 	}
 
 	wp := &data.WorkerPool{WokerPoolID: got}
-	t, err := draw.NewTable(cliCtx.Context, wp)
+	t, err := draw.NewTable(ctx, wp)
 	if err != nil {
 		return err
 	}
@@ -31,9 +32,9 @@ func watch(cliCtx *cli.Context) error {
 //
 // Returns the ID of the selected worker pool.
 // If public worker pool is selected and empty string is returned.
-func findAndSelectWorkerPool(cliCtx *cli.Context) (string, error) {
+func findAndSelectWorkerPool(ctx context.Context) (string, error) {
 	var query listPoolsQuery
-	if err := authenticated.Client.Query(cliCtx.Context, &query, map[string]interface{}{}); err != nil {
+	if err := authenticated.Client.Query(ctx, &query, map[string]interface{}{}); err != nil {
 		return "", err
 	}
 
---FILE---
@@ -1,13 +1,14 @@
 package workerpools
 
 import (
+	"context"
 	"encoding/json"
 	"fmt"
 	"time"
 
 	"github.com/pkg/errors"
 	"github.com/shurcooL/graphql"
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/internal/cmd"
 	"github.com/spacelift-io/spacectl/internal/cmd/authenticated"
@@ -48,21 +49,21 @@ type drainWorkerCommand struct{}
 
 type undrainWorkerCommand struct{}
 
-func (c *listWorkersCommand) listWorkers(cliCtx *cli.Context) error {
-	outputFormat, err := cmd.GetOutputFormat(cliCtx)
+func (c *listWorkersCommand) listWorkers(ctx context.Context, cliCmd *cli.Command) error {
+	outputFormat, err := cmd.GetOutputFormat(cliCmd)
 
 	if err != nil {
 		return err
 	}
 
-	workerPoolID := cliCtx.String(flagPoolIDNamed.Name)
+	workerPoolID := cliCmd.String(flagPoolIDNamed.Name)
 
 	var query listWorkersQuery
 	variables := map[string]interface{}{
 		"workerPool": workerPoolID,
 	}
 
-	if err := authenticated.Client.Query(cliCtx.Context, &query, variables); err != nil {
+	if err := authenticated.Client.Query(ctx, &query, variables); err != nil {
 		return err
 	}
 
@@ -113,10 +114,10 @@ func (c *listWorkersCommand) showOutputsTable(workers []worker) error {
 	return cmd.OutputTable(tableData, true)
 }
 
-func (c *drainWorkerCommand) drainWorker(cliCtx *cli.Context) error {
-	workerID := cliCtx.String(flagWorkerID.Name)
-	workerPoolID := cliCtx.String(flagPoolIDNamed.Name)
-	waitUntilDrained := cliCtx.Bool(flagWaitUntilDrained.Name)
+func (c *drainWorkerCommand) drainWorker(ctx context.Context, cliCmd *cli.Command) error {
+	workerID := cliCmd.String(flagWorkerID.Name)
+	workerPoolID := cliCmd.String(flagPoolIDNamed.Name)
+	waitUntilDrained := cliCmd.Bool(flagWaitUntilDrained.Name)
 
 	var mutation drainWorkerMutation
 	variables := map[string]interface{}{
@@ -125,12 +126,12 @@ func (c *drainWorkerCommand) drainWorker(cliCtx *cli.Context) error {
 		"drain":      graphql.Boolean(true),
 	}
 
-	if err := authenticated.Client.Mutate(cliCtx.Context, &mutation, variables); err != nil {
+	if err := authenticated.Client.Mutate(ctx, &mutation, variables); err != nil {
 		return err
 	}
 
 	if waitUntilDrained {
-		if err := c.waitUntilDrained(cliCtx, workerID, workerPoolID); err != nil {
+		if err := c.waitUntilDrained(ctx, workerID, workerPoolID); err != nil {
 			return err
 		}
 	}
@@ -140,7 +141,7 @@ func (c *drainWorkerCommand) drainWorker(cliCtx *cli.Context) error {
 	return nil
 }
 
-func (c *drainWorkerCommand) waitUntilDrained(cliCtx *cli.Context, workerID string, workerPoolID string) error {
+func (c *drainWorkerCommand) waitUntilDrained(ctx context.Context, workerID string, workerPoolID string) error {
 	var workerDrainedAndIdle = false
 	var firstRun = true
 
@@ -150,7 +151,7 @@ func (c *drainWorkerCommand) waitUntilDrained(cliCtx *cli.Context, workerID stri
 		}
 
 		var err error
-		workerDrainedAndIdle, err = c.drainedWorkerIsIdle(cliCtx, workerID, workerPoolID)
+		workerDrainedAndIdle, err = c.drainedWorkerIsIdle(ctx, workerID, workerPoolID)
 
 		if err != nil {
 			return err
@@ -162,7 +163,7 @@ func (c *drainWorkerCommand) waitUntilDrained(cliCtx *cli.Context, workerID stri
 	return nil
 }
 
-func (c *drainWorkerCommand) drainedWorkerIsIdle(cliCtx *cli.Context, workerID string, workerPoolID string) (bool, error) {
+func (c *drainWorkerCommand) drainedWorkerIsIdle(ctx context.Context, workerID string, workerPoolID string) (bool, error) {
 	type worker struct {
 		ID      string `graphql:"id"`
 		Drained bool   `graphql:"drained"`
@@ -179,7 +180,7 @@ func (c *drainWorkerCommand) drainedWorkerIsIdle(cliCtx *cli.Context, workerID s
 		"workerPool": graphql.ID(workerPoolID),
 	}
 
-	if err := authenticated.Client.Query(cliCtx.Context, &query, variables); err != nil {
+	if err := authenticated.Client.Query(ctx, &query, variables); err != nil {
 		return false, err
 	}
 
@@ -203,9 +204,9 @@ func (c *drainWorkerCommand) drainedWorkerIsIdle(cliCtx *cli.Context, workerID s
 	return !workerToDrain.Busy, nil
 }
 
-func (c *undrainWorkerCommand) undrainWorker(cliCtx *cli.Context) error {
-	workerID := cliCtx.String(flagWorkerID.Name)
-	workerPoolID := cliCtx.String(flagPoolIDNamed.Name)
+func (c *undrainWorkerCommand) undrainWorker(ctx context.Context, cliCmd *cli.Command) error {
+	workerID := cliCmd.String(flagWorkerID.Name)
+	workerPoolID := cliCmd.String(flagPoolIDNamed.Name)
 
 	var mutation drainWorkerMutation
 	variables := map[string]interface{}{
@@ -214,7 +215,7 @@ func (c *undrainWorkerCommand) undrainWorker(cliCtx *cli.Context) error {
 		"drain":      graphql.Boolean(false),
 	}
 
-	err := authenticated.Client.Mutate(cliCtx.Context, &mutation, variables)
+	err := authenticated.Client.Mutate(ctx, &mutation, variables)
 
 	if err != nil {
 		return err
@@ -225,19 +226,19 @@ func (c *undrainWorkerCommand) undrainWorker(cliCtx *cli.Context) error {
 	return nil
 }
 
-func (c *cycleWorkersCommand) cycleWorkers(cliCtx *cli.Context) error {
+func (c *cycleWorkersCommand) cycleWorkers(ctx context.Context, cliCmd *cli.Command) error {
 	var mutation cycleWorkerMutation
 	variables := map[string]interface{}{
-		"workerPoolId": graphql.ID(cliCtx.String(flagPoolIDNamed.Name)),
+		"workerPoolId": graphql.ID(cliCmd.String(flagPoolIDNamed.Name)),
 	}
 
-	err := authenticated.Client.Mutate(cliCtx.Context, &mutation, variables)
+	err := authenticated.Client.Mutate(ctx, &mutation, variables)
 
 	if err != nil {
 		return err
 	}
 
-	fmt.Printf("Successfully cycled worker pool %s\n", cliCtx.String(flagPoolIDNamed.Name))
+	fmt.Printf("Successfully cycled worker pool %s\n", cliCmd.String(flagPoolIDNamed.Name))
 
 	return nil
 }
---FILE---
@@ -4,10 +4,9 @@ import (
 	"context"
 	"log"
 	"os"
-	"time"
 
 	"github.com/Masterminds/semver/v3"
-	"github.com/urfave/cli/v2"
+	"github.com/urfave/cli/v3"
 
 	"github.com/spacelift-io/spacectl/client"
 	"github.com/spacelift-io/spacectl/client/session"
@@ -41,11 +40,11 @@ func getSpaceliftInstanceVersion() cmd.SpaceliftInstanceVersion {
 		InstanceType: cmd.SpaceliftInstanceTypeUnknown,
 	}
 
-	ctx, httpClient := session.Defaults()
+	httpClient := session.Defaults()
 
 	// Create a new session - this may fail if the user doesn't have valid credentials.
 	// In that case we just treat the version as unknown.
-	sess, err := session.New(ctx, httpClient)
+	sess, err := session.New(context.Background(), httpClient)
 	if err != nil {
 		return instanceVersion
 	}
@@ -80,23 +79,17 @@ func getSpaceliftInstanceVersion() cmd.SpaceliftInstanceVersion {
 }
 
 func main() {
-	compileTime, err := time.Parse(time.RFC3339, date)
-	if err != nil {
-		log.Fatalf("Could not parse compilation date: %v", err)
-	}
-
 	instanceVersion := getSpaceliftInstanceVersion()
 
 	if instanceVersion.InstanceType == cmd.SpaceliftInstanceTypeUnknown {
 		log.Println("Warning: Unable to determine Spacelift instance type. Some commands may be unavailable until you authenticate with Spacelift.")
 	}
 
-	app := &cli.App{
-		Name:                 "spacectl",
-		Version:              version,
-		Compiled:             compileTime,
-		Usage:                "Programmatic access to Spacelift GraphQL API.",
-		EnableBashCompletion: true,
+	app := &cli.Command{
+		Name:                  "spacectl",
+		Version:               version,
+		Usage:                 "Programmatic access to Spacelift GraphQL API.",
+		EnableShellCompletion: true,
 		Commands: append([]*cli.Command{
 			profile.Command(),
 			whoami.Command(),
@@ -115,7 +108,7 @@ func main() {
 		})...),
 	}
 
-	if err := app.Run(os.Args); err != nil {
+	if err := app.Run(context.Background(), os.Args); err != nil {
 		log.Fatal(err)
 	}
 }
---FILE---
@@ -130,20 +130,24 @@ NAME:
    spacectl - Programmatic access to Spacelift GraphQL API.
 
 USAGE:
-   spacectl [global options] command [command options] [arguments...]
+   spacectl [global options] [command [command options]]
 
 VERSION:
-   0.26.0
+   1.13.0
 
 COMMANDS:
-   module                   Manage a Spacelift module
    profile                  Manage Spacelift profiles
+   whoami                   Print out logged-in user's information
+   version                  Print out CLI version
+   module                   Manage a Spacelift module
+   stack                    Manage a Spacelift stack
    provider                 Manage a Terraform provider
    run-external-dependency  Manage Spacelift Run external dependencies
-   stack                    Manage a Spacelift stack
-   whoami                   Print out logged-in users information
-   version                  Print out CLI version
-   workerpool               Manages workerpools and their workers
+   workerpool               Manages workerpools and their workers.
+   blueprint                Manage Spacelift blueprints
+   policy                   Manage Spacelift policies
+   audit-trail              Manage Spacelift audit trail entries
+   mcp                      Manage MCP server
    help, h                  Shows a list of commands or help for one command
 
 GLOBAL OPTIONS:
@@ -159,19 +163,19 @@ NAME:
    spacectl profile - Manage Spacelift profiles
 
 USAGE:
-   spacectl profile command [command options] [arguments...]
+   spacectl profile [command [command options]] 
 
 COMMANDS:
-     current       Outputs your currently selected profile
-     export-token  Prints the current token to stdout. In order not to leak, we suggest piping it to your OS pastebin
-     list          List all your Spacelift account profiles
-     login         Create a profile for a Spacelift account
-     logout        Remove Spacelift credentials for an existing profile
-     select        Select one of your Spacelift account profiles
-     help, h       Shows a list of commands or help for one command
+   current       Outputs your currently selected profile
+   export-token  Prints the current token to stdout. In order not to leak, we suggest piping it to your OS pastebin
+   usage-csv     Prints CSV with usage data for the current account
+   list          List all your Spacelift account profiles
+   login         Create a profile for a Spacelift account
+   logout        Remove Spacelift credentials for an existing profile
+   select        Select one of your Spacelift account profiles
 
 OPTIONS:
-   --help, -h  show help (default: false)
+   --help, -h  show help
 ```
 
 ## Example
---FILE---
@@ -0,0 +1,14 @@
+package client
+
+import (
+	"net/http"
+	"time"
+)
+
+var httpClient *http.Client = &http.Client{
+	Timeout: 60 * time.Second,
+}
+
+func GetHTTPClient() *http.Client {
+	return httpClient
+}
---FILE---
@@ -1,10 +0,0 @@
-package session
-
-import (
-	"net/http"
-)
-
-// Defaults returns a HTTP client to use by clients that don't need any further configuration.
-func Defaults() *http.Client {
-	return http.DefaultClient
-}
---FILE---
@@ -38,7 +38,7 @@ var Client client.Client
 // Ensure is a way of ensuring that the Client exists, and it meant to be used
 // as a Before action for commands that need it.
 func Ensure(ctx context.Context, _ *cli.Command) (context.Context, error) {
-	httpClient := session.Defaults()
+	httpClient := client.GetHTTPClient()
 
 	if err := configureTLS(httpClient); err != nil {
 		return ctx, err
---FILE---
@@ -1,32 +0,0 @@
-#! /bin/bash
-
-# Macs have bash3 for which the bash-completion package doesn't include
-# _init_completion. This is a minimal version of that function.
-_cli_init_completion() {
-  COMPREPLY=()
-  _get_comp_words_by_ref "$@" cur prev words cword
-}
-
-_cli_bash_autocomplete() {
-  if [[ "${COMP_WORDS[0]}" != "source" ]]; then
-    local cur opts base words
-    COMPREPLY=()
-    cur="${COMP_WORDS[COMP_CWORD]}"
-    if declare -F _init_completion >/dev/null 2>&1; then
-      _init_completion -n "=:" || return
-    else
-      _cli_init_completion -n "=:" || return
-    fi
-    words=("${words[@]:0:$cword}")
-    if [[ "$cur" == "-"* ]]; then
-      requestComp="${words[*]} ${cur} --generate-bash-completion"
-    else
-      requestComp="${words[*]} --generate-bash-completion"
-    fi
-    opts=$(eval "${requestComp}" 2>/dev/null)
-    COMPREPLY=($(compgen -W "${opts}" -- ${cur}))
-    return 0
-  fi
-}
-
-complete -o bashdefault -o default -o nospace -F _cli_bash_autocomplete spacectl
---FILE---
@@ -1,57 +0,0 @@
-package completion
-
-import (
-	"bytes"
-	"context"
-	_ "embed"
-	"io"
-	"os"
-	"strings"
-
-	"github.com/urfave/cli/v3"
-)
-
-var (
-	//go:embed bash_autocomplete
-	bashAutocomplete []byte
-
-	//go:embed zsh_autocomplete
-	zshAutocomplete []byte
-)
-
-func Command() *cli.Command {
-	return &cli.Command{
-		Name:  "completion",
-		Usage: "Print out shell completion script",
-		Commands: []*cli.Command{
-			{
-				Name:  "bash",
-				Usage: "Print out bash shell completion script",
-				Action: func(_ context.Context, _ *cli.Command) error {
-					_, err := io.Copy(os.Stdout, bytes.NewReader(bashAutocomplete))
-					return err
-				},
-			},
-			{
-				Name:  "zsh",
-				Usage: "Print out zsh shell completion script",
-				Action: func(_ context.Context, _ *cli.Command) error {
-					_, err := io.Copy(os.Stdout, bytes.NewReader(zshAutocomplete))
-					return err
-				},
-			},
-			{
-				Name:  "fish",
-				Usage: "Print out fish shell completion script",
-				Action: func(_ context.Context, cliCmd *cli.Command) error {
-					s, err := cliCmd.Root().ToFishCompletion()
-					if err != nil {
-						return err
-					}
-					_, err = io.Copy(os.Stdout, strings.NewReader(s))
-					return err
-				},
-			},
-		},
-	}
-}
---FILE---
@@ -1,20 +0,0 @@
-#compdef spacectl
-
-_cli_zsh_autocomplete() {
-  local -a opts
-  local cur
-  cur=${words[-1]}
-  if [[ "$cur" == "-"* ]]; then
-    opts=("${(@f)$(${words[@]:0:#words[@]-1} ${cur} --generate-bash-completion)}")
-  else
-    opts=("${(@f)$(${words[@]:0:#words[@]-1} --generate-bash-completion)}")
-  fi
-
-  if [[ "${opts[1]}" != "" ]]; then
-    _describe 'values' opts
-  else
-    _files
-  fi
-}
-
-compdef _cli_zsh_autocomplete spacectl
---FILE---
@@ -31,7 +31,7 @@ func Command() cmd.Command {
 						EarliestVersion: cmd.SupportedVersionAll,
 						Command: &cli.Command{
 							ArgsUsage: cmd.EmptyArgsUsage,
-							Action: func(ctx context.Context, cliCmd *cli.Command) error {
+							Action: func(_ context.Context, _ *cli.Command) error {
 								s := mcpServer()
 
 								stack.RegisterMCPTools(s, stack.McpOptions{
@@ -47,7 +47,7 @@ func Command() cmd.Command {
 						EarliestVersion: cmd.SupportedVersion("2.5.0"),
 						Command: &cli.Command{
 							ArgsUsage: cmd.EmptyArgsUsage,
-							Action: func(ctx context.Context, cliCmd *cli.Command) error {
+							Action: func(_ context.Context, _ *cli.Command) error {
 								s := mcpServer()
 
 								stack.RegisterMCPTools(s, stack.McpOptions{
---FILE---
@@ -10,40 +10,38 @@ import (
 	"github.com/spacelift-io/spacectl/internal/cmd/authenticated"
 )
 
-func createVersionFunc() cli.ActionFunc {
-	return func(ctx context.Context, cliCmd *cli.Command) error {
-		moduleID := cliCmd.String(flagModuleID.Name)
-		forcedCommitSHA := cliCmd.String(flagCommitSHA.Name)
-		forcedVersion := cliCmd.String(flagVersion.Name)
-
-		var mutation struct {
-			CreateModuleVersion struct {
-				ID     string `graphql:"id"`
-				Number string `graphql:"number"`
-			} `graphql:"versionCreate(module: $module, commitSha: $commitSha, version: $version)"`
-		}
-
-		var version *graphql.String
-		if forcedVersion != "" {
-			version = graphql.NewString(graphql.String(forcedVersion))
-		}
-		var commitSha *graphql.String
-		if forcedCommitSHA != "" {
-			commitSha = graphql.NewString(graphql.String(forcedCommitSHA))
-		}
-
-		variables := map[string]interface{}{
-			"module":    graphql.ID(moduleID),
-			"commitSha": commitSha,
-			"version":   version,
-		}
-
-		if err := authenticated.Client.Mutate(ctx, &mutation, variables); err != nil {
-			return err
-		}
-
-		fmt.Printf("Module version %q has been successfully created\n", mutation.CreateModuleVersion.Number)
-
-		return nil
+func createVersion(ctx context.Context, cliCmd *cli.Command) error {
+	moduleID := cliCmd.String(flagModuleID.Name)
+	forcedCommitSHA := cliCmd.String(flagCommitSHA.Name)
+	forcedVersion := cliCmd.String(flagVersion.Name)
+
+	var mutation struct {
+		CreateModuleVersion struct {
+			ID     string `graphql:"id"`
+			Number string `graphql:"number"`
+		} `graphql:"versionCreate(module: $module, commitSha: $commitSha, version: $version)"`
 	}
+
+	var version *graphql.String
+	if forcedVersion != "" {
+		version = graphql.NewString(graphql.String(forcedVersion))
+	}
+	var commitSha *graphql.String
+	if forcedCommitSHA != "" {
+		commitSha = graphql.NewString(graphql.String(forcedCommitSHA))
+	}
+
+	variables := map[string]interface{}{
+		"module":    graphql.ID(moduleID),
+		"commitSha": commitSha,
+		"version":   version,
+	}
+
+	if err := authenticated.Client.Mutate(ctx, &mutation, variables); err != nil {
+		return err
+	}
+
+	fmt.Printf("Module version %q has been successfully created\n", mutation.CreateModuleVersion.Number)
+
+	return nil
 }
---FILE---
@@ -10,27 +10,25 @@ import (
 	"github.com/spacelift-io/spacectl/internal/cmd/authenticated"
 )
 
-func deleteVersionFunc() cli.ActionFunc {
-	return func(ctx context.Context, cliCmd *cli.Command) error {
-		moduleID := cliCmd.String(flagModuleID.Name)
-		versionID := cliCmd.String(flagVersionID.Name)
-
-		var mutation struct {
-			DeleteModuleVersion struct {
-				Number string `graphql:"number"`
-			} `graphql:"versionDelete(id: $id, module: $module)"`
-		}
-
-		variables := map[string]interface{}{
-			"id":     graphql.ID(versionID),
-			"module": graphql.ID(moduleID),
-		}
-
-		if err := authenticated.Client.Mutate(ctx, &mutation, variables); err != nil {
-			return err
-		}
-
-		fmt.Printf("Module version %q has been deleted\n", mutation.DeleteModuleVersion.Number)
-		return nil
+func deleteVersion(ctx context.Context, cliCmd *cli.Command) error {
+	moduleID := cliCmd.String(flagModuleID.Name)
+	versionID := cliCmd.String(flagVersionID.Name)
+
+	var mutation struct {
+		DeleteModuleVersion struct {
+			Number string `graphql:"number"`
+		} `graphql:"versionDelete(id: $id, module: $module)"`
 	}
+
+	variables := map[string]interface{}{
+		"id":     graphql.ID(versionID),
+		"module": graphql.ID(moduleID),
+	}
+
+	if err := authenticated.Client.Mutate(ctx, &mutation, variables); err != nil {
+		return err
+	}
+
+	fmt.Printf("Module version %q has been deleted\n", mutation.DeleteModuleVersion.Number)
+	return nil
 }
---FILE---
@@ -31,7 +31,7 @@ func Command() cmd.Command {
 								flagCommitSHA,
 								flagVersion,
 							},
-							Action:    createVersionFunc(),
+							Action:    createVersion,
 							Before:    authenticated.Ensure,
 							ArgsUsage: cmd.EmptyArgsUsage,
 						},
@@ -50,7 +50,7 @@ func Command() cmd.Command {
 								flagModuleID,
 								flagVersionID,
 							},
-							Action:    deleteVersionFunc(),
+							Action:    deleteVersion,
 							Before:    authenticated.Ensure,
 							ArgsUsage: cmd.EmptyArgsUsage,
 						},
---FILE---
@@ -15,7 +15,7 @@ func currentCommand() *cli.Command {
 		Name:      "current",
 		Usage:     "Outputs your currently selected profile",
 		ArgsUsage: cmd.EmptyArgsUsage,
-		Action: func(ctx context.Context, cliCmd *cli.Command) error {
+		Action: func(_ context.Context, _ *cli.Command) error {
 			currentProfile := manager.Current()
 
 			if currentProfile == nil {
---FILE---
@@ -17,7 +17,7 @@ func exportTokenCommand() *cli.Command {
 		Usage: "Prints the current token to stdout. In order not to leak, " +
 			"we suggest piping it to your OS pastebin",
 		ArgsUsage: cmd.EmptyArgsUsage,
-		Action: func(ctx context.Context, cliCmd *cli.Command) error {
+		Action: func(ctx context.Context, _ *cli.Command) error {
 			currentProfile := manager.Current()
 			if currentProfile == nil {
 				return errors.New("no account is currently selected")
---FILE---
@@ -48,7 +48,7 @@ var flagMethod = &cli.StringFlag{
 	Usage:    fmt.Sprintf("[Optional] the method to use for logging in to Spacelift: %s", strings.Join([]string{methodBrowser, methodAPI, methodGithub}, ", ")),
 	Required: false,
 	Sources:  cli.EnvVars("SPACECTL_LOGIN_METHOD"),
-	Action: func(ctx context.Context, cliCmd *cli.Command, v string) error {
+	Action: func(_ context.Context, _ *cli.Command, v string) error {
 		if v == "" {
 			return nil
 		}
@@ -80,7 +80,7 @@ var flagUsageViewCSVSince = &cli.StringFlag{
 	Required: false,
 	Sources:  cli.EnvVars("SPACECTL_USAGE_VIEW_CSV_SINCE"),
 	Value:    time.Now().Add(usageViewCSVDefaultRange).Format(usageViewCSVTimeFormat),
-	Action: func(ctx context.Context, cliCmd *cli.Command, s string) error {
+	Action: func(_ context.Context, _ *cli.Command, s string) error {
 		_, err := time.Parse(usageViewCSVTimeFormat, s)
 		if err != nil {
 			return err
@@ -95,7 +95,7 @@ var flagUsageViewCSVUntil = &cli.StringFlag{
 	Required: false,
 	Sources:  cli.EnvVars("SPACECTL_USAGE_VIEW_CSV_UNTIL"),
 	Value:    time.Now().Format(usageViewCSVTimeFormat),
-	Action: func(ctx context.Context, cliCmd *cli.Command, s string) error {
+	Action: func(_ context.Context, _ *cli.Command, s string) error {
 		_, err := time.Parse(usageViewCSVTimeFormat, s)
 		if err != nil {
 			return err
@@ -120,7 +120,7 @@ var flagUsageViewCSVAspect = &cli.StringFlag{
 	Required: false,
 	Sources:  cli.EnvVars("SPACECTL_USAGE_VIEW_CSV_ASPECT"),
 	Value:    aspectWorkerCount,
-	Action: func(ctx context.Context, cliCmd *cli.Command, s string) error {
+	Action: func(_ context.Context, _ *cli.Command, s string) error {
 		if _, isValidAspect := aspects[s]; !isValidAspect {
 			return fmt.Errorf("invalid aspect: %s", s)
 		}
@@ -144,7 +144,7 @@ var flagUsageViewCSVGroupBy = &cli.StringFlag{
 	Required: false,
 	Sources:  cli.EnvVars("SPACECTL_USAGE_VIEW_CSV_GROUP_BY"),
 	Value:    groupByRunType,
-	Action: func(ctx context.Context, cliCmd *cli.Command, s string) error {
+	Action: func(_ context.Context, _ *cli.Command, s string) error {
 		if _, isValidGroupBy := groupBys[s]; !isValidGroupBy {
 			return fmt.Errorf("invalid group-by: %s", s)
 		}
---FILE---
@@ -28,7 +28,7 @@ func listCommand() *cli.Command {
 		},
 		ArgsUsage: cmd.EmptyArgsUsage,
 		Before:    cmd.HandleNoColor,
-		Action: func(ctx context.Context, cliCmd *cli.Command) error {
+		Action: func(_ context.Context, cliCmd *cli.Command) error {
 			profiles := manager.GetAll()
 
 			currentProfile := manager.Current()
---FILE---
@@ -17,6 +17,7 @@ import (
 	"golang.org/x/term"
 
 	"github.com/spacelift-io/spacectl/browserauth"
+	"github.com/spacelift-io/spacectl/client"
 	"github.com/spacelift-io/spacectl/client/session"
 )
 
@@ -78,7 +79,7 @@ func loginAction(ctx context.Context, cliCmd *cli.Command) error {
 	}
 
 	// Check if the credentials are valid before we try persisting them.
-	if _, err := storedCredentials.Session(ctx, session.Defaults()); err != nil {
+	if _, err := storedCredentials.Session(ctx, client.GetHTTPClient()); err != nil {
 		return fmt.Errorf("credentials look invalid: %w", err)
 	}
 
---FILE---
@@ -15,7 +15,7 @@ func logoutCommand() *cli.Command {
 			_, err := setGlobalProfileAlias(cliCmd)
 			return ctx, err
 		},
-		Action: func(ctx context.Context, cliCmd *cli.Command) error {
+		Action: func(_ context.Context, _ *cli.Command) error {
 			return manager.Delete(profileAlias)
 		},
 	}
---FILE---
@@ -2,12 +2,6 @@ package runexternaldependency
 
 import "github.com/urfave/cli/v3"
 
-var flagRunID = &cli.StringFlag{
-	Name:     "run-id",
-	Usage:    "[Required] ID of the run",
-	Required: true,
-}
-
 var flagRunExternalDependencyID = &cli.StringFlag{
 	Name:     "id",
 	Usage:    "[Required] ID of the external dependency",
---FILE---
@@ -27,7 +27,7 @@ var flagSkipConfirmation = &cli.BoolFlag{
 
 func deleteStack() cli.ActionFunc {
 	return func(ctx context.Context, cliCmd *cli.Command) error {
-		stackID, err := getStackID(cliCmd)
+		stackID, err := getStackID(ctx, cliCmd)
 		if err != nil {
 			return err
 		}
---FILE---
@@ -55,7 +55,7 @@ func dependenciesOff(ctx context.Context, cliCmd *cli.Command) error {
 }
 
 func dependenciesListOneStack(ctx context.Context, cliCmd *cli.Command) (*stackWithDependencies, error) {
-	id, err := getStackID(cliCmd)
+	id, err := getStackID(ctx, cliCmd)
 	if err != nil {
 		return nil, err
 	}
---FILE---
@@ -34,7 +34,7 @@ func disable(ctx context.Context, cliCmd *cli.Command) error {
 }
 
 func enableDisable[T any](ctx context.Context, cliCmd *cli.Command) error {
-	stackID, err := getStackID(cliCmd)
+	stackID, err := getStackID(ctx, cliCmd)
 	if err != nil {
 		return err
 	}
---FILE---
@@ -90,7 +90,7 @@ func setVar(ctx context.Context, cliCmd *cli.Command) error {
 	envName := cliCmd.Args().Get(0)
 	envValue := cliCmd.Args().Get(1)
 
-	stackID, err := getStackID(cliCmd)
+	stackID, err := getStackID(ctx, cliCmd)
 	if err != nil {
 		return err
 	}
@@ -134,7 +134,7 @@ func (e *listEnvCommand) listEnv(ctx context.Context, cliCmd *cli.Command) error
 		return err
 	}
 
-	stackID, err := getStackID(cliCmd)
+	stackID, err := getStackID(ctx, cliCmd)
 	if err != nil {
 		return err
 	}
@@ -285,7 +285,7 @@ func mountFile(ctx context.Context, cliCmd *cli.Command) error {
 	nArgs := cliCmd.NArg()
 
 	envName := cliCmd.Args().Get(0)
-	stackID, err := getStackID(cliCmd)
+	stackID, err := getStackID(ctx, cliCmd)
 	if err != nil {
 		return err
 	}
@@ -338,7 +338,7 @@ func mountFile(ctx context.Context, cliCmd *cli.Command) error {
 }
 
 func deleteEnvironment(ctx context.Context, cliCmd *cli.Command) error {
-	stackID, err := getStackID(cliCmd)
+	stackID, err := getStackID(ctx, cliCmd)
 	if err != nil {
 		return err
 	}
---FILE---
@@ -25,7 +25,7 @@ func localPreview(useHeaders bool) cli.ActionFunc {
 			return err
 		}
 
-		stack, err := getStack[stack](cliCmd)
+		stack, err := getStack[stack](ctx, cliCmd)
 		if err != nil {
 			return err
 		}
---FILE---
@@ -28,7 +28,7 @@ var flagStackLockNote = &cli.StringFlag{
 }
 
 func lock(ctx context.Context, cliCmd *cli.Command) error {
-	stackID, err := getStackID(cliCmd)
+	stackID, err := getStackID(ctx, cliCmd)
 	if err != nil {
 		return err
 	}
@@ -48,7 +48,7 @@ func lock(ctx context.Context, cliCmd *cli.Command) error {
 }
 
 func unlock(ctx context.Context, cliCmd *cli.Command) error {
-	stackID, err := getStackID(cliCmd)
+	stackID, err := getStackID(ctx, cliCmd)
 	if err != nil {
 		return err
 	}
---FILE---
@@ -31,7 +31,7 @@ type showOutputsQuery struct {
 type showOutputsStackCommand struct{}
 
 func (c *showOutputsStackCommand) showOutputs(ctx context.Context, cliCmd *cli.Command) error {
-	stackID, err := getStackID(cliCmd)
+	stackID, err := getStackID(ctx, cliCmd)
 	if err != nil {
 		return err
 	}
---FILE---
@@ -12,7 +12,7 @@ import (
 )
 
 func resourcesList(ctx context.Context, cliCmd *cli.Command) error {
-	stackID, err := getStackID(cliCmd)
+	stackID, err := getStackID(ctx, cliCmd)
 	if err != nil {
 		if !errors.Is(err, errNoStackFound) {
 			return err
---FILE---
@@ -12,7 +12,7 @@ import (
 
 func runCancel() cli.ActionFunc {
 	return func(ctx context.Context, cliCmd *cli.Command) error {
-		stackID, err := getStackID(cliCmd)
+		stackID, err := getStackID(ctx, cliCmd)
 		if err != nil {
 			return err
 		}
---FILE---
@@ -12,7 +12,7 @@ import (
 )
 
 func runChanges(ctx context.Context, cliCmd *cli.Command) error {
-	stackID, err := getStackID(cliCmd)
+	stackID, err := getStackID(ctx, cliCmd)
 	if err != nil {
 		return err
 	}
---FILE---
@@ -13,7 +13,7 @@ import (
 
 func runConfirm() cli.ActionFunc {
 	return func(ctx context.Context, cliCmd *cli.Command) error {
-		stackID, err := getStackID(cliCmd)
+		stackID, err := getStackID(ctx, cliCmd)
 		if err != nil {
 			return err
 		}
---FILE---
@@ -10,7 +10,7 @@ import (
 )
 
 func runDeprioritize(ctx context.Context, cliCmd *cli.Command) error {
-	stackID, err := getStackID(cliCmd)
+	stackID, err := getStackID(ctx, cliCmd)
 	if err != nil {
 		return err
 	}
---FILE---
@@ -12,7 +12,7 @@ import (
 
 func runDiscard() cli.ActionFunc {
 	return func(ctx context.Context, cliCmd *cli.Command) error {
-		stackID, err := getStackID(cliCmd)
+		stackID, err := getStackID(ctx, cliCmd)
 		if err != nil {
 			return err
 		}
---FILE---
@@ -20,7 +20,7 @@ func runList(ctx context.Context, cliCmd *cli.Command) error {
 		return err
 	}
 
-	stackID, err := getStackID(cliCmd)
+	stackID, err := getStackID(ctx, cliCmd)
 	if err != nil {
 		return err
 	}
---FILE---
@@ -20,7 +20,7 @@ import (
 type actionOnRunState func(state structs.RunState, stackID, runID string) error
 
 func runLogs(ctx context.Context, cliCmd *cli.Command) error {
-	stackID, err := getStackID(cliCmd)
+	stackID, err := getStackID(ctx, cliCmd)
 	if err != nil {
 		return err
 	}
---FILE---
@@ -11,7 +11,7 @@ import (
 )
 
 func runPrioritize(ctx context.Context, cliCmd *cli.Command) error {
-	stackID, err := getStackID(cliCmd)
+	stackID, err := getStackID(ctx, cliCmd)
 	if err != nil {
 		return err
 	}
---FILE---
@@ -15,7 +15,7 @@ import (
 const rocketEmoji = "\U0001F680"
 
 func runReplan(ctx context.Context, cliCmd *cli.Command) error {
-	stackID, err := getStackID(cliCmd)
+	stackID, err := getStackID(ctx, cliCmd)
 	if err != nil {
 		return err
 	}
---FILE---
@@ -11,7 +11,7 @@ import (
 )
 
 func runRetry(ctx context.Context, cliCmd *cli.Command) error {
-	stackID, err := getStackID(cliCmd)
+	stackID, err := getStackID(ctx, cliCmd)
 	if err != nil {
 		return err
 	}
---FILE---
@@ -24,7 +24,7 @@ var flagRunReviewNote = &cli.StringFlag{
 }
 
 func runApprove(ctx context.Context, cliCmd *cli.Command) error {
-	stackID, err := getStackID(cliCmd)
+	stackID, err := getStackID(ctx, cliCmd)
 	if err != nil {
 		return err
 	}
@@ -39,7 +39,7 @@ func runApprove(ctx context.Context, cliCmd *cli.Command) error {
 }
 
 func runReject(ctx context.Context, cliCmd *cli.Command) error {
-	stackID, err := getStackID(cliCmd)
+	stackID, err := getStackID(ctx, cliCmd)
 	if err != nil {
 		return err
 	}
---FILE---
@@ -15,7 +15,7 @@ import (
 
 func runTrigger(spaceliftType, humanType string) cli.ActionFunc {
 	return func(ctx context.Context, cliCmd *cli.Command) error {
-		stackID, err := getStackID(cliCmd)
+		stackID, err := getStackID(ctx, cliCmd)
 		if err != nil {
 			return err
 		}
---FILE---
@@ -12,7 +12,7 @@ import (
 )
 
 func setCurrentCommit(ctx context.Context, cliCmd *cli.Command) error {
-	stackID, err := getStackID(cliCmd)
+	stackID, err := getStackID(ctx, cliCmd)
 	if err != nil {
 		return err
 	}
---FILE---
@@ -118,7 +118,7 @@ type showStackQuery struct {
 type showStackCommand struct{}
 
 func (c *showStackCommand) showStack(ctx context.Context, cliCmd *cli.Command) error {
-	stackID, err := getStackID(cliCmd)
+	stackID, err := getStackID(ctx, cliCmd)
 	if err != nil {
 		return err
 	}
---FILE---
@@ -28,18 +28,16 @@ const (
 // 1. Check the --id flag, if set, use that value.
 // 2. Check the --run flag, if set, try to get the stack associated with the run.
 // 2. Check the current directory to determine repository and subdirectory and search for a stack.
-func getStackID(cliCmd *cli.Command) (string, error) {
-	stack, err := getStack[stackID](cliCmd)
+func getStackID(ctx context.Context, cliCmd *cli.Command) (string, error) {
+	stack, err := getStack[stackID](ctx, cliCmd)
 	if err != nil {
 		return "", err
 	}
 
 	return stack.ID, nil
 }
 
-func getStack[T hasIDAndName](cliCmd *cli.Command) (*T, error) {
-	ctx := context.Background()
-
+func getStack[T hasIDAndName](ctx context.Context, cliCmd *cli.Command) (*T, error) {
 	if cliCmd.IsSet(flagStackID.Name) {
 		stackID := cliCmd.String(flagStackID.Name)
 		stack, err := stackGetByID[T](ctx, stackID)
---FILE---
@@ -11,7 +11,7 @@ import (
 )
 
 func syncCommit(ctx context.Context, cliCmd *cli.Command) error {
-	stackID, err := getStackID(cliCmd)
+	stackID, err := getStackID(ctx, cliCmd)
 	if err != nil {
 		return err
 	}
---FILE---
@@ -13,7 +13,7 @@ import (
 )
 
 func taskCommand(ctx context.Context, cliCmd *cli.Command) error {
-	stackID, err := getStackID(cliCmd)
+	stackID, err := getStackID(ctx, cliCmd)
 	if err != nil {
 		return err
 	}
---FILE---
@@ -15,7 +15,7 @@ func Command(spacectlVersion string, spaceliftVersion cmd.SpaceliftInstanceVersi
 	return &cli.Command{
 		Name:  "version",
 		Usage: "Print out CLI version",
-		Action: func(ctx context.Context, _ *cli.Command) error {
+		Action: func(_ context.Context, _ *cli.Command) error {
 			_, err := fmt.Fprintf(os.Stdout, "spacectl version: %s, Spacelift version: %s\n", spacectlVersion, spaceliftVersion.String())
 			return err
 		},
---FILE---
@@ -13,7 +13,6 @@ import (
 	"github.com/spacelift-io/spacectl/internal/cmd"
 	"github.com/spacelift-io/spacectl/internal/cmd/audittrail"
 	"github.com/spacelift-io/spacectl/internal/cmd/blueprint"
-	"github.com/spacelift-io/spacectl/internal/cmd/completion"
 	"github.com/spacelift-io/spacectl/internal/cmd/mcp"
 	"github.com/spacelift-io/spacectl/internal/cmd/module"
 	"github.com/spacelift-io/spacectl/internal/cmd/policy"
@@ -35,16 +34,16 @@ type debugInfoQuery struct {
 	} `graphql:"debugInfo"`
 }
 
-func getSpaceliftInstanceVersion() cmd.SpaceliftInstanceVersion {
+func getSpaceliftInstanceVersion(ctx context.Context) cmd.SpaceliftInstanceVersion {
 	instanceVersion := cmd.SpaceliftInstanceVersion{
 		InstanceType: cmd.SpaceliftInstanceTypeUnknown,
 	}
 
-	httpClient := session.Defaults()
+	httpClient := client.GetHTTPClient()
 
 	// Create a new session - this may fail if the user doesn't have valid credentials.
 	// In that case we just treat the version as unknown.
-	sess, err := session.New(context.Background(), httpClient)
+	sess, err := session.New(ctx, httpClient)
 	if err != nil {
 		return instanceVersion
 	}
@@ -79,7 +78,8 @@ func getSpaceliftInstanceVersion() cmd.SpaceliftInstanceVersion {
 }
 
 func main() {
-	instanceVersion := getSpaceliftInstanceVersion()
+	ctx := context.Background()
+	instanceVersion := getSpaceliftInstanceVersion(ctx)
 
 	if instanceVersion.InstanceType == cmd.SpaceliftInstanceTypeUnknown {
 		log.Println("Warning: Unable to determine Spacelift instance type. Some commands may be unavailable until you authenticate with Spacelift.")
@@ -94,7 +94,6 @@ func main() {
 			profile.Command(),
 			whoami.Command(),
 			versioncmd.Command(version, instanceVersion),
-			completion.Command(),
 		}, cmd.ResolveCommands(instanceVersion, []cmd.Command{
 			module.Command(),
 			stack.Command(),
@@ -108,7 +107,7 @@ func main() {
 		})...),
 	}
 
-	if err := app.Run(context.Background(), os.Args); err != nil {
+	if err := app.Run(ctx, os.Args); err != nil {
 		log.Fatal(err)
 	}
 }

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** All described migration changes are present - import updates to v3, function signature changes, context access updates, flag access pattern changes, and EnvVars to Sources conversion are all verified in code patches.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Comprehensive migration matches description exactly - 98 files updated with all stated API changes from urfave/cli v2 to v3, including package bumps in go.mod.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Complete alignment - all five described migration aspects are implemented across the codebase as stated in the description.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
