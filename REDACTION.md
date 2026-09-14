# Redaction Standard

Every entry in this repository is written to this standard. The purpose is to
produce an accurate account of the work without exposing anything that belongs to
the employer or its customers.

**Before the first entry:** confirm with the site manager or contract supervisor
that a private, redacted written journal for academic credit is acceptable. If any
part of this is not, that constraint is noted here and the affected entries are
reduced to task category and hours only.

## Not written down, ever

- Customer or client names, workloads, or any customer data
- Hostnames, IP addresses, subnets, VLAN IDs, rack or cage identifiers, serial numbers
- Names of internal tools, dashboards, runbooks, or ticketing systems
- Ticket numbers, change request IDs, or incident IDs
- Verbatim internal procedures, runbook steps, or configuration
- Physical security details: access procedures, badge/escort process, camera or lock placement
- Capacity figures, device counts, floor plans, or power/cooling specifications
- Photographs or screenshots of any kind
- Names of coworkers, managers, or engineers (use role descriptions instead)

## Written down

- Task categories and what was physically or logically done
- General technologies involved, where they are publicly known parts of the job
  description (Linux, Layer 2/3 networking, Cisco IOS, JunOS, Grafana, Splunk)
- Skills practiced, things learned, mistakes made and corrected
- The shape of a problem and the reasoning used, stated generically
- Questions raised, and what was done to answer them
- Hours worked

## How to generalize

The test: could a reader use this entry to locate, identify, or access anything?
If yes, generalize until they cannot.

| Too specific | Written as |
|---|---|
| "Replaced failed PSU in rack B14, host prod-db-0447" | "Replaced a failed power supply on a production server" |
| "Traced a bad run from switch sw-agg-3 port 22" | "Traced a bad cable run between a top-of-rack switch and a host" |
| "Customer X's cluster lost redundancy overnight" | "A production cluster lost redundancy overnight" |
| "Used [internal tool] to update the asset record" | "Updated the asset record for the replaced hardware" |
| "Escalated INC-88213 to the network team" | "Escalated to the network engineering team" |

When in doubt, write the skill rather than the system. "Reviewed system logs to
isolate a disk-level fault" is a complete and honest account of the work and
discloses nothing.
