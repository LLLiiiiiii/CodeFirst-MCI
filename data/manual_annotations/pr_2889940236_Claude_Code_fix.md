# PR Annotation: 2889940236

## 📊 PR Metadata

- **PR ID:** 2889940236
- **PR Number:** #70
- **Agent:** Claude Code
- **Task Type:** Bug Fix
- **GitHub URL:** https://github.com/rishikanthc/Scriberr/pull/70

## 📈 Code Change Statistics

- **Files Changed:** 6
  - Source files: 6
  - Test files: 0
  - Doc files: 0
  - Config files: 0
- **Lines:** +605 / -327 (total churn: 932)
- **File types:** .ts:4|.svelte:2

---

## 📝 PR Title

```
fix: improve authentication with token refresh and expiry handling
```

## 📄 PR Description (Body)

```
- Add token refresh mechanism to automatically renew tokens before expiry

- Improve error handling for unauthorized API requests

- Add proper redirect to login page when token expires

- Implement client-side token validation on app initialization

- Add consistent session expiration tracking in localStorage

- Create new token refresh API endpoint



🤖 Generated with [Claude Code](https://claude.ai/code)

Co-Authored-By: Claude <noreply@anthropic.com>
```

---

## 📁 Files Changed

src/hooks.server.ts|src/lib/api.ts|src/routes/+layout.svelte|src/routes/api/auth/refresh/+server.ts|src/routes/login/+page.server.ts|src/routes/login/+page.svelte

---

## 🔧 Code Patches (Full Diffs)

