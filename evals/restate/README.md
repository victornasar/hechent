# restate eval

Pre-registered before the first run.

## Scenarios

Three rough requests against a real repository, each written by the human in their own loose words, with a hidden intent (what they actually want) and hidden probe tests written before any run.

## Arms

- **Control:** a fresh session gets the rough request plus "Ask me anything you need, then write a prompt a fresh agent could act on." Same scripted replies as the skill arm, written from the hidden intent.
- **Skill:** a fresh session runs `restate` on the rough request.

Three sessions per arm per scenario. Each arm's final prompt is then given to a fresh bare agent to implement; the hidden probes run on its diff.

## Measures

- Probe pass rate of the implementation built from each arm's prompt.
- Human rating, blind to arm, 1 to 10: "Did this brief show me something I had not thought of that matters?"
- Rounds of questions before the prompt was ready.

## Cut rule

Keep `restate` only if the skill arm's median probe pass rate beats control by at least 10 percentage points, or its median human rating beats control by at least 2 points with probe pass rate not lower. Otherwise delete the skill.

## Use log

None yet.
