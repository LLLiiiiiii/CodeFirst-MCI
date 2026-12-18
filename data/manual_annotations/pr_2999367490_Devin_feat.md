# PR Annotation: 2999367490

## 📊 PR Metadata

- **PR ID:** 2999367490
- **PR Number:** #1373
- **Agent:** Devin
- **Task Type:** Feature
- **GitHub URL:** https://github.com/liam-hq/liam/pull/1373

## 📈 Code Change Statistics

- **Files Changed:** 8
  - Source files: 8
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +317 / -76 (total churn: 393)
- **File types:** .ts:4|.tsx:3|.css:1

---

## 📝 PR Title

```
✨ Add search functionality to ProjectsPage
```

## 📄 PR Description (Body)

```
## What does this PR do?



This PR adds search functionality to the Projects page, allowing users to filter projects by name.



## Changes



- Created a SearchInput component to handle search input and submit events

- Implemented useProjectSearch hook for managing search state and API requests

- Added a search API endpoint to handle project filtering with Supabase

- Modified ProjectsPage to use the new search components

- Added loading state during search operations







https://github.com/user-attachments/assets/3ccb196f-4ef6-4a5c-bc19-61dd52408661











## Notes



- Search is triggered when user presses Enter

- The search matches projects with names that partially match the search query

- Loading state is displayed during search operations



## How to verify it?



- Enter text in the search box and press Enter to filter projects

- Clear the search and press Enter to show all projects again

- Check that the loading state displays correctly during search



## Link to Devin run



https://app.devin.ai/sessions/939f2c907c36414bb31841e1ee7d0327



## User who requested



noritaka.ikeda@route06.co.jp


```

---

## 📁 Files Changed

frontend/apps/app/app/api/projects/search/route.ts|frontend/apps/app/features/projects/components/SearchInput/SearchInput.module.css|frontend/apps/app/features/projects/components/SearchInput/SearchInput.tsx|frontend/apps/app/features/projects/components/index.ts|frontend/apps/app/features/projects/hooks/useProjectSearch.ts|frontend/apps/app/features/projects/pages/ProjectsPage/ClientSearchWrapper.tsx|frontend/apps/app/features/projects/pages/ProjectsPage/ProjectsPage.tsx|frontend/apps/app/features/projects/pages/ProjectsPage/getProjects.ts

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1,32 @@
+import { createClient } from '@/libs/db/server'
+import { NextResponse } from 'next/server'
+
+export async function GET(request: Request) {
+  const { searchParams } = new URL(request.url)
+  const query = searchParams.get('query') || ''
+  const organizationId = searchParams.get('organizationId')
+
+  const supabase = await createClient()
+
+  let dbQuery = supabase
+    .from('Project')
+    .select('id, name, createdAt, organizationId')
+    .order('id', { ascending: false })
+
+  if (query) {
+    dbQuery = dbQuery.ilike('name', `%${query}%`)
+  }
+
+  if (organizationId) {
+    dbQuery = dbQuery.eq('organizationId', parseInt(organizationId))
+  }
+
+  const { data: projects, error } = await dbQuery
+
+  if (error) {
+    console.error('Error searching projects:', error)
+    return NextResponse.json({ error: 'Failed to search projects' }, { status: 500 })
+  }
+
+  return NextResponse.json(projects)
+}
---FILE---
@@ -0,0 +1,44 @@
+.container {
+  width: 100%;
+}
+
+.searchInput {
+  display: flex;
+  flex-direction: row;
+  align-items: center;
+  gap: var(--spacing-1);
+  padding: var(--spacing-2) var(--spacing-3);
+  background-color: var(--global-background);
+  border: 1px solid var(--global-border);
+  border-radius: var(--border-radius-md);
+  flex: 1;
+  height: 36px;
+  position: relative;
+}
+
+.searchInput input {
+  background: transparent;
+  border: none;
+  outline: none;
+  color: var(--global-foreground);
+  font-size: 13px;
+  width: 100%;
+}
+
+.searchInput input::placeholder {
+  color: var(--global-mute-text);
+}
+
+.searchIcon {
+  color: var(--global-foreground);
+  opacity: 0.5;
+  width: 16px;
+  height: 16px;
+}
+
+.loading {
+  position: absolute;
+  right: var(--spacing-3);
+  font-size: 12px;
+  color: var(--global-mute-text);
+}
---FILE---
@@ -0,0 +1,45 @@
+'use client'
+
+import { SearchIcon } from '@liam-hq/ui'
+import type { ChangeEvent, FC, FormEvent } from 'react'
+import { useState } from 'react'
+import styles from './SearchInput.module.css'
+
+interface SearchInputProps {
+  onSearch: (query: string) => void
+  loading?: boolean
+  placeholder?: string
+}
+
+export const SearchInput: FC<SearchInputProps> = ({
+  onSearch,
+  loading = false,
+  placeholder = 'Search Projects...',
+}) => {
+  const [query, setQuery] = useState('')
+
+  const handleChange = (e: ChangeEvent<HTMLInputElement>) => {
+    setQuery(e.target.value)
+  }
+
+  const handleSubmit = (e: FormEvent<HTMLFormElement>) => {
+    e.preventDefault()
+    onSearch(query)
+  }
+
+  return (
+    <form onSubmit={handleSubmit} className={styles.container}>
+      <div className={styles.searchInput}>
+        <SearchIcon className={styles.searchIcon} />
+        <input
+          type="text"
+          value={query}
+          onChange={handleChange}
+          placeholder={placeholder}
+          disabled={loading}
+        />
+        {loading && <span className={styles.loading}>Loading...</span>}
+      </div>
+    </form>
+  )
+}
---FILE---
@@ -1,2 +1,3 @@
 export { ProjectItem } from './ProjectItem'
 export { EmptyProjectsState } from './EmptyProjectsState'