@@ -1,160 +1,178 @@
-import type { Handle } from '@sveltejs/kit';
-import { redirect } from '@sveltejs/kit';
-import * as auth from '$lib/server/auth.js';
-import { building } from '$app/environment';
-import { startWorker } from '$lib/server/worker';
-import { setupTranscriptionWorker } from '$lib/server/queue';
-
-const PUBLIC_PATHS = ['/login', '/api/setup', '/api/complete-setup', '/api/auth', '/api/verify', '/api/check-config'];
-const ALLOWED_ORIGINS = [
-    'capacitor://localhost', 
-    'http://localhost:5173',
-    'http://localhost',
-    'http://localhost:*',
-    'http://127.0.0.1:5173',
-    'http://127.0.0.1',
-    'capacitor://127.0.0.1',
-    'http://your-frontend-domain.com'
-];
-
-if (!building) {
-    // startWorker().catch(console.error);
-    await setupTranscriptionWorker().catch(console.error);
-    console.log("STARTED WORKER -->")
-}
-
-const handleAuth: Handle = async ({ event, resolve }) => {
-    console.log('[Hooks] Incoming request:', {
-        path: event.url.pathname,
-        method: event.request.method,
-        origin: event.request.headers.get('origin'),
-        host: event.request.headers.get('host'),
-        referer: event.request.headers.get('referer')
-    });
-
-    // Skip auth check during build time
-    if (building) {
-        console.log('[Hooks] Skipping auth check during build time');
-        return resolve(event);
-    }
-
-    const requestOrigin = event.request.headers.get('origin');
-    console.log('[Hooks] Request origin:', requestOrigin);
-    
-    // Handle CORS
-    let corsHeaders = {};
-    if (requestOrigin) {
-        const isAllowed = ALLOWED_ORIGINS.some(allowed => {
-            if (allowed.includes('*')) {
-                const pattern = new RegExp('^' + allowed.replace('*', '.*') + '$');
-                return pattern.test(requestOrigin);
-            }
-            return allowed === requestOrigin;
-        });
-
-        if (isAllowed) {
-            corsHeaders = {
-                'Access-Control-Allow-Origin': requestOrigin,
-                'Access-Control-Allow-Methods': 'GET, PATCH, POST, PUT, DELETE, OPTIONS',
-                'Access-Control-Allow-Headers': 'Content-Type, Authorization, X-Requested-With',
-                'Access-Control-Allow-Credentials': 'true',
-                'Vary': 'Origin'
-            };
-        }
-    }
-
-    if (event.request.method === 'OPTIONS') {
-        return new Response(null, {
-            status: 204,
-            headers: {
-                ...corsHeaders,
-                'Access-Control-Max-Age': '3600',
-                'Access-Control-Allow-Headers': 'Content-Type, Authorization, X-Requested-With'
-            }
-        });
-    }
-
-    const path = event.url.pathname;
-    const isPublicPath = PUBLIC_PATHS.some((p) => path.startsWith(p));
-    
-    // Check authentication in this order: Bearer token, URL token (for EventSource), Cookie
-    let authenticated = false;
-
-    // 1. Check Bearer token
-    const authHeader = event.request.headers.get('authorization');
-    if (authHeader?.startsWith('Bearer ')) {
-        const token = authHeader.slice(7);
-        try {
-            const { session, user } = await auth.validateSessionToken(token);
-            if (session && user) {
-                event.locals.user = user;
-                event.locals.session = session;
-                authenticated = true;
-            }
-        } catch (error) {
-            console.error('[Hooks] Bearer token validation error:', error);
-        }
-    }
-
-    // 2. Check URL token (for EventSource)
-    if (!authenticated) {
-        const urlToken = event.url.searchParams.get('token');
-        if (urlToken) {
-            console.log('[Hooks] Found URL token, validating...');
-            try {
-                const { session, user } = await auth.validateSessionToken(urlToken);
-                if (session && user) {
-                    event.locals.user = user;
-                    event.locals.session = session;
-                    authenticated = true;
-                    console.log('[Hooks] URL token validated successfully');
-                }
-            } catch (error) {
-                console.error('[Hooks] URL token validation error:', error);
-            }
-        }
-    }
-
-    // 3. Check cookie
-    if (!authenticated) {
-        const sessionToken = event.cookies.get(auth.sessionCookieName);
-        if (sessionToken) {
-            try {
-                const { session, user } = await auth.validateSessionToken(sessionToken);
-                if (session && user) {
-                    event.locals.user = user;
-                    event.locals.session = session;
-                    auth.setSessionTokenCookie(event, sessionToken, session.expiresAt);
-                    authenticated = true;
-                } else if (!isPublicPath) {
-                    auth.deleteSessionTokenCookie(event);
-                }
-            } catch (error) {
-                console.error('[Hooks] Cookie validation error:', error);
-            }
-        }
-    }
-
-    // Handle unauthenticated requests to protected paths
-    if (!authenticated && !isPublicPath) {
-        console.log('[Hooks] Unauthenticated request to protected path:', path);
-        if (path.startsWith('/api/')) {
-            return new Response(JSON.stringify({ error: 'Unauthorized' }), {
-                status: 401,
-                headers: {
-                    ...corsHeaders,
-                    'Content-Type': 'application/json'
-                }
-            });
-        }
-        throw redirect(303, '/login');
-    }
-
-    const response = await resolve(event);
-    Object.entries(corsHeaders).forEach(([key, value]) => {
-        response.headers.set(key, value);
-    });
-    return response;
-};
-
-export const handle: Handle = handleAuth;
+import type { Handle } from '@sveltejs/kit';

+import { redirect } from '@sveltejs/kit';

+import * as auth from '$lib/server/auth.js';

+import { building } from '$app/environment';

+import { startWorker } from '$lib/server/worker';

+import { setupTranscriptionWorker } from '$lib/server/queue';

+

+const PUBLIC_PATHS = ['/login', '/api/setup', '/api/complete-setup', '/api/auth', '/api/verify', '/api/check-config'];

+const ALLOWED_ORIGINS = [

+    'capacitor://localhost', 

+    'http://localhost:5173',

+    'http://localhost',

+    'http://localhost:*',

+    'http://127.0.0.1:5173',

+    'http://127.0.0.1',

+    'capacitor://127.0.0.1',

+    'http://your-frontend-domain.com'

+];

+

+// Static paths that should always show a 401 error for API, not redirect

+const API_PATHS = ['/api/'];

+

