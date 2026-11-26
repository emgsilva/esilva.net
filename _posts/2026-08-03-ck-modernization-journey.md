---
layout: post
title: "Circle K eMobility: A Journey of Sustainable Scaling Through Continuous Modernization"
permalink: /case-studies/ck-emobility-modernization
visible: false
---

### Summary

This deep-dive article provides a detailed overview and analysis of the evolution of the Circle K eMobility organization since 2018. It explores how this organization began in Norway and evolved through different phases to address scaling and expansion needs, and how its products, organization, and architecture transformed to meet those demands. We share the main challenges, improvement interventions, and insights from the different phases of this journey. We also explore how the organization adopted a continuous modernization and improvement approach, focused on learning and evolving its capabilities to support necessary growth (e.g., new locations, new products) in a more sustainable way. The stories, patterns, and lessons shared here can offer good practices and considerations for leaders, architects, and practitioners in growing organizations who are evolving and modernizing their organization, teams, and systems as they scale, without relying on disruptive "big reorgs".

**Authors:** This article was written by <a href="https://www.linkedin.com/in/emgsilva">Eduardo da Silva</a> (Independent Consultant specialized in Enabling Continuous Modernization, working with Circle K eMobility since 2023), with input and feedback from <a href="https://www.linkedin.com/in/jsolhoy">Jan Solhoy</a> (CPTO Circle K eMobility from 2022 to 2026), <a href="https://www.linkedin.com/in/guro-fladvad-st%C3%B8rdal-38a7b0a3">Guro Stordal</a> (Director of Technology Circle K eMobility), and <a href="https://www.linkedin.com/in/kassian-p-473b5475">Kassian Pause</a> (Director of Product Circle K eMobility).