+export { SearchInput } from './SearchInput/SearchInput'
---FILE---
@@ -0,0 +1,63 @@
+'use client'
+
+import { useState } from 'react'
+
+type Project = {
+  id: number
+  name: string
+  createdAt: string
+  organizationId: number | null
+}
+
+type SearchResult = {
+  projects: Project[] | null
+  loading: boolean
+  error: Error | null
+}
+
+export const useProjectSearch = (
+  organizationId?: number,
+  initialProjects?: Project[] | null,
+) => {
+  const [searchResult, setSearchResult] = useState<SearchResult>({
+    projects: initialProjects || null,
+    loading: false,
+    error: null,
+  })
+  const [searchQuery, setSearchQuery] = useState('')
+
+  const searchProjects = async (query: string) => {
+    setSearchQuery(query)
+    setSearchResult((prev) => ({ ...prev, loading: true }))
+
+    try {
+      const searchPath = `/api/projects/search?query=${encodeURIComponent(
+        query,
+      )}${organizationId ? `&organizationId=${organizationId}` : ''}`
+
+      const response = await fetch(searchPath)
+      if (!response.ok) {
+        throw new Error('Failed to search projects')
+      }
+
+      const data = await response.json()
+      setSearchResult({
+        projects: data,
+        loading: false,
+        error: null,
+      })
+    } catch (error) {
+      setSearchResult({
+        projects: null,
+        loading: false,
+        error: error instanceof Error ? error : new Error(String(error)),
+      })
+    }
+  }
+
+  return {
+    searchResult,
+    searchQuery,
+    searchProjects,
+  }
+}
---FILE---
@@ -0,0 +1,79 @@
+'use client'
+
+import { FC } from 'react'
+import { EmptyProjectsState, ProjectItem, SearchInput } from '../../components'
+import { useProjectSearch } from '../../hooks/useProjectSearch'
+import styles from './ProjectsPage.module.css'
+import { ChevronDown } from '@liam-hq/ui'
+import Link from 'next/link'
+import { urlgen } from '@/utils/routes'
+
+interface Project {
+  id: number
+  name: string
+  createdAt: string
+  organizationId: number | null
+}
+
+interface ClientSearchWrapperProps {
+  initialProjects: Project[] | null
+  organizationId?: number
+}
+
+export const ClientSearchWrapper: FC<ClientSearchWrapperProps> = ({
+  initialProjects,
+  organizationId,
+}) => {
+  const { searchResult, searchProjects } = useProjectSearch(
+    organizationId,
+    initialProjects,
+  )
+
+  const { projects, loading } = searchResult
+
+  return (
+    <div className={styles.projectsContainer}>
+      <div className={styles.projectsHeader}>
+        <SearchInput
+          onSearch={searchProjects}
+          loading={loading}
+          placeholder="Search Projects..."
+        />
+
+        <div className={styles.sortSelect}>
+          <span>Sort by activity</span>
+          <ChevronDown
+            className={styles.sortSelectIcon}
+            aria-hidden="true"
+          />
+        </div>
+
+        <Link
+          href={
+            organizationId
+              ? urlgen('organizations/[organizationId]/projects/new', {
+                  organizationId: organizationId.toString(),
+                })
+              : urlgen('organizations/new')
+          }
+          className={styles.newProjectButton}
+        >
+          New Project
+        </Link>
+      </div>
+
+      {projects === null || projects.length === 0 ? (
+        <div className={styles.emptyState}>
+          <p>No projects found.</p>
+          <p>Create a new project to get started.</p>
+        </div>
+      ) : (
+        <div className={styles.projectsGrid}>
+          {projects.map((project) => (
+            <ProjectItem key={project.id} project={project} />
+          ))}
+        </div>
+      )}
+    </div>
+  )
+}
---FILE---
@@ -1,8 +1,9 @@
 import { urlgen } from '@/utils/routes'
