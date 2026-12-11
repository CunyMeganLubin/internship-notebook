## september 28

Mon Sep 28 | Piscataway | 7:30 – 4:30 | onboarding

First day on the data center operations contract. Orientation and onboarding, no floor work.

- Account provisioning and site access are separate systems, and neither is instant. My laptop credentials and my badge both came later than my start time.
- Spent most of the day with people from other teams and other shifts rather than in documentation. Faster way to learn how the site actually runs.
- Four sites rotate across day, afternoon, night and weekend shifts, so the staff on the floor changes with the clock.

## september 29

Tue Sep 29 | Piscataway | 7:30 – 4:30 | hardware tickets

Hardware ticket day. The queue is prioritised so only hardware work gets picked up.

- Shadowed a tech two months in on a DIMM replacement, start to finish.
- A DIMM shuffle means moving a known good module into the slot being worked on, then putting the new module into the slot that was freed up.
- The work is procedural, and the procedure is the job. Ticket ID, host ID and serial numbers all have to match before anything comes out of a chassis.
- Checking identifiers against the ticket is what stops a part being pulled from the wrong machine. Slow on purpose.
- The procedure is driven by internal software that walks you through it step by step, so the order is not left to memory.
- There is a two-person check before anything is touched, confirming the device is out of production and that the work will not disrupt other services.
- QC runs afterwards to check the health and status of the device: whether it powers back on, and whether the replacement actually took.
- Same instinct as not working on a live switch: confirm what you are about to act on, and have someone else confirm it too.

## october 1

Thu Oct 1 | Piscataway | 7:30 – 4:30 | power tour

Took the power tour, which walks through how the facility's power redundancy is built.

- A lot of information in one pass. I understood the shape of it rather than all the detail.
- The tour can be taken as many times as I want, so I plan to go again once the vocabulary has settled.
- Worth coming back with questions written down instead of trying to absorb it cold a second time.

## october 2

Fri Oct 2 | Piscataway | 7:30 – 4:30 | onboarding

Onboarding slides in the morning, then a vendor came on site for a MIB replacement and I went to watch.

- The slides are self-paced, so the balance is mine to manage: finish the required material without turning down a hands-on demonstration when one comes up.
- Heard about the vendor visit by overhearing it rather than being assigned to it, then asked a senior colleague whether I could shadow the replacement.
- Asking was the whole thing. Nobody was going to come and offer it, and the answer was yes.
- The vendor talked through every step as he went and explained the why behind it, not just the what. Clearest explanation of anything I have seen on site so far.
- Saw hardware I had only read about, including a TPM, which handles the cryptography and encryption side.
- Learned that a replacement part sitting in a warehouse long enough can arrive dead. A CMOS battery can be DOA before it is ever installed, so a new part is not automatically a working part.
- The vendor's procedure mirrors ours: bring the device up to POST, then run scripts and their own monitoring software to confirm the new part's details populate correctly.
- Same shape as the QC step on our side. Powering on is not the finish line; the system has to recognise what was installed.
- Shadowing teaches the parts the slides cannot. Watching a procedure run is worth more than reading the steps.
- First week closed out at 36 hours on site.

## october 5

Mon Oct 5 | Piscataway | early start | shadowing

Came in early to catch shift 3 before they went home. They work 11:00pm to 7:30am, so they finish as my shift starts.

The day was mostly learning rather than tasks, and pushing myself to start conversations with more senior colleagues rather than waiting to be included.

Today's desk puts me between two very senior people, and the arrangement is explicitly that I can ask them anything.

