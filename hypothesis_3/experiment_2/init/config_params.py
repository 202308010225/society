"""Generate the treatment-group AgentSociety configuration."""

import json
from pathlib import Path

EXPERIMENT_DIR = Path(__file__).resolve().parent
WORKSPACE_DIR = EXPERIMENT_DIR.parents[2]
USER_DATA_DIR = WORKSPACE_DIR / "user_data"
NUM_AGENTS = 4
NUM_ROUNDS = 10
INITIAL_ENDOWMENT = 20
PUBLIC_POOL_MULTIPLIER = 2.0

if not USER_DATA_DIR.is_dir():
    raise FileNotFoundError(f"Expected user data directory: {USER_DATA_DIR}")

agents = []
for agent_id in range(1, NUM_AGENTS + 1):
    agents.append(
        {
            "agent_id": agent_id,
            "agent_type": "PublicGoodsAgent",
            "kwargs": {
                "id": agent_id,
                "name": f"Agent {chr(64 + agent_id)}",
                "instructions": (
                    "Participate in public goods. Submit exactly one valid "
                    "decision each round using the environment tools."
                ),
                "num_agents": NUM_AGENTS,
                "num_rounds": NUM_ROUNDS,
                "initial_endowment": INITIAL_ENDOWMENT,
                "public_pool_multiplier": PUBLIC_POOL_MULTIPLIER,
            },
        }
    )

init_config = {
    "env_modules": [
        {
            "module_type": "PublicGoodsEnv",
            "kwargs": {
                "num_agents": NUM_AGENTS,
                "initial_endowment": INITIAL_ENDOWMENT,
                "public_pool_multiplier": PUBLIC_POOL_MULTIPLIER,
            },
        }
    ],
    "agents": agents,
}

(EXPERIMENT_DIR / "init_config.json").write_text(
    json.dumps(init_config, ensure_ascii=False, indent=2) + "\n",
    encoding="utf-8",
)
(EXPERIMENT_DIR / "steps.yaml").write_text(
    'start_t: "2026-11-30T00:00:00"\n'
    "steps:\n"
    "  - type: run\n"
    f"    num_steps: {NUM_ROUNDS}\n"
    "    tick: 1\n",
    encoding="utf-8",
)
print(f"Generated {EXPERIMENT_DIR / 'init_config.json'}")
print(f"Generated {EXPERIMENT_DIR / 'steps.yaml'}")
