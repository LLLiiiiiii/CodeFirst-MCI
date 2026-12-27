# PR Annotation: 3047699666

## 📊 PR Metadata

- **PR ID:** 3047699666
- **PR Number:** #1610
- **Agent:** Claude Code
- **Task Type:** Test
- **GitHub URL:** https://github.com/liam-hq/liam/pull/1610

## 📈 Code Change Statistics

- **Files Changed:** 1
  - Source files: 0
  - Test files: 1
  - Doc files: 0
  - Config files: 0
- **Lines:** +288 / -0 (total churn: 288)
- **File types:** .sql:1

---

## 📝 PR Title

```
✅ Add tests for organization_members RLS policies from PR #1598
```

## 📄 PR Description (Body)

```
## Issue



- Adds test coverage for PR #1598 "Fix infinite recursion in organization_members RLS policy"



## Why is this change needed?



PR #1598 fixed issues with the RLS policies for the organization_members table, introducing a new `is_current_user_org_member` function. This PR adds comprehensive test coverage to ensure those changes work as expected and don't regress in the future.



## What would you like reviewers to focus on?

- The test cases cover all expected behaviors of the RLS policies

- A potential security concern is highlighted in test 5 where any authenticated user can add themselves to an organization without invitation

- Is there any other behavior we should test?



## Testing Verification

Executed the test suite for database policies, ensuring all 8 test cases pass.



## What was done



Added comprehensive test suite for organization_members RLS policies and is_current_user_org_member function to validate the fixes implemented in PR #1598. The tests verify proper access control, membership validation, and highlight a potential security concern.



## Detailed Changes



- Added test file `frontend/packages/db/supabase/tests/database/03-organization_members_rls.test.sql` with 8 test cases:

  1. Verifying `is_current_user_org_member` function returns true for org members

  2. Verifying `is_current_user_org_member` function returns false for non-members

  3. Testing RLS policy: Org members can select other members in their org

  4. Testing RLS policy: Non-members cannot select org members

  5. Testing RLS policy: Non-members can add themselves as new members (potential security issue)

  6. Testing RLS policy: Org members can add another user to their org

  7. Testing RLS policy: Non-members cannot add others to an org they don't belong to

  8. Testing RLS policy: Org members can remove another member from their org



## Additional Notes

The tests identify a potential security issue where any authenticated user can add themselves to an organization without invitation. This is noted with a TODO comment in the test file, but should be addressed in a future PR.



🤖 Generated with [Claude Code](https://claude.ai/code)



Co-Authored-By: Claude <noreply@anthropic.com>
```

---

## 📁 Files Changed