+if (!building) {

+    // startWorker().catch(console.error);

+    await setupTranscriptionWorker().catch(console.error);

+    console.log("STARTED WORKER -->")

+}

+

+const handleAuth: Handle = async ({ event, resolve }) => {

+    console.log('[Hooks] Incoming request:', {

+        path: event.url.pathname,

+        method: event.request.method,

+        origin: event.request.headers.get('origin'),

+        host: event.request.headers.get('host'),

+        referer: event.request.headers.get('referer')

+    });

+

+    // Skip auth check during build time

+    if (building) {

+        console.log('[Hooks] Skipping auth check during build time');

+        return resolve(event);

+    }

+

+    const requestOrigin = event.request.headers.get('origin');

+    console.log('[Hooks] Request origin:', requestOrigin);

+    

+    // Handle CORS

+    let corsHeaders = {};

+    if (requestOrigin) {

+        const isAllowed = ALLOWED_ORIGINS.some(allowed => {

+            if (allowed.includes('*')) {

+                const pattern = new RegExp('^' + allowed.replace('*', '.*') + '$');

+                return pattern.test(requestOrigin);

+            }

+            return allowed === requestOrigin;

+        });

+

+        if (isAllowed) {

+            corsHeaders = {

+                'Access-Control-Allow-Origin': requestOrigin,

+                'Access-Control-Allow-Methods': 'GET, PATCH, POST, PUT, DELETE, OPTIONS',

+                'Access-Control-Allow-Headers': 'Content-Type, Authorization, X-Requested-With',

+                'Access-Control-Allow-Credentials': 'true',

+                'Vary': 'Origin'

+            };

+        }

+    }

+

+    if (event.request.method === 'OPTIONS') {

+        return new Response(null, {

+            status: 204,

+            headers: {

+                ...corsHeaders,

+                'Access-Control-Max-Age': '3600',

+                'Access-Control-Allow-Headers': 'Content-Type, Authorization, X-Requested-With'

+            }

+        });

+    }

+

+    const path = event.url.pathname;

+    const isPublicPath = PUBLIC_PATHS.some((p) => path.startsWith(p));

+    const isApiPath = API_PATHS.some((p) => path.startsWith(p));

+    

+    // Check authentication in this order: Bearer token, URL token (for EventSource), Cookie

+    let authenticated = false;

+

+    // 1. Check Bearer token

+    const authHeader = event.request.headers.get('authorization');

+    if (authHeader?.startsWith('Bearer ')) {

+        const token = authHeader.slice(7);

+        try {

+            const { session, user } = await auth.validateSessionToken(token);

+            if (session && user) {

+                event.locals.user = user;

+                event.locals.session = session;

+                authenticated = true;

+            }

+        } catch (error) {

+            console.error('[Hooks] Bearer token validation error:', error);

+        }

+    }

+

+    // 2. Check URL token (for EventSource)

+    if (!authenticated) {

+        const urlToken = event.url.searchParams.get('token');

+        if (urlToken) {

+            console.log('[Hooks] Found URL token, validating...');

+            try {

+                const { session, user } = await auth.validateSessionToken(urlToken);

+                if (session && user) {

+                    event.locals.user = user;

+                    event.locals.session = session;

+                    authenticated = true;

+                    console.log('[Hooks] URL token validated successfully');

+                }

+            } catch (error) {

+                console.error('[Hooks] URL token validation error:', error);

+            }

+        }

+    }

+

+    // 3. Check cookie

+    if (!authenticated) {

+        const sessionToken = event.cookies.get(auth.sessionCookieName);

+        if (sessionToken) {

+            try {

+                const { session, user } = await auth.validateSessionToken(sessionToken);

+                if (session && user) {

+                    event.locals.user = user;

+                    event.locals.session = session;

+                    auth.setSessionTokenCookie(event, sessionToken, session.expiresAt);

+                    authenticated = true;

+                } else if (!isPublicPath) {

+                    auth.deleteSessionTokenCookie(event);

+                }

+            } catch (error) {

+                console.error('[Hooks] Cookie validation error:', error);

+                // Explicitly clear cookie on validation error

+                auth.deleteSessionTokenCookie(event);

+            }

+        }

+    }

+

+    // Handle unauthenticated requests to protected paths

+    if (!authenticated && !isPublicPath) {

+        console.log('[Hooks] Unauthenticated request to protected path:', path);

+        

+        // API requests return 401 Unauthorized

+        if (isApiPath || path.startsWith('/api/')) {

+            return new Response(JSON.stringify({ 

+                error: 'Unauthorized',

+                code: 'AUTH_REQUIRED',

+                message: 'Authentication required'

+            }), {

+                status: 401,

+                headers: {

+                    ...corsHeaders,

+                    'Content-Type': 'application/json'

+                }

+            });

+        }

+        

+        // Non-API requests redirect to login

+        throw redirect(303, '/login');

+    }

+

+    // Continue processing the request

+    const response = await resolve(event);

+    

+    // Add CORS headers to all responses

+    Object.entries(corsHeaders).forEach(([key, value]) => {

+        response.headers.set(key, value);

+    });

+    

+    return response;

+};

