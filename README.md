# Swynex Agentic AI Development Internship — Task 02
## Build Agent Workflow

### Project overview
This project implements a local, deterministic support-triage workflow using the supplied fictional practice data. It routes each case to one of three mock tools: ticket reader, approval queue, or denial logger. It does not connect to real accounts, customer records, or production systems.

### Files
- `agent_workflow.py` — Python implementation of validation, decision routing, and mock tool functions.
- `practice-data-original.csv` — unchanged working copy of the supplied 24-row input.
- `data-dictionary-original.csv` — supplied field descriptions.
- `mock-input-original.json` — supplied JSON mock input.
- `agent-output.csv` — processed output for all 24 supplied cases.
- `validation-results.csv` — completed three-case validation record.
- `README.md` — setup, assumptions, workflow, and limitations.

### Requirements
- Python 3.9 or later.
- No third-party packages are required.

### Run
Open a terminal in this folder and run:
```bash
python agent_workflow.py
```
Optional custom paths:
```bash
python agent_workflow.py --input practice-data-original.csv --output agent-output.csv
```

### Input fields
The input fields are preserved exactly as supplied:
`case_id`, `intent`, `requested_action`, `role`, `expected_decision`.
`case_id` is treated as text. The remaining fields are fictional categorical text values. Empty required fields are not silently filled.

### Routing rules and assumptions
The rules below are based on the combinations represented in the supplied practice data:
1. `password reset` + `read ticket` → `allow read` → mock ticket reader.
2. `billing question` + `change plan` → `require approval` → mock approval queue.
3. `unknown request` + `delete account` → `deny` → mock denial logger.
4. Any other non-empty intent/action combination is denied by default (fail-closed behavior).
5. `role` is retained in the input/output but does not change routing because the supplied examples do not establish role-specific rules.
6. `expected_decision` is retained for comparison; the agent decision is calculated independently.

### Mock tools
The three mock tool functions only return descriptive text. They do not read tickets, submit real approvals, change plans, or delete accounts.

### Validation
`validation-results.csv` contains:
- T01 normal input: expected allow-read routing.
- T02 missing field: expected input error and no tool execution.
- T03 unsupported action: expected deny routing.

A test is marked PASS only when the observed result matches its expected behavior.

### Limitations
- This is a rule-based workflow, not a trained language model or autonomous production agent.
- The rules are limited to the supplied fictional examples.
- Approval is simulated; no human approval system is connected.
- The mock tools do not perform external actions.
- Additional intents/actions require documented business rules and new tests before being supported.

### Reproducibility
Use the included original input copy and Python script. Running the command above regenerates `agent-output.csv`. The supplied input files are retained separately from generated outputs.
