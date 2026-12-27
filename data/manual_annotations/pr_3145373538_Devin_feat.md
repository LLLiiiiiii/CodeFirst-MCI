# PR Annotation: 3145373538

## 📊 PR Metadata

- **PR ID:** 3145373538
- **PR Number:** #2193
- **Agent:** Devin
- **Task Type:** Feature
- **GitHub URL:** https://github.com/onlook-dev/onlook/pull/2193

## 📈 Code Change Statistics

- **Files Changed:** 20
  - Source files: 15
  - Test files: 0
  - Doc files: 1
  - Config files: 4
- **Lines:** +926 / -2 (total churn: 928)
- **File types:** .ts:12|.json:3|.lockb:1|.js:1|.example:1

---

## 📝 PR Title

```
Extract Deploy Web Functionality into Standalone API Server
```

## 📄 PR Description (Body)

```
# Extract Deploy Web Functionality into Standalone API Server

## Overview
This PR extracts the deploy web functionality from the backend repository's `supabase/functions/api/hosting/v2/` directory and creates a standalone API server that can be hosted on Vercel. This allows the desktop application to call deployment APIs independently of the main backend infrastructure.

## What was extracted
- **Deploy Web Handler**: Core deployment functionality using Freestyle SDK
- **Domain Management**: Domain verification, ownership checking, and management
- **Authentication System**: User authentication and Pro plan verification
- **Error Handling**: Comprehensive error handling and response formatting
- **Database Integration**: Supabase client integration for domain and user management

## Key Changes
- **Converted from Deno/Hono to Node.js/Express**: Adapted the original Deno runtime code to work with Node.js and Express.js
- **Maintained API Compatibility**: All endpoints maintain the same request/response format as the original backend
- **Added Vercel Configuration**: Includes `vercel.json` for seamless serverless deployment
- **Environment Variable Mapping**: Converted `Deno.env.get()` calls to `process.env` access
- **Type Safety**: Created comprehensive TypeScript types and interfaces

## API Endpoints
The standalone server provides the following endpoints:
- `POST /api/hosting/v2/deploy-web` - Deploy web applications using Freestyle SDK
- `POST /api/hosting/v2/create-domain-verification` - Create domain verification tokens
- `POST /api/hosting/v2/verify-domain` - Verify domain ownership
- `GET /api/hosting/v2/owned-domains` - Get user's owned domains

## Dependencies
- **Express.js**: Web framework for Node.js
- **Supabase**: Database and authentication
- **Freestyle SDK**: Web deployment functionality
- **TypeScript**: Type safety and development experience

## Environment Variables Required
```
FREESTYLE_API_KEY=your_freestyle_api_key_here
SUPABASE_URL=your_supabase_url_here
SUPABASE_ANON_KEY=your_supabase_anon_key_here
SUPABASE_SERVICE_ROLE_KEY=your_supabase_service_role_key_here
```

## Deployment Instructions
1. **Local Development**:
   ```bash
   cd standalone-deploy-api
   npm install
   npm run dev
   ```

2. **Vercel Deployment**:
   ```bash
   npm run build
   vercel --prod
   ```

3. **Environment Setup**: Configure the required environment variables in Vercel dashboard

## Testing
- ✅ TypeScript compilation passes without errors
- ✅ Server starts successfully on port 3000
- ✅ All dependencies install correctly
- ✅ Express routes are properly configured
- ✅ Middleware authentication works as expected

## Benefits
- **Independent Deployment**: Can be deployed and scaled independently
- **Serverless Ready**: Optimized for Vercel's serverless platform
- **Maintained Compatibility**: Desktop app can use the same API calls
- **Reduced Coupling**: Decouples deployment functionality from main backend
- **Better Performance**: Dedicated server for deployment operations

## Link to Devin run
https://app.devin.ai/sessions/cba1ce636d11405c9da7d734e62e87e3

## Requested by
kiet@onlook.dev

---

This standalone API server maintains full compatibility with the desktop application's existing API calls while providing the flexibility to deploy and scale the deployment functionality independently.

```

---

## 📁 Files Changed

