# PR Annotation: 3016277401

## 📊 PR Metadata

- **PR ID:** 3016277401
- **PR Number:** #1478
- **Agent:** Devin
- **Task Type:** Refactor
- **GitHub URL:** https://github.com/liam-hq/liam/pull/1478

## 📈 Code Change Statistics

- **Files Changed:** 33
  - Source files: 31
  - Test files: 0
  - Doc files: 2
  - Config files: 0
- **Lines:** +27 / -463 (total churn: 490)
- **File types:** .ts:20|.tsx:12|.jsonc:1

---

## 📝 PR Title

```
refactor: Remove app package files from knip ignore and fix unused code
```

## 📄 PR Description (Body)

```
## Issue

- resolve: Remove TODO entries from knip.jsonc's ignore section for frontend/apps/app/ and fix the code

## Why is this change needed?
Removing unused files and exports from the codebase makes it more maintainable.

## What would you like reviewers to focus on?
- Verify that the removed files and unused exports are actually unused
- Check that all issues detected by knip have been addressed

## Testing Verification
- Lint commands run successfully
- Knip tool runs without detecting issues in the modified files

```

---

## 📁 Files Changed

frontend/apps/app/app/(app)/app/organizations/[organizationId]/settings/constants.ts|frontend/apps/app/app/(app)/app/organizations/[organizationId]/settings/general/DeleteOrganizationButton.tsx|frontend/apps/app/app/(app)/app/organizations/[organizationId]/settings/general/index.ts|frontend/apps/app/app/(app)/app/projects/[projectId]/ref/[branchOrCommit]/docs/[...docFilePath]/getDocumentContent.ts|frontend/apps/app/app/(app)/app/projects/[projectId]/ref/[branchOrCommit]/docs/[...docFilePath]/getProjectRepository.ts|frontend/apps/app/components/AppBar/AppBar.tsx|frontend/apps/app/components/AppBar/index.ts|frontend/apps/app/components/BranchDropdown/BranchDropdown.tsx|frontend/apps/app/components/BranchDropdown/index.ts|frontend/apps/app/components/DiffCount/DiffCount.tsx|frontend/apps/app/components/DiffCount/DiffCounts.tsx|frontend/apps/app/components/ProjectsDropdown/ProjectsDropdown.tsx|frontend/apps/app/features/migrations/actions/resolveReviewIssue.ts|frontend/apps/app/features/migrations/components/RadarChart/RadarChart.tsx|frontend/apps/app/features/migrations/utils/calculateScores.ts|frontend/apps/app/features/migrations/utils/calculateScoresServer.ts|frontend/apps/app/features/organizations/actions/createOrganizations.ts|frontend/apps/app/features/organizations/actions/organizationClientActions.ts|frontend/apps/app/features/organizations/components/OrganizationSwitcher/OrganizationSwitcher.tsx|frontend/apps/app/features/organizations/components/OrganizationSwitcher/index.ts|frontend/apps/app/features/organizations/components/Tabs/Tabs.tsx|frontend/apps/app/features/organizations/components/Tabs/index.ts|frontend/apps/app/features/organizations/pages/OrganizationsPage/index.ts|frontend/apps/app/features/projects/components/ProjectItem/OrganizationData.tsx|frontend/apps/app/features/projects/components/index.ts|frontend/apps/app/features/projects/pages/KnowledgeSuggestionDetailPage/ErdViewer.tsx|frontend/apps/app/features/projects/pages/ProjectNewPage/InstallationSelector/index.ts|frontend/apps/app/features/schemas/pages/SchemaPage/constants.ts|frontend/apps/app/lib/index.ts|frontend/apps/app/lib/langfuse.ts|knip.jsonc|frontend/apps/app/features/projects/pages/ProjectsPage/ProjectsPage.tsx|frontend/apps/app/features/projects/components/EmptyProjectsState/index.ts

---

## 🔧 Code Patches (Full Diffs)