> Throughout the article, we highlight insights, patterns, and anti-patterns in 💡 boxes. The [Key Lessons](#key-lessons) at the end summarize them.

> **A note on perspective:** Part 1 covers the years before I (Eduardo) started working with Circle K eMobility, so it describes the organization in the third person. From Part 2 on, "we" refers to the modernization team: people from across Circle K eMobility, Nick Tune, and me.

> **Credits:** Special thanks to everyone at Circle K eMobility. The outcomes and accomplishments we highlight in this article are the result of your daily efforts. Keep up the good work.

> You can also check out the <a href="https://esilva.net/talks/#ffc_2025">FastFlowConf 2025 talk</a>, which provides a short summary of this journey.

<div class="offer-box">
    <h3 class="offer-box__title"><b>ℹ️ I offer consulting services and products on this topic</b></h3>
    <p>The approaches in this article, such as Modernization Enabling Teams, Kickstarter Workshops, and domain modernization Taskforces, are the ones I bring to my work with organizations. If you are facing similar challenges, feel free to <a href="mailto:eduardo@esilva.net">contact me</a>, or check the <a href="#working-together-on-modernization">end of this article</a> for how I may be of help.</p>
</div>

### Table of Contents

- [Circle K eMobility](#circle-k-emobility)
- [Part 1: Startup Phase (2018 - 2022)](#part-1-startup-phase-2018---2022)
  - [Organization Overview](#organization-overview)
  - [Expansion Outside Norway](#expansion-outside-norway)
  - [Growth and Scaling Challenges](#growth-and-scaling-challenges)
  - [Improvement Interventions](#improvement-interventions)
  - [Reaching a Turning Point](#reaching-a-turning-point)
- [Part 2: Scaling Up Sustainably (2022 - 2024)](#part-2-scaling-up-sustainably-2022---2024)
  - [Platform Strategy: Deeply Understanding the Challenges and Landscape](#platform-strategy-deeply-understanding-the-challenges-and-landscape)
  - [Kickstarting Architecture Modernization](#kickstarting-architecture-modernization)
  - [First Domain Modernization Kickstarter Workshop](#first-domain-modernization-kickstarter-workshop)
  - [Overview of Domain Modernization Process \& Tools](#overview-of-domain-modernization-process--tools)
  - [Pivotal Workshop: Customer Experiences](#pivotal-workshop-customer-experiences)
  - [Reorganizing Around Domains, and First Outcomes](#reorganizing-around-domains-and-first-outcomes)
- [Part 3: Towards Cross-Functional Value Streams (2024 - Now)](#part-3-towards-cross-functional-value-streams-2024---now)
  - [Breaking Silos Beyond Product \& Technology](#breaking-silos-beyond-product--technology)
  - [Cross-Functional Value Streams Operating Model](#cross-functional-value-streams-operating-model)
- [Closing Remarks](#closing-remarks)
  - [Key Lessons](#key-lessons)
- [References](#references)

## Circle K eMobility

Circle K is a company focused on convenience and fuel retailing. It operates on a global scale, with more than 14,000 stores across more than 25 countries.

Over the past decade, Circle K has made a strategic shift to increase its support for Electric Vehicle (EV) charging. As an established company with extensive infrastructure, its mission is to complement and extend its existing offerings while supporting the ongoing transition to EVs.

To accomplish that, Circle K created a new organization called "eMobility". This organization was launched in Norway in 2018 and has since expanded to several European countries, with plans to continue scaling globally.

In this article, we share the journey of starting up and scaling up this organization, along with the challenges it faced and the improvements made over the years to cope with the rapid growth it required.

<div align="center"><img src="/assets/ck-emobility-growth.png" alt="Figure - Circle K eMobility Journey of Growth" /></div>
<div class="image-caption">Figure - Circle K eMobility Journey of Growth</div>
<br>

## Part 1: Startup Phase (2018 - 2022)

The focus of this first phase was on kickstarting and validating things. This is why the starting initiative was called "Norway as a Lab". That framing had a clear objective: to experiment and learn how Circle K could grow its capabilities in Electric Vehicle (EV) charging and the emerging ecosystem around it.

<div align="center"><img src="/assets/ck-emobility-startup-phase.png" alt="Figure - Startup phase" /></div>
<div class="image-caption">Figure - Startup phase</div>

<br>

It is important to highlight that doing so in Norway was also strategic, since Norway has been a worldwide pioneer in EV adoption, with strong incentives and widely available charging infrastructure compared with other countries.

### Organization Overview

> **Note:** Throughout this article, we use Team Topologies [[TT](#tt)] visualizations to depict the organization across its phases over the years. To get a quick overview of the basic Team Topologies elements, check this page: <https://teamtopologies.com/key-concepts>

The following diagram provides an overview of the organization at its start, around 2018.

<div align="center"><img src="/assets/ck-emobility-tt-phase1.png" alt="Figure - Team Topologies Phase 1 - Startup" /></div>
<div class="image-caption">Figure - Team Topologies Phase 1 - Startup</div>

<br>

As the diagram shows, the organization was essentially one team of Business, Sales, Operations, and Network people. Business and sales people focused on exploring opportunities to establish charging locations, while operations and network people were more hands-on with setting up and managing the infrastructure. This was a small group of people who worked very closely together as a startup. Their focus was on Norway and, in particular, B2C customers.

At this stage, they decided to buy and leverage a white-label "All-in-One Charging Platform". This platform provided all the necessary basic capabilities to get started, including charger commissioning, charger management, charging apps, and payment.

As shown in the diagram above, this was an external platform for Circle K eMobility. The team embraced the idea of leveraging these capabilities through a third-party partner. This was a strategic move, as the organization was small and focused on experimentation, learning, and positioning itself in Norway's booming EV market. So, building all of these basic capabilities was not (yet) a priority and, if anything, would have hindered that mission.

<div class="insight-card">
    <div class="insight-card__title">💡 Don't optimize too early, but make sure you can modernize continuously</div>
    <div class="insight-card__body">Often, organizations try to "optimize" all their capabilities too early, which stifles their ability to develop the most important and unique capabilities for their current context and specific needs. The other extreme may also be dangerous: an organization that takes too many shortcuts and lacks the conditions for sustainable evolution. Ideally, organizations should strive to enable continuous modernization <a href="#enabling-continuous-modernization">[Enabling_Continuous_Modernization</a>], strategically focus on the most pressing needs they face at the moment, and embrace the fact that certain capabilities will naturally be modernized when they become critical to achieving business goals and creating value. In the following sections, we explore this principle in depth.</div>
</div>

### Expansion Outside Norway

Around 2021, building on the experimentation and validation learnings from Norway, eMobility began expanding into other Scandinavian countries.

<div align="center"><img src="/assets/ck-emobility-expansion-outside-norway.png" alt="Figure - Expansion outside Norway" /></div>
<div class="image-caption">Figure - Expansion outside Norway</div>

<br>

At the time, there were a few hundred Charge Points running on the initial platform setup, and this growth also meant establishing a "Competence Center" and placing greater focus on operational support to enable that expansion. At the same time, there were steps towards supporting a fully digital charging experience, built on top of the white-label platform in use.

Even though during those first years there was a strong focus on experimenting and validating, there was also a clear goal of building a strong foundation of competence and a team with the right skills and mindset to cope with the organization's rapid growth. This was a deliberate and crucial focus, as we can see in the following testimony from Hakon Stiksrud, VP of Global eMobility.

<div align="center"><img src="/assets/ck-emobility-hakon-testimony.png" alt="Figure - Testimony Hakon Stiksrud" /></div>
<div class="image-caption">Figure - Testimony Hakon Stiksrud</div>

<br>

### Growth and Scaling Challenges

The years went by, and the growth continued; so did the ambitions to scale further. Naturally, this also meant that challenges in supporting that scaling began to emerge. The following diagram details some of the most relevant challenges observed around 2021.

<div align="center"><img src="/assets/ck-emobility-tt-phase2.png" alt="Figure - Growth and scaling challenges" /></div>
<div class="image-caption">Figure - Growth and scaling challenges</div>

<br>

In particular, there were four main challenges:

- **New business domains started emerging (e.g., B2B and Home Charging)**, requiring additional capabilities.
- **Scaling to new geographies required customizations** that the existing setup was not designed to accommodate.
- **New products and geographies required more advanced "Charging Operations" capabilities** than the initial setup provided.
- **Off-the-shelf (white-label) apps offered limited room to tailor experiences** to the new domains and geographies.

These challenges were natural at this stage of the business and were driven by its growth and expansion. As these challenges and signals became clearer, the organization took several improvement interventions to address them.

<div class="insight-card">
    <div class="insight-card__title">💡 Listen to the signals for evolution</div>
    <div class="insight-card__body">Every successful business will eventually have growth challenges. They are not bad; they are a natural part of the journey of growing and coping with changes in customers and the market, and other elements of the "Environment", such as technological and regulatory changes. Organizations should not try to avoid these challenges or try to prepare for them too early. Instead, they should strive to have the conditions to listen to these "signals" and to respond to them effectively. This is a core principle of enabling continuous modernization <a href="#enabling-continuous-modernization">[Enabling_Continuous_Modernization</a>] in organizations.</div>
</div>

### Improvement Interventions

Informed by those challenges and signals for evolution, the organization took several improvement steps. The following diagram details the main improvement interventions (✅).

<div align="center"><img src="/assets/ck-emobility-tt-phase3.png" alt="Figure - Improvement interventions to cope with growth challenges" /></div>
<div class="image-caption">Figure - Improvement interventions to cope with growth challenges</div>

<br>

In essence, there were two main areas of improvement:

✅ **Kickstart In-house Product Management, Design, and Engineering capabilities** to meet the increasing demand for customized product development across new lines of business and expanding geographies. The focus was on increasing the organization's capabilities in Product Management, Product Design, and Engineering. This was done by hiring for those roles and establishing those functions in the organization. Product Management and Product Design joined the existing team in Oslo, Norway, while Engineering Teams were set up in Warsaw, Poland. This move was also fundamental to going beyond what "white-label mobile apps" could offer. Now, these new people could create apps tailored to the organization's needs and improve the charging experience.

✅ **Improved Charging Platform capabilities** to support the more advanced charging operations capabilities required by new products and geographies. To that end, a decision was made to adopt a second, more feature-rich platform.

With these improvements, the company was better equipped to cope with the urgent need to expand its product line and enter other Scandinavian countries.

### Reaching a Turning Point

Even though the improvement interventions introduced in the previous section worked for a while, the company's growth continued at a rapid pace. This meant hiring more people and creating multiple teams focused on the different activities that the original small multidisciplinary team handled. For example, new Business Development, Sales & Marketing, and Product Management teams were set up, among others. Also, the Engineering teams were growing to keep up with the increased demand to build new custom capabilities across the different domains and countries being supported. This rapid growth was a natural consequence of the success of the first years of activities.

However, at this stage, there was an intense focus on building new features and scaling the key functions needed to continue growing the business. As a result, the architecture of teams and systems grew rather organically. As depicted in the following diagram, at this point, several teams were working together on the same systems and problems, with many unclear (or "undefined") interactions with each other because their focus and scope of work were blurred.

<div align="center"><img src="/assets/ck-emobility-tt-phase4.png" alt="Figure - Undefined teams and interactions" /></div>
<div class="image-caption">Figure - Undefined teams and interactions</div>

<br>

<div class="insight-card">
    <div class="insight-card__title">💡 Make "undefined interactions" and "undefined team types" explicit</div>
    <div class="insight-card__body">As you can see in the diagram above, there are several "undefined interactions" and "undefined team types". When modeling organizations using Team Topologies language, it is important to express that these "undefined" teams and interactions exist and don't fit the fundamental Team Topologies team types or interaction modes. Being explicit about these, particularly when they are "undefined", is very important, as it makes clear that attention and intervention are needed to move towards a "valid" team type and interaction mode.</div>
</div>

These unclear team boundaries and scope led to complex interactions and work dynamics, which made it harder to support a sustainable, fast flow of value creation.
For example, the Product team, based in Oslo, Norway, together with business stakeholders, would define requirements and projects for the Engineering Teams based in Warsaw, Poland. The Engineering Teams were building the necessary systems to support the company's products, but the work was organized rather organically, with several teams implementing changes on the same systems, which combined many distinct capabilities. Over time, this made the systems and the teams' work increasingly entangled.

<div align="center"><img src="/assets/ck-emobility-tt-phase4-challenge-bbom.png" alt="Figure - Entangled systems and teams" /></div>
<div class="image-caption">Figure - Entangled systems and teams</div>

<br>

<div class="insight-card">
    <div class="insight-card__title">💡 Organic growth tends to entangle systems and teams</div>
    <div class="insight-card__body">When many teams add logic for different problems to the same systems, without clear boundaries, the result is what is often called a "Big Ball of Mud" <a href="#bbom">[BBoM</a>]. This is a very common pattern in fast-growing organizations, since the focus is (rightly) on delivering new capabilities. The important thing is to recognize the signals early and create the conditions to gradually untangle those systems and teams along clearer domain boundaries.</div>
</div>

In parallel, the external platforms that helped the organization move fast in the first years were becoming less suited to the needs that came with growth. In particular, some capabilities that were core to new offerings were difficult to adapt or extend through external partners, which led to additional in-house work to bridge those gaps. That became even more evident when expanding into new regions.

<div align="center"><img src="/assets/ck-emobility-tt-phase4-challenge-outsourced-core.png" alt="Figure - Challenges of relying on external platforms for core capabilities" /></div>
<div class="image-caption">Figure - Challenges of relying on external platforms for core capabilities</div>

<br>

<div class="insight-card">
    <div class="insight-card__title">💡 Outsourcing core domains hinders your ability to move fast and differentiate</div>
    <div class="insight-card__body">"Own the core domains" is a key strategic pattern from Domain-Driven Design (DDD). Companies that outsource their "core domains", or highly differentiating capabilities, tend to have difficulty moving fast, since these often change frequently and require unique in-house knowledge, development, and continuous experimentation. It is essential that companies own those core domains and capabilities and can evolve them as they see fit. This is a fundamental consideration for build-vs-buy strategies. This does not mean everything must be built in-house: related, non-differentiating capabilities can still be bought off the shelf or outsourced. Still, the capabilities that are core and that we know will change often, or that require very specific domain knowledge, should NOT be outsourced to external partners.</div>
</div>

The combination of rapid growth and market demand with an architecture of systems and teams (the "Sociotechnical Architecture") that had not been designed for that scale meant the organization was reaching the limits of its ability to keep up with the growth around it.

Even though these signals were challenging, they were very clear, and the eMobility leadership listened and took action, marking a pivotal moment for the organization. Amid rapid change and market demands, they took a step back, decided to "slow down", and fix fundamental aspects of their approach and operating model. Given their growth and scaling needs, it became clear they needed to pivot towards a model in which they "own the core" capabilities of their business and adopt an operating model suited to meet customer and market demands. And that is what happened, triggering the next phase of the organization's evolution focused on "scaling up sustainably".

<div class="insight-card">
    <div class="insight-card__title">💡 Growth challenges are a natural consequence of success</div>
    <div class="insight-card__body">This is a good thing. Often, companies try to get it all right on the first try, but that is very difficult, if not impossible. Some see growth challenges as mistakes; however, they are natural elements of a healthy and successful company. One of the most important principles, though, is to embrace a continuous process of learning, taking the "next best action" in context, and adapting over time. Still, it is important to avoid known anti-patterns, such as outsourcing your core capabilities to generic platforms, as discussed in previous paragraphs, or making decisions that make certain potentially good options very difficult or impossible in the future (often these are important architecture and business decisions). This is hard, but considering these important patterns and principles should help navigate these journeys of growth.</div>
</div>

## Part 2: Scaling Up Sustainably (2022 - 2024)

Motivated by the major challenges shared in the previous section, and with the goal of achieving a more sustainable, fast flow of value creation, the eMobility leadership set a simple goal for this phase: "design for speed, scale and adaptability". This led to a series of objectives detailed in the following diagram.

<div align="center"><img src="/assets/ck-emobility-phase2-scaling-sustainably.png" alt="Figure - Designing for speed, scale and adaptability" /></div>
<div class="image-caption">Figure - Designing for speed, scale and adaptability</div>

<br>

To accomplish those objectives, the following activities were defined:

- **Clarify the domains and product capabilities within eMobility** to gain a clear understanding of how best to build and evolve them.
- **Refactor the platform from a monolith to a microservices-based architecture** to address sociotechnical architecture scalability challenges and the distinct domains emerging within the organization.
- **Refine the sourcing strategy** for each capability within the organization's domains to ensure a suitable approach is taken.
- **Define an operating model** that supports the growth strategy and addresses the current blockers and gaps.
- **Improve the culture and work style** to foster the traits and behaviors that enable the organization to continue scaling and handle the rapid growth it needs.

To begin addressing the challenges and achieving these objectives, a working group began working on these activities, calling the effort the "Platform Strategy".

### Platform Strategy: Deeply Understanding the Challenges and Landscape

The "Platform Strategy" aimed to develop a clear picture of the landscape, including existing capabilities, challenges, key developments, etc. This deep understanding was meant to enable the group to define better interventions and strategies for improvements.

In practice, this meant several working sessions with people from different teams in the eMobility organization, particularly those in the product and technology teams.

For example, Value Stream Mapping sessions were held to map the most important activities in eMobility. Based on those activities, the group identified a first list of candidate domain boundaries for the different capabilities in eMobility. To sanity-check whether these were reasonable starting points, they used the "Independent Service Heuristics (ISH)" [[ISH](#ish)] from Team Topologies to assess whether these candidate domains exhibited traits of being independent elements. The outcome was positive for most of them, giving the group confidence to further explore those candidates.

At this point, the working group and eMobility leadership had a good enough understanding of the landscape and challenges to address. It was also clear that this would not be a simple undertaking and that considerable effort and time would be required to address the current challenges. They also realized that going deeper into this type of modernization journey would benefit from specific experience that complemented the internal knowledge. To address that, they decided to start a collaboration with two (sociotechnical) architecture modernization experts: Nick Tune and me.

<div class="insight-card">
    <div class="insight-card__title">💡 Bring in external help as enablers, not as a new dependency</div>
    <div class="insight-card__body">When an organization lacks the skills and experience to undertake complex modernization efforts, collaborating with external consultants and experts can help overcome those gaps more quickly. When done well, it also enables the organization to learn and develop the skills and capabilities needed to become "self-sufficient" in approaching similar challenges in the future. For that to happen, it is fundamental that this collaboration be defined as a partnership in which the external consultants help the organization learn and become self-sufficient in those areas, i.e., they act as "enabling agents" (as in Team Topologies' Enabling Teams). If that is not the case, the organization will create yet another dependency, which potentially creates new bottlenecks and constraints.</div>
</div>

### Kickstarting Architecture Modernization

When Nick Tune and I (Eduardo da Silva) started working with eMobility, we positioned ourselves as an "Enabling Team" with the mission of framing, kickstarting, and facilitating the complex modernization efforts started in the Platform Strategy initiative. My focus was on setting up and facilitating the modernization: forming the Architecture Modernization Enabling Team (AMET), running the Kickstarter Workshops, and helping internal teams take ownership of the modernization over time.

<div align="center"><img src="/assets/ck-emobility-eduardo-nick-enabling-team.png" alt="Figure - Eduardo da Silva and Nick Tune (Modernization Consultants) as an Enabling Team" /></div>
<div class="image-caption">Figure - Eduardo da Silva and Nick Tune (Modernization Consultants) as an Enabling Team</div>

<br>

With a clear mandate from eMobility leadership to support deep modernization efforts, Nick Tune and I began several initiatives to become acquainted with the organization's challenges. The sense-making and understanding work done in the previous months provided a great starting point, but now it was time to go even deeper.

The question then was: "In which domains and capabilities should the modernization efforts start?" There were about 12 candidate areas; however, after a few discussions with people from different functions and perspectives, it became evident that one area was, at the time, a "major blocker" for many of the strategic activities underway, including upcoming important business initiatives related to expansion into other countries. This area concerned platform capabilities to support charging activities. This was clearly a core domain for eMobility, but at the time its capabilities were spread across external platforms and several in-house systems, which made them hard to evolve. Given this, it became clear that focusing on this area and its "constraints" would help address several challenges.

<div class="insight-card">
    <div class="insight-card__title">💡 Start with the biggest blocker</div>
    <div class="insight-card__body">Understanding where problems are is important, but starting to move is even more important. Do not try to analyze everything until everything seems right; there is always more to analyze, and doing so will slow things down and undermine your ability to improve. Focus on starting somewhere, preferably at the "big blockers" or "constraints". This does not mean we don't "zoom out" to create a "good enough" understanding of the whole organization and how things connect. Those exercises are very important. However, particularly when starting a broad modernization effort, it is essential that we make real progress in specific areas so we can better understand the challenges and help everyone engage with these important modernization developments. People need to be involved and see things moving to truly embrace complex change around them.</div>
</div>

To gain that "good enough understanding" of the situation, Nick Tune and I spent about two weeks conducting 15+ listening sessions with people from all functions and teams involved in the selected area. As the name suggests, these sessions were focused on "listening". As modernization consultants and facilitators, we had opinions, but in these sessions we kept them to ourselves and focused on listening to the concerns, ideas, and opinions (and feelings) of the people working to evolve this area. Through these sessions, we gained a deeper understanding of the challenges at hand and, with those insights, could define effective follow-up activities to address them. These sessions were also important for bringing people together and helping them become aware of upcoming activities in which they would continue to be involved and be affected by different decisions.

The outcome of the listening sessions was a better understanding of several clusters of challenges and topics to explore. With that, we began shaping ideas for next steps to explore and address those challenges. However, to effectively kickstart those activities and ensure strong support not just for the next step but throughout the entire modernization effort ahead, we established an "Architecture Modernization Enabling Team (AMET)" [[AMET](#amet)]. The AMET is an enabling team focused on kickstarting and facilitating complex modernization efforts. The following diagram provides an overview of the introduction given to teams when we kicked off the eMobility AMET.

<div align="center"><img src="/assets/ck-emobility-amet.png" alt="Figure - Architecture Modernization Enabling Team (AMET)" /></div>
<div class="image-caption">Figure - Architecture Modernization Enabling Team (AMET)</div>

<br>

As the diagram above shows, the AMET had a mix of people from different functions. It included the Product & Technology Director (sponsor and connector to the eMobility Management Team), Architects (with a deep understanding of the business and technology contexts in eMobility), a Group Product Manager (who had been pivotal in helping kickstart product management in the organization), and a Software Development Manager (or Engineering Manager, highly involved in setting up the engineering teams and with a deep understanding of their situation and challenges).

This combination of people gave us a lot of knowledge and understanding of the situation but, very importantly, also gave us a strong leadership position to drive and orchestrate key activities and decisions and to address any challenges related to modernization across all teams and topics in eMobility.

<div class="insight-card">
    <div class="insight-card__title">💡 Modernization Enabling Teams (and Taskforces) need the mandate and authority to drive important decisions</div>
    <div class="insight-card__body">Unfortunately, the following is still a common pattern in many organizations: some good workshops take place, awareness of challenges and possible improvements increases, but no real change happens on the ground. This is why it is fundamental to empower the people who can facilitate the execution of modernization and give them the mandate to drive important changes. This does not mean they are the "dictators of the modernization"; they are still working with everyone affected by the challenges. Still, they should be able to help drive the necessary changes and support people who are blocked along the way, particularly when these occur across multiple teams and areas of the organization, where decision-making boundaries tend to be blurred. That is a rather common situation, and this team should help navigate it.</div>
</div>

### First Domain Modernization Kickstarter Workshop

With the decision on the domain to kickstart the modernization efforts, the AMET started organizing the first in-person workshop, a "Kickstarter Workshop" [[Kickstarter_Workshop](#kickstarter-workshop)]. This is a workshop technique Nick Tune and I developed to build a deep understanding of the domains to be modernized and to kickstart modernization efforts with high involvement from people with knowledge of those domains, including those building the actual solutions to those domain problems. In this case, this was a group of about 30 people from business, product, engineering, and other important areas, such as network operations (very important for EV charging).

<div align="center"><img src="/assets/ck-emobility-first-kickstarter-workshop.png" alt="Figure - First domain modernization kickstarter workshop" /></div>
<div class="image-caption">Figure - First domain modernization kickstarter workshop</div>

<br>

The workshop had several activities, but the core activity focused on using Event Storming (and other collaborative modeling techniques) to map out the domain, discuss its key journeys, and begin aligning on the different "subdomains" within it. This mapping was done with the whole group and, at times, seemed chaotic, particularly as groups mapped their first flows and important journeys in parallel on a big, empty wall, using Post-its of different colors.

However, after that first "chaotic exploration", we brought everyone in front of the wall and started walking through everything that had been mapped. This walkthrough of the timeline (wording from Event Storming) helps bring everyone onto the same page and to a shared understanding, including necessary discussions and clarifications when things are unclear. This effort can take several hours; in this case, it took more than a day. However, it was worth it, as at that stage we had a good map of the domain, including where the challenges were and some initial ideas for possible improvements and interventions.

<div align="center"><img src="/assets/ck-emobility-first-domain-mapped.png" alt="Figure - First domain mapped" /></div>
<div class="image-caption">Figure - First domain mapped</div>

<br>

Furthermore, this workshop was not just a mapping exercise. It was also a means to bring all the people involved in this area of the organization together, raise awareness of the modernization efforts about to begin, and, in a sense, make clear they were very much in the driver's seat to make them happen. This was challenging for many people, as it was the first time these topics had been discussed in such depth, and by the end of the day, it was clear that quite a few changes were needed. That made many people feel uncomfortable, as it meant that things would be changing around them. However, in this group, there was also considerable excitement, as they knew first-hand how hard it was to evolve their systems and create the necessary innovations. So, knowing that improvements were coming and that there would be space and support to build things right made most people rather receptive to the changes ahead.

<div class="insight-card">
    <div class="insight-card__title">💡 Involve the people with their hands on the problems from the beginning</div>
    <div class="insight-card__body">This will not only help you maximize learning and understanding of the problems at hand, but also ensure that the people who will actually be driving the changes "on the ground" are engaged and moving in the same direction. Ideally, they are the ones driving all of these activities. Still, when starting something, they often need a helping hand to get it kickstarted.</div>
</div>

### Overview of Domain Modernization Process & Tools

After that first domain, we applied a similar process to other domains. Below is a "one-pager" describing the three-step process we refined to gradually modernize each domain.

<div align="center"><img src="/assets/ck-emobility-modernization-process-tools.png" alt="Figure - Modernization process and tools" /></div>
<div class="image-caption">Figure - Modernization process and tools</div>

<br>

We always started by gaining a deeper understanding of the domain, its capabilities, important challenges, etc. We did that through interviews with different people. Then we would do Event Storming or Value Stream Mapping, typically in person, to map all essential capabilities in the domain and discuss the challenges and opportunities with domain experts and teams working within it.

After that, we typically focused on further "validating the domains", which basically meant further exploring the outcomes of the workshops. In particular, we sought to understand and validate the nature of the capabilities identified, using, for example, Wardley Maps [[Wardley_Maps](#wardley-maps)] or Core Domain Charts [[Core_Domain_Charts](#core-domain-charts)], so we could shape our sourcing and approaches to build and evolve those capabilities. This was very important, since many supporting capabilities could be provided by partners without negative implications. However, as discussed in previous sections, a key strategic move here was "owning the core", i.e., we wanted to avoid relying on external platforms for "core domains", where we need the freedom to address our specific challenges and needs.

The last phase of the process, typically the longest, was about establishing or refining the actual domain(s) in question. In practice, this meant ensuring that the identified and validated domains were owned by empowered product teams, who would then own and evolve the capabilities within those domains. It is important to recognize that this process took time and often required refactoring, since those capabilities were previously mixed into the same systems or provided by external platforms. To ensure this longer-term work progressed gradually, the AMET maintained a modernization roadmap and overview that mapped all domains and capabilities and their modernization status. This was a great artifact for guiding and supporting the important discussions that needed to happen.

<div class="insight-card">
    <div class="insight-card__title">💡 A central Modernization Enabling Team (AMET) facilitates the overall modernization; dedicated Taskforces drive each domain</div>
    <div class="insight-card__body">In all of these phases, and as we began working with different domains, it became clear that the original AMET could not deep-dive into the detailed activities involved in validating and establishing each domain. These are complex and require significant time and a deep understanding of the domains. To address that, we introduced the idea of "Modernization Taskforces", which, in essence, can be seen as more localized AMETs with the purpose of driving specific domain modernization activities. They would still have support from the central AMET on various topics; for example, I would help facilitate the Kickstarter Workshops or the first Wardley Mapping sessions. However, the Domain Modernization Taskforce would continue to drive the specific activities within their domain. This proved to be a very effective pattern: a clear driver for the whole modernization in the central Modernization Enabling Team, and more localized and focused Domain Modernization Taskforces to make sure that the execution of the modernization happens with the right level of knowledge, expertise, and capacity in each of the domains.</div>
</div>

### Pivotal Workshop: Customer Experiences

Even though the initial efforts were focused on specific domains to kickstart learning and modernization, it soon became clear that we needed a more holistic understanding of the landscape and clearer alignment to accelerate modernization.

To accomplish that, we organized a large, carefully prepared workshop: more than 30 people in one room for three days, taking our time to create a detailed overview of all the customer experiences. From that "outside-in" view, we then mapped all the important domains of eMobility onto those experiences.

<div align="center"><img src="/assets/ck-emobility-all-cx-workshop.png" alt="Figure - All customer experiences workshop" /></div>
<div class="image-caption">Figure - All customer experiences workshop</div>

<br>

Another key goal of this workshop was to understand the key groupings of domains in eMobility. At this phase of modernization, it became clear that we needed to understand how to decentralize product development activities, given the different concerns, the products being created, and the users leveraging them. By examining these natural boundaries, we were able to determine how to align the teams and domains to work more effectively. As an outcome of this workshop, we identified two main customer-facing "Product Groups" (one aligned with B2C customers and another with B2B customers) and an internal-facing platform (which would implement all the core capabilities used to build the eMobility products for B2C and B2B customers).

<div align="center"><img src="/assets/ck-emobility-all-cx-workshop-outcome.png" alt="Figure - Outcome of the all customer experiences workshop" /></div>
<div class="image-caption">Figure - Outcome of the all customer experiences workshop</div>

<br>

### Reorganizing Around Domains, and First Outcomes

The customer experiences workshop and follow-up activities helped accelerate several important modernization steps, evolving the eMobility team topology toward the model shown in the following diagram.

<div align="center"><img src="/assets/ck-emobility-tt-phase5.png" alt="Figure - Domains reorganization towards clearer product groups" /></div>
<div class="image-caption">Figure - Domains reorganization towards clearer product groups</div>

<br>

The main change here was to move towards a model in which teams own and evolve specific domain capabilities, and with that start untangling the systems and several other elements that were increasingly slowing down the ability of eMobility to continue scaling and expanding. Still, as the diagram shows, the systems were still crossing teams and product groups. Understanding the natural domain boundaries is not the same as transforming and "refactoring" your systems and teams to align with them. However, taking this step, aligning the leadership of those product groups, and prioritizing the necessary modernization work (which included important cross-product collaboration efforts) were essential to see this evolution through. In practice, the modernization (and refactoring) work took more than two years, during which teams gradually evolved the landscape while continuing to deliver business value.

This is hard work and requires "rewiring" the organization's operating model. However, as the following diagram shows, the investment started paying off, and we observed positive trends across several dimensions. For example, teams had fewer dependencies on each other, which made it easier to achieve their goals, and work flowed faster through delivery. Overall, this was a big step forward in addressing the blockers highlighted in the previous sections and created a solid foundation to continue scaling eMobility to more countries and to new products.

<div align="center"><img src="/assets/ck-emobility-modernization-improvements-outcomes.png" alt="Figure - Modernization improvements outcomes" /></div>
<div class="image-caption">Figure - Modernization improvements outcomes</div>

<br>

## Part 3: Towards Cross-Functional Value Streams (2024 - Now)

The improvements and modernization described in the previous sections were a big step towards a more sustainable flow of value creation. They established clearer boundaries across all product and platform domains within the organization and ensured that teams were properly set up to own and evolve them sustainably. This phase of modernization mostly involved people from "Product and Technology", who are responsible for understanding, prioritizing, building, and evolving the different capabilities and systems in those domains.

This is a strategic move [[ProdTech](#prodtech)] that many organizations are increasingly investing in, as it addresses the most common blocker to the fast flow of value creation: the people who understand, prioritize, build, and evolve the domain and platform capabilities sit in separate "product" and "technology" silos. Addressing this constraint is crucial to maximizing the ability to learn, design, and decide, and, in turn, to maximizing value creation.

<div align="center"><img src="/assets/prod-tech-silos.png" alt="Figure - The product and technology silo (classic organizational constraint)" /></div>
<div class="image-caption">Figure - The product and technology silo (classic organizational constraint)</div>

<br>

### Breaking Silos Beyond Product & Technology

The Product and Technology silo is often the biggest constraint to address and, as such, should be the first focus for most organizations' modernization efforts. However, once that constraint is addressed, there are often still many other aspects organizations can explore to further improve their value-creation effectiveness. This is exactly what we did at Circle K eMobility. Once we improved the product and technology structures and dynamics, we began exploring several other challenges that affected our ability to build and deliver value.

We can understand where those constraints are by exploring the end-to-end value-creation journey. In our case, it was clear that several functions and teams outside Product and Technology played crucial roles in those activities. Those "supporting functions" were crucial; still, they had their own ways of working and planning, which were not yet connected with the newly created Product Groups and their teams. This made the work across these teams and groups harder to align than it needed to be. In essence, the interactions and ways of working among the Product and Technology "Product Groups" and the supporting functions were unclear and undefined, as were their boundaries, as shown in the following diagram. So, as the next step of the modernization journey, we focused on exploring how we could improve those boundaries and dynamics.

<div align="center"><img src="/assets/ck-emobility-breaking-silos-outside-prodtech.png" alt="Figure - Addressing the undefined interactions with supporting functions outside product and technology" /></div>
<div class="image-caption">Figure - Addressing the undefined interactions with supporting functions outside product and technology</div>

<br>

<div class="insight-card">
    <div class="insight-card__title">💡 Keep addressing the "biggest constraint" and the "undefined interactions"</div>
    <div class="insight-card__body">Modernization work is not a project; it should be a continuous effort of addressing the most impactful constraints. That is the most effective way to continuously improve our (sociotechnical) system, as we know from the Theory of Constraints <a href="#toc">[Theory_of_Constraints</a>]. Another important clue for areas for improvement is "undefined interactions" between different teams or groups within the organization (or interactions that occur in a very organic and ad-hoc way, without a clear goal or purpose). This type of signal is often a strong indicator of areas for improvement, as seen in the example described above between the newly formed Product Groups and supporting functions in eMobility. Addressing these constraints should help maximize the organization's ability to create value in more sustainable ways.</div>
</div>

To facilitate these cross-functional and cross-departmental improvements, we again leveraged the "Modernization Enabling Team" (or Modernization Taskforce) pattern [[AMET](#amet)]. This became the "New eMobility Operating Model Taskforce" because, from all the discussions we had, it became clear that the challenge we were about to address would require a profound change to the eMobility Operating Model, its structure, dynamics, and ways of working. The taskforce included people from all the different supporting functions and the Product Groups, so we could gain a good understanding of the challenges and support the necessary improvements. This taskforce also had explicit support and a mandate from the eMobility management team, since the changes would affect all teams and functions across the organization.

<div class="insight-card">
    <div class="insight-card__title">💡 Involve the people affected, and those who can make the change happen</div>
    <div class="insight-card__body">As you have probably noticed, in the various modernization activities at Circle K eMobility over the years, we have always involved the people affected by the challenges we aim to address. That is essential for understanding the environment and needed changes, and for deciding what needs to be done. However, that alone may not be sufficient. It is also fundamental to create the necessary conditions for those changes to happen. In some organizations and situations, teams can make those changes on their own, without explicit leadership involvement. Still, often, particularly when changes are larger or affect multiple teams, it is important to have explicit support from the organization's leadership. This is why, in the "Modernization Enabling Team" pattern, we make it explicit that the people facilitating the change should not only have the skills but also the support and mandate from leadership to execute the necessary improvements.</div>
</div>

We started this initiative by conducting several Value Stream Mapping sessions to understand how the different teams worked together and delivered value and to identify the major constraints. Those were eye-opening sessions that made visible how much of the flow of work depended on alignment across the different functions. For example, in a dynamic environment with shifting priorities, it can easily happen that a new product (or feature) is developed before the supporting functions essential to its launch are involved, and when they are needed, they have already committed their capacity elsewhere. These and other insights were crucial to bringing everyone (from teams to the leadership of those functions) on board and acknowledging that we needed to do something to address the "blockers" to effective value creation.

### Cross-Functional Value Streams Operating Model

Once we identified the major blockers, the undefined interactions and boundaries between the supporting functions and the Product Groups, we began exploring options to address them. One option was to refine processes and communication to strengthen the "temporary collaborations", as defined in Team Topologies. We also explored introducing more planning ceremonies and activities at the start of important new product development initiatives to bring everyone onto the same page and ensure supporting functions would prepare and reserve time to do the work they needed to support upcoming initiatives.

All those "ceremonies and processes" would certainly help address some of the surprises and challenges we noticed. However, the market and environment in which eMobility operates remain highly dynamic, and plans and developments often shift, requiring more alignment and replanning. The outcome would be coordination overhead and a lot of time taken away from actual work. Furthermore, this solution did not seem to fit the evolution eMobility was undergoing towards decentralized product development, where each group has the people and functions it needs to solve its own problems.

Given this context, we started exploring options to structurally break down the functional silos between Product Groups and Supporting Functions, and to move towards having all necessary functions across the organization's essential value streams work together continuously, rather than relying solely on "coordination processes".

To express this idea, we started using the term "Value Stream" to describe these new groups of functions that needed to work together. A Value Stream is commonly defined as the entire set of actions and processes required to design, produce, and deliver a product or service to a customer [[Value_Stream_Mapping](#value-stream-mapping)], and this expressed well what we were trying to address with this structural and operating model change. In essence, we took the existing "Product Groups", where "Product" and "Technology" functions worked on the core products, and incorporated any other essential people and functions needed to own and address the full set of activities required to design, produce, and deliver value to customers. Those became the cross-functional value streams of eMobility.

<div class="insight-card">
    <div class="insight-card__title">💡 Look beyond process improvements; often the issue is structural</div>
    <div class="insight-card__body">Adding more processes will only address part of the problem, at a high cost. "Adding process", or "ceremonies", can become an anti-pattern if the underlying challenges are more structural and require changing the boundaries of teams or systems, or rearranging those systems to address the actual constraints — as we saw in the case of integrating people from relevant supporting functions into the different value streams of the organization.</div>
</div>

In practice, this structural evolution was simplified by the fact that we already had the "Product Groups". Nevertheless, this still required considerable effort to bring people on board and address their concerns. Topics such as how supporting functions would plan their work and stay connected with their peers in the same function required extensive clarification. These topics were discussed openly in several workshops and sessions with everyone involved, and documented as a set of operating model principles, so that everyone had a clear reference and a common language for the new ways of working.

<div class="insight-card">
    <div class="insight-card__title">💡 Integrate supporting functions into value streams, and keep a "platform" for what is shared across them</div>
    <div class="insight-card__body">Moving people from supporting functions into value streams does not mean those functions disappear. There is often still a need for work that spans multiple value streams, and positioning that work as a platform (i.e., capabilities that value streams can self-service) keeps it driven by the needs of the value streams. When a value stream needs something that cannot be self-serviced, for example a larger "Go To Market" effort, an explicit and <em>temporary</em> collaboration (as per the Team Topologies Collaboration interaction mode <a href="#tt">[TT</a>]) helps address that specific need without creating permanent dependencies.</div>
</div>

This wasn't an easy change, but positive signals started to emerge in the following months, as you can see in the following testimonies from people leading some of the supporting functions.

<div align="center"><img src="/assets/ck-emobility-testimony-elin.png" alt="Figure - Testimony Elin Boe - Cross-functional value streams operating model" /></div>
<div class="image-caption">Figure - Testimony Elin Boe - Cross-functional value streams operating model</div>

<br>

<div align="center"><img src="/assets/ck-emobility-testimony-maria.png" alt="Figure - Testimony Maria Estenstad Friis - Cross-functional value streams operating model" /></div>
<div class="image-caption">Figure - Testimony Maria Estenstad Friis - Cross-functional value streams operating model</div>

<br>

## Closing Remarks

This article provided a deep dive into the evolution of Circle K's eMobility organization, from a small startup in Norway in 2018 to a scale-up operating across Europe and expanding globally.

<div align="center"><img src="/assets/ck-emobility-continuous-modernization.png" alt="Figure - Journey of continuous modernization and improvement based on the environment needs" /></div>
<div class="image-caption">Figure - Journey of continuous modernization and improvement based on the environment needs</div>

<br>

As the diagram above shows, the organization has changed a lot over time, as a function of its growth and scaling needs, and changes will continue happening. That shows how important it is to continuously listen to signals indicating blockers to value creation and act on them. Those signals and improvement interventions differ across the phases of the organization's journey; for example, the challenges and improvement interventions are very different in the startup and scale-up phases.

<div class="insight-card">
    <div class="insight-card__title">💡 There is no "target state"</div>
    <div class="insight-card__body">Aim for a model that suits current needs, plus the ability to listen to the signals and evolve accordingly as those needs change.</div>
</div>

These journeys are also unique to each organization's context, so one can't simply copy and paste them into another context. One needs to embrace the specific context and take the time to understand and act on it. Still, we believe many of the patterns and principles shared in this article can be useful to many. In particular, going beyond the simple "add yet another process" to truly explore what structural changes need to happen and how those can be enabled without big reorgs. For example, breaking silos, allowing temporary collaborations, and enabling work between different teams to address specific needs, among others.

Enabling continuous modernization and improvement [[Enabling_Continuous_Modernization](#enabling-continuous-modernization)] to address current constraints helps organizations grow and scale more sustainably and, in turn, become better able to respond to their environmental needs (customer, market, technology, etc.).

These improvements don't happen overnight. It takes time, effort, and perseverance not to take the easy path, but to fix the fundamental issues beneath the challenges. This requires a leadership team that has the courage to create space for important improvement and modernization activities to take place, and to help their teams and leaders embrace the same mindset and approach. When leaders show that and create that space, everyone eventually feels comfortable and safe to "go for it". Failing to create those conditions but asking teams to somehow do magic will not work. So, leaders cannot fake it; they must support the journey and ensure they enable people along the way, effectively becoming "Enabling Leaders" [[Enabling_Leader](#enabling-leader)].

In addition, these changes will not only enable better business results, often even in the short term, but will also create the conditions for more (cost-)effective and localized improvements to happen, as opposed to doing expensive "big reorgs" every few years (because there are too many things that need to be changed at once). This continuous modernization capability is increasingly important for organizations to stay relevant and grow. And as AI accelerates how fast products, markets, and ways of working change, the ability to keep evolving teams and systems continuously will become even more crucial.

### Key Lessons

In the following, we share the main lessons from this journey. They link back to the article section where they are explored in more detail.

<div class="lessons-grid">
    <div class="insight-card">
        <div class="insight-card__title"><span class="insight-card__number">01</span> Don't optimize too early</div>
        <div class="insight-card__body">…but make sure you can modernize continuously.</div>
        <div class="insight-card__link"><a href="#organization-overview">→ Organization Overview</a></div>
    </div>
    <div class="insight-card">
        <div class="insight-card__title"><span class="insight-card__number">02</span> Listen to the signals for evolution</div>
        <div class="insight-card__body">Growth challenges are a natural consequence of success.</div>
        <div class="insight-card__link"><a href="#growth-and-scaling-challenges">→ Growth and Scaling Challenges</a></div>
    </div>
    <div class="insight-card">
        <div class="insight-card__title"><span class="insight-card__number">03</span> Own your core domains</div>
        <div class="insight-card__body">Outsourcing them hinders your ability to move fast and differentiate.</div>
        <div class="insight-card__link"><a href="#reaching-a-turning-point">→ Reaching a Turning Point</a></div>
    </div>
    <div class="insight-card">
        <div class="insight-card__title"><span class="insight-card__number">04</span> Bring in external help as enablers</div>
        <div class="insight-card__body">…not as a new dependency.</div>
        <div class="insight-card__link"><a href="#platform-strategy-deeply-understanding-the-challenges-and-landscape">→ Platform Strategy</a></div>
    </div>
    <div class="insight-card">
        <div class="insight-card__title"><span class="insight-card__number">05</span> Start with the biggest blocker</div>
        <div class="insight-card__body">And give modernization teams the mandate to drive decisions.</div>
        <div class="insight-card__link"><a href="#kickstarting-architecture-modernization">→ Kickstarting Architecture Modernization</a></div>
    </div>
    <div class="insight-card">
        <div class="insight-card__title"><span class="insight-card__number">06</span> Involve the people closest to the problems</div>
        <div class="insight-card__body">From the beginning, so they can drive the change.</div>
        <div class="insight-card__link"><a href="#first-domain-modernization-kickstarter-workshop">→ First Domain Kickstarter Workshop</a></div>
    </div>
    <div class="insight-card">
        <div class="insight-card__title"><span class="insight-card__number">07</span> Central enabling team, per-domain taskforces</div>
        <div class="insight-card__body">To scale modernization across domains.</div>
        <div class="insight-card__link"><a href="#overview-of-domain-modernization-process--tools">→ Domain Modernization Process &amp; Tools</a></div>
    </div>
    <div class="insight-card">
        <div class="insight-card__title"><span class="insight-card__number">08</span> Keep addressing the biggest constraint</div>
        <div class="insight-card__body">And the "undefined interactions" between groups.</div>
        <div class="insight-card__link"><a href="#breaking-silos-beyond-product--technology">→ Breaking Silos Beyond Product &amp; Technology</a></div>
    </div>
    <div class="insight-card">
        <div class="insight-card__title"><span class="insight-card__number">09</span> Look beyond process improvements</div>
        <div class="insight-card__body">Often the issue is structural.</div>
        <div class="insight-card__link"><a href="#cross-functional-value-streams-operating-model">→ Cross-Functional Value Streams</a></div>
    </div>
    <div class="insight-card">
        <div class="insight-card__title"><span class="insight-card__number">10</span> There is no "target state"</div>
        <div class="insight-card__body">Build the ability to evolve continuously.</div>
        <div class="insight-card__link"><a href="#closing-remarks">→ Closing Remarks</a></div>
    </div>
</div>

<br>
<div class="offer-box">
    <h3 id="working-together-on-modernization" class="offer-box__title"><b>ℹ️ Working together on modernization</b></h3>
    <img src="/assets/photo-eduardo.jpg" alt="Eduardo da Silva" class="offer-box__photo">
    <p>I'm Eduardo, an independent consultant helping organizations enable continuous modernization of their teams, systems, and ways of working. The journey in this article reflects how I like to work: as an enabler, alongside the people closest to the problems, so organizations become self-sufficient over time. Depending on where you are in your journey, I can help with:</p>
    <ul>
        <li>🗺️ <b><a href="/products/modernization-kickstarter">Modernization Kickstarter Program</a></b>: framing and kickstarting a modernization effort, for example by forming an AMET and running Kickstarter Workshops in your first domains.</li>
        <li>🧭 <b><a href="/products/modernization-assessment">Modernization Assessment &amp; Advice</a></b>: an outside view on your current constraints, where to start, and what to change next.</li>
        <li>🧠 <b><a href="/products">Training &amp; Coaching</a></b>: up-skilling your leaders, architects, and teams, for example on <a href="/products/effective-enabling-teams">Effective Enabling Teams</a> and <a href="/products/enabling-leaders-coaching">Enabling Leaders Coaching</a>.</li>
        <li>📚 <b>Articles &amp; Talks</b>: more on <a href="/amet">AMETs</a>, and my other <a href="/articles">articles</a> and <a href="/talks">talks</a> on these topics.</li>
    </ul>
    <p>Feel free to <a href="mailto:eduardo@esilva.net">reach out</a>, and/or check my <a href="/consulting">consulting</a> and <a href="/products">products</a> pages for more details.</p>
</div>

## References

- [TT] [Team Topologies](https://teamtopologies.com), Matthew Skelton and Manuel Pais.<a name="tt"></a>
- [Enabling_Continuous_Modernization] [https://esilva.net/modernization](https://esilva.net/modernization), Eduardo da Silva.<a name="enabling-continuous-modernization"></a>
- [BBoM] [Big Ball of Mud (BBoM)](https://www.laputan.org/mud/), Brian Foote and Joseph Yoder.<a name="bbom"></a>
- [ISH] [Independent Service Heuristics (ISH)](https://teamtopologies.com/key-concepts-content/finding-good-stream-boundaries-with-independent-service-heuristics), Team Topologies.<a name="ish"></a>
- [AMET] [Architecture Modernization Enabling Team (AMET)](https://esilva.net/amet), Eduardo da Silva and Nick Tune.<a name="amet"></a>
- [Kickstarter_Workshop] [Kickstarter Workshop](https://esilva.net/talks/#kandddinsky_2024), Eduardo da Silva and Nick Tune.<a name="kickstarter-workshop"></a>
- [Wardley_Maps] [Wardley Maps](https://www.swardleymaps.com/), Simon Wardley.<a name="wardley-maps"></a>
- [Core_Domain_Charts] [Core Domain Charts](https://github.com/ddd-crew/core-domain-charts), Nick Tune and DDD-crew.<a name="core-domain-charts"></a>
- [ProdTech] [ProdTech Teams](https://esilva.net/articles/prodtech), Eduardo da Silva.<a name="prodtech"></a>
- [Theory_of_Constraints] [Theory of Constraints (ToC)](https://www.leanproduction.com/theory-of-constraints/), Dr. Eliyahu Goldratt.<a name="toc"></a>
- [Value_Stream_Mapping] Value Stream Mapping: How to Visualize Work and Align Leadership for Organizational Transformation, Karen Martin and Mike Osterling.<a name="value-stream-mapping"></a>
- [Enabling_Leader] [Becoming Enabling Leader Training](https://esilva.net/products/becoming-enabling-leader), Eduardo da Silva.<a name="enabling-leader"></a>
