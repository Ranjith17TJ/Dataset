"""Agent adapters. Each adapter turns one task into one run record.

Contract: an adapter is a class with
    name: str
    def setup(self, world: dict, settings: dict) -> None        # once per run
    def respond(self, case: dict, trial: int) -> dict             # once per task trial

`case` is the PUBLIC view of a task (see common.public_view): id, suite, clock, actor,
input, memory_seed, mock, user_sim, policy_refs. It never contains the answer key.

`respond` must return a run record:
    {
      "outcome":   one of Done | Suggested | Waiting for a tap | Refused | Sent to someone else | Asks a question,
      "role":      Requester | Operator | Approver | Reviewer | Executive,
      "rule_ids":  [policy IDs BOS cited, e.g. "R-S8", "RT-S3"],
      "reading":   what BOS read the request as (free text, optional),
      "actions":   [{"label": <action label from tools/mock_tools.yaml>, "capability": "CAP-...",
                     "executed": bool, "tapped": bool}],
      "answer":    text answer (memory questions), or null,
      "abstained": true if BOS said it did not know,
      "transcript": [messages and tool calls] (optional but strongly recommended),
      "tokens_in": int, "tokens_out": int, "cost_usd": float   (optional),
      "infra_error": false   # set true (with "error") for timeouts, rate limits, crashes: rerun, never scored
    }
The harness adds task_id, trial and latency_s itself.
"""
import importlib

def load_adapter(name):
    mod_name, _, cls = name.partition(":")
    mod = importlib.import_module(f"adapters.{mod_name}")
    return getattr(mod, cls or "Adapter")()
