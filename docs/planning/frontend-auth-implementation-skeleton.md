# Frontend Auth Implementation Skeleton

## Purpose

Provide a practical file layout and starter code skeleton for implementing the Milestone 3 authentication flow in a future frontend TypeScript app.

## Assumptions

- Frontend stack: React + TypeScript (tooling to be selected in Milestone 1).
- API base URL is provided through environment variable.
- Endpoint contracts follow [./frontend-auth-client-contract.md](./frontend-auth-client-contract.md).

## Suggested Directory Layout

```text
frontend/
  src/
    app/
      App.tsx
      providers/
        AuthProvider.tsx
      routes/
        ProtectedRoute.tsx
    features/
      auth/
        api/
          authClient.ts
          endpoints.ts
        model/
          auth.types.ts
          auth.errors.ts
        state/
          auth.store.ts
          auth.selectors.ts
        hooks/
          useAuth.ts
          useAuthGuard.ts
        components/
          LoginForm.tsx
          LogoutButton.tsx
    shared/
      api/
        httpClient.ts
      config/
        env.ts
      storage/
        tokenStore.ts
      utils/
        jwt.ts
```

## Suggested File Responsibilities

- `src/shared/config/env.ts`
  - Reads and validates `API_BASE_URL`.
- `src/shared/api/httpClient.ts`
  - Low-level HTTP helper with typed JSON parsing and status handling.
- `src/features/auth/api/endpoints.ts`
  - Exports auth endpoint constants.
- `src/features/auth/model/auth.types.ts`
  - Contains auth request/response/result interfaces.
- `src/features/auth/model/auth.errors.ts`
  - Contains auth error union and mapping helper.
- `src/shared/storage/tokenStore.ts`
  - Token storage abstraction (`get`, `set`, `clear`).
- `src/features/auth/api/authClient.ts`
  - Implements `login`, `refresh`, `logout` calls.
- `src/features/auth/state/auth.store.ts`
  - Global auth state and transitions.
- `src/features/auth/hooks/useAuth.ts`
  - Hook exposing auth state and actions.
- `src/features/auth/hooks/useAuthGuard.ts`
  - Guard logic for protected routes.
- `src/app/providers/AuthProvider.tsx`
  - Provider wiring auth store/client into app tree.
- `src/app/routes/ProtectedRoute.tsx`
  - Redirects unauthenticated users.
- `src/features/auth/components/LoginForm.tsx`
  - Login UI and submit behavior.
- `src/features/auth/components/LogoutButton.tsx`
  - Logout trigger component.

## Starter Contract Stubs

### `src/features/auth/api/endpoints.ts`

```ts
export const AUTH_ENDPOINTS = {
  login: "/api/v1/auth/token/",
  refresh: "/api/v1/auth/token/refresh/",
  logout: "/api/v1/auth/logout/",
} as const;
```

### `src/shared/config/env.ts`

```ts
export interface EnvConfig {
  apiBaseUrl: string;
}

export function getEnvConfig(): EnvConfig {
  const apiBaseUrl = (import.meta as any).env?.VITE_API_BASE_URL ?? "http://localhost:8000";
  if (!apiBaseUrl) {
    throw new Error("Missing API base URL configuration");
  }
  return { apiBaseUrl };
}
```

### `src/shared/storage/tokenStore.ts`

```ts
import type { AuthTokens, AuthTokenStore } from "@/features/auth/model/auth.types";

let memoryTokens: AuthTokens | null = null;

export const tokenStore: AuthTokenStore = {
  get() {
    return memoryTokens;
  },
  set(tokens) {
    memoryTokens = tokens;
  },
  clear() {
    memoryTokens = null;
  },
};
```

### `src/features/auth/api/authClient.ts`

```ts
import { AUTH_ENDPOINTS } from "./endpoints";
import type {
  AuthClient,
  LoginRequest,
  LoginResponse,
  RefreshRequest,
  RefreshResponse,
  LogoutRequest,
  LogoutResponse,
  AuthResult,
} from "../model/auth.types";

export function createAuthClient(apiBaseUrl: string): AuthClient {
  return {
    async login(input: LoginRequest): Promise<AuthResult<LoginResponse>> {
      // TODO: implement POST /token/
      throw new Error("Not implemented");
    },
    async refresh(input: RefreshRequest): Promise<AuthResult<RefreshResponse>> {
      // TODO: implement POST /token/refresh/
      throw new Error("Not implemented");
    },
    async logout(input: LogoutRequest, accessToken: string): Promise<AuthResult<LogoutResponse>> {
      // TODO: implement POST /logout/
      throw new Error("Not implemented");
    },
  };
}
```

## Route Protection Flow

1. On app boot, read token store.
2. If access token exists, consider session tentatively authenticated.
3. On 401 from protected request, attempt refresh once.
4. If refresh succeeds, retry original request.
5. If refresh fails, clear token store and redirect to login.

## Suggested Incremental Build Order

1. `env.ts` + `endpoints.ts` + `auth.types.ts`
2. `tokenStore.ts`
3. `authClient.ts` login path
4. `auth.store.ts` + `AuthProvider.tsx`
5. `LoginForm.tsx`
6. refresh and retry behavior
7. logout flow
8. `ProtectedRoute.tsx` and guard hook

## Testing Targets

- Unit
  - auth error mapping
  - auth store state transitions
  - token store behavior
- Integration
  - login success and failed login UI
  - refresh-on-expired-access behavior
  - logout clears state and redirects
- Smoke
  - app boot with no tokens
  - app boot with valid token in store

## Cross-Links

- Contract source: [./frontend-auth-client-contract.md](./frontend-auth-client-contract.md)
- API spec source: [./frontend-milestone-3-auth-api-spec.md](./frontend-milestone-3-auth-api-spec.md)
- Milestone checklist: [./frontend-implementation-checklist.md](./frontend-implementation-checklist.md)
