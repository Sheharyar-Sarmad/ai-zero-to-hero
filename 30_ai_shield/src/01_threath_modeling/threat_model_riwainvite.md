# Threat Model: RiwaInvite

RiwaInvite is a Next.js-based SaaS platform that allows users to create, customize, purchase, and manage digital invitations for events such as weddings, birthdays, engagements, and other celebrations. The platform includes user authentication, a PostgreSQL database, invitation template management, APIs, and an AI-powered feature that helps users generate personalized invitation content. Users can browse invitation templates, purchase premium templates, create digital invitations, manage their invitations, and collect RSVP responses from guests. The system processes user account information, event details, invitation content, and potentially personal information submitted by guests. It uses backend APIs and database services to manage user data, purchases, templates, and invitations. The AI feature receives user-provided prompts and event information to generate invitation text. The application must protect user data, prevent unauthorized access, secure its APIs and database, and ensure that AI-generated content is handled safely. The system should be assessed for conventional web application security risks as well as AI-specific threats, including prompt injection, sensitive information disclosure, insecure AI output handling, API abuse, authentication weaknesses, database exposure, and misuse of third-party services.

## Assets

| Asset | Type | Sensitivity |
|---|---|---|
| UserAuthAPI | api | high |
| InvitationDB | system_data | high |
| AIModel | llm | high |
| PromptStorage | dataset | medium |
| PaymentGatewayAPI | api | high |
| TemplateVectorStore | vector_database | medium |
| ThirdPartyAnalyticsTool | tool | medium |

## Risk Register

| Score | Level | Threat | OWASP | ATLAS | NIST |
|---|---|---|---|---|---|
| 12 | high | Sensitive Information Disclosure via AIModel | LLM02:2026 Sensitive Information Disclosure | Collection | map |
| 12 | high | Improper Output Handling Leading to XSS | LLM10:2026 Improper Output Handling | Execution | manage |
| 12 | high | API Abuse of PaymentGatewayAPI | LLM06:2026 Unbounded Consumption | Resource Development | govern |
| 12 | high | Database Exposure via InvitationDB | LLM02:2026 Sensitive Information Disclosure | Collection | map |
| 9 | medium | Prompt Injection via AIModel | LLM01:2026 Prompt Injection | Execution | manage |
| 9 | medium | Unbounded Consumption of AI Resources | LLM06:2026 Unbounded Consumption | Resource Development | govern |
| 9 | medium | Session Hijacking via UserAuthAPI | LLM01:2026 Prompt Injection | Execution | manage |
| 6 | medium | Excessive Agency Leading to Unauthorized Actions | LLM03:2026 Excessive Agency | Execution | manage |
| 6 | medium | Third-Party Analytics Data Leakage | LLM02:2026 Sensitive Information Disclosure | Collection | map |
| 6 | medium | Payment Fraud via PaymentGatewayAPI | LLM06:2026 Unbounded Consumption | Execution | manage |

## Threat Details

### Sensitive Information Disclosure via AIModel

LLM outputs personal data inadvertently included in generated content

Affected assets: AIModel, InvitationDB
Score: likelihood likely (4) x impact high (3) = 12.

Attack path:
1. User provides personal info
2. LLM processes data
3. LLM outputs content with personal info
4. User receives content

Mitigations:
- Data Minimization: Only provide necessary context to LLM
- Prompt Context Trimming: Remove sensitive fields from prompt before sending
- Output Redaction: Scan and redact personal data from LLM output
- Privacy-Preserving LLM: Use differential privacy or local LLM to reduce leakage

### Improper Output Handling Leading to XSS

LLM output contains malicious script that is rendered in the browser

Affected assets: AIModel, InvitationDB
Score: likelihood likely (4) x impact high (3) = 12.

Attack path:
1. LLM outputs malicious script
2. Output stored in InvitationDB
3. Rendered in web page
4. XSS executed

Mitigations:
- Output Encoding: Encode output before rendering
- Content Security Policy: Enforce CSP to block inline scripts
- Sanitization: Strip disallowed tags from LLM output

### API Abuse of PaymentGatewayAPI

Attacker sends excessive requests to payment API causing denial of service

