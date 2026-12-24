---
name: terminal-mermaid
description: Plan or repair inline Mermaid diagrams for terminal viewing when width, height, branching or long labels can hide the result.
---

# Inline Mermaid

Lead with the takeaway in case the graph is clipped. Distinguish stated
rules from assumptions. Never infer permissions from step order. Show
only what the reader needs together. Use a list for a linear sequence
unless a diagram was requested.

Design for both dimensions of the visible pane. If size is unknown,
assume a narrow, short viewport. Estimate the widest row including labels
and arrows, and the longest path including branches. A tall TD graph
can be as hard to follow as a wide LR graph.

Use short labels with detail in prose. Collapse repeated steps. Prefer
TD for narrow branching flows and LR for a few short sequential nodes.
Separate a long path at a meaningful handoff. Split broad fan-out or a
sequence with many participants into small independent diagrams, repeating
a named boundary node for orientation. Keep the alternatives being
compared visible together.

Check each block for a readable path without scrolling back and forth.
Keep layout choices implicit. Avoid repeating the same flow in prose,
a table and a diagram. Simplify if the picture adds little. Respect requests
for a diagram. Do not assume access to a GUI, install a renderer or open
panes for an inline answer.