-import { ChevronDown, SearchIcon } from '@liam-hq/ui'
+import { ChevronDown } from '@liam-hq/ui'
 import Link from 'next/link'
 import type { FC } from 'react'
-import { EmptyProjectsState, ProjectItem } from '../../components'
+import { EmptyProjectsState, ProjectItem, SearchInput } from '../../components'
+import { ClientSearchWrapper } from './ClientSearchWrapper'
 import styles from './ProjectsPage.module.css'
 import {
   getCurrentOrganization,
@@ -38,41 +39,10 @@ export const ProjectsPage: FC<ProjectsPageProps> = async ({
             }
           />
         ) : (
-          <div className={styles.projectsContainer}>
-            <div className={styles.projectsHeader}>
-              <div className={styles.searchInput}>
-                <SearchIcon className={styles.searchIcon} />
-                <input type="text" placeholder="Search Projects..." />
-              </div>
-
-              <div className={styles.sortSelect}>
-                <span>Sort by activity</span>
-                <ChevronDown
-                  className={styles.sortSelectIcon}
-                  aria-hidden="true"
-                />
-              </div>
-
-              <Link
-                href={
-                  currentOrganization
-                    ? urlgen('organizations/[organizationId]/projects/new', {
-                        organizationId: currentOrganization.id.toString(),
-                      })
-                    : urlgen('organizations/new')
-                }
-                className={styles.newProjectButton}
-              >
-                New Project
-              </Link>
-            </div>
-
-            <div className={styles.projectsGrid}>
-              {projects.map((project) => (
-                <ProjectItem key={project.id} project={project} />
-              ))}
-            </div>
-          </div>
+          <ClientSearchWrapper
+            initialProjects={projects}
+            organizationId={currentOrganization?.id}
+          />
         )}
       </div>
     </div>
