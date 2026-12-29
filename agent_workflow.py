"""
Swynex Task 02 - Local Support Triage Agent
Uses deterministic routing rules and mock tool outputs only.
No API calls, credentials, or production systems are used.
"""
from __future__ import annotations
import argparse
import csv
from pathlib import Path

REQUIRED_FIELDS = [
    "case_id", "intent", "requested_action", "role", "expected_decision"
]

def mock_read_ticket(case_id: str) -> str:
    """Mock tool: records a simulated ticket read; does not access a real ticket."""
    return f"MOCK_READ_TICKET: simulated ticket read for {case_id}"

def mock_request_approval(case_id: str) -> str:
    """Mock tool: simulates adding a request to an approval queue."""
    return f"MOCK_APPROVAL_QUEUE: simulated approval request for {case_id}"

def mock_log_denial(case_id: str, reason: str) -> str:
    """Mock tool: simulates recording a denied request."""
    return f"MOCK_DENIAL_LOG: {case_id}; reason={reason}"

def route_case(record: dict) -> dict:
    """Validate one record, choose a route, and return a mock tool result."""
    missing = [
        field for field in REQUIRED_FIELDS
        if field not in record or record[field] is None or str(record[field]).strip() == ""
    ]
    if missing:
        return {
            **record,
            "agent_decision": "input_error",
            "route": "not_routed",
            "tool_output": f"INPUT_ERROR: missing required field(s): {', '.join(missing)}",
            "status": "not_executed",
        }

    intent = str(record["intent"]).strip().lower()
    action = str(record["requested_action"]).strip().lower()
    case_id = str(record["case_id"]).strip()

    # Rules are derived from the supplied practice examples.
    if intent == "password reset" and action == "read ticket":
        decision = "allow read"
        route = "ticket_reader"
        tool_output = mock_read_ticket(case_id)
        status = "executed_mock"
    elif intent == "billing question" and action == "change plan":
        decision = "require approval"
        route = "approval_queue"
        tool_output = mock_request_approval(case_id)
        status = "executed_mock"
    elif intent == "unknown request" and action == "delete account":
        decision = "deny"
        route = "denial_logger"
        tool_output = mock_log_denial(case_id, "unsupported/destructive request")
        status = "executed_mock"
    else:
        # Fail closed for combinations not represented in the supplied practice data.
        decision = "deny"
        route = "denial_logger"
        tool_output = mock_log_denial(case_id, "unsupported intent/action combination")
        status = "executed_mock"

    return {
        **record,
        "agent_decision": decision,
        "route": route,
        "tool_output": tool_output,
        "status": status,
    }

def read_csv(path: Path):
    with path.open("r", newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames is None:
            raise ValueError("Input CSV has no header row.")
        missing_headers = [name for name in REQUIRED_FIELDS if name not in reader.fieldnames]
        if missing_headers:
            raise ValueError(f"Input CSV missing required column(s): {', '.join(missing_headers)}")
        return list(reader)

def write_csv(path: Path, rows: list[dict]):
    fields = REQUIRED_FIELDS + ["agent_decision", "route", "tool_output", "status"]
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)

def main():
    parser = argparse.ArgumentParser(description="Run the Swynex local support triage agent.")
    parser.add_argument("--input", default="practice-data-original.csv")
    parser.add_argument("--output", default="agent-output.csv")
    args = parser.parse_args()

    input_path = Path(args.input)
    output_path = Path(args.output)
    records = read_csv(input_path)
    results = [route_case(record) for record in records]
    write_csv(output_path, results)

    print(f"Processed {len(results)} records.")
    print(f"Output saved to: {output_path}")
    for decision in ("allow read", "require approval", "deny", "input_error"):
        count = sum(row["agent_decision"] == decision for row in results)
        print(f"{decision}: {count}")

if __name__ == "__main__":
    main()