- The overlap between nights and days is thin by design, which means the only way to hear how nights run is to be there as they are leaving.
- Their work is a different set of tasks, not the same tasks at a different hour. Things that cannot be touched during the day become possible once it is after hours.
- That is the clearest explanation I have had of why the rotation exists. The schedule is built around when work is allowed to happen, not just around covering the clock.
- Worth doing again. Different shifts see different versions of the same site, and the handover is where that shows.
- Shadowed the same vendor again, this time on a heat sink replacement. Second time around I could follow the procedure instead of just watching it happen.
- Same procedure as the others, just a different component. Match the identifiers, confirm it is out of production, follow the guided steps, then verify it comes back up and reports itself correctly. The part changes; the sequence does not.
- Also spoke to someone who came in as a contractor and converted to full time. He walked me through the terminal commands the team actually uses day to day, and how to customise my own terminal.
- Useful on two counts: the commands are the work, and the conversion is proof the path exists here.
- Sitting between two senior mentors for the day is the fastest version of the same thing: questions get answered as they come up, instead of being saved for someone I have to go and find.
- Still doing the work of trying to figure things out myself first. Asking is faster, but turning up with what I have already checked is the difference between a question worth answering and offloading the problem.
- The day ended with turnover to shift 2: the outgoing shift walks the incoming one through what was done and what is still open or pending.
- Turnover is where the rotation holds together. Tasks do not belong to a shift, they belong to the site, and the handover is how they survive the change of crew.
- Stayed to talk to someone coming on for shift 2, which means I have now spoken to all three shifts in one day.
- He went through the network topologies from the onboarding slides with me, which landed faster than they would have cold. Running a homelab and working with Kubernetes already gave me the shape of most of it.
- He also said I am learning at a good pace for where I am. Useful to hear from someone who has watched plenty of people come through, since two weeks in I have no reliable sense of that myself.
- Taking the week's lesson as: keep my notes organised, get the onboarding slides done, and do not hyperfixate on them.
- The slides are a floor, not a ceiling. What has actually taught me the most so far is talking to people on other shifts and watching people doing tasks I have not been assigned yet.

## october 6

Tue Oct 6 | Piscataway | hardware tickets

Shadowed hardware again, and this time I had my hands on the parts rather than watching over someone's shoulder.

- Installed three DIMMs myself. First time physically handling the hardware instead of following along while someone else did it.
- I did not do the DIMM shuffle part. That stayed with the person I was shadowing.
- Everything around the install was the same sequence as always: identifiers matched against the ticket, confirmation the device was out of production, guided steps, then verification afterwards.
- Shadowed a NIC replacement too, so two different components in one day.
- Learned that tickets are not always written clearly. If the request is ambiguous, the ticket goes back to whoever raised it until there is enough detail to act on safely.
- Sending it back is the correct move, not a delay. Guessing at what a vague ticket meant is how the wrong device gets touched.

## october 7

Wed Oct 7 | Piscataway | slides and documentation

A hectic day on the floor, so not much shadowing. Spent it on the onboarding slides and reading the internal software documentation instead.

- Quiet days are the ones to spend on the required material. The floor decides when shadowing is possible; the slides are always available.
- Reading the documentation for the software that drives the procedures fills in the why behind steps I have only watched so far.
- The hectic part was coordination rather than hands-on work: a back and forth between several teams trying to agree a maintenance window on a machine whose primary users are in Germany.
- Time zones are part of change planning. A window that is quiet here is the middle of someone else's working day, so the schedule has to satisfy everyone who depends on the machine.
- Part of the back and forth was another team moving the agreed window abruptly, which undoes the planning everyone else did around it and pushes the renegotiation back to the start.
- The lesson for me: the window is a commitment to every team that depends on the machine, not a slot one team owns. Changing it unilaterally costs more than the change itself.
- There was also a disagreement about the correct procedure for bringing the machine down in the first place, so the window was not the only thing unsettled.
- Up to now the procedure has looked like a fixed thing you follow. Watching two teams disagree about which protocol applies showed me it is agreed on first, then followed.
- Discrepancies like that are serious. Until everyone agrees on concrete next steps, nothing should move, because if the wrong call is made there is real exposure and someone has to answer for it.
- That is why the process looks slow from outside. The caution is not bureaucracy, it is the cost of being wrong on a production machine other people depend on.
- The stakes are commercial as well as technical. Downtime on a client's machine costs money and costs trust, and the client relationship is harder to repair than the hardware.

## october 8

Thu Oct 8 | Piscataway | hardware tickets

My second ticket of my own: a power drain, which comes down to unplugging the power cables from the device.

- The physical action is trivial. Everything around it is not, and that is the point.
- Same sequence as every other ticket. Identifiers checked against the request, confirmation the device is out of production, the guided steps, then verification.
- A simple task on a production machine is still a production change. The risk lives in touching the wrong device, not in the difficulty of the work.
- What the task actually asks of me is precision, not skill: follow the ticket, do exactly what it asks, and nothing it does not ask for.
- That includes location before anything else: confirming the cabinet and the rack unit match the ticket. The right work in the wrong U is still the wrong device.
- Spent the rest of the day going back over the power material. Standing in front of the equipment is a different thing from reading the slides, so I keep asking questions while I am in front of it.
- The redundancy side is a lot to hold at once, and repetition is the only way it sticks. Easier to ask ten small questions on the floor than to re-read the deck.

