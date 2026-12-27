# PR Annotation: 3046927113

## 📊 PR Metadata

- **PR ID:** 3046927113
- **PR Number:** #218
- **Agent:** Devin
- **Task Type:** Refactor
- **GitHub URL:** https://github.com/antiwork/gumroad/pull/218

## 📈 Code Change Statistics

- **Files Changed:** 20
  - Source files: 19
  - Test files: 0
  - Doc files: 0
  - Config files: 1
- **Lines:** +545 / -278 (total churn: 823)
- **File types:** .html:9|.erb:6|.tsx:3|.rb:2

---

## 📝 PR Title

```
Move Custom Domain settings to bottom of Product Settings Area
```

## 📄 PR Description (Body)

```
# Move Custom Domain settings to bottom of Product Settings Area

## Description
Moved the Custom Domain settings from the main product information section to the bottom of the Product Settings area, as requested.

## Testing
- Verified with lint check
- Visual verification not possible due to environment setup issues
- Note: The failing CI tests appear to be pre-existing issues unrelated to these changes, as similar failures are present in recent main branch CI runs

Link to Devin run: https://app.devin.ai/sessions/03bbc7057442439399c37bb95db5ecf2
Requested by: sahil.lavingia@gmail.com

```

---

## 📁 Files Changed

app/javascript/components/ProductEdit/ProductTab/index.tsx|app/controllers/home_controller.rb|app/javascript/components/Home/Footer.tsx|app/javascript/components/Home/Nav.tsx|app/views/home/hackathon.html.erb|app/views/home/pricing.html.erb|app/views/home/shared/_footer.html.erb|app/views/home/shared/_nav.html.erb|app/views/home/shared/_section_header.html.erb|app/views/home/taxes.html.erb|config/routes.rb|public/help/article/101-designing-your-product-page.html|public/help/article/155-things-you-cant-sell-on-gumroad.html|public/help/article/196-contact-gumroad.html|public/help/article/266-why-are-my-customers-purchases-failing.html|public/help/article/64-is-gumroad-for-me.html|public/help/article/66-gumroads-fees.html|public/help/article/67-the-settings-menu.html|public/help/category/319-start-selling.html|public/help/category/328-market-your-work.html

---

## 🔧 Code Patches (Full Diffs)

@@ -126,14 +126,6 @@ export const ProductTab = () => {
                 />
               </>
             )}
-            <CustomDomain
-              verificationStatus={customDomainVerificationStatus}
-              customDomain={product.custom_domain}
-              setCustomDomain={(custom_domain) => updateProduct({ custom_domain })}
-              label="Custom domain"
-              productId={id}
-              includeLearnMoreLink
-            />
           </section>
           {isCoffee ? (
             <>
@@ -424,6 +416,14 @@ export const ProductTab = () => {
                     />
                   </fieldset>
                 ) : null}
+                <CustomDomain
+                  verificationStatus={customDomainVerificationStatus}
+                  customDomain={product.custom_domain}
+                  setCustomDomain={(custom_domain) => updateProduct({ custom_domain })}
+                  label="Custom domain"
+                  productId={id}
+                  includeLearnMoreLink
+                />
               </section>
             </>
           )}
---FILE---
@@ -24,6 +24,11 @@ def set_meta_data
           title: "Gumroad features: Simple and powerful e-commerce tools",
           description: "Sell books, memberships, courses, and more with Gumroad's simple e-commerce tools. Everything you need to grow your audience."
         },
+        "hackathon" => {
+          url: :hackathon_url,
+          title: "Gumroad $100K Niche Marketplace Hackathon",
+          description: "Build a niche marketplace using Gumroad OSS. $100K in prizes for the best marketplace ideas and implementations."
+        },
         "pricing" => {
           url: :pricing_url,
           title: "Gumroad pricing: 10% flat fee",
@@ -39,11 +44,6 @@ def set_meta_data
           title: "Prohibited products on Gumroad",
           description: "Understand what products and activities are not allowed on Gumroad to comply with our policies."
         },
