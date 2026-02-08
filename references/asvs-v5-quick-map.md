# ASVS 5.0 Quick Map (English)

Primary data file:
- `references/OWASP_Application_Security_Verification_Standard_5.0.0_en.flat.json` (bundled)

Level distribution (all requirements):
- `L1`: 70
- `L2`: 183
- `L3`: 92

Chapter distribution (`req_id` count):
- `V1` Encoding and Sanitization: 30
- `V2` Validation and Business Logic: 13
- `V3` Web Frontend Security: 31
- `V4` API and Web Service: 16
- `V5` File Handling: 13
- `V6` Authentication: 47
- `V7` Session Management: 19
- `V8` Authorization: 13
- `V9` Self-contained Tokens: 7
- `V10` OAuth and OIDC: 36
- `V11` Cryptography: 24
- `V12` Secure Communication: 12
- `V13` Configuration: 21
- `V14` Data Protection: 13
- `V15` Secure Coding and Architecture: 21
- `V16` Security Logging and Error Handling: 17
- `V17` WebRTC: 12

Review selection tips:
- Auth/session/token systems: prioritize `V6`, `V7`, `V9`, `V10`.
- Data-at-rest/in-transit/crypto concerns: prioritize `V11`, `V12`, `V14`.
- API-heavy systems: prioritize `V4`, `V8`, `V13`, `V15`, `V16`.
- Rich browser clients: prioritize `V3`, `V1`, `V2`, `V12`.