## october 9

Fri Oct 9 | Piscataway | hardware tickets

Checked a power connection and traced it to a faulty PSU: the power cord would not seat properly and kept flapping loose.

- Simple ticket, but it is the first one where the fault was not what the ticket described. The report was about the connection; the cause was the unit behind it.
- A cord that will not stay seated is a symptom. The question is whether the problem is the cable, the socket or the PSU, and here it was the PSU.

## october 11

Sun Oct 11 | Ridge Road | 3:30 – 12:30 | shift 2

First shift on the new rotation and at a different site. The hours take adjusting to, but less than I expected.

- Offered to do turnover. That is normally picked up around six weeks in and I am at about nine days, so I asked rather than waited to be handed it.
- Turnover is the part I understood earliest, from watching it from both sides in one day during onboarding. Volunteering for it was the obvious place to ask for more.
- Steadily asking for more responsibility rather than waiting to be assigned it. So far the answer has been yes every time.
- Everyone here has been generous with their time, which makes asking easy.

## october 12

Mon Oct 12 | Ridge Road | 3:30 – 12:30 | shift 2

Learned how to do vendor follow-ups in Jira. Straightforward, and much less intimidating than I had built it up to be.

- The whole skill is being concise: what was done, and what the next person needs to pick up.
- It is written for two audiences at once, whoever works the ticket next and whoever takes turnover. Both need the same thing, which is the current state without having to reconstruct it.
- Same principle as a ticket that gets sent back for being unclear, just from the other side. Now I am the one whose writing either saves someone time or costs them it.

## october 13

Tue Oct 13 | Ridge Road | 3:30 – 12:30 | shift 2

A quiet shift with little coming through the queue. Started feeling unwell partway through.

- Wednesday and Thursday were already days off, so the timing worked out.

## october 16

Fri Oct 16 | Ridge Road | 5 hours | shift 2

Short shift. Worked five hours while still unwell.

## october 19

Mon Oct 19 | last day | contingent worker

Final day as a CW on the data center operations contract. Resigned after accepting a permanent role.

- Called the agency first, then my manager at the site, so the handover would not land on anyone cold.
- Three weeks on the floor: hardware tickets, vendor shadowing, turnover, and enough of the power infrastructure to know what I still do not know.
- Signed the offer the same day.

## october 20

Tue Oct 20 | NYPL | onboarding

Background check and employment verification for the new role.

- Employment verification flagged two differences against an earlier role: the official title in their payroll system was not the title I used day to day, and my start date was an estimate from the academic calendar rather than the payroll date.
- Supplied W-2s, which match the employer's record. The lesson is to use the dates on the tax documents rather than the term dates when filling these in.

## november 16

Mon Nov 16 | Schwarzman Building | group orientation

Start date for the Junior Network Engineer role at the New York Public Library, IT Infrastructure and Operations. Welcome day for the week's intake, held at the Schwarzman Building rather than at my assigned site.

- Cohort of roughly fifteen: outside hires alongside part-time staff moving into full-time salaried roles, spanning IT, facilities and library services.
- Building tour, then benefits enrolment and role paperwork.
- The role covers LAN, WAN, wireless and internet across NYPL locations, working alongside senior engineers and service providers.
- Notes from here on will be about network infrastructure rather than data center operations.

## november 17

Tue Nov 17 | Andrew Heiskell | onboarding

First day with the network engineering team.

- Met my manager and the team, and people from the other IT departments, devops and cybersecurity among them.
- Workstation setup: accounts, access and equipment handled as the plan for the day rather than as an obstacle to it. Worth contrasting with the first day of the last placement, where access was unresolved and had to be worked around.
- No technical work yet.

## november 18

Wed Nov 18 | Andrew Heiskell | shadowing

Began shadowing the team. Most of the day in calls and planning rather than at a terminal.

- Containment technique: move a host onto its own VLAN and its own subnet, then control the routed boundary with firewall policy. The VLAN removes the layer 2 path to its former neighbours; the separate subnet forces anything leaving through a boundary where policy can be applied; default deny at that boundary.
- Isolation rather than disconnection. The host stays reachable for investigation and remediation while being denied everything else.
- Standing constraint on all planning: patron-facing services stay available.
- Departments each hold one part of a plan; the coordination exists because the parts have to line up.

## november 19

