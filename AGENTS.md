# Rules for AI agents

1. Do not change files under `specs` unless specifically asked to do so. That folder is reserved mostly for human writers.
2. This project is structured to be centred around human needs. The human jobs-to-be-done listed in `specs/jtbd-specs` are the centre of everything we do in this project, and everything else should follow from that. The hierarchy is as follows:
  1. Job spec: describes the human job to be served, with enough detail to help with design decisions.
  2. Design criteria: The criteria a design must meet to serve the job spec well.
  3. Design specs: The actual design decisions and specifications. The design should meet the design criteria.
  4. User storyboards: A design document that outlines example user stories and flows surrounding the job to be done. It's essentially a design spec document, but presented in the form of user stories on specific scenarios.