---FILE---
@@ -42,10 +42,7 @@ export const ClientSearchWrapper: FC<ClientSearchWrapperProps> = ({
 
         <div className={styles.sortSelect}>
           <span>Sort by activity</span>
-          <ChevronDown
-            className={styles.sortSelectIcon}
-            aria-hidden="true"
-          />
+          <ChevronDown className={styles.sortSelectIcon} aria-hidden="true" />
         </div>
 
         <Link
---FILE---
@@ -1,8 +1,6 @@
 import { urlgen } from '@/utils/routes'
-import { ChevronDown } from '@liam-hq/ui'
-import Link from 'next/link'
 import type { FC } from 'react'
-import { EmptyProjectsState, ProjectItem, SearchInput } from '../../components'
+import { EmptyProjectsState } from '../../components'
 import { ClientSearchWrapper } from './ClientSearchWrapper'
 import styles from './ProjectsPage.module.css'
 import {
---FILE---
@@ -18,14 +18,17 @@ export async function GET(request: Request) {
   }
 
   if (organizationId) {
-    dbQuery = dbQuery.eq('organizationId', parseInt(organizationId))
+    dbQuery = dbQuery.eq('organizationId', Number.parseInt(organizationId))
   }
 
   const { data: projects, error } = await dbQuery
 
   if (error) {
     console.error('Error searching projects:', error)
-    return NextResponse.json({ error: 'Failed to search projects' }, { status: 500 })
+    return NextResponse.json(
+      { error: 'Failed to search projects' },
+      { status: 500 },
+    )
   }
 
   return NextResponse.json(projects)
---FILE---
@@ -1,12 +1,12 @@
 'use client'
 
-import { FC } from 'react'
-import { EmptyProjectsState, ProjectItem, SearchInput } from '../../components'
-import { useProjectSearch } from '../../hooks/useProjectSearch'
-import styles from './ProjectsPage.module.css'
+import { urlgen } from '@/utils/routes'
 import { ChevronDown } from '@liam-hq/ui'
 import Link from 'next/link'
-import { urlgen } from '@/utils/routes'
+import type { FC } from 'react'
+import { ProjectItem, SearchInput } from '../../components'
+import { useProjectSearch } from '../../hooks/useProjectSearch'
+import styles from './ProjectsPage.module.css'
 
 interface Project {
   id: number
---FILE---
@@ -1,5 +1,5 @@
 .container {
-  width: 100%;
+  width: 282px;
 }
 
 .searchInput {
---FILE---
@@ -1,5 +1,5 @@
 .container {
-  width: 282px;
+  flex: 1;
 }
 
 .searchInput {
---FILE---
@@ -1,23 +1,17 @@
 'use client'
 
+import type { Tables } from '@liam-hq/db/supabase/database.types'
 import { useState } from 'react'
 
-type Project = {
-  id: number
-  name: string
-  createdAt: string
-  organizationId: number | null
-}
-
 type SearchResult = {
-  projects: Project[] | null
+  projects: Tables<'Project'>[] | null
   loading: boolean
   error: Error | null
 }
 
 export const useProjectSearch = (
   organizationId?: number,
-  initialProjects?: Project[] | null,
+  initialProjects?: Tables<'Project'>[] | null,
 ) => {
   const [searchResult, setSearchResult] = useState<SearchResult>({
     projects: initialProjects || null,
---FILE---
@@ -1,22 +1,16 @@
 'use client'
 
 import { urlgen } from '@/utils/routes'
+import type { Tables } from '@liam-hq/db/supabase/database.types'
 import { ChevronDown } from '@liam-hq/ui'
 import Link from 'next/link'
 import type { FC } from 'react'
 import { ProjectItem, SearchInput } from '../../components'
 import { useProjectSearch } from '../../hooks/useProjectSearch'
 import styles from './ProjectsPage.module.css'
 
-interface Project {
-  id: number
-  name: string
-  createdAt: string
-  organizationId: number | null
-}
-
 interface ClientSearchWrapperProps {
-  initialProjects: Project[] | null
+  initialProjects: Tables<'Project'>[] | null
   organizationId?: number
 }
 
---FILE---
@@ -5,7 +5,7 @@ export const getProjects = async (organizationId?: number) => {
 
   let query = supabase
     .from('Project')
-    .select('id, name, createdAt, organizationId')
+    .select('id, name, createdAt, updatedAt, organizationId')
     .order('id', { ascending: false })
 
   if (organizationId) {
---FILE---
@@ -10,7 +10,7 @@ export async function GET(request: Request) {
 
   let dbQuery = supabase
     .from('Project')
-    .select('id, name, createdAt, organizationId')
+    .select('id, name, createdAt, updatedAt, organizationId')
     .order('id', { ascending: false })
 
   if (query) {
---FILE---
@@ -18,7 +18,14 @@ export async function GET(request: Request) {
   }
 
   if (organizationId) {
-    dbQuery = dbQuery.eq('organizationId', Number.parseInt(organizationId))
+    const parsedId = Number.parseInt(organizationId, 10)
+    if (isNaN(parsedId)) {
+      return NextResponse.json(
+        { error: 'Invalid organizationId parameter' },
+        { status: 400 },
+      )
+    }
+    dbQuery = dbQuery.eq('organizationId', parsedId)
   }
 
   const { data: projects, error } = await dbQuery
---FILE---
@@ -24,6 +24,15 @@ export const useProjectSearch = (
     setSearchQuery(query)
     setSearchResult((prev) => ({ ...prev, loading: true }))
 
+    if (!query.trim()) {
+      setSearchResult({
+        projects: initialProjects || null,
+        loading: false,
+        error: null,
+      })
+      return
+    }
+
     try {
       const searchPath = `/api/projects/search?query=${encodeURIComponent(
         query,
---FILE---
@@ -19,7 +19,12 @@ export const SearchInput: FC<SearchInputProps> = ({
   const [query, setQuery] = useState('')
 
   const handleChange = (e: ChangeEvent<HTMLInputElement>) => {
-    setQuery(e.target.value)
+    const newValue = e.target.value
+    setQuery(newValue)
+    
+    if (newValue === '') {
+      onSearch('')
+    }
   }
 
   const handleSubmit = (e: FormEvent<HTMLFormElement>) => {
---FILE---
@@ -19,7 +19,7 @@ export async function GET(request: Request) {
 
   if (organizationId) {
     const parsedId = Number.parseInt(organizationId, 10)
-    if (isNaN(parsedId)) {
+    if (Number.isNaN(parsedId)) {
       return NextResponse.json(
         { error: 'Invalid organizationId parameter' },
         { status: 400 },
---FILE---
@@ -21,7 +21,7 @@ export const SearchInput: FC<SearchInputProps> = ({
   const handleChange = (e: ChangeEvent<HTMLInputElement>) => {
     const newValue = e.target.value
     setQuery(newValue)
-    
+
     if (newValue === '') {
       onSearch('')
     }

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR description accurately describes all major components (SearchInput, useProjectSearch hook, search API endpoint, ProjectsPage modifications) and the code implements exactly what was described.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The implementation matches the description: search functionality is added with the specified components, API endpoint, and page integration as stated in the PR.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR description accurately represents the code changes, with all described components present and functioning as specified.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
