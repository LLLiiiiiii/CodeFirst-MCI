# PR Annotation: 3245032324

## 📊 PR Metadata

- **PR ID:** 3245032324
- **PR Number:** #1811
- **Agent:** Cursor
- **Task Type:** Feature
- **GitHub URL:** https://github.com/langfuse/langfuse-docs/pull/1811

## 📈 Code Change Statistics

- **Files Changed:** 6
  - Source files: 5
  - Test files: 0
  - Doc files: 0
  - Config files: 1
- **Lines:** +245 / -65 (total churn: 310)
- **File types:** .mdx:2|.svg:1|.tsx:1|.xml:1|.json:1

---

## 📝 PR Title

```
Add mcp-use integration page
```

## 📄 PR Description (Body)

```
Add a new integration page for MCP-Use in the 'other' section to reciprocate their Langfuse integration documentation.
<!-- ELLIPSIS_HIDDEN -->


----

> [!IMPORTANT]
> Adds a new integration page for mcp-use with Langfuse, detailing setup, tracing capabilities, benefits, and troubleshooting.
> 
>   - **New Integration Page**:
>     - Adds `mcp-use.mdx` under `pages/integrations/other/` for mcp-use integration with Langfuse.
>     - Provides setup instructions, including obtaining API keys and configuring environment variables.
>   - **Functionality**:
>     - Describes what gets traced: agent interactions, tool executions, context usage, performance metrics, and error handling.
>     - Details viewing traces in Langfuse, including MCP protocol messages and tool call chains.
>   - **Benefits and Configuration**:
>     - Lists benefits such as observability, performance optimization, and security monitoring.
>     - Offers advanced configuration options for enhanced tracing and metadata enrichment.
>   - **Best Practices and Troubleshooting**:
>     - Suggests best practices for monitoring and optimizing workflows.
>     - Provides troubleshooting steps for common issues.
> 
> <sup>This description was created by </sup>[<img alt="Ellipsis" src="https://img.shields.io/badge/Ellipsis-blue?color=175173">](https://www.ellipsis.dev?ref=langfuse%2Flangfuse-docs&utm_source=github&utm_medium=referral)<sup> for 452784befaa5aa15d20f0a4f919542ecb0160d22. You can [customize](https://app.ellipsis.dev/langfuse/settings/summaries) this summary. It will automatically update as commits are pushed.</sup>


<!-- ELLIPSIS_HIDDEN -->
```

---

## 📁 Files Changed

