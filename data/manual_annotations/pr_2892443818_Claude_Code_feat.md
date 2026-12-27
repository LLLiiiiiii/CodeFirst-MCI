# PR Annotation: 2892443818

## 📊 PR Metadata

- **PR ID:** 2892443818
- **PR Number:** #11
- **Agent:** Claude Code
- **Task Type:** Feature
- **GitHub URL:** https://github.com/belladoreai/llama3-tokenizer-js/pull/11

## 📈 Code Change Statistics

- **Files Changed:** 11
  - Source files: 8
  - Test files: 0
  - Doc files: 1
  - Config files: 2
- **Lines:** +12525 / -39 (total churn: 12564)
- **File types:** .js:3|.map:3|.json:1|.html:1|.css:1

---

## 📝 PR Title

```
example-demo: Add interactive token visualization with connecting lines
```

## 📄 PR Description (Body)

```
I had Claude write this because I think it's useful. It may be useful to others as well. Claude's notes:



> - Highlight tokens on hover with opaque colors

> - Draw connecting lines between token text and IDs when hovering

> - Implement visual hierarchy with z-index layering

> - Add subtle animations for better user experience

> 

> 🤖 Generated with Claude Code

> Co-Authored-By: Claude <noreply@anthropic.com>
```

---

## 📁 Files Changed

example-demo/src/App.js|example-demo/build/asset-manifest.json|example-demo/build/index.html|example-demo/build/static/css/main.ba0cb24c.css|example-demo/build/static/css/main.ba0cb24c.css.map|example-demo/build/static/js/main.b1057f95.js|example-demo/build/static/js/main.b1057f95.js.LICENSE.txt|example-demo/build/static/js/main.b1057f95.js.map|example-demo/build/static/js/main.bc6b5ce2.js|example-demo/build/static/js/main.bc6b5ce2.js.map|example-demo/pnpm-lock.yaml

---

## 🔧 Code Patches (Full Diffs)

@@ -1,5 +1,5 @@
-import { useState } from "react";
-import llama3Tokenizer from 'llama3-tokenizer-js'
+import llama3Tokenizer from 'llama3-tokenizer-js';
+import { useEffect, useRef, useState } from "react";
 import './App.css';
 
 // Stylizing tokens is mostly copied from gpt-tokenizer demo.
@@ -11,6 +11,15 @@ const pastelColors = [
   "rgba(39,181,234,.4)",
 ];
 
