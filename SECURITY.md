# Security policy

## Reporting a vulnerability

Please do not open a public issue, discussion or pull request for a security
vulnerability. A public report can expose other users before a fix is in place.

Report it privately instead, with GitHub's private vulnerability reporting: the
"Report a vulnerability" button on this repository's Security tab.

Please include:

- what you found and where (a URL on app.endos.io, or a file in this
  repository);
- the steps to reproduce it;
- what an attacker could do with it.

Do not include real personal data, passwords, API keys or tokens in the
report. If you need to show that data was exposed, describe it or redact it.

## Scope

In scope:

- The hosted Endos MCP service at `https://app.endos.io`, including the MCP
  endpoint at `https://app.endos.io/mcp`, sign-in, and the dashboard.
- The files in this repository: documentation, setup files (`mcp.json`,
  `server.json`) and skills.

Out of scope:

- The AI apps you connect to Endos MCP, and the third-party services and
  tools behind it. Report problems in those to their own vendors.
- Inputs that Endos's checks do not catch, or ways around them. Finding these
  is not a security vulnerability under this policy and is not authorised
  testing; the Terms ban probing the checks (https://endos.io/terms).

The Endos MCP server code is not in this repository. A report about the
hosted service is still in scope; report it privately as above.

## What we have not promised yet

There is no published response time, bug bounty or safe-harbour statement
for this policy at this time. Please do not read any of these into this file.

## Using Endos MCP safely

These points describe how Endos MCP works today. They are not a guarantee
of protection.

- **You approve each agent.** After an AI app signs in with OAuth, it cannot
  use Endos MCP until you, the account owner, approve that agent on the
  sign-in page. Approve only agents you recognize.
- **Remove direct connections to the tools Endos guards.** Endos can only
  check calls that are routed through it. If your AI app also has its own
  direct connector to the same tool, the agent can reach that tool around
  Endos. Remove those direct connectors so calls go through Endos MCP.
- **Know the limits of the checks.** In calls routed through it, Endos
  refuses recognized personal data, secrets and risky links. It does not
  recognize every possible form of these. Keep your own care over what you
  give an agent access to.
