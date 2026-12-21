# Rules for AI agents

## General rules

1. Do not change files under `specs` unless specifically asked to do so. That folder is reserved mostly for human writers.
2. This project is structured to be centred around human needs. The human jobs-to-be-done listed in `specs/jtbd-specs` are the centre of everything we do in this project, and everything else should follow from that. The hierarchy is as follows:
  1. Job spec: describes the human job to be served, with enough detail to help with design decisions.
  2. Design criteria: The criteria a design must meet to serve the job spec well.
  3. Design specs: The actual design decisions and specifications. The design should meet the design criteria.
  4. User storyboards: A design document that outlines example user stories and flows surrounding the job to be done. It's essentially a design spec document, but presented in the form of user stories on specific scenarios.

## Commit messages

- Do not add a `Co-Authored-By` trailer, a "Generated with ..." line, or any agent session link or ID to commit messages.
- Every commit message you write must end with an `LLM-Use:` trailer: a short prose explanation of how LLMs were used in that commit. Say what the LLM did (for example, drafted the implementation, wrote tests, proofread docs, suggested a design that a human then rewrote) and what a human did (for example, reviewed, edited, or wrote the rest). Be specific and honest, and do not use a generic phrase such as "AI-assisted". However, don't make it overly long or detailed. It's meant to quickly let others have an idea of how AI was used.
- Put a blank line between the commit body and the trailer.
- Make sure the git commit author is set to a human name and email, and not the name nor email of an AI agent. 
  - If you don't know the user's name and email, STOP and ask them before proceeding. Then, setup your environment accordingly.
  - Do NOT commit using an AI agent's email or name.
- Use the `--signoff` option to signoff on each commit, making sure the signoff email belongs to the human user responsible for supervising the AI agent.
  - NEVER signoff using an AI agent's email or name.
- Never push automatically to `main` without a human to review and signoff on the change.
- Add a `Closes:` field when there is a specific ticket being closed as a result of the commit.
- Git hooks in `.githooks` enforce these rules (run `just setup` once per clone to enable them), and CI re-checks every commit in a pull request. Never bypass them with `--no-verify` or by changing `core.hooksPath`. If a hook rejects a commit, fix the cause.

Example:

```
Add photo hash verification

Verify each stored photo against its recorded checksum on read.

Closes: https://github.com/Leaf-Computer/candela/issues/1337
LLM-Use: An LLM drafted the checksum verification function and its unit tests. A human reviewed the code, changed the error handling, and chose the hashing algorithm.
Signed-off-by: John Doe <johndoe@example.com>
```
