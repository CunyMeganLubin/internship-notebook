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