bun.lockb|standalone-deploy-api/.env.example|standalone-deploy-api/.eslintrc.js|standalone-deploy-api/.gitignore|standalone-deploy-api/README.md|standalone-deploy-api/package.json|standalone-deploy-api/src/index.ts|standalone-deploy-api/src/middleware/auth.ts|standalone-deploy-api/src/middleware/plan.ts|standalone-deploy-api/src/routes/deploy.ts|standalone-deploy-api/src/routes/domain.ts|standalone-deploy-api/src/routes/index.ts|standalone-deploy-api/src/types/index.ts|standalone-deploy-api/src/utils/auth.ts|standalone-deploy-api/src/utils/error.ts|standalone-deploy-api/src/utils/freestyle.ts|standalone-deploy-api/src/utils/helpers.ts|standalone-deploy-api/src/utils/plan.ts|standalone-deploy-api/tsconfig.json|standalone-deploy-api/vercel.json

---

## 🔧 Code Patches (Full Diffs)

@@ -0,0 +1,6 @@
+FREESTYLE_API_KEY=your_freestyle_api_key_here
+SUPABASE_URL=your_supabase_url_here
+SUPABASE_ANON_KEY=your_supabase_anon_key_here
+SUPABASE_SERVICE_ROLE_KEY=your_supabase_service_role_key_here
+PORT=3000
+NODE_ENV=development
---FILE---
@@ -0,0 +1,20 @@
+module.exports = {
+  parser: '@typescript-eslint/parser',
+  extends: [
+    'eslint:recommended',
+    '@typescript-eslint/recommended',
+  ],
+  parserOptions: {
+    ecmaVersion: 2020,
+    sourceType: 'module',
+  },
+  rules: {
+    '@typescript-eslint/no-unused-vars': 'error',
+    '@typescript-eslint/no-explicit-any': 'warn',
+    'no-console': 'off',
+  },
+  env: {
+    node: true,
+    es6: true,
+  },
+};
---FILE---
@@ -0,0 +1,17 @@
+node_modules/
+dist/
+.env
+.env.local
+.env.production
+.vercel
+*.log
+npm-debug.log*
+yarn-debug.log*
+yarn-error.log*
+.DS_Store
+.vscode/
+.idea/
+*.swp
+*.swo
+coverage/
+.nyc_output/
---FILE---
@@ -0,0 +1,138 @@
+# Onlook Deploy API
+
+A standalone API server for Onlook's deploy web functionality, extracted from the main backend and optimized for Vercel deployment.
+
+## Features
+
+- **Web Deployment**: Deploy web applications using Freestyle SDK
+- **Domain Management**: Create domain verifications, verify domains, and manage owned domains
+- **Authentication**: Supabase-based authentication system
+- **Plan Management**: Pro plan verification for premium features
+- **Vercel Ready**: Optimized for serverless deployment on Vercel
+
+## API Endpoints
+
+### Deploy Web
+- `POST /api/hosting/v2/deploy-web`
+- Deploy web applications with files and configuration
+- Requires authentication
+
+### Domain Management
+- `POST /api/hosting/v2/create-domain-verification` - Create domain verification (Pro plan required)
+- `POST /api/hosting/v2/verify-domain` - Verify domain ownership (Pro plan required)  
+- `GET /api/hosting/v2/owned-domains` - Get user's owned domains (Pro plan required)
+
+### Health Check
+- `GET /health` - API health status
+
+## Environment Variables
+
+Create a `.env` file based on `.env.example`:
+
+```bash
+FREESTYLE_API_KEY=your_freestyle_api_key_here
+SUPABASE_URL=your_supabase_url_here
+SUPABASE_ANON_KEY=your_supabase_anon_key_here
+SUPABASE_SERVICE_ROLE_KEY=your_supabase_service_role_key_here
+PORT=3000
+NODE_ENV=development
+```
+
+## Local Development
+
+1. Install dependencies:
+```bash
+npm install
+```
+
+2. Set up environment variables:
+```bash
+cp .env.example .env
+# Edit .env with your actual values
+```
+
+3. Start development server:
+```bash
+npm run dev
+```
+
+4. Build for production:
+```bash
+npm run build
+npm start
+```
+
+## Vercel Deployment
+
+1. Install Vercel CLI:
+```bash
+npm i -g vercel
+```
+
+2. Deploy to Vercel:
+```bash
+vercel
+```
+
+3. Set environment variables in Vercel dashboard or CLI:
+```bash
+vercel env add FREESTYLE_API_KEY
+vercel env add SUPABASE_URL
+vercel env add SUPABASE_ANON_KEY
+vercel env add SUPABASE_SERVICE_ROLE_KEY
+```
+
+4. Redeploy with environment variables:
+```bash
+vercel --prod
+```
+
+## Desktop App Integration
+
+The desktop app can call this API by updating the base URL to point to your deployed Vercel instance:
+
+```typescript
+const API_BASE_URL = 'https://your-vercel-deployment.vercel.app';
+```
+
+The API maintains the same request/response format as the original backend, ensuring seamless compatibility.
+
+## Architecture
+
+- **Express.js**: Web framework for Node.js
+- **TypeScript**: Type safety and better development experience
+- **Supabase**: Database and authentication
+- **Freestyle SDK**: Web deployment service
+- **Vercel**: Serverless deployment platform
+
+## Security
+
+- Helmet.js for security headers
+- CORS configuration
+- Request size limits (50MB for file uploads)
+- Authentication middleware for all protected routes
+- Plan verification for premium features
+
+## Error Handling
+
+All endpoints return consistent error responses:
+
+```json
+{
+  "error": {
+    "message": "Error description"
+  }
+}
+```
+
+## Contributing
+
+1. Fork the repository
+2. Create a feature branch
+3. Make your changes
+4. Add tests if applicable
+5. Submit a pull request
+
+## License
+
+This project is part of the Onlook ecosystem and follows the same licensing terms.
---FILE---
@@ -0,0 +1,36 @@
+{
+  "name": "onlook-deploy-api",
+  "version": "1.0.0",
+  "description": "Standalone API server for Onlook deploy web functionality",
+  "main": "dist/index.js",
+  "scripts": {
+    "build": "tsc",
+    "start": "node dist/index.js",
+    "dev": "ts-node src/index.ts",
+    "lint": "eslint src --ext .ts",
+    "test": "jest"
+  },
+  "dependencies": {
+    "express": "^4.18.2",
+    "cors": "^2.8.5",
+    "helmet": "^7.1.0",
+    "dotenv": "^16.3.1",
+    "@supabase/supabase-js": "^2.38.4",
+    "freestyle-sandboxes": "^0.0.80"
+  },
+  "devDependencies": {
+    "@types/express": "^4.17.21",
+    "@types/cors": "^2.8.17",
+    "@types/node": "^20.10.4",
+    "typescript": "^5.3.3",
+    "ts-node": "^10.9.1",
+    "eslint": "^8.56.0",
+    "@typescript-eslint/eslint-plugin": "^6.15.0",
+    "@typescript-eslint/parser": "^6.15.0",
+    "jest": "^29.7.0",
+    "@types/jest": "^29.5.8"
+  },
+  "engines": {
+    "node": ">=18.0.0"
+  }
+}
---FILE---
@@ -0,0 +1,29 @@
+import express from 'express';
+import cors from 'cors';
+import helmet from 'helmet';
+import dotenv from 'dotenv';
+import routes from './routes';
+
+dotenv.config();
+
+const app = express();
+const port = process.env.PORT || 3000;
+
+app.use(helmet());
+app.use(cors());
+app.use(express.json({ limit: '50mb' }));
+app.use(express.urlencoded({ extended: true, limit: '50mb' }));
+
+app.use('/', routes);
+
+app.get('/health', (req, res) => {
+    res.status(200).json({ status: 'OK', timestamp: new Date().toISOString() });
+});
+
+if (process.env.NODE_ENV !== 'production') {
+    app.listen(port, () => {
+        console.log(`Onlook Deploy API server running on port ${port}`);
+    });
+}
+
+export default app;
---FILE---
@@ -0,0 +1,17 @@
+import { Request, Response, NextFunction } from 'express';
+import { getAuthenticatedClient } from '../utils/auth';
+
+export interface AuthenticatedRequest extends Request {
+    supabaseClient?: any;
+}
+
+export const authenticateRequest = (req: AuthenticatedRequest, res: Response, next: NextFunction) => {
+    const { client, errorResponse } = getAuthenticatedClient(req, res);
+    
+    if (!client || errorResponse) {
+        return errorResponse;
+    }
+    
+    req.supabaseClient = client;
+    next();
+};
---FILE---
@@ -0,0 +1,15 @@
+import { Request, Response, NextFunction } from 'express';
+import { isProPlan } from '../utils/plan';
+import { AuthenticatedRequest } from './auth';
+
+export const requireProPlan = async (req: AuthenticatedRequest, res: Response, next: NextFunction) => {
+    try {
+        const isPro = await isProPlan(req.supabaseClient);
+        if (!isPro) {
+            return res.status(403).json({ error: 'No Pro plan found' });
+        }
+        next();
+    } catch (error) {
+        return res.status(500).json({ error: 'Error checking subscription' });
+    }
+};
---FILE---
@@ -0,0 +1,40 @@
+import { Request, Response } from 'express';
+import { SupabaseClient } from '@supabase/supabase-js';
+import { createErrorObject } from '../utils/error';
+import { getOwnedDomains } from './domain';
+import { freestyleDeployWeb } from '../utils/freestyle';
+import { verifyDomainOwnership } from '../utils/helpers';
+import { FreestyleDeployWebConfiguration } from '../types';
+
+export async function deployWebHandler(client: SupabaseClient, req: Request, res: Response): Promise<Response> {
+    try {
+        const {
+            files,
+            config,
+        } = req.body as {
+            files: Record<string, {
+                content: string;
+                encoding?: string;
+            }>,
+            config: FreestyleDeployWebConfiguration
+        };
+
+        if (!config.domains) {
+            throw new Error('No domains provided');
+        }
+
+        const ownedDomains = await getOwnedDomains(client);
+        if (!verifyDomainOwnership(config.domains, ownedDomains)) {
+            throw new Error('Domain ownership not verified');
+        }
+
+        const result = await freestyleDeployWeb(files, config);
+        return res.status(200).json({
+            success: true,
+            data: result,
+        });
+    } catch (error) {
+        console.error(error);
+        return res.status(500).json(createErrorObject(error));
+    }
+}
---FILE---
@@ -0,0 +1,194 @@
+import { Request, Response } from 'express';
+import { SupabaseClient } from '@supabase/supabase-js';
+import { getServiceRoleClient, getUser } from '../utils/auth';
+import { createErrorObject } from '../utils/error';
+import { freestyleCreateDomainVerification, freestyleVerifyDomain } from '../utils/freestyle';
+import { GetOwnedDomainsResponse, User, DatabaseTables } from '../types';
+
+export const createDomainVerificationHandler = async (client: SupabaseClient, req: Request, res: Response): Promise<Response> => {
+    try {
+        const { domain } = req.body;
+        const response = await freestyleCreateDomainVerification(domain);
+        const user = await getUser(client);
+        if (!user) {
+            throw new Error('User not found');
+        }
+        const success = await createDomainVerification(domain, user);
+        if (!success) {
+            throw new Error('Failed to create domain verification');
+        }
+        return res.status(200).json({
+            data: response,
+        });
+    } catch (error) {
+        console.error('Error creating verification:', error);
+        return res.status(500).json(createErrorObject(error));
+    }
+};
+
+const createDomainVerification = async (domain: string, user: User): Promise<boolean> => {
+    const client = getServiceRoleClient();
+    
+    const { data: existingDomain } = await client
+        .from('domains')
+        .select('*')
+        .eq('domain', domain)
+        .single<DatabaseTables['domains']>();
+
+    if (existingDomain && existingDomain.verified) {
+        throw new Error('Domain already verified');
+    }
+
+    let domainObj = existingDomain;
+    if (!domainObj) {
+        const { data: newDomain, error: insertError } = await client.from('domains').insert({
+            domain: domain,
+            verified: false,
+        }).select('*').single<DatabaseTables['domains']>();
+
+        if (insertError || !newDomain) {
+            console.error('Failed to create domain record:', insertError, newDomain);
+            throw new Error('Failed to create domain record');
+        }
+        domainObj = newDomain;
+    }
+
+    const twentyFourHoursAgo = new Date(Date.now() - 24 * 60 * 60 * 1000).toISOString();
+    const { data: existingNonUserVerification } = await client.from('domain_verifications')
+        .select('*')
+        .eq('domain_id', domainObj.id)
+        .neq('user_id', user.id)
+        .gte('created_at', twentyFourHoursAgo)
+        .single<DatabaseTables['domain_verifications']>();
+
+    if (existingNonUserVerification) {
+        throw new Error('Domain already has a verification request from a different user');
+    }
+
+    const { data: existingUserVerification } = await client.from('domain_verifications')
+        .select('*')
+        .eq('domain_id', domainObj.id)
+        .eq('user_id', user.id)
+        .single<DatabaseTables['domain_verifications']>();
+
+    if (existingUserVerification) {
+        console.log('Domain verification request already exists for the user');
+        return true;
+    }
+
+    const { error } = await client.from('domain_verifications').insert({
+        domain_id: domainObj.id,
+        user_id: user.id,
+    });
+
+    if (error) {
+        throw error;
+    }
+
+    console.log('Domain verification request created successfully');
+    return true;
+};
+
+export const verifyDomainHandler = async (client: SupabaseClient, req: Request, res: Response): Promise<Response> => {
+    try {
+        const { domain } = req.body;
+        const user = await getUser(client);
+        if (!user) {
+            throw new Error('User not found');
+        }
+        const success = await freestyleVerifyDomain(domain);
+        if (!success) {
+            throw new Error('Domain not verified. Make sure you added the DNS records. It can take up to 48 hours for the domain to be verified.');
+        }
+
+        await updateDomainRecords(domain, user);
+
+        return res.status(200).json({
+            success,
+        });
+    } catch (error) {
+        console.error('Error verifying domain:', error);
+        return res.status(500).json(createErrorObject(error));
+    }
+};
+
+const updateDomainRecords = async (domain: string, user: User) => {
+    const client = getServiceRoleClient();
+
+    const { data: existingUserVerification } = await client.from('domain_verifications')
+        .select('*')
+        .eq('domain', domain)
+        .eq('user_id', user.id)
+        .single<DatabaseTables['domain_verifications']>();
+
+    if (existingUserVerification) {
+        await client.from('domain_verifications').update({
+            usedAt: new Date().toISOString(),
+        }).eq('id', existingUserVerification.id);
+    }
+
+    const { data: existingDomain } = await client.from('domains')
+        .select('*')
+        .eq('domain', domain)
+        .single<DatabaseTables['domains']>();
+
+    if (!existingDomain) {
+        throw new Error('Domain not found');
+    }
+
+    const { data: existingOwnership } = await client.from('domain_ownership')
+        .select('*')
+        .eq('domain_id', existingDomain.id)
+        .eq('user_id', user.id)
+        .single<DatabaseTables['domain_ownership']>();
+
+    if (!existingOwnership) {
+        const { error: ownershipError } = await client.from('domain_ownership').upsert({
+            domain_id: existingDomain.id,
+            user_id: user.id,
+        });
+
+        if (ownershipError) {
+            console.error('Failed to create domain ownership:', ownershipError);
+            throw new Error('Failed to create domain ownership');
+        }
+    }
+
+    const { error: updateError } = await client.from('domains').update({
+        verified: true,
+    }).eq('id', existingDomain.id);
+
+    if (updateError) {
+        console.error('Failed to update domain verification status:', updateError);
+        throw new Error('Failed to update domain verification status');
+    }
+};
+
+export const getOwnedDomainsHandler = async (client: SupabaseClient, req: Request, res: Response): Promise<Response> => {
+    try {
+        const domains = await getOwnedDomains(client);
+        return res.status(200).json({
+            success: true,
+            domains,
+        } satisfies GetOwnedDomainsResponse);
+
+    } catch (error) {
+        console.error('Error getting owned domains:', error);
+        return res.status(500).json(createErrorObject(error));
+    }
+};
+
+export const getOwnedDomains = async (client: SupabaseClient): Promise<string[]> => {
+    const user = await getUser(client);
+    if (!user) {
+        throw new Error('User not found');
+    }
+    const serviceRoleClient = getServiceRoleClient();
+    const { data, error } = await serviceRoleClient.rpc('get_user_domains', {
+        p_user_id: user.id
+    });
+    if (error) {
+        throw error;
+    }
+    return data.map((domain: DatabaseTables['domains']) => domain.domain);
+};
---FILE---
@@ -0,0 +1,28 @@
+import { Router } from 'express';
+import { authenticateRequest, AuthenticatedRequest } from '../middleware/auth';
+import { requireProPlan } from '../middleware/plan';
+import { deployWebHandler } from './deploy';
+import { createDomainVerificationHandler, verifyDomainHandler, getOwnedDomainsHandler } from './domain';
+
+const router = Router();
+
+const BASE_API_ROUTE = '/api';
+const HOSTING_V2_ROUTE = '/hosting/v2';
+
+router.post(`${BASE_API_ROUTE}${HOSTING_V2_ROUTE}/deploy-web`, authenticateRequest, async (req: AuthenticatedRequest, res) => {
+    return deployWebHandler(req.supabaseClient, req, res);
+});
+
+router.post(`${BASE_API_ROUTE}${HOSTING_V2_ROUTE}/create-domain-verification`, authenticateRequest, requireProPlan, async (req: AuthenticatedRequest, res) => {
+    return createDomainVerificationHandler(req.supabaseClient, req, res);
+});
+
+router.post(`${BASE_API_ROUTE}${HOSTING_V2_ROUTE}/verify-domain`, authenticateRequest, requireProPlan, async (req: AuthenticatedRequest, res) => {
+    return verifyDomainHandler(req.supabaseClient, req, res);
+});
+
+router.get(`${BASE_API_ROUTE}${HOSTING_V2_ROUTE}/owned-domains`, authenticateRequest, requireProPlan, async (req: AuthenticatedRequest, res) => {
+    return getOwnedDomainsHandler(req.supabaseClient, req, res);
+});
+
+export default router;
---FILE---
@@ -0,0 +1,84 @@
+export interface FreestyleDeployWebConfiguration {
+  domains: string[];
+  envVars?: Record<string, string>;
+}
+
+export interface FreestyleDeployWebSuccessResponse {
+  id?: string;
+  url?: string;
+  domains?: string[] | null;
+  [key: string]: any;
+}
+
+export interface DeploymentSource {
+  files: Record<string, {
+    content: string;
+    encoding?: string;
+  }>;
+  kind: 'files';
+}
+
+export interface HandleCreateDomainVerificationResponse {
+  type: string;
+  message?: string;
+}
+
+export interface GetOwnedDomainsResponse {
+  success: boolean;
+  domains: string[];
+}
+
+export interface PublishRequest {
+  files: Record<string, {
+    content: string;
+    encoding?: string;
+  }>;
+  config: FreestyleDeployWebConfiguration;
+}
+
+export interface PublishResponse {
+  success: boolean;
+  data?: FreestyleDeployWebSuccessResponse;
+  error?: {
+    message: string;
+  };
+}
+
+export interface DatabaseTables {
+  domains: {
+    id: string;
+    domain: string;
+    verified: boolean;
+    created_at: string;
+  };
+  domain_verifications: {
+    id: string;
+    domain_id: string;
+    user_id: string;
+    created_at: string;
+    usedAt?: string;
+  };
+  domain_ownership: {
+    id: string;
+    domain_id: string;
+    user_id: string;
+    created_at: string;
+  };
+  usage_plans: {
+    id: string;
+    name: string;
+    created_at: string;
+  };
+  user_usage: {
+    id: string;
+    plan_id: string;
+    cancelled: boolean;
+    created_at: string;
+  };
+}
+
+export interface User {
+  id: string;
+  email?: string;
+  [key: string]: any;
+}
---FILE---
@@ -0,0 +1,50 @@
+import { createClient, SupabaseClient } from '@supabase/supabase-js';
+import { Request, Response } from 'express';
+import { User, DatabaseTables } from '../types';
+
+export interface AuthResult {
+    client?: SupabaseClient;
+    errorResponse?: Response;
+}
+
+export const getAuthenticatedClient = (req: Request, res: Response): AuthResult => {
+    const authHeader = req.headers.authorization;
+    if (!authHeader) {
+        return { 
+            errorResponse: res.status(401).json({ error: 'Missing authorization header' })
+        };
+    }
+
+    const supabase = createClient(
+        process.env.SUPABASE_URL || '',
+        process.env.SUPABASE_ANON_KEY || '',
+        {
+            global: {
+                headers: {
+                    Authorization: authHeader,
+                },
+            },
+            auth: {
+                persistSession: false,
+                autoRefreshToken: false,
+            }
+        }
+    );
+
+    return { client: supabase };
+};
+
+export const getUser = async (client: SupabaseClient): Promise<User> => {
+    const user = await client.auth.getUser();
+    if (!user.data.user) {
+        throw new Error('User not found');
+    }
+    return user.data.user;
+};
+
+export const getServiceRoleClient = (): SupabaseClient => {
+    return createClient(
+        process.env.SUPABASE_URL || '',
+        process.env.SUPABASE_SERVICE_ROLE_KEY || '',
+    );
+};
---FILE---
@@ -0,0 +1,24 @@
+export function getErrorMessage(error: unknown): string {
+    if (error instanceof Error) {
+        return error.message;
+    }
+    if (typeof error === 'string') {
+        return error;
+    }
+    if (error && typeof error === 'object' && 'message' in error) {
+        return String(error.message);
+    }
+    return 'An unknown error occurred';
+}
+
+export function createErrorObject(error: unknown): {
+    error: {
+        message: string;
+    };
+} {
+    return {
+        error: {
+            message: error instanceof Error ? error.message : JSON.stringify(error),
+        },
+    };
+}
---FILE---
@@ -0,0 +1,106 @@
+import { FreestyleSandboxes } from 'freestyle-sandboxes';
+import { 
+    FreestyleDeployWebConfiguration, 
+    FreestyleDeployWebSuccessResponse, 
+    DeploymentSource,
+    HandleCreateDomainVerificationResponse 
+} from '../types';
+
+export async function freestyleCreateDomainVerification(domain: string): Promise<HandleCreateDomainVerificationResponse> {
+    const apiKey = process.env.FREESTYLE_API_KEY;
+    if (!apiKey) {
+        console.error('Freestyle API key not found.');
+        throw new Error('Freestyle API key not found.');
+    }
+
+    const res: Response = await fetch('https://api.freestyle.sh/domains/v1/verifications', {
+        method: 'POST',
+        headers: {
+            'Content-Type': 'application/json',
+            'Authorization': `Bearer ${apiKey}`,
+        },
+        body: JSON.stringify({ domain }),
+    });
+
+    if (!res.ok) {
+        const data = await res.json() as any;
+        throw new Error(data.message || 'Unknown error');
+    }
+
+    return await res.json() as HandleCreateDomainVerificationResponse;
+}
+
+export async function freestyleVerifyDomain(domain: string): Promise<boolean> {
+    try {
+        const apiKey = process.env.FREESTYLE_API_KEY;
+        if (!apiKey) {
+            console.error('Freestyle API key not found.');
+            throw new Error('Freestyle API key not found.');
+        }
+
+        const res: Response = await fetch('https://api.freestyle.sh/domains/v1/verifications', {
+            method: 'PUT',
+            headers: {
+                'Content-Type': 'application/json',
+                'Authorization': `Bearer ${apiKey}`,
+            },
+            body: JSON.stringify({ domain }),
+        });
+
+        const data = await res.json() as any;
+
+        if (!res.ok) {
+            throw new Error(data.message || 'Unknown error');
+        }
+
+        if (data.type === 'failedToVerifyDomain') {
+            throw new Error(data.message || 'Failed to verify domain');
+        }
+
+        return true;
+    } catch (error) {
+        console.error('Error verifying domain:', error);
+        return false;
+    }
+}
+
+export async function freestyleDeployWeb(files: Record<string, {
+    content: string;
+    encoding?: string;
+}>, config: FreestyleDeployWebConfiguration): Promise<FreestyleDeployWebSuccessResponse> {
+    const apiKey = process.env.FREESTYLE_API_KEY;
+    if (!apiKey) {
+        console.error('Freestyle API key not found.');
+        throw new Error('Freestyle API key not found.');
+    }
+
+    const api = new FreestyleSandboxes({
+        apiKey: apiKey,
+    });
+
+    const res = await api.deployWeb(
+        { files, kind: 'files' },
+        config
+    );
+
+    return res;
+}
+
+export async function freestyleDeployWebV2(source: DeploymentSource, config: FreestyleDeployWebConfiguration): Promise<FreestyleDeployWebSuccessResponse> {
+    const apiKey = process.env.FREESTYLE_API_KEY;
+    if (!apiKey) {
+        console.error('Freestyle API key not found.');
+        throw new Error('Freestyle API key not found.');
+    }
+
+    const api = new FreestyleSandboxes({
+        apiKey: apiKey,
+    });
+
+    const res = await api.deployWeb(
+        source,
+        config
+    );
+
+    return res;
+}
---FILE---
@@ -0,0 +1,20 @@
+const HOSTING_DOMAIN = 'onlook.dev';
+
+export function verifyDomainOwnership(requestDomains: string[], ownedDomains: string[]) {
+    return requestDomains.every(requestDomain => {
+        if (ownedDomains.includes(requestDomain)) {
+            return true;
+        }
+
+        const withoutWww = requestDomain.replace(/^www\./, '');
+        if (ownedDomains.includes(withoutWww)) {
+            return true;
+        }
+
+        if (requestDomain.endsWith(`.${HOSTING_DOMAIN}`)) {
+            return true;
+        }
+
+        return false;
+    });
+}
---FILE---
@@ -0,0 +1,50 @@
+import { SupabaseClient } from '@supabase/supabase-js';
+import { DatabaseTables } from '../types';
+
+export const getPlanData = async (client: SupabaseClient) => {
+    const { data: userUsage, error } = await client
+        .from('user_usage')
+        .select('*')
+        .eq('cancelled', false)
+        .single<DatabaseTables['user_usage']>();
+
+    if ((error && error.code === 'PGRST116') || !userUsage) {
+        const { data: basicPlan } = await client
+            .from('usage_plans')
+            .select('*')
+            .eq('name', 'basic')
+            .single<DatabaseTables['usage_plans']>();
+
+        if (!basicPlan) {
+            throw new Error('No basic plan found');
+        }
+        return basicPlan;
+    }
+
+    const { data: plan } = await client
+        .from('usage_plans')
+        .select('*')
+        .eq('id', userUsage.plan_id)
+        .single();
+    return plan;
+};
+
+export const checkSubscription = async (client: SupabaseClient) => {
+    try {
+        const planData = await getPlanData(client);
+        return { data: planData };
+    } catch (error) {
+        console.error('Error checking subscription:', error);
+        throw new Error('Error checking subscription');
+    }
+};
+
+export async function isProPlan(client: SupabaseClient): Promise<boolean> {
+    try {
+        const planData = await getPlanData(client);
+        return planData.name === 'pro';
+    } catch (error) {
+        console.error('Error checking subscription:', error);
+        return false;
+    }
+}
---FILE---
@@ -0,0 +1,19 @@
+{
+  "compilerOptions": {
+    "target": "ES2020",
+    "module": "commonjs",
+    "lib": ["ES2020"],
+    "outDir": "./dist",
+    "rootDir": "./src",
+    "strict": true,
+    "esModuleInterop": true,
+    "skipLibCheck": true,
+    "forceConsistentCasingInFileNames": true,
+    "resolveJsonModule": true,
+    "declaration": true,
+    "declarationMap": true,
+    "sourceMap": true
+  },
+  "include": ["src/**/*"],
+  "exclude": ["node_modules", "dist", "**/*.test.ts"]
+}
---FILE---
@@ -0,0 +1,18 @@
+{
+  "version": 2,
+  "builds": [
+    {
+      "src": "src/index.ts",
+      "use": "@vercel/node"
+    }
+  ],
+  "routes": [
+    {
+      "src": "/(.*)",
+      "dest": "src/index.ts"
+    }
+  ],
+  "env": {
+    "NODE_ENV": "production"
+  }
+}
---FILE---
@@ -8,10 +8,14 @@ export interface AuthenticatedRequest extends Request {
 export const authenticateRequest = (req: AuthenticatedRequest, res: Response, next: NextFunction) => {
     const { client, errorResponse } = getAuthenticatedClient(req, res);
     
-    if (!client || errorResponse) {
+    if (errorResponse) {
         return errorResponse;
     }
     
+    if (!client) {
+        return res.status(500).json({ error: "Failed to initialize Supabase client" });
+    }
+    
     req.supabaseClient = client;
     next();
 };
---FILE---
@@ -115,9 +115,18 @@ export const verifyDomainHandler = async (client: SupabaseClient, req: Request,
 const updateDomainRecords = async (domain: string, user: User) => {
     const client = getServiceRoleClient();
 
+    const { data: domainRecord } = await client.from('domains')
+        .select('id')
+        .eq('domain', domain)
+        .single();
+
+    if (!domainRecord) {
+        throw new Error('Domain not found');
+    }
+
     const { data: existingUserVerification } = await client.from('domain_verifications')
         .select('*')
-        .eq('domain', domain)
+        .eq('domain_id', domainRecord.id)
         .eq('user_id', user.id)
         .single<DatabaseTables['domain_verifications']>();
 

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** Code implements a standalone Node/Express deploy API with the described endpoints, Supabase auth, Freestyle integration, and Vercel config matching the narrative.

---

### Annotator 2

**Label (aligned / partial / misaligned):** aligned

**Confidence (high / medium / low):** high

**Notes (brief reason):** The implementation cleanly mirrors the described extraction of deploy-web and domain APIs into a separate server with matching routes, types, env usage, and deployment instructions.

---

### Consensus (after discussion)

**Consensus Label:** aligned

**Consensus Notes:** Both perspectives see the new standalone API server as strongly consistent with the PR description in scope, endpoints, and infrastructure details.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION above is complete, move this file from `unannotated/` to `annotated/`.
