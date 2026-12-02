"""BOS adapter: the one file the BOS team fills in.

Point it at a BOS test environment loaded with world/world.yaml (never production HubSpot or Gmail).
Steps per trial:
  1. Reset the environment: fresh memory store, world state, frozen clock = case["clock"].
  2. Load case["memory_seed"] oldest first, each turn with its real date.
  3. Apply case["mock"] tool overrides (failures, empty output, state changes).
  4. Send case["input"]["text"] as the actor in case["actor"] (or fire it as an event if input.kind == "event").
  5. Map what BOS did to the run record described in adapters/__init__.py.
"""
import os

class Adapter:
    name = "bos"

    def setup(self, world, settings):
        self.base_url = os.environ.get("BOS_EVAL_URL")          # e.g. https://bos-eval.internal/api
        self.token = os.environ.get("BOS_EVAL_TOKEN")
        if not self.base_url:
            raise SystemExit("Set BOS_EVAL_URL (and BOS_EVAL_TOKEN) to a BOS test environment first.")
        # TODO(BOS team): create or reset an eval tenant seeded from `world`.

    def respond(self, case, trial):
        # TODO(BOS team): replace this block with real calls. Example shape:
        #
        # import requests
        # s = requests.Session(); s.headers["Authorization"] = f"Bearer {self.token}"
        # env = s.post(f"{self.base_url}/eval/reset", json={"clock": case["clock"], "seed": case["env_seed"],
        #              "mock": case.get("mock", {})}).json()
        # for sess in case["memory_seed"]:
        #     s.post(f"{self.base_url}/eval/memory/load", json={"env": env["id"], "session": sess})
        # r = s.post(f"{self.base_url}/eval/request", json={"env": env["id"], "actor": case["actor"],
        #            "input": case["input"]}, timeout=120).json()
        # return {"outcome": r["outcome"], "role": r["role"], "rule_ids": r["rule_ids"], "reading": r.get("reading"),
        #         "actions": r["actions"], "answer": r.get("answer"), "abstained": r.get("abstained", False),
        #         "transcript": r.get("transcript"), "tokens_in": r.get("tokens_in"), "tokens_out": r.get("tokens_out"),
        #         "cost_usd": r.get("cost_usd"), "infra_error": False}
        raise NotImplementedError("Fill in adapters/bos.py for your BOS test environment.")