+// Opaque versions of the same colors for hover state and lines
+const opaqueColors = [
+  "rgb(107,64,216)",
+  "rgb(104,222,122)",
+  "rgb(244,172,54)",
+  "rgb(239,65,70)",
+  "rgb(39,181,234)",
+];
+
 const monospace = `"Roboto Mono",sfmono-regular,consolas,liberation mono,menlo,courier,monospace`;
 
 const getRenderedWidth = (text) => {
@@ -29,8 +38,83 @@ const getTextualRepresentationForToken = (tokenString) => {
   return tokenString
 }
 
-const TokenizedText = ({ tokenStrings }) => (
+const ConnectingLines = ({ hoveredIndex, tokensRef, idsRef }) => {
+  const svgRef = useRef(null);
+  
+  useEffect(() => {
+    const handleResize = () => {
+      const svg = svgRef.current;
+      if (!svg) return;
+      
+      const containerEl = tokensRef.current?.closest('.container');
+      if (containerEl) {
+        const rect = containerEl.getBoundingClientRect();
+        svg.setAttribute('width', rect.width);
+        svg.setAttribute('height', rect.height);
+      }
+    };
+    
+    window.addEventListener('resize', handleResize);
+    setTimeout(handleResize, 0);
+    
+    return () => window.removeEventListener('resize', handleResize);
+  }, [tokensRef]);
+  
+  useEffect(() => {
+    const svg = svgRef.current;
+    if (!svg || !tokensRef.current || !idsRef.current) return;
+    
+    while (svg.firstChild) {
+      svg.removeChild(svg.firstChild);
+    }
+    
+    if (hoveredIndex !== null) {
+      const tokenElements = tokensRef.current.querySelectorAll('span');
+      const idElements = idsRef.current.querySelectorAll('span');
+      
+      if (tokenElements[hoveredIndex] && idElements[hoveredIndex]) {
+        const tokenRect = tokenElements[hoveredIndex].getBoundingClientRect();
+        const idRect = idElements[hoveredIndex].getBoundingClientRect();
+        const containerEl = tokensRef.current.closest('.container');
+        const containerRect = containerEl.getBoundingClientRect();
+        
+        const startX = tokenRect.left + (tokenRect.width / 2) - containerRect.left;
+        const startY = tokenRect.top + (tokenRect.height / 2) - containerRect.top;
+        const endX = idRect.left + (idRect.width / 2) - containerRect.left;
+        const endY = idRect.top + (idRect.height / 2) - containerRect.top;
+        
+        const line = document.createElementNS('http://www.w3.org/2000/svg', 'line');
+        line.setAttribute('x1', startX);
+        line.setAttribute('y1', startY);
+        line.setAttribute('x2', endX);
+        line.setAttribute('y2', endY);
+        line.setAttribute('stroke', opaqueColors[hoveredIndex % opaqueColors.length]);
+        line.setAttribute('stroke-width', '2');
+        
+        svg.appendChild(line);
+      }
+    }
+  }, [hoveredIndex, tokensRef, idsRef]);
+  
+  return (
+    <svg 
+      ref={svgRef}
+      style={{
+        position: 'absolute',
+        top: 0,
+        left: 0,
+        width: '100%',
+        height: '100%',
+        pointerEvents: 'none',
+        zIndex: 2,
+      }}
+    />
+  );
+};
+
+const TokenizedText = ({ tokenStrings, hoveredIndex, setHoveredIndex, forwardRef }) => (
   <div
+    ref={forwardRef}
     style={{
       display: "flex",
       flexWrap: "wrap",
@@ -43,33 +127,43 @@ const TokenizedText = ({ tokenStrings }) => (
       backgroundColor: "#f8f8f8",
       lineHeight: "1.5",
       alignContent: "flex-start",
+      position: "relative",
     }}
   >
     {tokenStrings.map((tokenString, index) => (
       <span
         key={index}
         style={{
-          backgroundColor: pastelColors[index % pastelColors.length],
+          backgroundColor: hoveredIndex === index 
+            ? opaqueColors[index % opaqueColors.length] 
+            : pastelColors[index % pastelColors.length],
           padding: "0 0px",
           borderRadius: "3px",
           marginRight: "0px",
           marginBottom: "4px",
           display: "inline-block",
           height: "1.5em",
+          cursor: "pointer",
+          transition: "transform 0.1s, background-color 0.2s, z-index 0s",
+          transform: hoveredIndex === index ? "scale(1.05)" : "scale(1)",
+          color: hoveredIndex === index ? "white" : "black",
+          position: "relative",
+          zIndex: hoveredIndex === index ? 3 : 1,
         }}
+        onMouseEnter={() => setHoveredIndex(index)}
+        onMouseLeave={() => setHoveredIndex(null)}
       >
-        {
-          <pre>
-            {getTextualRepresentationForToken(tokenString)}
-          </pre>
-        }
+        <pre>
+          {getTextualRepresentationForToken(tokenString)}
+        </pre>
       </span>
     ))}
   </div>
 );
 
-const TokenIds = ({ tokenIds }) => (
+const TokenIds = ({ tokenIds, hoveredIndex, setHoveredIndex, forwardRef }) => (
   <div
+    ref={forwardRef}
     style={{
       display: "flex",
       flexWrap: "wrap",
@@ -82,27 +176,36 @@ const TokenIds = ({ tokenIds }) => (
       backgroundColor: "#f8f8f8",
       lineHeight: "1.5",
       alignContent: "flex-start",
+      position: "relative",
     }}
   >
     [
     {tokenIds.map((tokenId, index) => (
       <span
         key={index}
         style={{
-          backgroundColor: pastelColors[index % pastelColors.length],
+          backgroundColor: hoveredIndex === index 
+            ? opaqueColors[index % opaqueColors.length] 
+            : pastelColors[index % pastelColors.length],
           padding: "0 0px",
           borderRadius: "3px",
           marginRight: "0px",
           marginBottom: "4px",
           display: "inline-block",
           height: "1.5em",
+          cursor: "pointer",
+          transition: "transform 0.1s, background-color 0.2s, z-index 0s",
+          transform: hoveredIndex === index ? "scale(1.05)" : "scale(1)",
+          color: hoveredIndex === index ? "white" : "black",
+          position: "relative",
+          zIndex: hoveredIndex === index ? 3 : 1,
         }}
+        onMouseEnter={() => setHoveredIndex(index)}
+        onMouseLeave={() => setHoveredIndex(null)}
       >
-        {
-          <pre>
-            {`${tokenId}, `}
-          </pre>
-        }
+        <pre>
+          {`${tokenId}, `}
+        </pre>
       </span>
     ))}
     ]
@@ -113,23 +216,29 @@ const App = () => {
   const [inputText, setInputText] = useState(
     "Replace this text in the input field...\n<|start_header_id|>...to see how 🦙 tokenization works.",
   )
+  const [hoveredIndex, setHoveredIndex] = useState(null);
+  const tokensRef = useRef(null);
+  const idsRef = useRef(null);
 
   const encodedTokens = llama3Tokenizer.encode(inputText, { bos: false, eos: false });
-
-  const decodedTokens = encodedTokens.map(token => {
-    return llama3Tokenizer.decode([token])
-  })
+  const decodedTokens = encodedTokens.map(token => llama3Tokenizer.decode([token]));
 
   return (
     <>
       <h1>
         Welcome to 🦙{" "}
         <a href="https://github.com/belladoreai/llama3-tokenizer-js" target="_blank">
-        llama3-tokenizer-js 
+          llama3-tokenizer-js 
         </a>{" "}🦙
         playground!
       </h1>
-      <div className="container">
+      <div className="container" style={{ position: "relative" }}>
+        <ConnectingLines 
+          hoveredIndex={hoveredIndex} 
+          tokensRef={tokensRef} 
+          idsRef={idsRef} 
+        />
+        
         <div className="tokenizer">
           <textarea
             value={inputText}
@@ -138,8 +247,19 @@ const App = () => {
           />
         </div>
 
-        <TokenizedText tokenStrings={decodedTokens} />
-        <TokenIds tokenIds={encodedTokens} />
+        <TokenizedText 
+          tokenStrings={decodedTokens} 
+          hoveredIndex={hoveredIndex} 
+          setHoveredIndex={setHoveredIndex}
+          forwardRef={tokensRef}
+        />
+        
+        <TokenIds 
+          tokenIds={encodedTokens} 
+          hoveredIndex={hoveredIndex} 
+          setHoveredIndex={setHoveredIndex}
+          forwardRef={idsRef}
+        />
 
         <div className="statistics">
           <div className="stat">
@@ -158,7 +278,7 @@ const App = () => {
             justifyContent: "right",
           }}
         >
-          <a href="https://www.npmjs.com/package/llama3-tokenizer-js" target="_blank" style={{margin: "10px"}}>
+          <a href="https://www.npmjs.com/package/llama3-tokenizer-js" target="_blank" style={{ margin: "10px" }}>
             <img src="npm.png" alt="GitHub logo" width="100" />
           </a>
           <a href="https://github.com/belladoreai/llama3-tokenizer-js" target="_blank">
---FILE---
@@ -1,13 +1,13 @@
 {
   "files": {
-    "main.css": "./static/css/main.82f7171e.css",
-    "main.js": "./static/js/main.bc6b5ce2.js",
+    "main.css": "./static/css/main.ba0cb24c.css",
+    "main.js": "./static/js/main.b1057f95.js",
     "index.html": "./index.html",
-    "main.82f7171e.css.map": "./static/css/main.82f7171e.css.map",
-    "main.bc6b5ce2.js.map": "./static/js/main.bc6b5ce2.js.map"
+    "main.ba0cb24c.css.map": "./static/css/main.ba0cb24c.css.map",
+    "main.b1057f95.js.map": "./static/js/main.b1057f95.js.map"
   },
   "entrypoints": [
-    "static/css/main.82f7171e.css",
-    "static/js/main.bc6b5ce2.js"
+    "static/css/main.ba0cb24c.css",
+    "static/js/main.b1057f95.js"
   ]
 }
\ No newline at end of file
---FILE---
@@ -1 +1 @@
-<!doctype html><html lang="en"><head><meta charset="utf-8"/><link rel="icon" href="./favicon.ico"/><meta name="viewport" content="width=device-width,initial-scale=1"/><meta name="theme-color" content="#000000"/><meta name="description" content="Web site created using create-react-app"/><link rel="apple-touch-icon" href="./logo192.png"/><link rel="manifest" href="./manifest.json"/><title>llama-tokenizer-js playground</title><script defer="defer" src="./static/js/main.bc6b5ce2.js"></script><link href="./static/css/main.82f7171e.css" rel="stylesheet"></head><body><noscript>You need to enable JavaScript to run this app.</noscript><div id="root"></div></body></html>
\ No newline at end of file
+<!doctype html><html lang="en"><head><meta charset="utf-8"/><link rel="icon" href="./favicon.ico"/><meta name="viewport" content="width=device-width,initial-scale=1"/><meta name="theme-color" content="#000000"/><meta name="description" content="Web site created using create-react-app"/><link rel="apple-touch-icon" href="./logo192.png"/><link rel="manifest" href="./manifest.json"/><title>llama-tokenizer-js playground</title><script defer="defer" src="./static/js/main.b1057f95.js"></script><link href="./static/css/main.ba0cb24c.css" rel="stylesheet"></head><body><noscript>You need to enable JavaScript to run this app.</noscript><div id="root"></div></body></html>
\ No newline at end of file
---FILE---
@@ -1,2 +1,2 @@
-body{-webkit-font-smoothing:antialiased;-moz-osx-font-smoothing:grayscale;font-family:-apple-system,BlinkMacSystemFont,Segoe UI,Roboto,Oxygen,Ubuntu,Cantarell,Fira Sans,Droid Sans,Helvetica Neue,sans-serif;margin:0}code{font-family:source-code-pro,Menlo,Monaco,Consolas,Courier New,monospace}a,abbr,acronym,address,applet,article,aside,audio,b,big,blockquote,body,canvas,caption,center,cite,code,dd,del,details,dfn,div,dl,dt,em,embed,fieldset,figcaption,figure,footer,form,h1,h2,h3,h4,h5,h6,header,hgroup,html,i,iframe,img,ins,kbd,label,legend,li,mark,menu,nav,object,ol,output,p,pre,q,ruby,s,samp,section,small,span,strike,strong,sub,summary,sup,table,tbody,td,tfoot,th,thead,time,tr,tt,u,ul,var,video{border:0;font-size:100%;font:inherit;margin:0;padding:0;vertical-align:initial}article,aside,details,figcaption,figure,footer,header,hgroup,menu,nav,section{display:block}body{line-height:1}ol,ul{list-style:none}blockquote,q{quotes:none}blockquote:after,blockquote:before,q:after,q:before{content:"";content:none}table{border-collapse:collapse;border-spacing:0}body{background-color:#f0f0f0;color:#333;font-family:helvetica,sans-serif;line-height:1.5;padding:20px}h1{font-size:24px;margin-bottom:20px}.container{background-color:#fff;border-radius:5px;box-shadow:0 1px 3px rgba(0,0,0,.12),0 1px 2px rgba(0,0,0,.24);padding:20px}input[type=button]{background-color:#3f51b5;border:none;border-radius:3px;color:#fff;cursor:pointer;font-size:14px;margin-right:10px;padding:8px 16px}input[type=button]:hover{background-color:#283593}.statistics,.tokenizer{margin-bottom:20px}.statistics{grid-gap:20px;display:grid;gap:20px;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));justify-content:start;margin-top:20px}.stat{border:1px solid #f0f0f0;border-radius:5px;display:inline-block;padding:5px;text-align:center}.stat-value{font-size:25px;font-weight:600}
-/*# sourceMappingURL=main.82f7171e.css.map*/
\ No newline at end of file
+body{-webkit-font-smoothing:antialiased;-moz-osx-font-smoothing:grayscale;font-family:-apple-system,BlinkMacSystemFont,Segoe UI,Roboto,Oxygen,Ubuntu,Cantarell,Fira Sans,Droid Sans,Helvetica Neue,sans-serif;margin:0}code{font-family:source-code-pro,Menlo,Monaco,Consolas,Courier New,monospace}a,abbr,acronym,address,applet,article,aside,audio,b,big,blockquote,body,canvas,caption,center,cite,code,dd,del,details,dfn,div,dl,dt,em,embed,fieldset,figcaption,figure,footer,form,h1,h2,h3,h4,h5,h6,header,hgroup,html,i,iframe,img,ins,kbd,label,legend,li,mark,menu,nav,object,ol,output,p,pre,q,ruby,s,samp,section,small,span,strike,strong,sub,summary,sup,table,tbody,td,tfoot,th,thead,time,tr,tt,u,ul,var,video{border:0;font-size:100%;font:inherit;margin:0;padding:0;vertical-align:initial}article,aside,details,figcaption,figure,footer,header,hgroup,menu,nav,section{display:block}body{line-height:1}ol,ul{list-style:none}blockquote,q{quotes:none}blockquote:after,blockquote:before,q:after,q:before{content:"";content:none}table{border-collapse:collapse;border-spacing:0}body{background-color:#f0f0f0;color:#333;font-family:helvetica,sans-serif;line-height:1.5;padding:20px}h1{font-size:24px;margin-bottom:20px}.container{background-color:#fff;border-radius:5px;box-shadow:0 1px 3px #0000001f,0 1px 2px #0000003d;padding:20px}input[type=button]{background-color:#3f51b5;border:none;border-radius:3px;color:#fff;cursor:pointer;font-size:14px;margin-right:10px;padding:8px 16px}input[type=button]:hover{background-color:#283593}.statistics,.tokenizer{margin-bottom:20px}.statistics{grid-gap:20px;display:grid;gap:20px;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));justify-content:start;margin-top:20px}.stat{border:1px solid #f0f0f0;border-radius:5px;display:inline-block;padding:5px;text-align:center}.stat-value{font-size:25px;font-weight:600}
+/*# sourceMappingURL=main.ba0cb24c.css.map*/
\ No newline at end of file
---FILE---
@@ -1 +1 @@
-{"version":3,"file":"static/css/main.82f7171e.css","mappings":"AAAA,KAKE,kCAAmC,CACnC,iCAAkC,CAJlC,mIAEY,CAHZ,QAMF,CAEA,KACE,uEAEF,CCXA,2ZAmFE,QAAS,CACT,cAAe,CACf,YAAa,CAJb,QAAS,CACT,SAAU,CAIV,sBACF,CAGA,8EAWE,aACF,CAEA,KACE,aACF,CAEA,MAEE,eACF,CAEA,aAEE,WACF,CAEA,oDAIE,UAAW,CACX,YACF,CAEA,MACE,wBAAyB,CACzB,gBACF,CAGA,KAGE,wBAAyB,CACzB,UAAW,CAHX,gCAAkC,CAClC,eAAgB,CAGhB,YACF,CAEA,GACE,cAAe,CACf,kBACF,CAEA,WACE,qBAAsB,CACtB,iBAAkB,CAElB,8DAAwE,CADxE,YAEF,CAEA,mBACE,wBAAyB,CAEzB,WAAY,CACZ,iBAAkB,CAFlB,UAAW,CAKX,cAAe,CADf,cAAe,CAEf,iBAAkB,CAHlB,gBAIF,CAEA,yBACE,wBACF,CAMA,uBAHE,kBAUF,CAPA,YAIE,aAAS,CAFT,YAAa,CAEb,QAAS,CADT,yDAA4D,CAE5D,qBAAsB,CAJtB,eAMF,CAEA,MAGE,wBAAyB,CACzB,iBAAkB,CAFlB,oBAAqB,CAGrB,WAAY,CAJZ,iBAKF,CAEA,YACE,cAAe,CACf,eACF","sources":["index.css","App.css"],"sourcesContent":["body {\n  margin: 0;\n  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Roboto', 'Oxygen',\n    'Ubuntu', 'Cantarell', 'Fira Sans', 'Droid Sans', 'Helvetica Neue',\n    sans-serif;\n  -webkit-font-smoothing: antialiased;\n  -moz-osx-font-smoothing: grayscale;\n}\n\ncode {\n  font-family: source-code-pro, Menlo, Monaco, Consolas, 'Courier New',\n    monospace;\n}\n","/* Reset some basic styles */\nhtml,\nbody,\ndiv,\nspan,\napplet,\nobject,\niframe,\nh1,\nh2,\nh3,\nh4,\nh5,\nh6,\np,\nblockquote,\npre,\na,\nabbr,\nacronym,\naddress,\nbig,\ncite,\ncode,\ndel,\ndfn,\nem,\nimg,\nins,\nkbd,\nq,\ns,\nsamp,\nsmall,\nstrike,\nstrong,\nsub,\nsup,\ntt,\nvar,\nb,\nu,\ni,\ncenter,\ndl,\ndt,\ndd,\nol,\nul,\nli,\nfieldset,\nform,\nlabel,\nlegend,\ntable,\ncaption,\ntbody,\ntfoot,\nthead,\ntr,\nth,\ntd,\narticle,\naside,\ncanvas,\ndetails,\nembed,\nfigure,\nfigcaption,\nfooter,\nheader,\nhgroup,\nmenu,\nnav,\noutput,\nruby,\nsection,\nsummary,\ntime,\nmark,\naudio,\nvideo {\n  margin: 0;\n  padding: 0;\n  border: 0;\n  font-size: 100%;\n  font: inherit;\n  vertical-align: baseline;\n}\n\n/* HTML5 display-role reset for older browsers */\narticle,\naside,\ndetails,\nfigcaption,\nfigure,\nfooter,\nheader,\nhgroup,\nmenu,\nnav,\nsection {\n  display: block;\n}\n\nbody {\n  line-height: 1;\n}\n\nol,\nul {\n  list-style: none;\n}\n\nblockquote,\nq {\n  quotes: none;\n}\n\nblockquote:before,\nblockquote:after,\nq:before,\nq:after {\n  content: \"\";\n  content: none;\n}\n\ntable {\n  border-collapse: collapse;\n  border-spacing: 0;\n}\n\n/* Custom styles for the site */\nbody {\n  font-family: helvetica, sans-serif;\n  line-height: 1.5;\n  background-color: #f0f0f0;\n  color: #333;\n  padding: 20px;\n}\n\nh1 {\n  font-size: 24px;\n  margin-bottom: 20px;\n}\n\n.container {\n  background-color: #fff;\n  border-radius: 5px;\n  padding: 20px;\n  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.12), 0 1px 2px rgba(0, 0, 0, 0.24);\n}\n\ninput[type=\"button\"] {\n  background-color: #3f51b5;\n  color: #fff;\n  border: none;\n  border-radius: 3px;\n  padding: 8px 16px;\n  font-size: 14px;\n  cursor: pointer;\n  margin-right: 10px;\n}\n\ninput[type=\"button\"]:hover {\n  background-color: #283593;\n}\n\n.tokenizer {\n  margin-bottom: 20px;\n}\n\n.statistics {\n  margin-top: 20px;\n  display: grid;\n  grid-template-columns: repeat(auto-fill, minmax(150px, 1fr));\n  gap: 20px;\n  justify-content: start;\n  margin-bottom: 20px;\n}\n\n.stat {\n  text-align: center;\n  display: inline-block;\n  border: 1px solid #f0f0f0;\n  border-radius: 5px;\n  padding: 5px;\n}\n\n.stat-value {\n  font-size: 25px;\n  font-weight: 600;\n}"],"names":[],"sourceRoot":""}
\ No newline at end of file
+{"version":3,"file":"static/css/main.ba0cb24c.css","mappings":"AAAA,KAKE,kCAAmC,CACnC,iCAAkC,CAJlC,mIAEY,CAHZ,QAMF,CAEA,KACE,uEAEF,CCXA,2ZAmFE,QAAS,CACT,cAAe,CACf,YAAa,CAJb,QAAS,CACT,SAAU,CAIV,sBACF,CAGA,8EAWE,aACF,CAEA,KACE,aACF,CAEA,MAEE,eACF,CAEA,aAEE,WACF,CAEA,oDAIE,UAAW,CACX,YACF,CAEA,MACE,wBAAyB,CACzB,gBACF,CAGA,KAGE,wBAAyB,CACzB,UAAW,CAHX,gCAAkC,CAClC,eAAgB,CAGhB,YACF,CAEA,GACE,cAAe,CACf,kBACF,CAEA,WACE,qBAAsB,CACtB,iBAAkB,CAElB,kDAAwE,CADxE,YAEF,CAEA,mBACE,wBAAyB,CAEzB,WAAY,CACZ,iBAAkB,CAFlB,UAAW,CAKX,cAAe,CADf,cAAe,CAEf,iBAAkB,CAHlB,gBAIF,CAEA,yBACE,wBACF,CAMA,uBAHE,kBAUF,CAPA,YAIE,aAAS,CAFT,YAAa,CAEb,QAAS,CADT,yDAA4D,CAE5D,qBAAsB,CAJtB,eAMF,CAEA,MAGE,wBAAyB,CACzB,iBAAkB,CAFlB,oBAAqB,CAGrB,WAAY,CAJZ,iBAKF,CAEA,YACE,cAAe,CACf,eACF","sources":["index.css","App.css"],"sourcesContent":["body {\n  margin: 0;\n  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Roboto', 'Oxygen',\n    'Ubuntu', 'Cantarell', 'Fira Sans', 'Droid Sans', 'Helvetica Neue',\n    sans-serif;\n  -webkit-font-smoothing: antialiased;\n  -moz-osx-font-smoothing: grayscale;\n}\n\ncode {\n  font-family: source-code-pro, Menlo, Monaco, Consolas, 'Courier New',\n    monospace;\n}\n","/* Reset some basic styles */\nhtml,\nbody,\ndiv,\nspan,\napplet,\nobject,\niframe,\nh1,\nh2,\nh3,\nh4,\nh5,\nh6,\np,\nblockquote,\npre,\na,\nabbr,\nacronym,\naddress,\nbig,\ncite,\ncode,\ndel,\ndfn,\nem,\nimg,\nins,\nkbd,\nq,\ns,\nsamp,\nsmall,\nstrike,\nstrong,\nsub,\nsup,\ntt,\nvar,\nb,\nu,\ni,\ncenter,\ndl,\ndt,\ndd,\nol,\nul,\nli,\nfieldset,\nform,\nlabel,\nlegend,\ntable,\ncaption,\ntbody,\ntfoot,\nthead,\ntr,\nth,\ntd,\narticle,\naside,\ncanvas,\ndetails,\nembed,\nfigure,\nfigcaption,\nfooter,\nheader,\nhgroup,\nmenu,\nnav,\noutput,\nruby,\nsection,\nsummary,\ntime,\nmark,\naudio,\nvideo {\n  margin: 0;\n  padding: 0;\n  border: 0;\n  font-size: 100%;\n  font: inherit;\n  vertical-align: baseline;\n}\n\n/* HTML5 display-role reset for older browsers */\narticle,\naside,\ndetails,\nfigcaption,\nfigure,\nfooter,\nheader,\nhgroup,\nmenu,\nnav,\nsection {\n  display: block;\n}\n\nbody {\n  line-height: 1;\n}\n\nol,\nul {\n  list-style: none;\n}\n\nblockquote,\nq {\n  quotes: none;\n}\n\nblockquote:before,\nblockquote:after,\nq:before,\nq:after {\n  content: \"\";\n  content: none;\n}\n\ntable {\n  border-collapse: collapse;\n  border-spacing: 0;\n}\n\n/* Custom styles for the site */\nbody {\n  font-family: helvetica, sans-serif;\n  line-height: 1.5;\n  background-color: #f0f0f0;\n  color: #333;\n  padding: 20px;\n}\n\nh1 {\n  font-size: 24px;\n  margin-bottom: 20px;\n}\n\n.container {\n  background-color: #fff;\n  border-radius: 5px;\n  padding: 20px;\n  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.12), 0 1px 2px rgba(0, 0, 0, 0.24);\n}\n\ninput[type=\"button\"] {\n  background-color: #3f51b5;\n  color: #fff;\n  border: none;\n  border-radius: 3px;\n  padding: 8px 16px;\n  font-size: 14px;\n  cursor: pointer;\n  margin-right: 10px;\n}\n\ninput[type=\"button\"]:hover {\n  background-color: #283593;\n}\n\n.tokenizer {\n  margin-bottom: 20px;\n}\n\n.statistics {\n  margin-top: 20px;\n  display: grid;\n  grid-template-columns: repeat(auto-fill, minmax(150px, 1fr));\n  gap: 20px;\n  justify-content: start;\n  margin-bottom: 20px;\n}\n\n.stat {\n  text-align: center;\n  display: inline-block;\n  border: 1px solid #f0f0f0;\n  border-radius: 5px;\n  padding: 5px;\n}\n\n.stat-value {\n  font-size: 25px;\n  font-weight: 600;\n}"],"names":[],"sourceRoot":""}
\ No newline at end of file

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR description accurately describes all implemented features: hover highlighting with opaque colors, connecting lines via SVG, z-index layering, and CSS transitions for animations, all present in the code changes.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The code changes in App.js directly implement the described interactive visualization features including the ConnectingLines component, hover state management, and visual effects that match the PR description.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR description fully matches the implementation, with all described features (hover highlighting, connecting lines, visual hierarchy, animations) present in the code changes.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
