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