Thu Nov 19 | Andrew Heiskell | exercises

Two role-play exercises alongside the day's meetings.

- Managers' scenario: a recurring issue at a branch where every individual ticket had been answered and closed correctly. Takeaway is that a ticket system measures closure rather than resolution, so root-cause work has to be deliberately scheduled against the incoming queue or it never happens.
- Cross-departmental tabletop on a ransomware scenario, run with the IT-adjacent departments. The composition of the room is the point: the response reaches communications and branch operations, not only IT.
- Running theme of the week: learning what each department does and where the handoffs sit.

## november 20

Fri Nov 20 | remote | documentation

Remote day. Meetings, then first access to Jira and the documentation on the shared drive.

- Spent the day reading the documentation and working back through past tickets to learn the environment.
- A ticket archive records what has actually gone wrong and how often, which is not something a walkthrough conveys.
- Reading someone else's turnover notes six weeks after writing my own for strangers is a fair argument for writing them properly.

## november 23

Mon Nov 23 | learning the environment

Working through the topology and the tools: where things sit, what connects to what, and which system reports on each.

- Different shape of estate from a data center. Concentrated equipment in a few rooms versus many locations all needing to reach the same services, which puts the interesting problems at the edges.
- Noted how much of the routine work is carried out by hand.
- Holding off on conclusions about that. Two kinds of manual step look identical from outside: one is a gap nobody has got to, the other is a safeguard where the human check is load-bearing. Recording which processes look repetitive and coming back to the list once I understand the environment.

## november 24

Tue Nov 24 | vendor product | short week

Short week, with Wednesday a half day ahead of the holiday.

- Introduced to the network consultancy the library works with, including access to a product they are building for the clients they advise.
- Shape of it: an agent over the network. Troubleshooting, configuration changes gated on approval, and a dashboard of device health, with a chat interface over the top.
- Architecture underneath is existing tooling exposed to a model through MCP, so integrations are standard rather than bespoke per vendor.
- Worth recording: "run configurations, with approval" is the two-person check with a model in one of the seats. It automates the diagnosis and keeps the approval.
- Onboarding here has been arranged rather than improvised. No chasing people for introductions.

## november 30

Mon Nov 30 | testing and research

Testing the third-party tool extensively and documenting where it stops.

- Being new is an advantage for this: no established habit of routing around the gaps, and time to write each one down.
- Researched how the parts communicate. An MCP server exposes a system's operations in a standard shape; the model discovers what is available and calls it, so the hard part moves from plumbing to deciding what the model may do with it.
- Raised the in-house question with my manager. He had been working towards the same conclusion, and frames it as control rather than cost: over where data goes, what a tool may touch, and what gets built next.
- The gap was never the idea. It was that nobody had the time to document what the current tool does not reach.

## december 1

Tue Dec 1 | proposal

Saying more in meetings about how we use the tool, where it helps and where we work around it.

- Someone from another department responded by asking why we do not build our own. Third person to reach that conclusion independently.
- The forum for this is the monthly Thursday IT staff meeting: ongoing issues, ideas, and role-play scenarios of the kind run in November.
- Started writing the proposal. Scoped to one first phase rather than the whole platform: what the current tool reaches and where it stops, what the pieces would be, what we would control that we do not today, and what it would cost in time.

## december 2

Wed Dec 2 | proposal review

Worked on the proposal deck, then took it to my manager and asked him to find what was wrong with it.

- The review was for accuracy rather than polish. The deck makes factual claims about a 92-branch estate at three weeks in, and some were wrong.
- Corrections applied. Being wrong in private costs an afternoon; being wrong in the room costs the argument, because a wrong detail puts everything else back under review.
- Going in wanting the security people to argue with it. The proposal touches credentials, data flow, what a model is permitted to do and who can see which branch, and the objections I have thought of are only the ones I was able to think of.

## december 3

Thu Dec 3 | proposal presented | first ticket closed

Presented the proposal at the monthly IT staff meeting. It went well; my manager reports one person, anonymously, did not like it.

- What I had not accounted for: documenting where the current tool stops reads, to the people who chose it and work with it daily, as a critique of what they already do. The evidence that made the case is the same evidence that stings.
- A pitch is also not the same as being transparent. Everything in the deck was accurate, but making a case means choosing what to put in front of a room and in what order, which is a different exercise from laying everything out.
- In a room where people are not used to automation or to change, those choices carry as much weight as the facts do. Worth knowing before the next one rather than working it out afterwards.
- My manager gave me a heads-up to be careful with it, which is the useful half of the outcome. The idea was heard. The framing is the part that needs work, and that is a fixable thing.