@@ -17,7 +17,7 @@ export const SettingsTabSchema = union([
 
 export type SettingsTabValue = InferOutput<typeof SettingsTabSchema>
 
-export interface SettingsTab {
+interface SettingsTab {
   value: SettingsTabValue
   label: string
   icon: typeof BookMarked
---FILE---
@@ -1,65 +0,0 @@
-'use client'
-
-import { Button } from '@liam-hq/ui'
-import { useState } from 'react'
-import { DeleteConfirmationModal } from './DeleteConfirmationModal'
-
-interface DeleteOrganizationButtonProps {
-  organizationId: string
-  organizationName: string
-  handleDeleteOrganization: (formData: FormData) => Promise<void>
-}
-
-export function DeleteOrganizationButton({
-  organizationId,
-  organizationName,
-  handleDeleteOrganization,
-}: DeleteOrganizationButtonProps) {
-  const [isModalOpen, setIsModalOpen] = useState(false)
-  const [confirmText, setConfirmText] = useState('')
-
-  const handleOpenModal = () => {
-    setIsModalOpen(true)
-    // Reset confirmation text when opening the modal
-    setConfirmText('')
-  }
-
-  const handleCloseModal = () => {
-    setIsModalOpen(false)
-  }
-
-  const handleConfirmTextChange = (text: string) => {
-    setConfirmText(text)
-  }
-
-  const handleConfirmDelete = async () => {
-    // Check if confirmation text matches organization name
-    if (confirmText === organizationName) {
-      // Create FormData object directly
-      const formData = new FormData()
-      formData.append('organizationId', organizationId)
-      formData.append('confirmText', organizationName)
-
-      // Call server action directly with the form data
-      await handleDeleteOrganization(formData)
-    }
-  }
-
-  return (
-    <>
-      <Button variant="solid-danger" onClick={handleOpenModal}>
-        Delete
-      </Button>
-
-      <DeleteConfirmationModal
-        isOpen={isModalOpen}
-        onClose={handleCloseModal}
-        organizationName={organizationName}
-        confirmText={confirmText}
-        onConfirmTextChange={handleConfirmTextChange}
-        isConfirmEnabled={confirmText === organizationName}
-        onConfirm={handleConfirmDelete}
-      />
-    </>
-  )
-}
---FILE---
@@ -1 +0,0 @@
-export * from './GeneralPage'
---FILE---
@@ -1,7 +1,7 @@
 import { getFileContent } from '@liam-hq/github'
 import { getProjectRepository } from './getProjectRepository'
 
-export interface DocumentContentParams {
+interface DocumentContentParams {
   projectId: string
   branchOrCommit: string
   docFilePath: string[]
---FILE---
@@ -1,6 +1,6 @@
 import { createClient } from '@/libs/db/server'
 
-export interface ProjectRepository {
+interface ProjectRepository {
   repository: {
     name: string
     owner: string
---FILE---
@@ -22,20 +22,20 @@ export interface Project {
   name: string
 }
 
-export interface ProjectsList {
+interface ProjectsList {
   projects: Project[]
   onProjectSelect: (project: Project) => void
   onAddNewProject?: () => void
 }
 
 // Define a simple Branch interface that matches BranchItem
-export interface Branch {
+interface Branch {
   id: string
   name: string
   tag?: string
 }
 
-export interface BranchesList {
+interface BranchesList {
   branches: Branch[]
   onBranchSelect: (branch: Branch) => void
 }
---FILE---
@@ -1 +0,0 @@
-export * from './AppBar'
---FILE---
@@ -7,13 +7,13 @@ import { Check, GitBranch } from '@liam-hq/ui/src/icons'
 import type { ComponentProps } from 'react'
 import styles from './BranchDropdown.module.css'
 
-export interface BranchItem {
+interface BranchItem {
   id: string
   name: string
   tag?: string
 }
 
-export interface BranchDropdownProps extends ComponentProps<'div'> {
+interface BranchDropdownProps extends ComponentProps<'div'> {
   branches: BranchItem[]
   selectedBranchId?: string | undefined
   onBranchSelect: (branch: BranchItem) => void
---FILE---
@@ -1 +0,0 @@
-export * from './BranchDropdown'
---FILE---
@@ -1,9 +1,9 @@
 import type { FC } from 'react'
 import styles from './DiffCount.module.css'
 
-export type DiffCountVariant = 'new' | 'delete'
+type DiffCountVariant = 'new' | 'delete'
 
-export interface DiffCountProps {
+interface DiffCountProps {
   count: number
   variant: DiffCountVariant
 }
---FILE---
@@ -2,7 +2,7 @@ import { DiffCount } from '@/components/DiffCount'
 import type { FC } from 'react'
 import styles from './DiffCounts.module.css'
 
-export interface DiffCountsProps {
+interface DiffCountsProps {
   additions: number
   deletions: number
 }
---FILE---
@@ -7,12 +7,12 @@ import { Check, Plus } from '@liam-hq/ui/src/icons'
 import type { ComponentProps } from 'react'
 import { ProjectIcon } from '../ProjectIcon'
 import styles from './ProjectsDropdown.module.css'
-export interface ProjectItem {
+interface ProjectItem {
   id: string
   name: string
 }
 
-export interface ProjectsDropdownProps extends ComponentProps<'div'> {
+interface ProjectsDropdownProps extends ComponentProps<'div'> {
   projects: ProjectItem[]
   selectedProjectId?: string | undefined
   onProjectSelect: (project: ProjectItem) => void
---FILE---
@@ -1,45 +0,0 @@
-'use server'
-
-import { createClient } from '@/libs/db/server'
-import * as v from 'valibot'
-
-const requestSchema = v.object({
-  issueId: v.pipe(v.string()),
-  resolutionComment: v.optional(v.nullable(v.string())),
-})
-
-export const resolveReviewFeedback = async (data: {
-  issueId: string
-  resolutionComment?: string | null
-}) => {
-  const parsedData = v.safeParse(requestSchema, data)
-
-  if (!parsedData.success) {
-    throw new Error(`Invalid data: ${JSON.stringify(parsedData.issues)}`)
-  }
-
-  const { issueId, resolutionComment } = parsedData.output
-
-  try {
-    const supabase = await createClient()
-
-    const { data: updatedIssue, error } = await supabase
-      .from('review_feedbacks')
-      .update({
-        resolved_at: new Date().toISOString(),
-        resolution_comment: resolutionComment || null,
-        updated_at: new Date().toISOString(),
-      })
-      .eq('id', issueId)
-      .select()
-
-    if (error) {
-      throw new Error(`Failed to resolve issue: ${error.message}`)
-    }
-
-    return { success: true, data: updatedIssue }
-  } catch (error) {
-    console.error('Error resolving review issue:', error)
-    throw error
-  }
-}
---FILE---
@@ -3,7 +3,7 @@
 import { useMemo } from 'react'
 import styles from './RadarChart.module.css'
 
-export const categoryEnum = {
+const categoryEnum = {
   MIGRATION_SAFETY: 'MIGRATION_SAFETY',
   DATA_INTEGRITY: 'DATA_INTEGRITY',
   PERFORMANCE_IMPACT: 'PERFORMANCE_IMPACT',
@@ -13,7 +13,7 @@ export const categoryEnum = {
 
 export type CategoryEnum = (typeof categoryEnum)[keyof typeof categoryEnum]
 
-export type ReviewScore = {
+type ReviewScore = {
   id: string
   overallReviewId: string
   overallScore: number
---FILE---
@@ -2,13 +2,13 @@
 
 import type { CategoryEnum } from '../components/RadarChart/RadarChart'
 
-export type ReviewFeedbackForScore = {
+type ReviewFeedbackForScore = {
   category: string
   severity: string
   resolvedAt?: string | null
 }
 
-export type CalculatedScore = {
+type CalculatedScore = {
   id: string
   overallReviewId: string
   overallScore: number
---FILE---
@@ -1,67 +0,0 @@
-// Server-side version of the score calculation logic (no 'use client' directive)
-
-import type { CategoryEnum } from '../components/RadarChart/RadarChart'
-
-export type ReviewFeedbackForScore = {
-  category: string
-  severity: string
-  resolvedAt?: string | null
-}
-
-export type CalculatedScore = {
-  id: string
-  overallReviewId: string
-  overallScore: number
-  category: CategoryEnum
-}
-
-/**
- * Calculates scores from review feedbacks, excluding resolved feedbacks
- */
-export const calculateScoresFromIssues = (
-  feedbacks: ReviewFeedbackForScore[],
-): CalculatedScore[] => {
-  // Group feedbacks by category
-  const feedbacksByCategory = feedbacks.reduce<
-    Record<string, Array<{ severity: string; resolvedAt?: string | null }>>
-  >((acc, feedback) => {
-    if (!acc[feedback.category]) {
-      acc[feedback.category] = []
-    }
-    acc[feedback.category].push({
-      severity: feedback.severity,
-      resolvedAt: feedback.resolvedAt,
-    })
-    return acc
-  }, {})
-
-  // Calculate scores for each category
-  return Object.entries(feedbacksByCategory).map(
-    ([category, categoryFeedbacks]) => {
-      // Start with 10 points
-      let score = 10
-
-      // Calculate deductions based on feedback severity (only for unresolved feedbacks)
-      for (const feedback of categoryFeedbacks) {
-        if (feedback.resolvedAt) continue // Skip resolved feedbacks
-
-        if (feedback.severity === 'CRITICAL') {
-          score -= 3
-        } else if (feedback.severity === 'WARNING') {
-          score -= 1
-        }
-        // No deduction for POSITIVE or QUESTION feedback
-      }
-
-      // Ensure minimum score is 0
-      score = Math.max(0, score)
-
-      return {
-        id: category, // Use category as ID
-        overallReviewId: '', // Not needed anymore
-        overallScore: score,
-        category: category as CategoryEnum,
-      }
-    },
-  )
-}
---FILE---
@@ -2,7 +2,7 @@
 
 import { createClient } from '@/libs/db/server'
 
-export type CreateOrganizationResult =
+type CreateOrganizationResult =
   | { success: true; organizationId: string }
   | { success: false; error: string }
 
---FILE---
@@ -8,7 +8,7 @@ import {
 } from './organizationActions'
 
 // Type definition for action state
-export type ActionState =
+type ActionState =
   | { success: false; error: string; message?: undefined }
   | { success: true; message: string; error?: undefined }
   | { success: false; error: null; message: null }
---FILE---
@@ -1,134 +0,0 @@
-'use client'
-
-import { urlgen } from '@/utils/routes'
-import Link from 'next/link'
-import { useRouter } from 'next/navigation'
-import { type FC, useEffect, useRef, useState } from 'react'
-import styles from './OrganizationSwitcher.module.css'
-
-interface Organization {
-  id: string
-  name: string
-}
-
-interface OrganizationSwitcherProps {
-  currentOrganization: Organization
-  organizations: Organization[]
-}
-
-export const OrganizationSwitcher: FC<OrganizationSwitcherProps> = ({
-  currentOrganization,
-  organizations,
-}) => {
-  const [isOpen, setIsOpen] = useState(false)
-  const dropdownRef = useRef<HTMLDivElement>(null)
-  const router = useRouter()
-
-  useEffect(() => {
-    const handleClickOutside = (event: globalThis.MouseEvent) => {
-      if (
-        dropdownRef.current &&
-        !dropdownRef.current.contains(event.target as Node)
-      ) {
-        setIsOpen(false)
-      }
-    }
-
-    document.addEventListener('mousedown', handleClickOutside)
-    return () => {
-      document.removeEventListener('mousedown', handleClickOutside)
-    }
-  }, [])
-
-  return (
-    <div className={styles.container} ref={dropdownRef}>
-      <button
-        type="button"
-        className={styles.currentOrg}
-        onClick={() => setIsOpen(!isOpen)}
-      >
-        <span>{currentOrganization.name}</span>
-        <svg
-          className={`${styles.arrow} ${isOpen ? styles.arrowUp : ''}`}
-          width="12"
-          height="6"
-          viewBox="0 0 12 6"
-          fill="none"
-          xmlns="http://www.w3.org/2000/svg"
-          aria-hidden="true"
-        >
-          <title>Toggle dropdown</title>
-          <path
-            d="M1 1L6 5L11 1"
-            stroke="currentColor"
-            strokeWidth="2"
-            strokeLinecap="round"
-            strokeLinejoin="round"
-          />
-        </svg>
-      </button>
-
-      <Link
-        href={urlgen('organizations/[organizationId]/projects', {
-          organizationId: `${currentOrganization.id}`,
-        })}
-        className={styles.settingsButton}
-      >
-        <svg
-          className={styles.icon}
-          width="16"
-          height="16"
-          viewBox="0 0 24 24"
-          fill="none"
-          xmlns="http://www.w3.org/2000/svg"
-          aria-hidden="true"
-        >
-          <title>Organization settings</title>
-          <path
-            d="M12 15C13.6569 15 15 13.6569 15 12C15 10.3431 13.6569 9 12 9C10.3431 9 9 10.3431 9 12C9 13.6569 10.3431 15 12 15Z"
-            stroke="currentColor"
-            strokeWidth="2"
-            strokeLinecap="round"
-            strokeLinejoin="round"
-          />
-          <path
-            d="M19.4 15C19.2669 15.3016 19.2272 15.6362 19.286 15.9606C19.3448 16.285 19.4995 16.5843 19.73 16.82L19.79 16.88C19.976 17.0657 20.1235 17.2863 20.2241 17.5291C20.3248 17.7719 20.3766 18.0322 20.3766 18.295C20.3766 18.5578 20.3248 18.8181 20.2241 19.0609C20.1235 19.3037 19.976 19.5243 19.79 19.71C19.6043 19.896 19.3837 20.0435 19.1409 20.1441C18.8981 20.2448 18.6378 20.2966 18.375 20.2966C18.1122 20.2966 17.8519 20.2448 17.6091 20.1441C17.3663 20.0435 17.1457 19.896 16.96 19.71L16.9 19.65C16.6643 19.4195 16.365 19.2648 16.0406 19.206C15.7162 19.1472 15.3816 19.1869 15.08 19.32C14.7842 19.4468 14.532 19.6572 14.3543 19.9255C14.1766 20.1938 14.0813 20.5082 14.08 20.83V21C14.08 21.5304 13.8693 22.0391 13.4942 22.4142C13.1191 22.7893 12.6104 23 12.08 23C11.5496 23 11.0409 22.7893 10.6658 22.4142C10.2907 22.0391 10.08 21.5304 10.08 21V20.91C10.0723 20.579 9.96512 20.258 9.77251 19.9887C9.5799 19.7194 9.31074 19.5143 9 19.4C8.69838 19.2669 8.36381 19.2272 8.03941 19.286C7.71502 19.3448 7.41568 19.4995 7.18 19.73L7.12 19.79C6.93425 19.976 6.71368 20.1235 6.47088 20.2241C6.22808 20.3248 5.96783 20.3766 5.705 20.3766C5.44217 20.3766 5.18192 20.3248 4.93912 20.2241C4.69632 20.1235 4.47575 19.976 4.29 19.79C4.10405 19.6043 3.95653 19.3837 3.85588 19.1409C3.75523 18.8981 3.70343 18.6378 3.70343 18.375C3.70343 18.1122 3.75523 17.8519 3.85588 17.6091C3.95653 17.3663 4.10405 17.1457 4.29 16.96L4.35 16.9C4.58054 16.6643 4.73519 16.365 4.794 16.0406C4.85282 15.7162 4.81312 15.3816 4.68 15.08C4.55324 14.7842 4.34276 14.532 4.07447 14.3543C3.80618 14.1766 3.49179 14.0813 3.17 14.08H3C2.46957 14.08 1.96086 13.8693 1.58579 13.4942C1.21071 13.1191 1 12.6104 1 12.08C1 11.5496 1.21071 11.0409 1.58579 10.6658C1.96086 10.2907 2.46957 10.08 3 10.08H3.09C3.42099 10.0723 3.742 9.96512 4.0113 9.77251C4.28059 9.5799 4.48572 9.31074 4.6 9C4.73312 8.69838 4.77282 8.36381 4.714 8.03941C4.65519 7.71502 4.50054 7.41568 4.27 7.18L4.21 7.12C4.02405 6.93425 3.87653 6.71368 3.77588 6.47088C3.67523 6.22808 3.62343 5.96783 3.62343 5.705C3.62343 5.44217 3.67523 5.18192 3.77588 4.93912C3.87653 4.69632 4.02405 4.47575 4.21 4.29C4.39575 4.10405 4.61632 3.95653 4.85912 3.85588C5.10192 3.75523 5.36217 3.70343 5.625 3.70343C5.88783 3.70343 6.14808 3.75523 6.39088 3.85588C6.63368 3.95653 6.85425 4.10405 7.04 4.29L7.1 4.35C7.33568 4.58054 7.63502 4.73519 7.95941 4.794C8.28381 4.85282 8.61838 4.81312 8.92 4.68H9C9.29577 4.55324 9.54802 4.34276 9.72569 4.07447C9.90337 3.80618 9.99872 3.49179 10 3.17V3C10 2.46957 10.2107 1.96086 10.5858 1.58579C10.9609 1.21071 11.4696 1 12 1C12.5304 1 13.0391 1.21071 13.4142 1.58579C13.7893 1.96086 14 2.46957 14 3V3.09C14.0013 3.41179 14.0966 3.72618 14.2743 3.99447C14.452 4.26276 14.7042 4.47324 15 4.6C15.3016 4.73312 15.6362 4.77282 15.9606 4.714C16.285 4.65519 16.5843 4.50054 16.82 4.27L16.88 4.21C17.0657 4.02405 17.2863 3.87653 17.5291 3.77588C17.7719 3.67523 18.0322 3.62343 18.295 3.62343C18.5578 3.62343 18.8181 3.67523 19.0609 3.77588C19.3037 3.87653 19.5243 4.02405 19.71 4.21C19.896 4.39575 20.0435 4.61632 20.1441 4.85912C20.2448 5.10192 20.2966 5.36217 20.2966 5.625C20.2966 5.88783 20.2448 6.14808 20.1441 6.39088C20.0435 6.63368 19.896 6.85425 19.71 7.04L19.65 7.1C19.4195 7.33568 19.2648 7.63502 19.206 7.95941C19.1472 8.28381 19.1869 8.61838 19.32 8.92V9C19.4468 9.29577 19.6572 9.54802 19.9255 9.72569C20.1938 9.90337 20.5082 9.99872 20.83 10H21C21.5304 10 22.0391 10.2107 22.4142 10.5858C22.7893 10.9609 23 11.4696 23 12C23 12.5304 22.7893 13.0391 22.4142 13.4142C22.0391 13.7893 21.5304 14 21 14H20.91C20.5882 14.0013 20.2738 14.0966 20.0055 14.2743C19.7372 14.452 19.5268 14.7042 19.4 15Z"
-            stroke="currentColor"
-            strokeWidth="2"
-            strokeLinecap="round"
-            strokeLinejoin="round"
-          />
-        </svg>
-      </Link>
-
-      {isOpen && (
-        <div className={styles.dropdown}>
-          {organizations.map((org) => (
-            <button
-              type="button"
-              key={org.id}
-              className={`${styles.dropdownItem} ${
-                org.id === currentOrganization.id ? styles.active : ''
-              }`}
-              onClick={() => {
-                if (org.id !== currentOrganization.id) {
-                  router.push(
-                    urlgen('organizations/[organizationId]/projects', {
-                      organizationId: org.id.toString(),
-                    }),
-                  )
-                }
-                setIsOpen(false)
-              }}
-            >
-              {org.name}
-            </button>
-          ))}
-          <Link href={urlgen('organizations/new')} className={styles.createNew}>
-            Create New Organization
-          </Link>
-        </div>
-      )}
-    </div>
-  )
-}
---FILE---
@@ -1 +0,0 @@
-export * from './OrganizationSwitcher'
---FILE---
@@ -1,52 +0,0 @@
-'use client'
-
-import { type FC, type ReactNode, useState } from 'react'
-import styles from './Tabs.module.css'
-
-interface TabProps {
-  id: string
-  label: string
-  children: ReactNode
-}
-
-export const Tab: FC<TabProps> = ({ children }) => {
-  return <div className={styles.tabContent}>{children}</div>
-}
-
-interface TabsProps {
-  tabs: Array<TabProps>
-  defaultTab?: string
-}
-
-export const Tabs: FC<TabsProps> = ({ tabs, defaultTab }) => {
-  const [activeTab, setActiveTab] = useState(defaultTab || tabs[0]?.id || '')
-
-  return (
-    <div className={styles.tabs}>
-      <div className={styles.tabList}>
-        {tabs.map((tab) => (
-          <button
-            type="button"
-            key={tab.id}
-            className={`${styles.tabTrigger} ${activeTab === tab.id ? styles.active : ''}`}
-            onClick={() => setActiveTab(tab.id)}
-            role="tab"
-            aria-selected={activeTab === tab.id}
-            tabIndex={0}
-            onKeyDown={(e) => {
-              if (e.key === 'Enter' || e.key === ' ') {
-                e.preventDefault()
-                setActiveTab(tab.id)
-              }
-            }}
-          >
-            {tab.label}
-          </button>
-        ))}
-      </div>
-      <div className={styles.tabsContent}>
-        {tabs.find((tab) => tab.id === activeTab)?.children}
-      </div>
-    </div>
-  )
-}
---FILE---
@@ -1 +0,0 @@
-export * from './Tabs'
---FILE---
@@ -1 +0,0 @@
-export * from './OrganizationsPage'
---FILE---
@@ -30,7 +30,7 @@ export async function fetchOrganizationData(
 }
 
 // Server component
-export async function OrganizationData({
+async function OrganizationData({
   installationId,
   owner,
   repo,
---FILE---
@@ -1,4 +1,4 @@
 export { ProjectItem } from './ProjectItem'
-export { EmptyProjectsState } from './EmptyProjectsState'
+
 export { SearchInput } from './SearchInput/SearchInput'
 export { SortDropdown, type SortOption } from './SortDropdown/SortDropdown'
---FILE---
@@ -16,7 +16,7 @@ type ErrorObject = {
   instruction?: string
 }
 
-export type Props = {
+type Props = {
   schema: Schema
   tableGroups?: Record<string, TableGroup>
   errorObjects: ErrorObject[]
---FILE---
@@ -1 +0,0 @@
-export * from './InstallationSelector'
---FILE---
@@ -3,9 +3,9 @@ export const SCHEMA_TAB = {
   EDITOR: 'editor',
 } as const
 
-export type SchemaTabValue = (typeof SCHEMA_TAB)[keyof typeof SCHEMA_TAB]
+type SchemaTabValue = (typeof SCHEMA_TAB)[keyof typeof SCHEMA_TAB]
 
-export interface SchemaTab {
+interface SchemaTab {
   value: SchemaTabValue
   label: string
 }
---FILE---
@@ -1 +0,0 @@
-export * from './langfuse'
---FILE---
@@ -1,11 +0,0 @@
-import { CallbackHandler } from 'langfuse-langchain'
-
-export const langfuseLangchainHandler = new CallbackHandler({
-  publicKey: process.env.LANGFUSE_PUBLIC_KEY,
-  secretKey: process.env.LANGFUSE_SECRET_KEY,
-  baseUrl: process.env.LANGFUSE_BASE_URL || 'https://cloud.langfuse.com',
-  // Setting flushAt to 1 sends events immediately without batching
-  flushAt: 1,
-  // Set environment name for Langfuse to track different environments
-  environment: process.env.NEXT_PUBLIC_ENV_NAME,
-})
---FILE---
@@ -42,38 +42,8 @@
     "frontend/packages/jobs/src/utils/categoryUtils.ts",
     "frontend/packages/jobs/src/utils/schemaUtils.ts",
     "frontend/packages/ui/src/components/Toast/types.ts",
-    "frontend/apps/app/components/AppBar/index.ts",
-    "frontend/apps/app/components/AppBar/AppBar.tsx",
-    "frontend/apps/app/components/BranchDropdown/index.ts",
-    "frontend/apps/app/components/BranchDropdown/BranchDropdown.tsx",
-    "frontend/apps/app/components/DiffCount/DiffCount.tsx",
-    "frontend/apps/app/components/DiffCount/DiffCounts.tsx",
-    "frontend/apps/app/components/ProjectsDropdown/ProjectsDropdown.tsx",
-    "frontend/apps/app/features/migrations/actions/resolveReviewIssue.ts",
-    "frontend/apps/app/features/migrations/utils/calculateScoresServer.ts",
-    "frontend/apps/app/features/migrations/components/RadarChart/RadarChart.tsx",
-    "frontend/apps/app/features/migrations/utils/calculateScores.ts",
-    "frontend/apps/app/features/organizations/components/OrganizationSwitcher/OrganizationSwitcher.tsx",
-    "frontend/apps/app/features/organizations/components/OrganizationSwitcher/index.ts",
-    "frontend/apps/app/features/organizations/components/Tabs/Tabs.tsx",
-    "frontend/apps/app/features/organizations/components/Tabs/index.ts",
-    "frontend/apps/app/features/organizations/pages/OrganizationsPage/index.ts",
-    "frontend/apps/app/features/organizations/actions/createOrganizations.ts",
-    "frontend/apps/app/features/organizations/actions/organizationClientActions.ts",
-    "frontend/apps/app/features/projects/pages/ProjectNewPage/InstallationSelector/index.ts",
-    "frontend/apps/app/features/projects/components/index.ts",
-    "frontend/apps/app/features/projects/components/ProjectItem/OrganizationData.tsx",
-    "frontend/apps/app/features/projects/pages/KnowledgeSuggestionDetailPage/ErdViewer.tsx",
-    "frontend/apps/app/features/schemas/pages/SchemaPage/constants.ts",
-    "frontend/apps/app/lib/index.ts",
-    "frontend/apps/app/lib/langfuse.ts",
     "frontend/apps/docs/components/CopyButton/CopyButton.tsx",
-    "frontend/apps/app/app/(app)/app/organizations/[organizationId]/settings/general/DeleteOrganizationButton.tsx",
-    "frontend/apps/app/app/(app)/app/organizations/[organizationId]/settings/general/index.ts",
-    "frontend/apps/docs/app/docs/sitemap.ts",
-    "frontend/apps/app/app/(app)/app/organizations/[organizationId]/settings/constants.ts",
-    "frontend/apps/app/app/(app)/app/projects/[projectId]/ref/[branchOrCommit]/docs/[...docFilePath]/getDocumentContent.ts",
-    "frontend/apps/app/app/(app)/app/projects/[projectId]/ref/[branchOrCommit]/docs/[...docFilePath]/getProjectRepository.ts"
+    "frontend/apps/docs/app/docs/sitemap.ts"
   ],
 
   // TODO: Review ignoreDependencies configuration later
---FILE---
@@ -1,15 +1,6 @@
 'use server'
 
 import { getOrganizationInfo } from '@liam-hq/github'
-import { OrganizationIcon } from './OrganizationIcon'
-import { ProjectIcon } from './ProjectIcon'
-import styles from './ProjectItem.module.css'
-
-interface OrganizationDataProps {
-  installationId: number
-  owner: string
-  repo: string
-}
 
 // Separating data fetching function as a server action
 export async function fetchOrganizationData(
@@ -28,18 +19,3 @@ export async function fetchOrganizationData(
     return null
   }
 }
-
-// Server component
-async function OrganizationData({
-  installationId,
-  owner,
-  repo,
-}: OrganizationDataProps) {
-  const avatarUrl = await fetchOrganizationData(installationId, owner, repo)
-
-  if (avatarUrl) {
-    return <OrganizationIcon avatarUrl={avatarUrl} owner={owner} />
-  }
-
-  return <ProjectIcon className={styles.projectIcon} />
-}
---FILE---
@@ -2,3 +2,4 @@ export { ProjectItem } from './ProjectItem'
 
 export { SearchInput } from './SearchInput/SearchInput'
 export { SortDropdown, type SortOption } from './SortDropdown/SortDropdown'
+export { EmptyProjectsState } from './EmptyProjectsState/EmptyProjectsState'
---FILE---
@@ -1,6 +1,6 @@
 import { urlgen } from '@/utils/routes'
 import { notFound } from 'next/navigation'
-import { EmptyProjectsState } from '../../components/EmptyProjectsState'
+import { EmptyProjectsState } from '../../components'
 import styles from './ProjectsPage.module.css'
 import { ServerProjectsDataProvider } from './ServerProjectsDataProvider'
 import {
---FILE---
@@ -1 +0,0 @@
-export * from './EmptyProjectsState'

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Code removes unused exports by converting them to internal types, deletes unused files, and updates knip.jsonc ignore list as described in the PR.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Implementation matches description: unused exports removed, unused files deleted, and knip configuration updated to reflect cleaned codebase.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Refactoring successfully removes unused code and updates tooling configuration as intended.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
