---
tags:
  - fde
---
## What is the goal of this exercise
---
We need to understand the feasibility, required work, estimated hours, number of components, new vs. existing builds (not taking existing NDPs that aren't related), new APIs that need to be built,  and overall just the effort it would take to build each of the required components of the aspirational lucid chart in the current development ecosystem in CIS.

## Overall Steps
---
Go through each shaded area one at a time and identify what needs to be built for that component to exist. There are lots of references to Azure and other services, ignore those. We must assume the build will be conducted in the CIS ecosystem with the components/requests available to be built using dev studio.

There is a document in the `../res` folder of this directory with more and even redundant information on what MCPs/APIs/etc. exist within our ecosystem as well - when needed - query that for gaps only to verify that gap exists.

One important aspect of this project is agent isolation as a security measure, keep that in mind when defining components

At the bottom of each section, include a security section on what needs to be built to ensure the componets are secure.

Also include a traceability/observability layer for each major component of the chart, this will be required.

Create a new document for each shaded region.

You must use Atlassian MCP to understand and speak to the current ecosystem, use other MCPs or documents only when information is missing from the Atlassian MCP.

Start with **AI Core** → **Context Engine** and then I will define which section is next.