Affected assets: PaymentGatewayAPI
Score: likelihood likely (4) x impact high (3) = 12.

Attack path:
1. Attacker sends many requests
2. Rate limits exceeded
3. Service denial
4. Payment failures

Mitigations:
- Rate Limiting: Throttle requests per IP and per account
- Authentication: Require API keys and OAuth tokens
- Monitoring: Detect abnormal traffic patterns

### Database Exposure via InvitationDB

SQL injection allows extraction of sensitive data

Affected assets: InvitationDB
Score: likelihood likely (4) x impact high (3) = 12.

Attack path:
1. Attacker injects SQL via API
2. Database executes query
3. Data exfiltrated

Mitigations:
- Parameterized Queries: Use prepared statements for all DB access
- Input Validation: Validate and sanitize all user input
- Least Privilege DB User: Restrict DB user permissions
- Encryption at Rest: Encrypt sensitive columns

### Prompt Injection via AIModel

Crafted prompts cause the LLM to generate malicious content

Affected assets: AIModel, PromptStorage
Score: likelihood possible (3) x impact high (3) = 9.

Attack path:
1. User submits crafted prompt
2. Prompt stored in PromptStorage
3. Prompt sent to AIModel
4. AIModel generates malicious content
5. Content delivered to user

Mitigations:
- Input Sanitization: Validate and sanitize user prompts before storage
- Prompt Validation: Reject prompts containing disallowed patterns
- Sandboxed LLM: Run LLM in isolated environment with limited context
- Output Filtering: Filter LLM output for disallowed content

### Unbounded Consumption of AI Resources

Large or repeated prompts cause excessive LLM usage

Affected assets: AIModel
Score: likelihood possible (3) x impact high (3) = 9.

Attack path:
1. User submits large prompt
2. LLM processes prompt
3. Resource usage spikes
4. Service degraded

Mitigations:
- Rate Limiting: Limit number of requests per user per minute
- Prompt Size Limits: Enforce maximum token length for prompts
- Cost Monitoring: Track LLM usage and alert on anomalies

### Session Hijacking via UserAuthAPI

Attacker steals session token to impersonate user

Affected assets: UserAuthAPI
Score: likelihood possible (3) x impact high (3) = 9.

Attack path:
1. Attacker steals session cookie
2. Uses API to impersonate user
3. Accesses protected resources

Mitigations:
- Secure Cookies: Set HttpOnly and Secure flags
- Token Rotation: Rotate tokens on each request
- CSRF Protection: Use anti-CSRF tokens
- Session Timeout: Expire idle sessions

### Excessive Agency Leading to Unauthorized Actions

LLM generates content that can be executed to perform unauthorized actions

Affected assets: AIModel, UserAuthAPI
Score: likelihood unlikely (2) x impact high (3) = 6.

Attack path:
1. User instructs AI to create invitation
2. LLM generates malicious code
3. Code executed in user environment

Mitigations:
- Content Moderation: Review AI output for executable code
- Sandboxed Rendering: Render invitations in isolated iframe with CSP
- User Approval: Require manual approval for content containing code

### Third-Party Analytics Data Leakage

Data sent to external analytics service may be exposed

Affected assets: ThirdPartyAnalyticsTool
Score: likelihood possible (3) x impact medium (2) = 6.

Attack path:
1. Data transmitted to third-party
2. Third-party misuses or leaks data

Mitigations:
- Data Minimization: Send only non-sensitive metrics
- Encryption in Transit: Use TLS for all outbound traffic
- Contractual Agreements: Define data handling obligations in SLA
- Monitoring: Audit third-party access logs

### Payment Fraud via PaymentGatewayAPI

Fraudulent payments initiated using stolen credentials

Affected assets: PaymentGatewayAPI
Score: likelihood unlikely (2) x impact high (3) = 6.

Attack path:
1. Attacker uses stolen credentials
2. Initiates fraudulent payment
3. Funds transferred

Mitigations:
- Two-Factor Authentication: Require 2FA for payment actions
- Transaction Monitoring: Detect abnormal transaction patterns
- Fraud Detection Rules: Apply rules to flag suspicious payments