Also closed a ticket the same day: added a new SSID template.

- Working in the Meraki and Extreme dashboards. Both are more straightforward than expected; the concepts underneath are the CCNA ones with a management interface over the top, so the learning is where things live rather than what they are.
- First ticket of my own here, six weeks after the last one I closed at the other place.
- Worth recording why a template is the right unit: it is how one change reaches many sites at once, instead of configuring each location by hand. The same problem the proposal is about, already solved for wireless.

## december 4

Fri Dec 4 | documentation

Writing up the SSID template procedure, for the team and so I can follow it again myself.

- A thing done once and not written down has to be worked out from scratch the next time, by me or by whoever picks it up.
- Six weeks ago I was the one reading someone else's notes to learn an environment. This is the other side of that.

## december 7

Mon Dec 7 | meraki guide finished | proposal approvals

Finished the Meraki guide and handed it to the team: how the vendor portal is laid out and how to get from a request to a change without hunting for it.

- Small, but it is the first thing I have produced here that other people use rather than read for context.

Continued the approval conversations for the network platform proposal with the other departments.

- Those conversations turned up housekeeping the network engineering team needs to do before any of it can work.
- We poll several sources for inventory and analytics, and they disagree: duplicate records for the same device, equipment still listed after it is gone, and alerting that is steady in volume without being informative.
- Consequence for the plan: a registry built over records that are wrong returns wrong answers with more confidence than the scattered sources do. The cleanup is the first phase of the work, not a prerequisite to be assumed away.

## december 8

Tue Dec 8 | documentation | scope

More work on the guide, which is turning into a survey of the tooling: what we have, what each one covers, and where one stops and the next begins.

- Writing a procedure down means learning it well enough to explain it to someone who cannot ask a follow-up question, which is a higher bar than using it once.
- That survey is the same information the housekeeping needs. You cannot resolve two sources that disagree without knowing what each is supposed to hold and which should be believed. The documentation and the cleanup are one piece of work, not two.

On scope, from the approval conversations.

- A proposal that depends on other teams only moves if those teams can tell what is being asked of them. Vague scope gets no yes and no no, so it sits.
- Same lesson 4900 taught first, through the learning agreement and the project proposal: a scope specific enough to disagree with is what makes the conversation useful.

## december 9

Wed Dec 9 | documentation | standing invitation to meetings

Continued finishing the guide, past the point where it was already useful to me.

- The probation period here is six months. My own read is that I have been proactive with it: the guide, the testing that mapped where the third-party tool stops, and the proposal that came out of that were all work I went and found rather than work handed to me.

My manager offered that I can sit in on meetings as a pair of eyes and ears, contributing or asking questions only if I want to.

- The obligation-free part is what makes it work. No position to prepare, no contribution to manufacture to justify the chair.
- Directly useful after the third: what went wrong there was reading the room, not the technical content. Time spent watching how things get raised and what gets pushback is the way to close that, and this is the no-stakes version of it.

## december 10

Thu Dec 10 | firewall HA flapping | IT christmas party

Took one of the noisy alerts and worked it properly: a firewall pair flapping between primary and secondary instead of settling.

- First time on firewalls. The concept carried over from HSRP: two devices negotiating which one is live, and something making them disagree.
- Worked up the OSI layers to narrow it to the link between the firewalls and the switch they connect through, rather than anything internal to either firewall. Logs, plus looking up diagnostic commands for an unfamiliar platform as I went.
- Not resolved. It needs a packet capture taken while it is flapping, because logs record that a failover happened and not why the pair stopped agreeing. The open question is physical — cable, optic, port — versus OS level, and those are different fixes with nothing in common but the symptom.
- Correction to Monday's note: this category of alert is not uninformative, it is unsorted. Opening one turned up a real recurring fault. Different problem, different fix, and it belongs in the housekeeping.

Department Christmas party, with games and awards given out across IT.

- First setting here that was not transactional. Meetings, tickets and approval conversations all teach you what a department does; none of them teach you much about the people in it.
- My department won one of the awards and I was invited to stand with it alongside my manager, under a month in and with no part in the work being recognised.
- Welcome day was November 16th, a group tour with fifteen strangers. Worth recording the distance between those two days while the contrast is still sharp.