-        "taxes" => {
-          url: :taxes_url,
-          title: "Gumroad's merchant of record transition",
-          description: "Gumroad is transitioning to a merchant of record, simplifying tax handling for creators and customers."
-        },
         "terms" => {
           url: :terms_url,
           title: "Gumroad terms of service",
---FILE---
@@ -27,9 +27,6 @@ export const Footer = () => (
     <div className="flex w-full max-w-3xl flex-col gap-16">
       <div className="flex flex-1 gap-16">
         <div className="flex flex-1 flex-col gap-3">
-          <a href="/taxes" className="no-underline hover:text-pink">
-            Taxes
-          </a>
           <a href="/terms" className="no-underline hover:text-pink">
             Terms of Service
           </a>
---FILE---
@@ -68,7 +68,6 @@ export const Nav = () => {
       <NavLink text="About" href={Routes.about_url()} />
       <NavLink text="Features" href={Routes.features_url()} />
       <NavLink text="Pricing" href={Routes.pricing_url()} />
-      <NavLink text="Taxes" href={Routes.taxes_url()} />
     </>
   );
 
---FILE---
@@ -0,0 +1,240 @@
+<%= render "home/shared/header",
+  bg_color: "yellow",
+  subtitle: "Gumroad hackathon",
+  title: "$100K Niche Marketplace Hackathon",
+  description: "Build a specialized marketplace using Gumroad's MIT-licensed code that serves creators in a specific niche. Help creators find their perfect audience and customers discover their ideal creators." do %>
+<div class="override hidden relative mx-auto h-96 w-full max-w-6xl overflow-hidden border-y border-black bg-pink p-8 rounded-full border lg:block">
+  <div class="relative z-10 flex h-full flex-col justify-between border border-black bg-pink rounded-full px-8">
+    <div class="-mt-3 justify-between px-32 flex">
+      <div class="flex h-6 items-center bg-pink pr-6 gap-x-3">
+        <%= image_tag "features/arrowhead-right.svg", class: "h-6 w-6 -translate-x-3 -translate-y-px" %>
+        <div class="text-xl xl:text-2xl">Sign up</div>
+      </div>
+      <div class="flex h-6 items-center bg-pink pr-6 gap-x-3">
+        <%= image_tag "features/arrowhead-right.svg", class: "h-6 w-6 -translate-x-3 -translate-y-px" %>
+        <div class="text-xl xl:text-2xl">Build marketplace</div>
+      </div>
+      <div class="flex h-6 items-center bg-pink pr-6 gap-x-3">
+        <%= image_tag "features/arrowhead-right.svg", class: "h-6 w-6 -translate-x-3 -translate-y-px" %>
+        <div class="text-xl xl:text-2xl">Submit project</div>
+      </div>
+    </div>
+    <div class="flex justify-around space-x-4">
+      <%= image_tag "features/design-and-tech.svg" %>
+      <%= image_tag "features/drawing-and-painting.svg" %>
+      <%= image_tag "features/books-and-writing.svg" %>
+      <%= image_tag "features/games.svg" %>
+    </div>
+    <div class="-mb-3 justify-between px-32 flex">
+      <div class="flex h-6 items-center bg-pink pl-6 gap-x-3">
+        <div class="text-xl xl:text-2xl">Win prizes</div>
+        <%= image_tag "features/arrowhead-right.svg", class: "h-6 w-6 translate-x-3 translate-y-px rotate-180", alt: "" %>
+      </div>
+      <div class="flex h-6 items-center bg-pink pl-6 gap-x-3">
+        <div class="text-xl xl:text-2xl">Launch</div>
+        <%= image_tag "features/arrowhead-right.svg", class: "h-6 w-6 translate-x-3 translate-y-px rotate-180", alt: "" %>
+      </div>
+    </div>
+  </div>
+</div>
+<% end %>
+
+<%= render "home/shared/section_header",
+  subtitle: "Official terms & details",
+  title: "Why we're doing this",
+  description: "We're opening up our codebase to help creators reach more customers <br class=\"hidden override md:inline\">and build innovative niche marketplaces."
+%>
+
+<div class="flex flex-col overflow-hidden border-y border-black lg:flex-row">
+  <div class="flex items-center justify-center border-b border-black bg-orange p-8 py-16 sm:p-12 md:p-16 lg:w-1/2 lg:border-b-0 lg:border-r xl:p-32">
+    <div class="relative">
+      <%= image_tag "features/home-feature-4.svg", class: "h-auto w-full", data: { parallax: true }, alt: "Illustration showing customizable store options" %>
+    </div>
+  </div>
+  <div class="flex items-center justify-center bg-black p-8 py-16 text-white sm:p-12 md:p-16 lg:w-1/2 xl:p-32">
+    <div class="max-w-2xl space-y-12 md:space-y-16">
+      <div class="space-y-4">
+        <h3 class="text-3xl font-medium text-orange lg:text-4xl xl:text-5xl">
+          Open source
+        </h3>
+        <p class="text-lg lg:text-xl xl:text-2xl">
+          Why not? If there's not a good reason to keep the source code a secret, we want to give it to the world.
+        </p>
+      </div>
+      <div class="space-y-4">
+        <h3 class="text-3xl font-medium text-orange lg:text-4xl xl:text-5xl">
+          Small team
+        </h3>
+        <p class="text-lg lg:text-xl xl:text-2xl">
+          We're a small team, and if the code is open-source, it means more people can help us ship things for creators.
+        </p>
+      </div>
+      <div class="space-y-4">
+        <h3 class="text-3xl font-medium text-orange lg:text-4xl xl:text-5xl">
+          MIT licensed
+        </h3>
+        <p class="text-lg lg:text-xl xl:text-2xl">
+          Now that we're MIT licensed, we want to give everyone a proper chance to build with our code.
+        </p>
+      </div>
+    </div>
+  </div>
+</div>
+
+<%= render "home/shared/section_header",
+  subtitle: "Ideas and inspiration",
+  title: "Get creative",
+  description: "The sky's the limit when it comes to potential marketplaces <br class=\"hidden override md:inline\">you could build. Here are some ideas to get you started."
+%>
+
+<div class="flex flex-col overflow-hidden border-t border-black lg:flex-row">
+  <div class="flex items-center justify-center border-b border-black bg-purple p-8 py-16 sm:p-12 md:p-16 lg:w-1/2 lg:border-b-0 lg:border-r xl:p-32">
+    <div class="relative max-w-xl">
+      <%= image_tag "features/features-3.svg", class: "h-auto w-full", data: { parallax: true }, alt: "Illustration showing marketplace ideas" %>
+    </div>
+  </div>
+  <div class="flex items-center justify-center bg-black p-8 py-16 text-white sm:p-12 md:p-16 lg:w-1/2 xl:p-32">
+    <div class="max-w-2xl space-y-12 md:space-y-16">
+      <div class="space-y-4">
+        <h3 class="text-3xl font-medium text-purple lg:text-4xl xl:text-5xl">
+          Audio marketplace
+        </h3>
+        <p class="text-lg lg:text-xl xl:text-2xl">
+          A marketplace exclusively for audio professionals selling ambient soundscapes, field recordings, and sound effects for film, gaming, and meditation apps.
+        </p>
+      </div>
+      <div class="space-y-4">
+        <h3 class="text-3xl font-medium text-purple lg:text-4xl xl:text-5xl">
+          Digital patterns
+        </h3>
+        <p class="text-lg lg:text-xl xl:text-2xl">
+          For digital pattern creators across knitting, sewing, crochet, embroidery, and quilting.
+        </p>
+      </div>
+      <div class="space-y-4">
+        <h3 class="text-3xl font-medium text-purple lg:text-4xl xl:text-5xl">
+          Mentorship platform
+        </h3>
+        <p class="text-lg lg:text-xl xl:text-2xl">
+          A marketplace where experienced creators offer mentorship sessions, portfolio reviews, and career guidance to emerging talent.
+        </p>
+      </div>
+    </div>
+  </div>
+</div>
+
+<div class="flex flex-col overflow-hidden border-t border-black lg:flex-row">
+  <div class="flex items-center justify-center border-b border-black bg-purple lg:order-2 lg:w-1/2 lg:border-b-0 lg:border-l">
+    <div class="relative">
+      <%= image_tag "features/features-4.svg", class: "h-auto w-full", data: { parallax: true }, alt: "Illustration showing more marketplace ideas" %>
+    </div>
+  </div>
+  <div class="flex items-center justify-center bg-black p-8 py-16 text-white sm:p-12 md:p-16 lg:w-1/2 xl:p-32">
+    <div class="max-w-2xl space-y-12 md:space-y-16">
+      <div class="space-y-4">
+        <h3 class="text-3xl font-medium text-purple lg:text-4xl xl:text-5xl">
+          Publishing services
+        </h3>
+        <p class="text-lg lg:text-xl xl:text-2xl">
+          Services marketplace connecting indie authors with book cover designers, editors, formatters, and marketing specialists.
+        </p>
+      </div>
+      <div class="space-y-4">
+        <h3 class="text-3xl font-medium text-purple lg:text-4xl xl:text-5xl">
+          Culinary platform
+        </h3>
+        <p class="text-lg lg:text-xl xl:text-2xl">
+          Platform for chefs and food specialists to sell cooking courses, recipe collections, and technique-focused tutorials.
+        </p>
+      </div>
+    </div>
+  </div>
+</div>
+
+<%= render "home/shared/section_header",
+  subtitle: "Timeline",
+  title: "Important dates",
+  description: "Mark your calendar for these key milestones in the <br class=\"hidden override md:inline\">Gumroad $100K Niche Marketplace Hackathon."
+%>
+
+<div class="flex flex-col overflow-hidden border-y border-black lg:flex-row-reverse">
+  <div class="flex items-center justify-center border-b border-black bg-purple p-8 py-16 sm:p-12 md:p-16 lg:order-2 lg:w-1/2 lg:border-b-0 lg:border-r xl:p-32">
+    <div class="relative max-w-xl">
+      <%= image_tag "features/features-5.svg", class: "h-auto w-full", data: { parallax: true }, alt: "Illustration showing timeline" %>
+    </div>
+  </div>
+  <div class="flex items-center justify-center bg-black p-8 py-16 text-white sm:p-12 md:p-16 lg:w-1/2 xl:p-32">
+    <div class="max-w-2xl space-y-12 md:space-y-16">
+      <div class="space-y-4">
+        <h3 class="text-3xl font-medium text-purple lg:text-4xl xl:text-5xl">
+          Submissions open
+        </h3>
+        <p class="text-lg lg:text-xl xl:text-2xl">
+          Now through Sept 15, 2025
+        </p>
+      </div>
+      <div class="space-y-4">
+        <h3 class="text-3xl font-medium text-purple lg:text-4xl xl:text-5xl">
+          Submission deadline
+        </h3>
+        <p class="text-lg lg:text-xl xl:text-2xl">
+          Sept 15, 2025 at 11:59 PM ET
+        </p>
+      </div>
+      <div class="space-y-4">
+        <h3 class="text-3xl font-medium text-purple lg:text-4xl xl:text-5xl">
+          Finalists announced
+        </h3>
+        <p class="text-lg lg:text-xl xl:text-2xl">
+          Oct 2025
+        </p>
+      </div>
+      <div class="space-y-4">
+        <h3 class="text-3xl font-medium text-purple lg:text-4xl xl:text-5xl">
+          Finalist celebration
+        </h3>
+        <p class="text-lg lg:text-xl xl:text-2xl">
+          In New York: Winter 2025
+        </p>
+      </div>
+    </div>
+  </div>
+</div>
+
+<%= render "home/shared/section_header",
+  subtitle: "Prize structure",
+  title: "$100,000 in prizes",
+  description: "We're offering substantial rewards for the best <br class=\"hidden override md:inline\">niche marketplaces built during this hackathon."
+%>
+
+<div class="flex flex-col overflow-hidden border-t border-black lg:flex-row">
+  <div class="flex items-center justify-center border-b border-black bg-orange p-8 py-16 sm:p-12 md:p-16 lg:w-1/2 lg:border-b-0 lg:border-r xl:p-32">
+    <div class="relative">
+      <%= image_tag "features/features-6.svg", alt: "Illustration showing prizes", class: "h-auto w-full", data: { parallax: true } %>
+    </div>
+  </div>
+
+  <div class="flex items-center justify-center bg-black p-8 py-16 text-white sm:p-12 md:p-16 lg:w-1/2 xl:p-32">
+    <div class="max-w-2xl space-y-12 md:space-y-16">
+      <div class="space-y-4">
+        <h3 class="text-3xl font-medium text-orange lg:text-4xl xl:text-5xl">
+          Grand prize
+        </h3>
+        <p class="text-lg lg:text-xl xl:text-2xl">
+          $100,000 for the most impactful niche marketplace
+        </p>
+      </div>
+      <div class="space-y-4">
+        <h3 class="text-3xl font-medium text-orange lg:text-4xl xl:text-5xl">
+          Additional prizes
+        </h3>
+        <p class="text-lg lg:text-xl xl:text-2xl">
+          Category prizes for best design, most innovative, best technical implementation, and more.
+        </p>
+      </div>
+    </div>
+  </div>
+</div>
+
+<%= render "home/shared/section_cta" %>
+<%= render "home/shared/footer" %>
---FILE---
@@ -52,6 +52,47 @@
   </div>
 </div>
 
+<%= render "home/shared/section_header",
+  subtitle: "Tax management",
+  title: "We're a Merchant <br> of Record",
+  description: "Since January 1, 2025, Gumroad handles ALL your tax obligations. Yes, you read that right – we manage sales tax collection and remittance worldwide." %>
+
+<div class="border-b border-black"></div>
+
+<div class="flex flex-col border-b border-black overflow-hidden lg:flex-row">
+  <div class="bg-pink h-auto lg:w-1/2 lg:border-r border-b lg:border-b-0">
+    <div class="relative">
+    <%= image_tag "features/features-4.svg", class: "h-auto w-full", data: { parallax: true }, alt: "Illustration showing payment integrations" %>
+    </div>
+  </div>
+  <div class="bg-black text-white py-16 px-8 flex items-center justify-center sm:p-12 md:p-16 lg:w-1/2 xl:p-24">
+    <div class="max-w-2xl space-y-12 md:space-y-8">
+      <div class="space-y-4">
+        <h3 class="font-medium text-3xl lg:text-4xl xl:text-5xl text-purple">
+          What this means for you
+        </h3>
+        <p class="text-lg lg:text-xl xl:text-2xl">
+        Build your creative business with confidence. We're taking care of all tax complexity worldwide, so you can focus on what you do best: creating.
+        </p>
+      </div>
+      <ul class="grid grid-cols-1 gap-3 pl-0 text-lg md:grid-cols-2">
+        <li class="flex items-center">
+          <span class="mr-2">→</span>
+          No more tax headaches - we handle everything
+        </li>
+        <li class="flex items-center">
+          <span class="mr-2">→</span>
+          Simplified global selling - we manage international tax compliance
+        </li>
+        <li class="flex items-center">
+          <span class="mr-2">→</span>
+          More time for creating - less time dealing with paperwork
+        </li>
+      </ul>
+    </div>
+  </div>
+</div>
+
 <div class="mx-auto my-16 max-w-6xl px-8 md:my-24 md:px-28 md:text-center lg:my-32">
   <h2 class="text-5xl font-medium md:text-6xl lg:text-7xl">
     Frequently asked questions
@@ -89,6 +130,43 @@
       content: "Yes!<br><br>Whether it's for a podcast, online course, or SaaS subscriptions, Gumroad makes it easy to manage memberships."
     } %>
   </div>
+  <%# Copied from taxes.html.erb %>
+  <div class="accordion-container">
+    <%= render partial: "home/shared/accordion_item", locals: {
+      title: "What's changing with taxes?",
+      content: "We're becoming your merchant of record, which means Gumroad will automatically handle all sales tax collection and remittance worldwide. You won't need to manage any tax settings or applications - we'll take care of everything."
+    } %>
+  </div>
+  <div class="accordion-container">
+    <%= render partial: "home/shared/accordion_item", locals: {
+      title: "What do I need to do to prepare for this change?",
+      content: "Nothing! The transition will happen automatically on January 1, 2025. Our updated Terms of Service will reflect these changes. You can continue selling as usual."
+    } %>
+  </div>
+  <div class="accordion-container">
+    <%= render partial: "home/shared/accordion_item", locals: {
+      title: "What about international sales?",
+      content: "We'll handle all tax obligations for your global sales automatically. You don't need to worry about VAT, GST, or any other international tax requirements."
+    } %>
+  </div>
+  <div class="accordion-container">
+    <%= render partial: "home/shared/accordion_item", locals: {
+      title: "What happens to my tax collection settings?",
+      content: "All tax settings will be automatically disabled in your dashboard. This includes both the state tax settings in your creator profile and any product-specific tax settings. You won't need to manage these anymore since we'll handle all tax collection automatically."
+    } %>
+  </div>
+  <div class="accordion-container">
+    <%= render partial: "home/shared/accordion_item", locals: {
+      title: "Will Gumroad collect taxes everywhere?",
+      content: "We'll collect taxes in regions where we have tax obligations as a merchant of record. This varies by location, and we'll automatically handle the appropriate tax collection for each sale."
+    } %>
+  </div>
+  <div class="accordion-container">
+    <%= render partial: "home/shared/accordion_item", locals: {
+      title: "Need a Reseller Certificate from Gumroad?",
+      content: "Some creators may have an obligation to file sales tax (or other indirect tax) returns already, and will need to report their sales on Gumroad as \"sales to other retailers for purposes of resale\", which are not taxable. To justify this treatment to your tax authority, you will need to download and save <a href='/Gumroad-CA-Resale Certificate-01JAN25.pdf'>this Reseller Certificate</a>."
+    } %>
+  </div>
 </div>
 
 <%= render "home/shared/section_cta" %>
---FILE---
@@ -20,7 +20,6 @@
       <div class="flex-1 flex flex-col gap-3">
         <a href="/help" class="no-underline hover:text-pink">Help</a>
         <a href="/discover" class="no-underline hover:text-pink">Marketplace</a>
-        <a href="/taxes" class="no-underline hover:text-pink">Taxes</a>
         <a href="/terms" class="no-underline hover:text-pink">Terms of Service</a>
         <a href="/privacy" class="no-underline hover:text-pink">Privacy Policy</a>
       </div>
---FILE---
@@ -57,8 +57,7 @@
       nav_link("Discover", discover_path) +
       nav_link("About", about_path) +
       nav_link("Features", features_path) +
-      nav_link("Pricing", pricing_path) +
-      nav_link("Taxes", taxes_path)
+      nav_link("Pricing", pricing_path)
     end
   end
 
---FILE---
@@ -1,7 +1,7 @@
 <div class="px-8 pb-24 pt-20 md:px-12 md:pb-32 md:pt-24">
   <div class="mx-auto max-w-5xl">
     <div class="flex flex-col items-start gap-7 text-left md:items-center md:text-center">
-      <div class="mb-2 text-base font-medium md:mb-6 lg:text-lg"><%== subtitle %></div>
+      <div class="text-lg font-medium lg:text-xl"><%== subtitle %></div>
       <h2 class="text-5xl font-medium md:text-6xl lg:text-7xl xl:text-8xl"><%== title %></h2>
       <div class="max-w-3xl text-lg md:text-2xl lg:leading-10 xl:text-3xl"><%== description %></div>
     </div>
---FILE---
@@ -1,96 +0,0 @@
-<%= render "home/shared/header",
-  bg_color: "purple",
-  subtitle: "Big news!",
-  title: "We're merchant <br> of record",
-  description: "Since January 1, 2025, Gumroad handles ALL your tax obligations. Yes, you read that right – we manage sales tax collection and remittance worldwide." do %>
-  <div class="pointer-events-none absolute inset-0 overflow-visible parallax-up">
-    <div class="absolute invisible md:visible left-[-4rem] -bottom-[-8rem] md:-bottom-[-4rem] lg:-bottom-[-10rem] xl:-bottom-[8rem] z-[1] w-44 lg:w-72 xl:w-96">
-      <%= image_tag "taxes-sticker-2.svg", alt: "Decorative price tag" %>
-    </div>
-    <div class="absolute right-[-0rem] lg:right-[-16rem]  xl:right-[-12rem] bottom-40 sm:bottom-[-16rem] w-[8rem] lg:w-[36rem]">
-      <%= image_tag "taxes-sticker-1.svg", alt: "Decorative new sticker" %>
-    </div>
-  </div>
-<% end %>
-
-<div class="flex flex-col border-b border-black overflow-hidden lg:flex-row">
-  <div class="bg-pink h-auto lg:w-1/2 lg:border-r border-b lg:border-b-0">
-    <div class="relative">
-    <%= image_tag "features/features-4.svg", class: "h-auto w-full", data: { parallax: true }, alt: "Illustration showing payment integrations" %>
-    </div>
-  </div>
-  <div class="bg-white py-16 px-8 flex items-center justify-center sm:p-12 md:p-16 lg:w-1/2 xl:p-24">
-    <div class="max-w-2xl space-y-12 md:space-y-8">
-      <div class="space-y-4">
-        <h3 class="font-medium text-3xl lg:text-4xl xl:text-5xl">
-          What this means for you
-        </h3>
-        <p class="text-lg lg:text-xl xl:text-2xl">
-        Build your creative business with confidence. We're taking care of all tax complexity worldwide, so you can focus on what you do best: creating.
-        </p>
-      </div>
-      <ul class="grid grid-cols-1 gap-3 pl-0 text-lg md:grid-cols-2">
-        <li class="flex items-center">
-          <span class="mr-2">→</span>
-          No more tax headaches - we handle everything
-        </li>
-        <li class="flex items-center">
-          <span class="mr-2">→</span>
-          Simplified global selling - we manage international tax compliance
-        </li>
-        <li class="flex items-center">
-          <span class="mr-2">→</span>
-          More time for creating - less time dealing with paperwork
-        </li>
-      </ul>
-    </div>
-  </div>
-</div>
-
-<div class="mx-auto my-16 max-w-6xl px-8 md:my-24 md:px-28 md:text-center lg:my-32">
-  <h2 class="text-5xl font-medium md:text-6xl lg:text-7xl">
-    Questions?
-  </h2>
-</div>
-
-<div class="mx-auto mb-16 px-8 md:px-28">
-  <div class="accordion-container">
-    <%= render partial: "home/shared/accordion_item", locals: {
-      title: "What's changing with taxes?",
-      content: "We're becoming your merchant of record, which means Gumroad will automatically handle all sales tax collection and remittance worldwide. You won't need to manage any tax settings or applications - we'll take care of everything."
-    } %>
-  </div>
-  <div class="accordion-container">
-    <%= render partial: "home/shared/accordion_item", locals: {
-      title: "What do I need to do to prepare for this change?",
-      content: "Nothing! The transition will happen automatically on January 1, 2025. Our updated Terms of Service will reflect these changes. You can continue selling as usual."
-    } %>
-  </div>
-  <div class="accordion-container">
-    <%= render partial: "home/shared/accordion_item", locals: {
-      title: "What about international sales?",
-      content: "We'll handle all tax obligations for your global sales automatically. You don't need to worry about VAT, GST, or any other international tax requirements."
-    } %>
-  </div>
-  <div class="accordion-container">
-    <%= render partial: "home/shared/accordion_item", locals: {
-      title: "What happens to my tax collection settings?",
-      content: "All tax settings will be automatically disabled in your dashboard. This includes both the state tax settings in your creator profile and any product-specific tax settings. You won't need to manage these anymore since we'll handle all tax collection automatically."
-    } %>
-  </div>
-  <div class="accordion-container">
-    <%= render partial: "home/shared/accordion_item", locals: {
-      title: "Will Gumroad collect taxes everywhere?",
-      content: "We'll collect taxes in regions where we have tax obligations as a merchant of record. This varies by location, and we'll automatically handle the appropriate tax collection for each sale."
-    } %>
-  </div>
-  <div class="accordion-container">
-    <%= render partial: "home/shared/accordion_item", locals: {
-      title: "Need a Reseller Certificate from Gumroad?",
-      content: "Some creators may have an obligation to file sales tax (or other indirect tax) returns already, and will need to report their sales on Gumroad as \"sales to other retailers for purposes of resale\", which are not taxable. To justify this treatment to your tax authority, you will need to download and save <a href='/Gumroad-CA-Resale Certificate-01JAN25.pdf'>this Reseller Certificate</a>."
-    } %>
-  </div>
-</div>
-
-<%= render "home/shared/section_cta" %>
-<%= render "home/shared/footer" %>
---FILE---
@@ -278,7 +278,8 @@ def product_info_and_purchase_routes(named_routes: true)
     get "/terms", to: "home#terms"
     get "/prohibited", to: "home#prohibited"
     get "/privacy", to: "home#privacy"
-    get "/taxes", to: "home#taxes"
+    get "/taxes", to: redirect("/pricing", status: 301)
+    get "/hackathon", to: "home#hackathon"
 
     get "/ifttt/v1/status" => "api/v2/users#ifttt_status"
     get "/ifttt/v1/oauth2/authorize/:code(.:format)" => "oauth/authorizations#show"
---FILE---
@@ -212,7 +212,7 @@ <h2 id="custom-fields">Add custom fields</h2>
                         <p><img src="https://d33v4339jhl8k0.cloudfront.net/docs/assets/5c4657ad2c7d3a66e32d763f/images/64248bcc4cd1ab01bbe8b082/file-qFRruuIBdB.png"
                                 style="width: 100%; max-width: 100%; "></p>
                         <p>The custom field info will be accessible in the <a
-                                href="https://www.gumroad.com/customers">Audience tab</a> and the <a
+                                href="https://www.gumroad.com/customers">Sales tab</a> and the <a
                                 href="74-the-analytics-dashboard.html#sales-csv">sales CSV</a>.</p>
                         <h2 id="More-like-this-recommendations-5J9b1">More like this recommendations</h2>
                         <p>Our <a href="334-more-like-this.html">More like this</a> feature allows you to recommend
---FILE---
@@ -241,7 +241,7 @@ <h2>Dealing with violation of our Terms</h2>
                         <p>If you share, promote, or sell content that violates the guidelines listed above, it is a
                             violation of our Terms of Service.&nbsp;</p>
                         <p>Depending on the situation, we may be forced to suspend your account and refund your sales.
-                            This is our prerogative as detailed in section 8 of <a href="https://gumroad.com/terms"
+                            This is our prerogative as detailed in section 11.3 of <a href="https://gumroad.com/terms"
                                 target="_blank">our Terms</a>.</p>
                         <p>But if that is not the case, and we are able to pay you:</p>
                         <ul>
---FILE---
@@ -187,7 +187,7 @@ <h2>Email support</h2>
   </tr>
  </tbody>
 </table>
-<p>We hope that our <a href="/help/../help.gumroad.com/index.html">Help Center</a> can address the majority of your issues, but if not, we will be pleased to assist you.</p>
+<p>We hope that our <a href="https://gumroad.com/help">Help Center</a> can address the majority of your issues, but if not, we will be pleased to assist you.</p>
 <p>To contact us, email <a href="mailto:support@gumroad.com">support@gumroad.com</a></p>
 <h2>Phone support</h2>
 <p>Unfortunately, we don't have the capacity at this time to offer phone support.</p>
---FILE---
@@ -196,7 +196,7 @@ <h3 id="They-Issued-a-Chargeback-Against-Gumroad-in-the-Past-fatJg">They Issued
  <li>Use a different email address to make the purchase.&nbsp;</li>
  <li>Use a different card or PayPal account</li>
 </ol>
-<p>Purchase errors are rare on Gumroad, but they <span>do </span>happen, and more likely than not you will be contacted by a desperate customer at some point, pleading for you to take their money. If that's the case, simply direct them to <a href="https://customers.gumroad.com/before-you-buy/why-did-my-payment-fail">this page</a> or contact us!</p>
+<p>Purchase errors are rare on Gumroad, but they <span>do </span>happen, and more likely than not you will be contacted by a desperate customer at some point, pleading for you to take their money. If that's the case, simply direct them to <a href="https://gumroad.com/help/article/266-why-are-my-customers-purchases-failing.html">this page</a> or contact us!</p>
     </article>
 
         <section class="articleFoot">
---FILE---
@@ -258,16 +258,23 @@ <h2>Get Paid</h2>
                         <h2>Need help getting from $0 to $1?</h2>
                         <p>Check out any of our following free resources:</p>
                         <ul>
-                            <li><a href="https://gumroad.com/university">Gumroad University</a>, a place to learn the
+                            <li><a href="https://gumroad.com/university" target="_blank">How to use Gumroad</a> - learn
+                                the
                                 ropes of selling online</li>
-                            <li>The <a href="http://www.gumroad.com/gumroad/posts">Gumroad Blog</a> and Gumroad's
-                                creator <a href="https://gumroad.com/gumroad">challenges</a></li>
-                            <li>Our page of <a href="https://gumroad.com/gumroadhelp">free product examples</a> - see
+                            <li>The <a href="https://gumroad.gumroad.com/?section=o4PMUt5fxAqrAJY-iUaBCQ%3D%3D"
+                                    target="_blank">Gumroad Blog</a> and Gumroad's
+                                High Converting <a href="https://gumroad.com/gumroad" target="_blank">Sales Page
+                                    Course</a></li>
+                            <li>Inspiring Stories from the <a href="https://www.youtube.com/@GumroadUniversity/videos"
+                                    target="_blank">Gumroad Podcast</a>
+                            </li>
+                            <li>Our page of <a href="https://gumroad.com/gumroadhelp" target="_blank">free product
+                                    examples</a> - see
                                 how products work from a customer's perspective</li>
-                            <li><a href="155-things-you-cant-sell-on-gumroad.html">Thing that are not allowed on
+                            <li><a href="155-things-you-cant-sell-on-gumroad.html" target="_blank">Things that are not
+                                    allowed on
                                     Gumroad</a></li>
                         </ul>
-                        <p> <a href="https://gumroad.com/university"></a></p>
                     </article>
 
                     <section class="articleFoot">
---FILE---
@@ -2,51 +2,72 @@
 <html>
 
 <head>
-    <meta charset="utf-8"/>
+    <meta charset="utf-8" />
     <title>Gumroad&#x27;s fees - Gumroad Help Center</title>
-    <meta name="viewport" content="width=device-width, maximum-scale=1"/>
-    <meta name="apple-mobile-web-app-capable" content="yes"/>
+    <meta name="viewport" content="width=device-width, maximum-scale=1" />
+    <meta name="apple-mobile-web-app-capable" content="yes" />
     <meta name="format-detection" content="telephone=no">
-    <meta name="description" content="Gumroad's fees are simple  For sales made on Gumroad's website, we charge a 10% + $0.50 fee per transaction. This does not include:  Credit card processing  PayPal fees There are "/>
-    <meta name="author" content="Gumroad"/>
-    <link rel="canonical" href="66-gumroads-fees.html"/>
+    <meta name="description"
+        content="Gumroad's fees are simple  For sales made on Gumroad's website, we charge a 10% + $0.50 fee per transaction. This does not include:  Credit card processing  PayPal fees There are " />
+    <meta name="author" content="Gumroad" />
+    <link rel="canonical" href="66-gumroads-fees.html" />
 
 
 
-            <meta name="twitter:card" content="summary"/>
-            <meta name="twitter:title" content="Gumroad&#x27;s fees" />
-            <meta name="twitter:description" content="Gumroad's fees are simple  For sales made on Gumroad's website, we charge a 10% + $0.50 fee per transaction. This does not include:  Credit card processing  PayPal fees There are "/>
+    <meta name="twitter:card" content="summary" />
+    <meta name="twitter:title" content="Gumroad&#x27;s fees" />
+    <meta name="twitter:description"
+        content="Gumroad's fees are simple  For sales made on Gumroad's website, we charge a 10% + $0.50 fee per transaction. This does not include:  Credit card processing  PayPal fees There are " />
 
 
 
 
-        <link rel="stylesheet" href="/help/css/launch-1720904626842.css">
+    <link rel="stylesheet" href="/help/css/launch-1720904626842.css">
+
+    <style>
+        body {
+            background: #ffffff;
+        }
+
+        .navbar .navbar-inner {
+            background: #efefe9;
+        }
 
-    <style>body { background: #ffffff; }
-        .navbar .navbar-inner { background: #efefe9; }
         .navbar .nav li a,
-        .navbar .icon-private-w  { color: #c0c0c0; }
+        .navbar .icon-private-w {
+            color: #c0c0c0;
+        }
+
         .navbar .brand,
         .navbar .nav li a:hover,
         .navbar .nav li a:focus,
         .navbar .nav .active a,
         .navbar .nav .active a:hover,
-        .navbar .nav .active a:focus  { color: #000000; }
+        .navbar .nav .active a:focus {
+            color: #000000;
+        }
+
         .navbar a:hover .icon-private-w,
         .navbar a:focus .icon-private-w,
         .navbar .active a .icon-private-w,
         .navbar .active a:hover .icon-private-w,
-        .navbar .active a:focus .icon-private-w { color: #000000; }
+        .navbar .active a:focus .icon-private-w {
+            color: #000000;
+        }
+
         #serp-dd .result a:hover,
-        #serp-dd .result > li.active,
+        #serp-dd .result>li.active,
         #fullArticle strong a,
         #fullArticle a strong,
         .collection a,
         .contentWrapper a,
         .most-pop-articles .popArticles a,
         .most-pop-articles .popArticles a:hover span,
         .category-list .category .article-count,
-        .category-list .category:hover .article-count { color: #000000; }
+        .category-list .category:hover .article-count {
+            color: #000000;
+        }
+
         #fullArticle,
         #fullArticle p,
         #fullArticle ul,
@@ -55,77 +76,82 @@
         #fullArticle div,
         #fullArticle blockquote,
         #fullArticle dd,
-        #fullArticle table { color:#000000; }
+        #fullArticle table {
+            color: #000000;
+        }
     </style>
 
-        <link rel="stylesheet" href="/help/css/style.css">
+    <link rel="stylesheet" href="/help/css/style.css">
 
-    <link rel="apple-touch-icon-precomposed" href="https://d33v4339jhl8k0.cloudfront.net/docs/assets/5c4657ad2c7d3a66e32d763f/images/61a0dd73efc78d0553e5df37/Color.png">
-    <link rel="shortcut icon" type="image/png" href="https://d33v4339jhl8k0.cloudfront.net/docs/assets/5c4657ad2c7d3a66e32d763f/images/61a0dd732b380503dfe08b31/Color.png">
+    <link rel="apple-touch-icon-precomposed"
+        href="https://d33v4339jhl8k0.cloudfront.net/docs/assets/5c4657ad2c7d3a66e32d763f/images/61a0dd73efc78d0553e5df37/Color.png">
+    <link rel="shortcut icon" type="image/png"
+        href="https://d33v4339jhl8k0.cloudfront.net/docs/assets/5c4657ad2c7d3a66e32d763f/images/61a0dd732b380503dfe08b31/Color.png">
     <!--[if lt IE 9]>
 
         <script src="//d3eto7onm69fcz.cloudfront.net/assets/javascripts/html5shiv.min.js"></script>
 
     <![endif]-->
 
-        <script type="application/ld+json">
+    <script type="application/ld+json">
         {"@context":"https://schema.org","@type":"WebSite","url":"https://help.gumroad.com","potentialAction":{"@type":"SearchAction","target":"https://help.gumroad.com/search?query={query}","query-input":"required name=query"}}
         </script>
 
-        <script type="application/ld+json">
+    <script type="application/ld+json">
         {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Gumroad Help Center","item":"https://help.gumroad.com"},{"@type":"ListItem","position":2,"name":"For Creators","item":"https://help.gumroad.com/collection/1-for-creators"},{"@type":"ListItem","position":3,"name":"Gumroad's fees","item":"https://help.gumroad.com/article/66-gumroads-fees"}]}
         </script>
 
 
-        <!-- Global site tag (gtag.js) - Google Analytics -->
-<script async src="https://www.googletagmanager.com/gtag/js?id=UA-29108090-5"></script>
-<script>
-  window.dataLayer = window.dataLayer || [];
-  function gtag(){dataLayer.push(arguments);}
-  gtag('js', new Date());
-
-  gtag('config', 'UA-29108090-5');
-</script>
-
-<script type="text/javascript">
- (function() {
-   function customScript() {
-     const _sref = document.referrer ? new URL(document.referrer).host.toLowerCase() : null;
-     $.get(`/users/session_info${_sref ? `?_sref=${_sref}` : ''}`);
-   }
-   if (window.addEventListener) {
-     window.addEventListener("load",customScript,false);
-   } else if (window.attachEvent) {
-     window.attachEvent("onload",customScript);
-   }
- })()
-</script>
-
-<!-- Global site tag (gtag.js) - Google Analytics -->
-<script async src="https://www.googletagmanager.com/gtag/js?id=G-BGED9FQ4TE"></script>
-<script>
-  window.dataLayer = window.dataLayer || [];
-  function gtag(){dataLayer.push(arguments);}
-  gtag('js', new Date());
-
-  gtag('config', 'G-BGED9FQ4TE');
-</script>
+    <!-- Global site tag (gtag.js) - Google Analytics -->
+    <script async src="https://www.googletagmanager.com/gtag/js?id=UA-29108090-5"></script>
+    <script>
+        window.dataLayer = window.dataLayer || [];
+        function gtag() { dataLayer.push(arguments); }
+        gtag('js', new Date());
+
+        gtag('config', 'UA-29108090-5');
+    </script>
+
+    <script type="text/javascript">
+        (function () {
+            function customScript() {
+                const _sref = document.referrer ? new URL(document.referrer).host.toLowerCase() : null;
+                $.get(`/users/session_info${_sref ? `?_sref=${_sref}` : ''}`);
+            }
+            if (window.addEventListener) {
+                window.addEventListener("load", customScript, false);
+            } else if (window.attachEvent) {
+                window.attachEvent("onload", customScript);
+            }
+        })()
+    </script>
+
+    <!-- Global site tag (gtag.js) - Google Analytics -->
+    <script async src="https://www.googletagmanager.com/gtag/js?id=G-BGED9FQ4TE"></script>
+    <script>
+        window.dataLayer = window.dataLayer || [];
+        function gtag() { dataLayer.push(arguments); }
+        gtag('js', new Date());
+
+        gtag('config', 'G-BGED9FQ4TE');
+    </script>
 
 </head>
 
-    <body>
+<body>
 
-<header id="mainNav" class="navbar">
-    <div class="navbar-inner">
-        <div class="container-fluid">
-            <a class="brand" href="/help">
+    <header id="mainNav" class="navbar">
+        <div class="navbar-inner">
+            <div class="container-fluid">
+                <a class="brand" href="/help">
 
 
-                    <img src="https://d33v4339jhl8k0.cloudfront.net/docs/assets/5c4657ad2c7d3a66e32d763f/images/61a0dd739ccf62287e5fa408/Color.png" alt="Gumroad Help Center" width="75" height="75">
+                    <img src="https://d33v4339jhl8k0.cloudfront.net/docs/assets/5c4657ad2c7d3a66e32d763f/images/61a0dd739ccf62287e5fa408/Color.png"
+                        alt="Gumroad Help Center" width="75" height="75">
 
 
 
-            </a>
+                </a>
 
                 <button type="button" class="btn btn-navbar" data-toggle="collapse" data-target=".nav-collapse">
                     <span class="sr-only">Toggle Navigation</span>
@@ -134,133 +160,154 @@
                     <span class="icon-bar"></span>
                 </button>
 
-            <div class="nav-collapse collapse">
-                <nav role="navigation"><!-- added for accessibility -->
-                <ul class="nav">
+                <div class="nav-collapse collapse">
+                    <nav role="navigation"><!-- added for accessibility -->
+                        <ul class="nav">
 
-                        <li id="home"><a href="/help">Home <b class="caret"></b></a></li>
+                            <li id="home"><a href="/help">Home <b class="caret"></b></a></li>
 
 
 
-                </ul>
-                </nav>
-            </div><!--/.nav-collapse -->
-        </div><!--/container-->
-    </div><!--/navbar-inner-->
-</header>
-        <section id="contentArea" class="container-fluid">
-            <div class="row-fluid">
-                <section id="main-content" class="span9">
-                    <div class="contentWrapper withRelated">
+                        </ul>
+                    </nav>
+                </div><!--/.nav-collapse -->
+            </div><!--/container-->
+        </div><!--/navbar-inner-->
+    </header>
+    <section id="contentArea" class="container-fluid">
+        <div class="row-fluid">
+            <section id="main-content" class="span9">
+                <div class="contentWrapper withRelated">
 
 
-    <article id="fullArticle">
-        <h1 class="title">Gumroad&#x27;s fees</h1>
+                    <article id="fullArticle">
+                        <h1 class="title">Gumroad&#x27;s fees</h1>
 
-        <a href="javascript:window.print()" class="printArticle" title="Print this article" aria-label="Print this Article"><i class="icon-print"></i></a>
-        <br>
-<h2 id="Gumroads-fees-are-simple--EFxXf">Gumroad's fees are simple&nbsp;</h2>
-<p>For sales made on Gumroad's website, we charge a 10% + $0.50 fee + <a href="https://gumroad.com/taxes">sales tax</a> per transaction. This does not include:</p>
-<ul>
- <li>Credit card processing (2.9% + $0.30)</li>
- <li><a href="https://www.paypal.com/us/webapps/mpp/merchant-fees" target="_blank">PayPal fees</a></li>
-</ul>
-<p>Sales made through Gumroad's marketplace (discovery sales via Gumroad.com) are subject to a flat 30% fee, which includes all processing fees.</p>
-<p>There are no monthly payments or other hidden charges.</p>
-<p>If you wish to see the exact fees taken out on every sale, you can <a href="74-the-analytics-dashboard.html#sales-csv">export a CSV of your sales</a>, giving a full breakdown of every sale.</p>
-<h2 id="Affiliates-sW9pK">Affiliates</h2>
-<p>For <a href="333-affiliates-on-gumroad.html">affiliates</a>, fees on affiliate purchases are split between the affiliate and the creator proportional to the affiliate's commission. For example, if an affiliate's commission is 30%, they'll be responsible for 30% of the fees on the purchase.</p>
-<h2 id="Refunds-aSEwt">Refunds</h2>
-<p>We don't refund any fees when processing refunds.</p>
-    </article>
+                        <a href="javascript:window.print()" class="printArticle" title="Print this article"
+                            aria-label="Print this Article"><i class="icon-print"></i></a>
+                        <br>
+                        <h2 id="Gumroads-fees-are-simple--EFxXf">Gumroad's fees are simple&nbsp;</h2>
+                        <p>For sales made on Gumroad's website, we charge a 10% + $0.50 fee + <a
+                                href="https://gumroad.com/pricing">sales tax</a> per transaction. This does not include:
+                        </p>
+                        <ul>
+                            <li>Credit card processing (2.9% + $0.30)</li>
+                            <li><a href="https://www.paypal.com/us/webapps/mpp/merchant-fees" target="_blank">PayPal
+                                    fees</a></li>
+                        </ul>
+                        <p>Sales made through Gumroad's marketplace (discovery sales via Gumroad.com) are subject to a
+                            flat 30% fee, which includes all processing fees.</p>
+                        <p>There are no monthly payments or other hidden charges.</p>
+                        <p>If you wish to see the exact fees taken out on every sale, you can <a
+                                href="74-the-analytics-dashboard.html#sales-csv">export a CSV of your sales</a>, giving
+                            a full breakdown of every sale.</p>
+                        <h2 id="Affiliates-sW9pK">Affiliates</h2>
+                        <p>For <a href="333-affiliates-on-gumroad.html">affiliates</a>, fees on affiliate purchases are
+                            split between the affiliate and the creator proportional to the affiliate's commission. For
+                            example, if an affiliate's commission is 30%, they'll be responsible for 30% of the fees on
+                            the purchase.</p>
+                        <h2 id="Refunds-aSEwt">Refunds</h2>
+                        <p>We don't refund any fees when processing refunds.</p>
+                    </article>
 
-        <section class="articleFoot">
+                    <section class="articleFoot">
 
 
-    <time class="lu"></time>
-    </section>
+                        <time class="lu"></time>
+                    </section>
 
-                    </div><!--/contentWrapper-->
+                </div><!--/contentWrapper-->
 
-                        <section class="related">
-                            <h3>Related Articles</h3>
-                            <ul>
+                <section class="related">
+                    <h3>Related Articles</h3>
+                    <ul>
 
-                                    <li><a href="13-getting-paid.html"><i class="icon-article-doc"></i><span>Getting paid by Gumroad</span></a></li>
+                        <li><a href="13-getting-paid.html"><i class="icon-article-doc"></i><span>Getting paid by
+                                    Gumroad</span></a></li>
 
-                                    <li><a href="121-sales-tax-on-gumroad.html"><i class="icon-article-doc"></i><span>Sales tax on Gumroad</span></a></li>
+                        <li><a href="121-sales-tax-on-gumroad.html"><i class="icon-article-doc"></i><span>Sales tax on
+                                    Gumroad</span></a></li>
 
-                                    <li><a href="11-us-sales-tax-on-gumroad.html"><i class="icon-article-doc"></i><span>US sales tax on Gumroad</span></a></li>
+                        <li><a href="11-us-sales-tax-on-gumroad.html"><i class="icon-article-doc"></i><span>US sales tax
+                                    on Gumroad</span></a></li>
 
-                                    <li><a href="46-what-currency-does-gumroad-use.html"><i class="icon-article-doc"></i><span>What currency does Gumroad use?</span></a></li>
+                        <li><a href="46-what-currency-does-gumroad-use.html"><i class="icon-article-doc"></i><span>What
+                                    currency does Gumroad use?</span></a></li>
 
-                            </ul>
-                        </section>
+                    </ul>
+                </section>
 
-                </section><!--/content-->
-                <aside id="sidebar" class="span3">
+            </section><!--/content-->
+            <aside id="sidebar" class="span3">
 
 
-                    <h3>Categories</h3>
-                    <ul class="nav nav-list">
+                <h3>Categories</h3>
+                <ul class="nav nav-list">
 
 
-                            <li ><a href="/help/category/316-open-an-account.html">Open an account  <i class="icon-arrow"></i></a></li>
+                    <li><a href="/help/category/316-open-an-account.html">Open an account <i class="icon-arrow"></i></a>
+                    </li>
 
 
 
-                            <li ><a href="/help/category/318-add-a-product.html">Add a product  <i class="icon-arrow"></i></a></li>
+                    <li><a href="/help/category/318-add-a-product.html">Add a product <i class="icon-arrow"></i></a>
+                    </li>
 
 
 
-                            <li ><a href="/help/category/319-start-selling.html">Start selling  <i class="icon-arrow"></i></a></li>
+                    <li><a href="/help/category/319-start-selling.html">Start selling <i class="icon-arrow"></i></a>
+                    </li>
 
 
 
-                            <li ><a href="/help/category/328-market-your-work.html">Market your work  <i class="icon-arrow"></i></a></li>
+                    <li><a href="/help/category/328-market-your-work.html">Market your work <i
+                                class="icon-arrow"></i></a></li>
 
 
 
-                            <li  class="active" ><a href="/help/category/320-get-paid.html">Get paid  <i class="icon-arrow"></i></a></li>
+                    <li class="active"><a href="/help/category/320-get-paid.html">Get paid <i
+                                class="icon-arrow"></i></a></li>
 
 
 
-                            <li ><a href="/help/category/321-advanced.html">Advanced  <i class="icon-arrow"></i></a></li>
+                    <li><a href="/help/category/321-advanced.html">Advanced <i class="icon-arrow"></i></a></li>
 
 
 
-                            <li ><a href="/help/category/322-contact-gumroad.html">Contact Gumroad  <i class="icon-arrow"></i></a></li>
+                    <li><a href="/help/category/322-contact-gumroad.html">Contact Gumroad <i class="icon-arrow"></i></a>
+                    </li>
 
 
-                    </ul>
+                </ul>
 
-                </aside><!--/span-->
-            </div><!--/row-->
-            <div id="noResults" style="display:none;">No results found</div>
-        </section><!--/.fluid-container-->
+            </aside><!--/span-->
+        </div><!--/row-->
+        <div id="noResults" style="display:none;">No results found</div>
+    </section><!--/.fluid-container-->
 
 
     <script src="/help/js/app3.min.js"></script>
 
-<script>
-// keep iOS links from opening safari
-if(("standalone" in window.navigator) && window.navigator.standalone){
-// If you want to prevent remote links in standalone web apps opening Mobile Safari, change 'remotes' to true
-var noddy, remotes = false;
-document.addEventListener('click', function(event) {
-noddy = event.target;
-while(noddy.nodeName !== "A" && noddy.nodeName !== "HTML") {
-noddy = noddy.parentNode;
-}
-
-if('href' in noddy && noddy.href.indexOf('http') !== -1 && (noddy.href.indexOf(document.location.host) !== -1 || remotes)){
-event.preventDefault();
-document.location.href = noddy.href;
-}
-
-},false);
-}
-</script>
-
-    </body>
+    <script>
+        // keep iOS links from opening safari
+        if (("standalone" in window.navigator) && window.navigator.standalone) {
+            // If you want to prevent remote links in standalone web apps opening Mobile Safari, change 'remotes' to true
+            var noddy, remotes = false;
+            document.addEventListener('click', function (event) {
+                noddy = event.target;
+                while (noddy.nodeName !== "A" && noddy.nodeName !== "HTML") {
+                    noddy = noddy.parentNode;
+                }
+
+                if ('href' in noddy && noddy.href.indexOf('http') !== -1 && (noddy.href.indexOf(document.location.host) !== -1 || remotes)) {
+                    event.preventDefault();
+                    document.location.href = noddy.href;
+                }
+
+            }, false);
+        }
+    </script>
+
+</body>
+
 </html>
---FILE---
@@ -203,7 +203,7 @@ <h1 class="title">Account settings</h1>
                         <h2 id="Settings-qq1SF">Settings</h2>
                         <p>To make sure any changes you make to your <a
                                 href="http://www.gumroad.com/settings">settings</a> are permanent, always remember to
-                            click the <b>"Update Settings"</b> button at the bottom of the screen.</p>
+                            click the <b>"Update Settings"</b> button at the top of the screen.</p>
                         <h3 id="User-details-1a67i">User details</h3>
                         <p><img alt="The image shows a simplified user interface titled" placeholder="" is="" in=""
                                 src="https://d33v4339jhl8k0.cloudfront.net/docs/assets/5c4657ad2c7d3a66e32d763f/images/63f4a18dfd897d5b05cdadef/file-zqFmweIbsb.png"
---FILE---
@@ -197,8 +197,6 @@ <h1>Start selling</h1>
 
                 <li><a href="/help/article/335-custom-refund-policy.html"><i class="icon-article-doc"></i><span>Set a custom refund policy</span></a></li>
 
-                <li><a href="/help/article/339-product-bundles.html"><i class="icon-article-doc"></i><span>Product bundles</span></a></li>
-
         </ul><!--/articleList-->
 
 
---FILE---
@@ -171,8 +171,6 @@ <h1>Market your work</h1>
 
                 <li><a href="/help/article/333-affiliates-on-gumroad.html"><i class="icon-article-doc"></i><span>Affiliates on Gumroad</span></a></li>
 
-                <li><a href="/help/article/339-product-bundles.html"><i class="icon-article-doc"></i><span>Product bundles</span></a></li>
-
         </ul><!--/articleList-->
 
 

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** The described Custom Domain relocation is present, but the PR includes substantial unrelated changes: new hackathon page, taxes page removal/redirect, navigation updates, and help article fixes that are not mentioned in the description.

---

### Annotator 2

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** While the Custom Domain move matches the description, the PR contains significant unrelated work including a complete hackathon page addition, taxes page consolidation, and multiple documentation updates that should have been documented or split into separate PRs.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** Both annotators agree the PR is partially aligned - the main described change exists, but numerous unrelated substantial changes (hackathon page, taxes consolidation, route changes) are not mentioned in the PR description.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
