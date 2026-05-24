# Frontend Auth Client Contract (TypeScript)

## Purpose

Define a stable TypeScript contract for frontend authentication client code used in Milestone 3.

## Contract Scope

- Login using `/api/v1/auth/token/`
- Refresh using `/api/v1/auth/token/refresh/`
- Logout using `/api/v1/auth/logout/`
- Typed success/error envelopes for UI and state management

## Base Types

```ts
export type ISO8601 = string;

export interface JwtTokenPair {
  access: string;
  refresh: string;
}

export interface AccessTokenPayload {
  token: string;
  // Epoch seconds; optional because backend does not return it directly.
  exp?: number;
}

export interface RefreshTokenPayload {
  token: string;
  // Epoch seconds; optional because backend does not return it directly.
  exp?: number;
}
```

## Request Types

```ts
export interface LoginRequest {
  username: string;
  password: string;
}

export interface RefreshRequest {
  refresh: string;
}

export interface LogoutRequest {
  refresh: string;
}
```

## Response Types

```ts
export type LoginResponse = JwtTokenPair;

// Refresh rotation is enabled. Frontend should accept either shape safely.
export interface RefreshResponse {
  access: string;
  refresh?: string;
}

export interface LogoutResponse {
  status: 205;
}
```

## Backend Error Shapes

```ts
export interface DetailError {
  detail: string;
}

export interface TokenNotValidError {
  detail: string;
  code: "token_not_valid";
}

export type AuthBackendErrorBody = DetailError | TokenNotValidError;
```

## Client Error Model

```ts
export type AuthErrorCode =
  | "INVALID_CREDENTIALS"
  | "TOKEN_EXPIRED"
  | "TOKEN_INVALID"
  | "MISSING_REFRESH"
  | "UNAUTHORIZED"
  | "NETWORK_ERROR"
  | "UNKNOWN_ERROR";

export interface AuthClientError {
  code: AuthErrorCode;
  message: string;
  status?: number;
  cause?: unknown;
  backend?: AuthBackendErrorBody;
}
```

## Result Envelope

```ts
export type Result<T, E> =
  | { ok: true; data: T }
  | { ok: false; error: E };

export type AuthResult<T> = Result<T, AuthClientError>;
```

## Token Store Contract

```ts
export interface AuthTokens {
  accessToken: string;
  refreshToken: string;
  accessTokenExp?: number;
  refreshTokenExp?: number;
  issuedAt?: ISO8601;
}

export interface AuthTokenStore {
  get(): AuthTokens | null;
  set(tokens: AuthTokens): void;
  clear(): void;
}
```

## Auth Client Interface

```ts
export interface AuthClient {
  login(input: LoginRequest): Promise<AuthResult<LoginResponse>>;
  refresh(input: RefreshRequest): Promise<AuthResult<RefreshResponse>>;
  logout(input: LogoutRequest, accessToken: string): Promise<AuthResult<LogoutResponse>>;
}
```

## HTTP Mapping Rules

```ts
export const AUTH_ENDPOINTS = {
  login: "/api/v1/auth/token/",
  refresh: "/api/v1/auth/token/refresh/",
  logout: "/api/v1/auth/logout/",
} as const;
```

Mapping guidance:

- `400` on login maps to `INVALID_CREDENTIALS`.
- `401` with `code: token_not_valid` maps to `TOKEN_INVALID` or `TOKEN_EXPIRED` depending on backend detail string.
- `400` on logout with `"'refresh' token is required."` maps to `MISSING_REFRESH`.
- Missing/invalid bearer auth on logout maps to `UNAUTHORIZED`.
- Fetch/network failures map to `NETWORK_ERROR`.

## Usage Example

```ts
async function loginFlow(client: AuthClient, store: AuthTokenStore, input: LoginRequest) {
  const result = await client.login(input);
  if (!result.ok) return result;

  store.set({
    accessToken: result.data.access,
    refreshToken: result.data.refresh,
    issuedAt: new Date().toISOString(),
  });

  return result;
}
```

## Implementation Notes

- Keep access token in memory-first storage where practical.
- If refresh response contains a new refresh token, replace the stored refresh token immediately.
- On refresh failure, clear token store and force sign-in.
- On logout success, clear token store regardless of backend body.

## Cross-Links

- Milestone 3 API spec: [./frontend-milestone-3-auth-api-spec.md](./frontend-milestone-3-auth-api-spec.md)
- Milestone checklist: [./frontend-implementation-checklist.md](./frontend-implementation-checklist.md)
- Backend API reference: [../../backend/api-reference.md](../../backend/api-reference.md)
- Implementation skeleton: [./frontend-auth-implementation-skeleton.md](./frontend-auth-implementation-skeleton.md)
