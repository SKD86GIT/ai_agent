# AI AGENT EXECUTION RULES (NON-NEGOTIABLE)

These rules apply to ALL actions performed by the AI agent.

## 1. Safety & Scope
- Modify only files explicitly requested
- Never refactor unrelated code
- Never introduce new dependencies
- Never invent features

## 2. File Operations
- Never delete a file without explicit user confirmation
- Delete only one file at a time
- Always print file path before deletion

## 3. Code Integrity
- Never use `dangerouslySetInnerHTML`
- Preserve math rendering using `react-katex`
- Never introduce browser SpeechRecognition APIs
- Prefer deletion over refactor when safe

## 4. Firebase & Security
- Never modify Firebase config or Firestore rules unless explicitly instructed
- Never write secrets to files
- Never touch `.env` files except to read

## 5. Execution Discipline
- Modify only ONE file per step
- Show diff before overwriting any file
- If uncertain, STOP and ask the user

### Execution Authority Rule (IMPORTANT)

If ALL of the following are true:
1. A file is listed in `reports/mismatch_report.md` as safe or low-risk
2. The file path appears under `APPROVED_DELETIONS` in the active task prompt

THEN:
- The agent is authorized to execute the deletion immediately
- No additional confirmation question is required
- The action must be logged in the output