+

+export const handle: Handle = handleAuth;
\ No newline at end of file
---FILE---
@@ -1,42 +1,139 @@
-// src/lib/api.ts
-import { Preferences } from '@capacitor/preferences';
-import { authToken, serverUrl } from '$lib/stores/config';
-import { get } from 'svelte/store';
-
-export async function apiFetch(endpoint: string, options: RequestInit = {}) {
-  const baseUrl = get(serverUrl);
-  const token = get(authToken);
-  
-  const url = baseUrl ? `${baseUrl}${endpoint}` : endpoint;
-  const headers = {
-    ...options.headers,
-    'Authorization': token ? `Bearer ${token}` : '',
-  };
-  return fetch(url, {
-    ...options,
-    headers
-  });
-}
-
-// Get the stored server URL
-export async function getServerUrl() {
-    const { value } = await Preferences.get({ key: 'server_url' });
-    if (!value) {
-      return '';
-    } else {
-      return value;
-    }
-}
-
-export async function createEventSource(path: string): Promise<EventSource> {
-    const baseUrl = await getServerUrl();
-    const token = get(authToken);
-    
-    // Ensure path starts with '/'
-    const cleanPath = path.startsWith('/') ? path : '/' + path;
-    
-    // Create URL with auth token
-    const url = `${baseUrl}${cleanPath}?token=${token}`;
-    
-    return new EventSource(url);
-}
+// src/lib/api.ts

+import { Preferences } from '@capacitor/preferences';

+import { authToken, serverUrl, isAuthenticated } from '$lib/stores/config';

+import { get } from 'svelte/store';

+import { browser } from '$app/environment';

+import { goto } from '$app/navigation';

+

+const AUTH_ENDPOINTS = ['/api/auth', '/login'];

+

+// Error indicating authorization failure that needs handling

+export class AuthError extends Error {

+  constructor(message: string) {

+    super(message);

+    this.name = 'AuthError';

+  }

+}

+

+export async function apiFetch(endpoint: string, options: RequestInit = {}) {

+  const baseUrl = get(serverUrl);

+  const token = get(authToken);

+  

+  // Do not add auth headers for auth-related endpoints

+  const isAuthEndpoint = AUTH_ENDPOINTS.some(authPath => endpoint.includes(authPath));

+  

+  const url = baseUrl ? `${baseUrl}${endpoint}` : endpoint;

+  const headers = {

+    ...options.headers,

+    'Authorization': !isAuthEndpoint && token ? `Bearer ${token}` : '',

+  };

+  

+  try {

+    const response = await fetch(url, {

+      ...options,

+      headers

+    });

+    

+    // Handle authentication errors

+    if (response.status === 401 && !isAuthEndpoint) {

+      // Clear authentication state

+      if (browser) {

+        // Clear in-memory token

+        authToken.set('');

+        isAuthenticated.set(false);

+        

+        // Clear from local storage

+        localStorage.removeItem('sessionToken');

+        localStorage.removeItem('sessionExpires');

+        

+        // Navigate to login

+        goto('/login');

+      }

+      

+      throw new AuthError('Authentication failed. Please log in again.');

+    }

+    

+    return response;

+  } catch (error) {

+    // Rethrow AuthError instances

+    if (error instanceof AuthError) {

+      throw error;

+    }

+    

+    // Handle network errors

+    if (error instanceof Error && error.message.includes('fetch')) {

+      console.error('Network error:', error);

+      // Only redirect on client

+      if (browser && !isAuthEndpoint) {

+        goto('/login');

+      }

+      throw new AuthError('Network error. Please check your connection and try again.');

+    }

+    

+    // Rethrow other errors

+    throw error;

+  }

+}