pages/integrations/other/mcp-use.mdx|public/images/integrations/mcp-use_icon.svg|pages/_meta.tsx|pages/research.mdx|public/github-discussions-sitemap.xml|src/langfuse_github_discussions.json

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1,131 @@
+---
+title: Observability for MCP-Use with Langfuse
+sidebarTitle: MCP-Use
+logo: /images/integrations/mcp-use_icon.png
+description: Monitor and trace your MCP-Use agents and tool executions with Langfuse for comprehensive observability and debugging capabilities.
+category: Integrations
+---
+
+# MCP-Use Integration with Langfuse
+
+[**MCP-Use**](https://docs.mcp-use.com) is a platform that implements the Model Context Protocol (MCP), an open standard developed by Anthropic for connecting AI agents to external data sources and tools. With Langfuse integration, you can monitor and trace your MCP-Use agent interactions for enhanced observability.
+
+> **What is MCP (Model Context Protocol)?** MCP is an open standard that enables AI agents to securely connect to external data sources and tools. It standardizes how AI applications communicate with external services, making it easier to build context-aware AI agents that can interact with databases, APIs, and other tools.
+
+> **What is MCP-Use?** MCP-Use is a platform that implements the Model Context Protocol, providing developers with tools to build and deploy AI agents that can seamlessly interact with external systems while maintaining proper governance and security.
+
+## Integration
+
+### Prerequisites
+
+- An MCP-Use account and configured agents
+- A Langfuse project (sign up at [cloud.langfuse.com](https://cloud.langfuse.com) or self-host)
+
+### Setup Langfuse Integration
+
+1. **Get your Langfuse API keys** from your Langfuse project settings page.
+
+2. **Configure Langfuse in MCP-Use** by navigating to your MCP-Use platform settings and adding your Langfuse credentials in the observability section:
+
+   ```bash
+   # Environment variables for MCP-Use
+   LANGFUSE_PUBLIC_KEY=pk-lf-...
+   LANGFUSE_SECRET_KEY=sk-lf-...
+   LANGFUSE_HOST=https://cloud.langfuse.com  # or your self-hosted URL
+   ```
+
+3. **Enable observability** in your MCP-Use configuration to start sending traces to Langfuse.
+
+### What Gets Traced
+
+With the Langfuse integration enabled, MCP-Use automatically captures:
+
+- **Agent Interactions**: Complete conversations and agent decision-making processes
+- **Tool Executions**: Detailed traces of external tool calls and their results
+- **Context Usage**: How context is managed and utilized across interactions  
+- **Performance Metrics**: Latency, token usage, and execution times
+- **Error Handling**: Failed requests and error recovery processes
+
+### Viewing Traces in Langfuse
+
+Once configured, you'll see detailed traces in your Langfuse dashboard that include:
+
+- **MCP Protocol Messages**: Request/response patterns between agents and tools
+- **Tool Call Chains**: Visualization of how agents invoke external tools
+- **Context Flow**: How context is passed and maintained across interactions
+- **Resource Access**: Details about external data sources and API calls
+
+Example trace structure:
+```
+Agent Request
+├── Context Preparation
+├── Tool Discovery
+├── External Tool Call
+│   ├── API Request
+│   └── Response Processing  
+└── Agent Response
+```
+
+## Benefits
+
+The MCP-Use and Langfuse integration provides:
+
+- **Complete Observability**: Full visibility into agent behavior and tool usage
+- **Performance Optimization**: Identify bottlenecks in tool execution and context handling
+- **Debugging Support**: Trace failures and understand agent decision-making
+- **Security Monitoring**: Track data access patterns and tool permissions
+- **Cost Management**: Monitor token usage and API call patterns
+
+## Configuration Options
+
+### Advanced Settings
+
+You can customize the integration with additional configuration options:
+
+```javascript
+// Example configuration for enhanced tracing
+{
+  "observability": {
+    "langfuse": {
+      "enabled": true,
+      "traceLevel": "detailed", // basic, detailed, verbose
+      "captureToolInputs": true,
+      "captureToolOutputs": true,
+      "captureContext": true,
+      "filterSensitiveData": true
+    }
+  }
+}
+```
+
+### Metadata Enrichment
+
+MCP-Use can automatically enrich traces with metadata about:
+- Agent configurations and capabilities
+- Tool permissions and access levels
+- Context sources and data lineage
+- User sessions and interaction patterns
+
+## Best Practices
+
+1. **Monitor Tool Performance**: Use Langfuse dashboards to track tool execution times and success rates
+2. **Analyze Context Usage**: Understand how context affects agent performance and accuracy
+3. **Set Up Alerts**: Configure alerts for failed tool executions or performance degradation
+4. **Review Security Patterns**: Regularly audit tool access patterns and data usage
+5. **Optimize Workflows**: Use trace data to identify and eliminate unnecessary tool calls
+
+## Troubleshooting
+
+If traces aren't appearing in Langfuse:
+
+1. **Verify Credentials**: Ensure your Langfuse API keys are correct and have proper permissions
+2. **Check Network**: Confirm MCP-Use can reach your Langfuse instance (firewall/proxy settings)
+3. **Review Configuration**: Validate that observability is enabled in your MCP-Use settings
+4. **Check Logs**: Review MCP-Use logs for any integration errors or warnings
+
+## Learn More
+
+- [MCP-Use Documentation](https://docs.mcp-use.com)
+- [MCP-Use Observability Guide](https://docs.mcp-use.com/development/observability)
+- [Model Context Protocol Specification](https://modelcontextprotocol.io)
+- [Langfuse Tracing Guide](/docs/tracing)
\ No newline at end of file
---FILE---
@@ -1,48 +1,50 @@
 ---
-title: Observability for MCP-Use with Langfuse
-sidebarTitle: MCP-Use
-logo: /images/integrations/mcp-use_icon.png
-description: Monitor and trace your MCP-Use agents and tool executions with Langfuse for comprehensive observability and debugging capabilities.
+title: Observability for mcp-use with Langfuse
+sidebarTitle: mcp-use
+logo: /images/integrations/mcp-use_icon.svg
+description: Monitor and trace your mcp-use agents and tool executions with Langfuse for comprehensive observability and debugging capabilities.
 category: Integrations
 ---
 
-# MCP-Use Integration with Langfuse
+# mcp-use Integration with Langfuse
 
-[**MCP-Use**](https://docs.mcp-use.com) is a platform that implements the Model Context Protocol (MCP), an open standard developed by Anthropic for connecting AI agents to external data sources and tools. With Langfuse integration, you can monitor and trace your MCP-Use agent interactions for enhanced observability.
+[**mcp-use**](https://docs.mcp-use.com) is a platform that implements the Model Context Protocol (MCP), an open standard developed by Anthropic for connecting AI agents to external data sources and tools. With Langfuse integration, you can monitor and trace your mcp-use agent interactions for enhanced observability.
 
 > **What is MCP (Model Context Protocol)?** MCP is an open standard that enables AI agents to securely connect to external data sources and tools. It standardizes how AI applications communicate with external services, making it easier to build context-aware AI agents that can interact with databases, APIs, and other tools.
 
-> **What is MCP-Use?** MCP-Use is a platform that implements the Model Context Protocol, providing developers with tools to build and deploy AI agents that can seamlessly interact with external systems while maintaining proper governance and security.
+> **What is mcp-use?** mcp-use is a platform that implements the Model Context Protocol, providing developers with tools to build and deploy AI agents that can seamlessly interact with external systems while maintaining proper governance and security.
 
 ## Integration
 
+<Steps>
+
 ### Prerequisites
 
-- An MCP-Use account and configured agents
+- An mcp-use account and configured agents
 - A Langfuse project (sign up at [cloud.langfuse.com](https://cloud.langfuse.com) or self-host)
 
 ### Setup Langfuse Integration
 
 1. **Get your Langfuse API keys** from your Langfuse project settings page.
 
-2. **Configure Langfuse in MCP-Use** by navigating to your MCP-Use platform settings and adding your Langfuse credentials in the observability section:
+2. **Configure Langfuse in mcp-use** by navigating to your mcp-use platform settings and adding your Langfuse credentials in the observability section:
 
    ```bash
-   # Environment variables for MCP-Use
+   # Environment variables for mcp-use
    LANGFUSE_PUBLIC_KEY=pk-lf-...
    LANGFUSE_SECRET_KEY=sk-lf-...
    LANGFUSE_HOST=https://cloud.langfuse.com  # or your self-hosted URL
    ```
 
-3. **Enable observability** in your MCP-Use configuration to start sending traces to Langfuse.
+3. **Enable observability** in your mcp-use configuration to start sending traces to Langfuse.
 
 ### What Gets Traced
 
-With the Langfuse integration enabled, MCP-Use automatically captures:
+With the Langfuse integration enabled, mcp-use automatically captures:
 
 - **Agent Interactions**: Complete conversations and agent decision-making processes
 - **Tool Executions**: Detailed traces of external tool calls and their results
-- **Context Usage**: How context is managed and utilized across interactions  
+- **Context Usage**: How context is managed and utilized across interactions
 - **Performance Metrics**: Latency, token usage, and execution times
 - **Error Handling**: Failed requests and error recovery processes
 
@@ -56,19 +58,22 @@ Once configured, you'll see detailed traces in your Langfuse dashboard that incl
 - **Resource Access**: Details about external data sources and API calls
 
 Example trace structure:
+
 ```
 Agent Request
 ├── Context Preparation
 ├── Tool Discovery
 ├── External Tool Call
 │   ├── API Request
-│   └── Response Processing  
+│   └── Response Processing
 └── Agent Response
 ```
 
+</Steps>
+
 ## Benefits
 
-The MCP-Use and Langfuse integration provides:
+The mcp-use and Langfuse integration provides:
 
 - **Complete Observability**: Full visibility into agent behavior and tool usage
 - **Performance Optimization**: Identify bottlenecks in tool execution and context handling
@@ -100,7 +105,8 @@ You can customize the integration with additional configuration options:
 
 ### Metadata Enrichment
 
-MCP-Use can automatically enrich traces with metadata about:
+mcp-use can automatically enrich traces with metadata about:
+
 - Agent configurations and capabilities
 - Tool permissions and access levels
 - Context sources and data lineage
@@ -119,13 +125,13 @@ MCP-Use can automatically enrich traces with metadata about:
 If traces aren't appearing in Langfuse:
 
 1. **Verify Credentials**: Ensure your Langfuse API keys are correct and have proper permissions
-2. **Check Network**: Confirm MCP-Use can reach your Langfuse instance (firewall/proxy settings)
-3. **Review Configuration**: Validate that observability is enabled in your MCP-Use settings
-4. **Check Logs**: Review MCP-Use logs for any integration errors or warnings
+2. **Check Network**: Confirm mcp-use can reach your Langfuse instance (firewall/proxy settings)
+3. **Review Configuration**: Validate that observability is enabled in your mcp-use settings
+4. **Check Logs**: Review mcp-use logs for any integration errors or warnings
 
 ## Learn More
 
-- [MCP-Use Documentation](https://docs.mcp-use.com)
-- [MCP-Use Observability Guide](https://docs.mcp-use.com/development/observability)
+- [mcp-use Documentation](https://docs.mcp-use.com)
+- [mcp-use Observability Guide](https://docs.mcp-use.com/development/observability)
 - [Model Context Protocol Specification](https://modelcontextprotocol.io)
-- [Langfuse Tracing Guide](/docs/tracing)
\ No newline at end of file
+- [Langfuse Tracing Guide](/docs/tracing)
---FILE---
@@ -0,0 +1,9 @@
+<?xml version="1.0" encoding="UTF-8"?>
+<!-- Generated by Pixelmator Pro 3.7 -->
+<svg width="214" height="214" viewBox="0 0 214 214" xmlns="http://www.w3.org/2000/svg">
+    <path id="Path" fill="#000000" stroke="none" d="M 71.483803 72.235901 C 56.3218 87.39801 31.7393 87.39801 16.5772 72.235901 C 1.4152 57.073898 1.4152 32.491394 16.5772 17.329407 C 31.7393 2.167404 56.3218 2.167404 71.483803 17.329407 C 86.645798 32.491394 86.645798 57.073898 71.483803 72.235901 Z"/>
+    <path id="path1" fill="#000000" stroke="none" d="M 196.671005 197.423004 C 181.509003 212.585007 156.925995 212.585007 141.764008 197.423004 C 126.602005 182.261002 126.602005 157.677994 141.764008 142.516006 C 156.925995 127.354004 181.509003 127.354004 196.671005 142.516006 C 211.832993 157.677994 211.832993 182.261002 196.671005 197.423004 Z"/>
+    <path id="path2" fill="#000000" fill-rule="evenodd" stroke="none" d="M 130.289001 168.625 L 153.171005 191.507004 L 191.604996 153.072006 L 169.807999 131.274994 C 147.572006 131.110001 125.388 122.544006 108.421997 105.578003 C 91.456001 88.612503 82.890297 66.427704 82.724602 44.191895 L 60.927696 22.394897 L 22.493099 60.829407 L 45.374802 83.711197 C 66.892998 84.390503 88.208801 92.942001 104.633003 109.366997 C 121.057999 125.791 129.610001 147.106995 130.289001 168.625 Z"/>
+    <path id="path3" fill="#000000" stroke="none" d="M 82.428596 170.395996 C 82.428596 191.838348 65.046143 209.220795 43.603802 209.220795 C 22.161453 209.220795 4.779 191.838348 4.779 170.395996 C 4.779 148.953659 22.161453 131.571198 43.603802 131.571198 C 65.046143 131.571198 82.428596 148.953659 82.428596 170.395996 Z"/>
+    <path id="path4" fill="#000000" stroke="none" d="M 208.220795 44.603806 C 208.220795 66.046143 190.838348 83.428589 169.395996 83.428589 C 147.953659 83.428589 130.571198 66.046143 130.571198 44.603806 C 130.571198 23.161453 147.953659 5.779007 169.395996 5.779007 C 190.838348 5.779007 208.220795 23.161453 208.220795 44.603806 Z"/>
+</svg>
---FILE---
@@ -131,6 +131,15 @@ export default {
       timestamp: false,
     },
   },
+  research: {
+    title: "Research",
+    type: "page",
+    display: "hidden",
+    theme: {
+      typesetting: "article",
+      timestamp: false,
+    },
+  },
   library: {
     title: "Library",
     type: "page",
---FILE---
@@ -2,70 +2,75 @@
 title: Langfuse for Research & Education
 description: Generous benefits for Academic, Researchers, Students and Teachers.
 ---
-## Langfuse for Research & Education
+
+# Langfuse for Research & Education
 
 Robust LLM research should not be gated by infrastructure cost. Langfuse delivers end‑to‑end observability and evaluation for language‑model systems, in **open-source** and with **generous academic benefits**. Langfuse scales from coursework to large‑scale experiments.
 
 ## Offer Overview
 
-
 > **TLDR;** Langfuse has a generous free offering to get you started. Beyond this, the US $200 monthly fast grant covers the entire Core Plan base fee plus additional usage. Approved research grants can lift limits entirely.
 
-
 ### 1. Free Plan & OSS
+
 **Who it's for:** Anyone, no verification needed
 
 **Benefits:**
-* Langfuse Cloud **Free Plan** | 50k usage units / month
-* Self‑host: Unlimited use of MIT‑licensed open‑source
+
+- Langfuse Cloud **Free Plan** | 50k usage units / month
+- Self‑host: Unlimited use of MIT‑licensed open‑source
 
 **How to start:** [Sign up to Cloud](https://cloud.langfuse.com/signup) or [deploy via Docker/Kubernetes](/self-hosting)
 
 ---
 
-### 2. Langfuse Fast Grant *Most Popular*
+### 2. Langfuse Fast Grant _Most Popular_
+
 **Who it's for:** Self certified: Researcher, Academic, Student, Teacher
 
 **Benefits:**
-* **US $200 monthly credit** towards any Cloud plan
-* Unlimited collaborators
+
+- **US $200 monthly credit** towards any Cloud plan
+- Unlimited collaborators
 
 import { FilePenLine } from "lucide-react";
 
 <Cards num={1}>
   <Card
     title="Request a Fast Grant"
-    href="https://docs.google.com/forms/d/1NjhevE0s9jHaZ1-sS7IQ_118TVas2n-BYjW0a3C5gHU"
+    href="https://forms.gle/GLwLmS8X4Vy1dLxJ6"
     icon={<FilePenLine />}
   />
 </Cards>
 
 ---
 
 ### 3. Langfuse Research Grant
+
 **Who it's for:** University labs, large thesis or teaching projects, student teams needing more
 
 **Benefits:**
-* Complimentary **Enterprise** licence for on‑prem/self‑host **or**
-* Larger Cloud credit allotments (up to 100% granted)
+
+- Complimentary **Enterprise** licence for on‑prem/self‑host **or**
+- Larger Cloud credit allotments (up to 100% granted)
 
 **How to start:** Email research@langfuse.com with your academic address.
 
 ---
 
 ## Why Langfuse?
 
-* **Open Source, MIT‑licensed** – inspect, extend, and cite confidently.
-* **Deep Ecosystem Integrations** – LangChain, LlamaIndex, OpenAI, DSpy, Ollama, Hugging Face and more.
-* **Reproducibility** – deterministic trace storage, versioned prompt experiments, and built‑in dataset snapshots.
-* **Flexible Deployment** – fully‑managed Cloud, dedicated VPC, or self‑hosted Kubernetes/Helm chart.
+- **Open Source, MIT‑licensed** – inspect, extend, and cite confidently.
+- **Deep Ecosystem Integrations** – LangChain, LlamaIndex, OpenAI, DSpy, Ollama, Hugging Face and more.
+- **Reproducibility** – deterministic trace storage, versioned prompt experiments, and built‑in dataset snapshots.
+- **Flexible Deployment** – fully‑managed Cloud, dedicated VPC, or self‑hosted Kubernetes/Helm chart.
 
 ---
 
 ## Eligibility
 
 1. You are enrolled, employed, or formally affiliated with an accredited academic or research institution **or** your work is intended for peer‑review publication.
-2. The workload is non‑commercial. (Spin‑outs and start‑ups should see the [Startups Programme](https://langfuse.com/startups).)
+2. The workload is non‑commercial. (Spin‑outs and start‑ups should see the [Startups Program](/startups).)
 
 There is **no funding cap**: grant‑funded or industry‑sponsored research is eligible.
 
@@ -75,21 +80,21 @@ There is **no funding cap**: grant‑funded or industry‑sponsored research is
 
 ### Free Plan & OSS
 
-* **Cloud**: Create a workspace on Langfuse Cloud and stay on the Free tier.
-* **Self‑host**: `docker compose up` or apply the Helm chart from GitHub—no licence key required.
+- **Cloud**: Create a workspace on Langfuse Cloud and stay on the Free tier.
+- **Self‑host**: `docker compose up` or apply the Helm chart/Terraform from GitHub—no licence key required.
 
-### Self‑serve Academic Credit
+### Self‑serve Academic Credit (Langfuse Fast Grant)
 
 1. Sign up to Langfuse Cloud with your academic address.
-2. Go to **Settings → Billing → Coupons**.
-3. Paste `EDU200` and click **Apply**. A recurring US $200 credit appears on every invoice.
+2. Fill out this form: https://forms.gle/GLwLmS8X4Vy1dLxJ6
+3. You will receive a Coupon Code if you meet eligibility criteria.
+4. Apply the Coupon Code when you upgrade to Core/Pro from your Langfuse Account.
 
 ### Research Grant Application
 
-1. Fill the 2‑minute Google Form (link forthcoming).
-2. Our team verifies eligibility (within 48 h).
-3. We email either an expanded Cloud credit code **or** an Enterprise licence key for self‑host.
-4. Build, teach, publish.
+1. Send an email with your project/proposal to research@langfuse.com
+2. Our team verifies eligibility (within ~48 h).
+3. We email either an expanded Cloud credit code **or** an Enterprise licence key for self‑hosting.
 
 ---
 
@@ -115,20 +120,19 @@ Share your published paper or pre‑print with **[research@langfuse.com](mailto:
 
 Help peers adopt best‑practice LLM observability:
 
-* Lead a workshop or guest lecture using Langfuse dashboards.
-* Organise a hackathon or reading group on evaluation methods.
-* Contribute integration examples to our open‑source repository.
+- Lead a workshop or guest lecture using Langfuse dashboards.
+- Organise a hackathon or reading group on evaluation methods.
+- Contribute integration examples to our open‑source repository.
 
 Interested? Email **[research@langfuse.com](mailto:research@langfuse.com)** with a short proposal. We supply resources, swag, and technical support.
 
 ---
 
-
 ## Terms & Fine Print
 
-* Credits reset monthly; unused amounts do not roll over.
-* We may request proof of affiliation and reserve the right to revoke benefits in cases of abuse.
-* Programme details may evolve, but active grants remain valid for their full term.
+- Credits reset monthly; unused amounts do not roll over.
+- We may request proof of affiliation and reserve the right to revoke benefits in cases of abuse.
+- Programme details may evolve, but active grants remain valid for their full term.
 
 ---
 
---FILE---
@@ -1,5 +1,10 @@
 <?xml version="1.0" ?>
 <urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
+  <url>
+    <loc>https://github.com/orgs/langfuse/discussions/7948</loc>
+    <lastmod>2025-07-18T20:06:00+00:00</lastmod>
+    <priority>0.8</priority>
+  </url>
   <url>
     <loc>https://github.com/orgs/langfuse/discussions/7936</loc>
     <lastmod>2025-07-17T10:02:43+00:00</lastmod>
@@ -2832,7 +2837,7 @@
   </url>
   <url>
     <loc>https://github.com/orgs/langfuse/discussions/7962</loc>
-    <lastmod>2025-07-18T08:52:31+00:00</lastmod>
+    <lastmod>2025-07-18T23:12:27+00:00</lastmod>
     <priority>0.8</priority>
   </url>
   <url>
---FILE---
@@ -1,9 +1,25 @@
 {
-  "updated_at": "2025-07-18T18:06:37.637873+00:00",
+  "updated_at": "2025-07-20T00:23:44.203381+00:00",
   "categories": [
     {
       "category": "Support",
       "discussions": [
+        {
+          "number": 7969,
+          "title": "Unable to set custom trace id from span attributes",
+          "href": "https://github.com/orgs/langfuse/discussions/7969",
+          "created_at": "2025-07-18T21:34:46Z",
+          "updated_at": "2025-07-18T21:38:05Z",
+          "upvotes": 1,
+          "comment_count": 1,
+          "resolved": false,
+          "labels": [],
+          "author": {
+            "login": "lilianskim",
+            "html_url": "https://github.com/lilianskim"
+          },
+          "category": "Support"
+        },
         {
           "number": 7967,
           "title": "Some traces not showing in Langfuse UI when using streamText in long-running Express server",
@@ -121,10 +137,10 @@
           "title": "How to parametrize items in a dataset correctly",
           "href": "https://github.com/orgs/langfuse/discussions/7948",
           "created_at": "2025-07-17T17:49:44Z",
-          "updated_at": "2025-07-18T08:13:17Z",
+          "updated_at": "2025-07-18T20:06:00Z",
           "upvotes": 1,
           "comment_count": 1,
-          "resolved": false,
+          "resolved": true,
           "labels": [],
           "author": {
             "login": "aumeshm",
@@ -1530,7 +1546,7 @@
           "title": "Ui doesnt show session id & tokens",
           "href": "https://github.com/orgs/langfuse/discussions/7553",
           "created_at": "2025-06-28T13:51:52Z",
-          "updated_at": "2025-06-30T18:53:49Z",
+          "updated_at": "2025-07-19T13:38:15Z",
           "upvotes": 0,
           "comment_count": 2,
           "resolved": false,
@@ -6683,7 +6699,7 @@
           "href": "https://github.com/orgs/langfuse/discussions/5901",
           "created_at": "2025-03-06T19:53:06Z",
           "updated_at": "2025-03-07T14:56:24Z",
-          "upvotes": 1,
+          "upvotes": 2,
           "comment_count": 1,
           "resolved": true,
           "labels": [
@@ -16276,7 +16292,7 @@
           "title": "Render base64 data URIs in UI",
           "href": "https://github.com/orgs/langfuse/discussions/7962",
           "created_at": "2025-07-16T18:20:03Z",
-          "updated_at": "2025-07-18T08:52:31Z",
+          "updated_at": "2025-07-18T23:12:27Z",
           "upvotes": 1,
           "comment_count": 4,
           "resolved": false,
@@ -20485,7 +20501,7 @@
           "href": "https://github.com/orgs/langfuse/discussions/6017",
           "created_at": "2025-03-14T05:17:00Z",
           "updated_at": "2025-07-18T07:07:52Z",
-          "upvotes": 13,
+          "upvotes": 14,
           "comment_count": 2,
           "resolved": false,
           "labels": [
@@ -23740,7 +23756,7 @@
           "href": "https://github.com/orgs/langfuse/discussions/4454",
           "created_at": "2024-11-27T01:04:26Z",
           "updated_at": "2025-06-30T08:27:38Z",
-          "upvotes": 41,
+          "upvotes": 42,
           "comment_count": 6,
           "resolved": false,
           "labels": [
@@ -23792,7 +23808,7 @@
           "href": "https://github.com/orgs/langfuse/discussions/4397",
           "created_at": "2024-11-24T09:43:01Z",
           "updated_at": "2025-07-07T07:26:03Z",
-          "upvotes": 67,
+          "upvotes": 70,
           "comment_count": 19,
           "resolved": false,
           "labels": [
@@ -28213,7 +28229,7 @@
           "href": "https://github.com/orgs/langfuse/discussions/2210",
           "created_at": "2024-06-03T06:58:45Z",
           "updated_at": "2025-07-02T13:07:34Z",
-          "upvotes": 20,
+          "upvotes": 21,
           "comment_count": 5,
           "resolved": false,
           "labels": [

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR description accurately describes the main change of adding mcp-use integration page with all documented sections, though some unrelated research.mdx formatting changes are present.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The core feature matches perfectly - new integration page with setup, tracing, benefits, and troubleshooting sections are all implemented as described in the PR.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR description accurately captures the main feature addition, with minor unrelated formatting changes not affecting alignment.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