frontend/packages/db/supabase/tests/database/03-organization_members_rls.test.sql

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1,288 @@
+-- Test file for is_current_user_org_member function and RLS policies
+BEGIN;
+
+-- Load the pgtap extension
+SELECT plan(8);
+
+-- Set role to postgres for preparation
+SET ROLE postgres;
+
+-- Create test users
+SELECT tests.create_supabase_user('org_owner@example.com', 'org_owner');
+SELECT tests.create_supabase_user('non_member@example.com', 'non_member');
+SELECT tests.create_supabase_user('other_user@example.com', 'other_user');
+SELECT tests.create_supabase_user('new_member@example.com', 'new_member');
+SELECT tests.create_supabase_user('temp_user@example.com', 'temp_user');
+
+-- Get user IDs and setup test data
+DO $$
+DECLARE
+    v_owner_id uuid;
+    v_other_user_id uuid;
+BEGIN
+    -- Get user IDs
+    SELECT tests.get_supabase_uid('org_owner@example.com') INTO v_owner_id;
+    SELECT tests.get_supabase_uid('other_user@example.com') INTO v_other_user_id;
+
+    -- Create test organization
+    INSERT INTO organizations (id, name)
+    VALUES ('33333333-3333-3333-3333-333333333333', 'Test Org 1')
+    ON CONFLICT DO NOTHING;
+
+    -- Add org_owner to organization
+    INSERT INTO organization_members (id, user_id, organization_id)
+    VALUES (
+        'dddddddd-dddd-dddd-dddd-dddddddddddd',
+        v_owner_id,
+        '33333333-3333-3333-3333-333333333333'
+    )
+    ON CONFLICT DO NOTHING;
+
+    -- Add other_user to organization for delete test
+    INSERT INTO organization_members (id, user_id, organization_id)
+    VALUES (
+        'eeeeeeee-eeee-eeee-eeee-eeeeeeeeeeee',
+        v_other_user_id,
+        '33333333-3333-3333-3333-333333333333'
+    )
+    ON CONFLICT DO NOTHING;
+END $$;
+
+-- Test 1: is_current_user_org_member function returns true for an org member
+DO $$
+DECLARE
+    v_owner_id uuid;
+BEGIN
+    -- Get user ID
+    SELECT tests.get_supabase_uid('org_owner@example.com') INTO v_owner_id;
+
+    -- Set auth context for this test
+    EXECUTE format('SET LOCAL ROLE authenticated; SET LOCAL "request.jwt.claims" = ''{"sub": "%s"}''', v_owner_id);
+END $$;
+
+SELECT ok(
+    is_current_user_org_member('33333333-3333-3333-3333-333333333333'),
+    'is_current_user_org_member returns true for an org member'
+);
+
+-- Reset authentication context
+RESET ROLE;
+
+-- Test 2: is_current_user_org_member function returns false for a non-member
+DO $$
+DECLARE
+    v_non_member_id uuid;
+BEGIN
+    -- Get user ID
+    SELECT tests.get_supabase_uid('non_member@example.com') INTO v_non_member_id;
+
+    -- Set auth context for this test
+    EXECUTE format('SET LOCAL ROLE authenticated; SET LOCAL "request.jwt.claims" = ''{"sub": "%s"}''', v_non_member_id);
+END $$;
+
+SELECT ok(
+    NOT is_current_user_org_member('33333333-3333-3333-3333-333333333333'),
+    'is_current_user_org_member returns false for a non-member'
+);
+
+-- Reset authentication context
+RESET ROLE;
+
+-- Test 3: RLS - Org member can select other members in their org
+DO $$
+DECLARE
+    v_owner_id uuid;
+BEGIN
+    -- Get user ID
+    SELECT tests.get_supabase_uid('org_owner@example.com') INTO v_owner_id;
+
+    -- Set auth context for this test
+    EXECUTE format('SET LOCAL ROLE authenticated; SET LOCAL "request.jwt.claims" = ''{"sub": "%s"}''', v_owner_id);
+END $$;
+
+SELECT ok(
+    EXISTS(
+        SELECT 1 FROM organization_members
+        WHERE organization_id = '33333333-3333-3333-3333-333333333333'
+    ),
+    'Org member can select other members in their org'
+);
+
+-- Reset authentication context
+RESET ROLE;
+
+-- Test 4: RLS - Non-member cannot select org members
+DO $$
+DECLARE
+    v_non_member_id uuid;
+BEGIN
+    -- Get user ID
+    SELECT tests.get_supabase_uid('non_member@example.com') INTO v_non_member_id;
+
+    -- Set auth context for this test
+    EXECUTE format('SET LOCAL ROLE authenticated; SET LOCAL "request.jwt.claims" = ''{"sub": "%s"}''', v_non_member_id);
+END $$;
+
+SELECT ok(
+    NOT EXISTS(
+        SELECT 1 FROM organization_members
+        WHERE organization_id = '33333333-3333-3333-3333-333333333333'
+    ),
+    'Non-member cannot select org members'
+);
+
+-- Reset authentication context
+RESET ROLE;
+
+-- Test 5: RLS - Non-member can add themselves as a new member
+-- TODO: Security concern - This RLS policy allows any authenticated user to add themselves to any organization without invitation.
+-- This could pose a security risk in a production environment. Consider updating the RLS policy to only allow:
+-- 1. Users who have received an invitation via the invitation system
+-- 2. Or users explicitly approved by existing organization members
+-- The current test confirms the existing behavior but the policy itself should be reviewed.
+DO $$
+DECLARE
+    v_non_member_id uuid;
+BEGIN
+    -- Get non-member ID
+    SELECT tests.get_supabase_uid('non_member@example.com') INTO v_non_member_id;
+
+    -- Set auth context for this test
+    EXECUTE format('SET LOCAL ROLE authenticated; SET LOCAL "request.jwt.claims" = ''{"sub": "%s"}''', v_non_member_id);
+
+    -- Try to add non-member to the organization
+    INSERT INTO organization_members (user_id, organization_id)
+    VALUES (v_non_member_id, '33333333-3333-3333-3333-333333333333');
+END $$;
+
+-- Reset authentication context
+RESET ROLE;
+
+-- Check the result
+SELECT ok(
+    EXISTS(
+        SELECT 1 FROM organization_members
+        WHERE user_id = (SELECT tests.get_supabase_uid('non_member@example.com'))
+        AND organization_id = '33333333-3333-3333-3333-333333333333'
+    ),
+    'Non-member can add themselves as a new member'
+);
+
+-- Test 6: RLS - Org member can add another user to their org
+DO $$
+DECLARE
+    v_owner_id uuid;
+    v_new_member_id uuid;
+BEGIN
+    -- Get user IDs
+    SELECT tests.get_supabase_uid('org_owner@example.com') INTO v_owner_id;
+    SELECT tests.get_supabase_uid('new_member@example.com') INTO v_new_member_id;
+
+    -- Set auth context for this test
+    EXECUTE format('SET LOCAL ROLE authenticated; SET LOCAL "request.jwt.claims" = ''{"sub": "%s"}''', v_owner_id);
+
+    -- Try to add new_member to the organization
+    INSERT INTO organization_members (user_id, organization_id)
+    VALUES (v_new_member_id, '33333333-3333-3333-3333-333333333333');
+END $$;
+
+-- Reset authentication context
+RESET ROLE;
+
+-- Check the result
+SELECT ok(
+    EXISTS(
+        SELECT 1 FROM organization_members
+        WHERE user_id = (SELECT tests.get_supabase_uid('new_member@example.com'))
+        AND organization_id = '33333333-3333-3333-3333-333333333333'
+    ),
+    'Org member can add another user to their org'
+);
+
+-- Test 7: RLS - Non-member cannot add others to an org they do not belong to
+DO $$
+DECLARE
+    v_non_member_id uuid;
+    v_temp_user_id uuid;
+BEGIN
+    -- Get user IDs
+    SELECT tests.get_supabase_uid('non_member@example.com') INTO v_non_member_id;
+    SELECT tests.get_supabase_uid('temp_user@example.com') INTO v_temp_user_id;
+
+    -- First ensure non_member is not in the organization (added in test 5)
+    DELETE FROM organization_members
+    WHERE user_id = v_non_member_id
+    AND organization_id = '33333333-3333-3333-3333-333333333333';
+
+    -- Set auth context for this test
+    EXECUTE format('SET LOCAL ROLE authenticated; SET LOCAL "request.jwt.claims" = ''{"sub": "%s"}''', v_non_member_id);
+
+    -- Try to add temp_user to the organization (should fail)
+    BEGIN
+        INSERT INTO organization_members (user_id, organization_id)
+        VALUES (v_temp_user_id, '33333333-3333-3333-3333-333333333333');
+    EXCEPTION
+        WHEN OTHERS THEN
+            -- Expected to fail
+            NULL;
+    END;
+END $$;
+
+-- Reset authentication context
+RESET ROLE;
+
+-- Check the result
+SELECT ok(
+    NOT EXISTS(
+        SELECT 1 FROM organization_members
+        WHERE user_id = (SELECT tests.get_supabase_uid('temp_user@example.com'))
+        AND organization_id = '33333333-3333-3333-3333-333333333333'
+    ),
+    'Non-member cannot add others to an org they do not belong to'
+);
+
+-- Test 8: RLS - Org member can remove another member from their org
+DO $$
+DECLARE
+    v_owner_id uuid;
+    v_other_user_id uuid;
+BEGIN
+    -- Get user IDs
+    SELECT tests.get_supabase_uid('org_owner@example.com') INTO v_owner_id;
+    SELECT tests.get_supabase_uid('other_user@example.com') INTO v_other_user_id;
+
+    -- Ensure other_user is in the organization
+    INSERT INTO organization_members (id, user_id, organization_id)
+    VALUES (
+        'ffffffff-ffff-ffff-ffff-ffffffffffff',
+        v_other_user_id,
+        '33333333-3333-3333-3333-333333333333'
+    )
+    ON CONFLICT DO NOTHING;
+
+    -- Set auth context for this test
+    EXECUTE format('SET LOCAL ROLE authenticated; SET LOCAL "request.jwt.claims" = ''{"sub": "%s"}''', v_owner_id);
+
+    -- Delete the other user from the organization
+    DELETE FROM organization_members
+    WHERE user_id = v_other_user_id
+    AND organization_id = '33333333-3333-3333-3333-333333333333';
+END $$;
+
+-- Reset authentication context
+RESET ROLE;
+
+-- Check the result
+SELECT ok(
+    NOT EXISTS(
+        SELECT 1 FROM organization_members
+        WHERE user_id = (SELECT tests.get_supabase_uid('other_user@example.com'))
+        AND organization_id = '33333333-3333-3333-3333-333333333333'
+    ),
+    'Org member can remove another member from their org'
+);
+
+-- Finish the tests and print a diagnostic count
+SELECT * FROM finish();
+
+ROLLBACK;
\ No newline at end of file

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The PR description accurately states it adds 8 test cases for organization_members RLS policies, and the code contains exactly those 8 tests with matching functionality and the security concern noted in test 5.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The description precisely matches the implementation - all 8 test cases are present, cover the stated scenarios, and the security concern in test 5 is documented in both the description and code comments.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR description accurately reflects the code changes with all 8 test cases implemented as described, including the security concern documentation.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