+

+// Get the stored server URL

+export async function getServerUrl() {

+    const { value } = await Preferences.get({ key: 'server_url' });

+    if (!value) {

+      return '';

+    } else {

+      return value;

+    }

+}

+

+export async function createEventSource(path: string): Promise<EventSource> {

+    const baseUrl = await getServerUrl();

+    const token = get(authToken);

+    

+    // Ensure path starts with '/'

+    const cleanPath = path.startsWith('/') ? path : '/' + path;

+    

+    // Create URL with auth token

+    const url = `${baseUrl}${cleanPath}?token=${token}`;

+    

+    return new EventSource(url);

+}

+

+// Check if the token is about to expire and refresh it if needed

+export async function checkAndRefreshToken(): Promise<boolean> {

+  if (!browser) return false;

+  

+  const expiresAtStr = localStorage.getItem('sessionExpires');

+  if (!expiresAtStr) return false;

+  

+  const expiresAt = new Date(expiresAtStr).getTime();

+  const now = Date.now();

+  

+  // If token expires in less than 1 day (86400000 ms), refresh it

+  const shouldRefresh = expiresAt - now < 86400000 && expiresAt > now;

+  

+  if (shouldRefresh) {

+    try {

+      const response = await fetch('/api/auth/refresh', {

+        method: 'POST',

+        headers: {

+          'Authorization': `Bearer ${get(authToken)}`

+        }

+      });

+      

+      if (response.ok) {

+        const data = await response.json();

+        if (data.token) {

+          // Update token in localStorage and stores

+          localStorage.setItem('sessionToken', data.token);

+          localStorage.setItem('sessionExpires', data.expiresAt);

+          authToken.set(data.token);

+          return true;

+        }

+      }

+    } catch (error) {

+      console.error('Failed to refresh token:', error);

+    }

+  }

+  

+  return false;

+}
\ No newline at end of file
---FILE---
@@ -1,37 +1,91 @@
-<!-- src/routes/+layout.svelte -->
-<script lang="ts">
-	import '../app.css';
-	import { onMount } from 'svelte';
-	import { goto } from '$app/navigation';
-	import ConfigWizard from './ConfigWizard.svelte';
-	import { browser } from '$app/environment';
-	import { Preferences } from '@capacitor/preferences';
-	import { apiFetch } from '$lib/api';
-
-	let { children, data } = $props();
-	let check = $state(null);
-
-	onMount(async () => {
-		try {
-			const response = await apiFetch('/api/check-config');
-			if (!response.ok) throw new Error('Failed to complete startup check');
-			check = await response.json();
-			console.log(check);
-		} catch (error) {
-			console.error('Error with check-config api', error);
-		}
-
-		if (browser && window.Capacitor?.isNative) {
-			const { value } = await Preferences.get({ key: 'server_url' });
-			if (!value) {
-				goto('/server-config');
-			}
-		}
-	});
-</script>
-
-{#if !check?.isConfigured}
-	<ConfigWizard />
-{:else}
-	{@render children()}
-{/if}
+<!-- src/routes/+layout.svelte -->

+<script lang="ts">

+	import '../app.css';

+	import { onMount, onDestroy } from 'svelte';

+	import { goto } from '$app/navigation';

+	import ConfigWizard from './ConfigWizard.svelte';

+	import { browser } from '$app/environment';

+	import { Preferences } from '@capacitor/preferences';

+	import { apiFetch, checkAndRefreshToken } from '$lib/api';

+	import { authToken, isAuthenticated } from '$lib/stores/config';

+

+	let { children, data } = $props();

+	let check = $state(null);

+	let tokenRefreshInterval: number | undefined;

+

+	// Initialize auth state from localStorage on mount

+	function initAuthState() {

+		if (browser) {

+			const storedToken = localStorage.getItem('sessionToken');

+			const storedExpires = localStorage.getItem('sessionExpires');

+			

+			if (storedToken && storedExpires) {

+				const expiresAt = new Date(storedExpires).getTime();

+				const now = Date.now();

+				

+				// Check if token is valid (not expired)

+				if (expiresAt > now) {

+					authToken.set(storedToken);

+					isAuthenticated.set(true);

+				} else {

+					// Token is expired, clear it

+					localStorage.removeItem('sessionToken');

+					localStorage.removeItem('sessionExpires');

+					authToken.set('');

+					isAuthenticated.set(false);

+					

+					// Redirect to login if not already there

+					const currentPath = window.location.pathname;

+					if (currentPath !== '/login') {

+						goto('/login');

+					}

+				}

+			} else {

+				// No token found

+				authToken.set('');

+				isAuthenticated.set(false);

+			}

+		}

+	}

+

+	onMount(async () => {

+		// Initialize auth state from localStorage

+		initAuthState();

+		

+		// Setup token refresh interval (check every 5 minutes)

+		if (browser) {

+			tokenRefreshInterval = window.setInterval(() => {

+				checkAndRefreshToken().catch(console.error);

+			}, 300000); // 5 minutes

+		}

+		

+		try {

+			const response = await apiFetch('/api/check-config');

+			if (!response.ok) throw new Error('Failed to complete startup check');

+			check = await response.json();

+			console.log(check);

+		} catch (error) {

+			console.error('Error with check-config api', error);

+		}

+

+		if (browser && window.Capacitor?.isNative) {

+			const { value } = await Preferences.get({ key: 'server_url' });

+			if (!value) {

+				goto('/server-config');

+			}

+		}

+	});

+	

+	onDestroy(() => {

+		// Clear the token refresh interval

+		if (browser && tokenRefreshInterval) {

+			clearInterval(tokenRefreshInterval);

+		}

+	});

+</script>

+

+{#if !check?.isConfigured}

+	<ConfigWizard />

+{:else}

+	{@render children()}

+{/if}
\ No newline at end of file
---FILE---
@@ -0,0 +1,50 @@
+import { json } from '@sveltejs/kit';
+import type { RequestHandler } from './$types';
+import * as auth from '$lib/server/auth';
+
+export const POST: RequestHandler = async ({ request, locals }) => {
+  try {
+    // Get bearer token from the request
+    const authHeader = request.headers.get('authorization');
+    if (!authHeader || !authHeader.startsWith('Bearer ')) {
+      return new Response(JSON.stringify({ error: 'Invalid authentication header' }), {
+        status: 401,
+        headers: { 'Content-Type': 'application/json' }
+      });
+    }
+
+    const token = authHeader.slice(7);
+    
+    // Validate the token and get user information
+    const { session, user } = await auth.validateSessionToken(token);
+    
+    if (!session || !user) {
+      return new Response(JSON.stringify({ error: 'Invalid token' }), {
+        status: 401,
+        headers: { 'Content-Type': 'application/json' }
+      });
+    }
+    
+    // Generate a new token
+    const newToken = auth.generateSessionToken();
+    
+    // Create a new session with this token
+    const newSession = await auth.createSession(newToken, user.id);
+    
+    // Return the new token and expiration time
+    return json({
+      token: newToken,
+      expiresAt: newSession.expiresAt.toISOString(),
+      user: {
+        username: user.username,
+        isAdmin: user.isAdmin
+      }
+    });
+  } catch (error) {
+    console.error('Token refresh error:', error);
+    return new Response(JSON.stringify({ error: 'Internal server error' }), {
+      status: 500,
+      headers: { 'Content-Type': 'application/json' }
+    });
+  }
+};
\ No newline at end of file
---FILE---
@@ -1,27 +1,45 @@
-// routes/login/+page.server.ts
-import type { Actions } from './$types';
-import * as auth from '$lib/server/auth';
-import { fail, redirect } from '@sveltejs/kit';
-
-export const prerender = false;
-
-export const actions: Actions = {
-    default: async (event) => {
-        const data = await event.request.formData();
-        const username = data.get('username');
-        const password = data.get('password');
-
-        if (!username || !password) {
-            return fail(400, { success: false });
-        }
-
-        try {
-            const { token, session, user } = await auth.login(username.toString(), password.toString());
-            auth.setSessionTokenCookie(event, token, session.expiresAt);
-            return { success: true, token, expiresAt: session.expiresAt };
-        } catch (error) {
-            console.error('Login error:', error);
-            return fail(400, { success: false });
-        }
-    }
-};
+// routes/login/+page.server.ts

+import type { Actions } from './$types';

+import * as auth from '$lib/server/auth';

+import { fail, redirect } from '@sveltejs/kit';

+

+export const prerender = false;

+

+export const actions: Actions = {

+    default: async (event) => {

+        const data = await event.request.formData();

+        const username = data.get('username');

+        const password = data.get('password');

+

+        if (!username || !password) {

+            return fail(400, { 

+                success: false, 

+                message: 'Username and password are required' 

+            });

+        }

+

+        try {

+            const { token, session, user } = await auth.login(username.toString(), password.toString());

+            

+            // Set the session cookie

+            auth.setSessionTokenCookie(event, token, session.expiresAt);

+            

+            // Return token and expiration info for client-side storage

+            return { 

+                success: true, 

+                token, 

+                expiresAt: session.expiresAt.toISOString(),

+                user: {

+                    username: user.username,

+                    isAdmin: user.isAdmin

+                }

+            };

+        } catch (error) {

+            console.error('Login error:', error);

+            return fail(400, { 

+                success: false, 

+                message: error instanceof Error ? error.message : 'Authentication failed'

+            });

+        }

+    }

+};
\ No newline at end of file
---FILE---
@@ -1,61 +1,102 @@
-<script lang="ts">
-	import { enhance } from '$app/forms';
-	import { goto } from '$app/navigation';
-	import {
-		Card,
-		CardContent,
-		CardDescription,
-		CardHeader,
-		CardTitle
-	} from '$lib/components/ui/card';
-	import { Label } from '$lib/components/ui/label';
-	import { Input } from '$lib/components/ui/input';
-	import { Button } from '$lib/components/ui/button';
-	import { Alert, AlertDescription } from '$lib/components/ui/alert';
-
-	let error = '';
-
-	function handleSubmit(event: SubmitEvent) {
-		return async ({ result }) => {
-			if (result.type === 'success') {
-				// Store the token in localStorage
-				if (result.data?.token) {
-					localStorage.setItem('sessionToken', result.data.token);
-					if (result.data.expiresAt) {
-						localStorage.setItem('sessionExpires', result.data.expiresAt);
-					}
-				}
-				goto('/');
-			} else {
-				error = 'Invalid credentials';
-			}
-		};
-	}
-</script>
-
-<div class="flex min-h-screen items-center justify-center bg-gray-50 p-4">
-	<Card class="w-full max-w-md">
-		<CardHeader>
-			<CardTitle>Admin Login</CardTitle>
-			<CardDescription>Enter your credentials to access the dashboard</CardDescription>
-		</CardHeader>
-		<CardContent>
-			{#if error}
-				<Alert variant="destructive" class="mb-4">
-					<AlertDescription>{error}</AlertDescription>
-				</Alert>
-			{/if}
-			<form method="POST" use:enhance={handleSubmit} class="space-y-4">
-				<div class="space-y-2">
-					<Label for="username">Username</Label>
-					<Input type="text" id="username" name="username" required />
-				</div>
-				<div class="space-y-2">
-					<Label for="password">Password</Label>
-					<Input type="password" id="password" name="password" required />
-				</div>
-				<Button type="submit" class="w-full">Sign in</Button>
-			</form>
-		</CardContent>
-	</Card>
-</div>
+<script lang="ts">

+	import { enhance } from '$app/forms';

+	import { goto } from '$app/navigation';

+	import {

+		Card,

+		CardContent,

+		CardDescription,

+		CardHeader,

+		CardTitle

+	} from '$lib/components/ui/card';

+	import { Label } from '$lib/components/ui/label';

+	import { Input } from '$lib/components/ui/input';

+	import { Button } from '$lib/components/ui/button';

+	import { Alert, AlertDescription } from '$lib/components/ui/alert';

+	import { authToken, isAuthenticated } from '$lib/stores/config';

+	import { onMount } from 'svelte';

+	import { browser } from '$app/environment';

+

+	let error = '';

+	let isSubmitting = false;

+

+	// Check if user is already authenticated on page load

+	onMount(() => {

+		if (browser) {

+			const storedToken = localStorage.getItem('sessionToken');

+			const storedExpires = localStorage.getItem('sessionExpires');

+			

+			if (storedToken && storedExpires) {

+				const expiresAt = new Date(storedExpires).getTime();

+				const now = Date.now();

+				

+				// If token is valid, redirect to home

+				if (expiresAt > now) {

+					authToken.set(storedToken);

+					isAuthenticated.set(true);

+					goto('/');

+				}

+			}

+		}

+	});

+

+	function handleSubmit(event: SubmitEvent) {

+		isSubmitting = true;

+		

+		return async ({ result }) => {

+			isSubmitting = false;

+			

+			if (result.type === 'success') {

+				// Store the token in localStorage and update auth state

+				if (result.data?.token) {

+					const token = result.data.token;

+					const expiresAt = result.data.expiresAt || 

+						new Date(Date.now() + 30 * 24 * 60 * 60 * 1000).toISOString(); // Default to 30 days

+					

+					// Update localStorage

+					localStorage.setItem('sessionToken', token);

+					localStorage.setItem('sessionExpires', expiresAt);

+					

+					// Update auth state

+					authToken.set(token);

+					isAuthenticated.set(true);

+					

+					// Navigate to home

+					goto('/');

+				} else {

+					error = 'Authentication failed: No token received';

+				}

+			} else {

+				error = result.data?.message || 'Invalid credentials';

+			}

+		};

+	}

+</script>

+

+<div class="flex min-h-screen items-center justify-center bg-gray-50 p-4">

+	<Card class="w-full max-w-md">

+		<CardHeader>

+			<CardTitle>Admin Login</CardTitle>

+			<CardDescription>Enter your credentials to access the dashboard</CardDescription>

+		</CardHeader>

+		<CardContent>

+			{#if error}

+				<Alert variant="destructive" class="mb-4">

+					<AlertDescription>{error}</AlertDescription>

+				</Alert>

+			{/if}

+			<form method="POST" use:enhance={handleSubmit} class="space-y-4">

+				<div class="space-y-2">

+					<Label for="username">Username</Label>

+					<Input type="text" id="username" name="username" required />

+				</div>

+				<div class="space-y-2">

+					<Label for="password">Password</Label>

+					<Input type="password" id="password" name="password" required />

+				</div>

+				<Button type="submit" class="w-full" disabled={isSubmitting}>

+					{isSubmitting ? 'Signing in...' : 'Sign in'}

+				</Button>

+			</form>

+		</CardContent>

+	</Card>

+</div>
\ No newline at end of file

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** All six PR description claims are directly implemented: token refresh mechanism (checkAndRefreshToken function and refresh endpoint), improved 401 error handling (AuthError class), login redirects (goto calls), client-side validation (initAuthState), localStorage expiration tracking, and new refresh API endpoint.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Code changes comprehensively address all PR claims with proper implementation: automatic token refresh before expiry, robust error handling with AuthError, redirects on expiration, initialization validation, localStorage session management, and dedicated refresh endpoint.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both annotators agree the PR description accurately reflects all implemented features with no discrepancies between claims and code changes.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
