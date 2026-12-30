#!/usr/bin/env python3
"""Rebuild the repaired Riva corporate primary pages.

Writes the industry pages, /services/, /faq/, and /privacy-policy/.
Does not write /contact/, redirect stubs, division pages, or other sites.
A rerun is intended to match the committed HTML for the pages it owns.
"""
import json
import os
from pathlib import Path
import html

ROOT = Path(os.environ.get("RIVA_BUILD_ROOT", Path(__file__).resolve().parents[1]))
BASE = "https://rivastrategies.com"
PHONE = "832-905-0570"
EMAIL = "growth@rivastrategies.com"
ORG = BASE + "/#organization"

DATA = json.loads(r"""{
  "industries": {
    "financial-services": {
      "name": "Financial Services",
      "title": "Financial Services Growth Consulting | Riva Strategies",
      "desc": "Trust, client acquisition, relationship development and operating systems for financial, insurance and advisory organizations.",
      "h1": "Financial Services Growth Consulting",
      "lead": "Build trust before the conversation, improve relationship development and make client growth measurable without sacrificing credibility.",
      "market_h2": "Built Around Advisory, Insurance, And Finance Firms",
      "market_p": "Financial advisory, insurance services, commercial finance, accounting and tax, and specialty financial providers have to earn trust before the conversation, and relationship development cannot sit with one person.",
      "break_h2": "Where Financial Services Growth Breaks Down",
      "break_p": "Differentiation is limited to credentials and claims. Relationship development depends on individuals. Educational content is disconnected from conversion. Lead handling and follow-up are inconsistent, and compliance review slows execution.",
      "cap_h2": "One Trust-Led System For Relationships And Client Growth",
      "cap_p": "The result is a trust-led growth system connecting expertise, education, relationship development, qualification, and client expansion.",
      "sub": [
        "Financial advisory",
        "Insurance services",
        "Commercial finance",
        "Accounting & tax",
        "Specialty financial providers"
      ],
      "constraints": [
        "Differentiation limited to credentials and claims",
        "Relationship development dependent on individuals",
        "Educational content disconnected from conversion",
        "Lead handling and follow-up inconsistent",
        "Compliance review slows execution"
      ],
      "cards": {
        "visibility": "Expertise and education that go beyond credentials and claims.",
        "demand": "Relationship development and follow-up that more than one person can run.",
        "systems": "Lead handling that still leaves room for compliance review.",
        "intelligence": "Qualification and client expansion the firm can measure without sacrificing credibility."
      },
      "method": [
        "Establish where trust, follow-up, and educational content fail to become a qualified conversation.",
        "Design the expertise, education, relationship, and qualification path, including the compliance review it has to pass.",
        "Build it so relationship development is not held by one person.",
        "Use qualified client growth, not claims or activity, to adjust the system."
      ],
      "faq_h2": "What Financial Services Firms Ask First",
      "cta_h2": "Find The Trust And Follow-Up Constraint First",
      "outcome": "A trust-led growth system connecting expertise, education, relationship development, qualification and client expansion.",
      "proof": "<strong>Division alignment:</strong> This market is supported through <a href=\"/services/\">Riva Strategies</a>, backed by Riva Strategies' shared capabilities."
    },
    "healthcare-medical": {
      "name": "Healthcare & Medical",
      "title": "Healthcare & Medical Growth Systems | Riva Strategies",
      "desc": "Patient-access, reputation, referral and operating systems for medical groups, clinics and healthcare service organizations.",
      "h1": "Healthcare & Medical Growth Systems",
      "lead": "Improve access, trust and follow-through while respecting the operational and reputational realities of healthcare.",
      "market_h2": "Built Around Clinics, Practices, And Healthcare Services",
      "market_p": "Medical groups and clinics, dental and specialty practices, behavioral health providers, healthcare service companies, and multi-location practices have to improve access and trust while respecting how care operations actually run.",
      "break_h2": "Where Healthcare Growth Breaks Down",
      "break_p": "Patient access and response are inconsistent. Local trust signals are incomplete. Referral development is undocumented. Systems are fragmented across locations, and marketing activity is disconnected from capacity.",
      "cap_h2": "One Access And Reputation System For Healthcare Operators",
      "cap_p": "The result is a responsible growth system connecting visibility, access, reputation, referral relationships, workflow, and capacity.",
      "sub": [
        "Medical groups & clinics",
        "Dental and specialty practices",
        "Behavioral health providers",
        "Healthcare service companies",
        "Multi-location practices"
      ],
      "constraints": [
        "Patient access and response inconsistent",
        "Local trust signals incomplete",
        "Referral development undocumented",
        "Systems fragmented across locations",
        "Marketing activity disconnected from capacity"
      ],
      "cards": {
        "visibility": "Visibility and local trust signals for the practices and locations being served.",
        "demand": "Patient access and response that match the capacity the organization actually has.",
        "systems": "Referral relationships and workflows that are not undocumented or split across locations.",
        "intelligence": "Marketing activity read against capacity, not run apart from it."
      },
      "method": [
        "Establish where access, response, local trust signals, referrals, and capacity diverge.",
        "Design the visibility, access, reputation, referral, and workflow system around that constraint.",
        "Build it with the people who handle intake, locations, and follow-through.",
        "Use access and capacity, not marketing activity alone, to adjust the work."
      ],
      "faq_h2": "What Healthcare Operators Ask First",
      "cta_h2": "Find The Access And Capacity Constraint First",
      "outcome": "A responsible growth system connecting visibility, access, reputation, referral relationships, workflow and capacity.",
      "proof": "<strong>Division alignment:</strong> This market is supported through <a href=\"/services/\">Riva Strategies</a>, backed by Riva Strategies' shared capabilities. Visibility and local trust signals can be checked through <a href=\"/aio/\">RivaAIO</a>. Reputation communications sit with <a href=\"/riva-pr/\">RivaPR</a>."
    },
    "hospitality-food-service": {
      "name": "Hospitality & Food Service",
      "title": "Hospitality Growth Consulting | Riva Strategies",
      "desc": "Growth systems for restaurants, bars, hotels, resorts, marinas and clubs, from visibility and guest acquisition to retention and revenue expansion.",
      "h1": "Hospitality Growth Consulting",
      "lead": "Turn attention into loyal guests, stronger revenue and an operation built to perform beyond the next promotion.",
      "market_h2": "Built Around Restaurants, Hotels, And Guest Demand",
      "market_p": "Restaurants and bars, hotels and resorts, marinas and private clubs, catering and event venues, and multi-location hospitality groups do not buy attention the same way. Guest acquisition, retention, and revenue depend on search, maps, reviews, and the offer in front of the guest.",
      "break_h2": "Where Hospitality Growth Breaks Down",
      "break_p": "Visibility is fragmented across search, maps, and review platforms. Guest acquisition costs rise without dependable retention. Catering, events, and partnerships stay underdeveloped. Reporting is disconnected from actual revenue, and growth still depends on the owner.",
      "cap_h2": "One Hospitality System For Visibility, Guests, And Revenue",
      "cap_p": "The work connects those constraints into a hospitality growth system spanning visibility, guest acquisition, retention, revenue expansion, and strategic development.",
      "sub": [
        "Restaurants & bars",
        "Hotels & resorts",
        "Marinas & private clubs",
        "Catering & event venues",
        "Multi-location hospitality groups"
      ],
      "constraints": [
        "Fragmented visibility across search, maps and review platforms",
        "Guest acquisition costs rising without dependable retention",
        "Catering, events and partnerships underdeveloped",
        "Reporting disconnected from actual revenue",
        "Growth dependent on owner intervention"
      ],
      "cards": {
        "visibility": "Search, maps, review platforms, and AI discovery for restaurants, hotels, venues, and clubs.",
        "demand": "Guest acquisition, catering, events, and partnerships that are not left to the next promotion.",
        "systems": "Retention and operating follow-through so growth does not depend on owner intervention.",
        "intelligence": "Reporting connected to actual revenue, not to campaign activity alone."
      },
      "method": [
        "Establish how search, maps, reviews, guest acquisition, and retention perform, and which constraint returns the most.",
        "Design the visibility, retention, catering, events, and revenue-reporting system, with owners and measurement.",
        "Build and launch that system with the people running the restaurants, hotels, venues, or clubs.",
        "Use revenue, not activity, to adjust guest acquisition, retention, events, and partnerships."
      ],
      "faq_h2": "What Hospitality Operators Ask First",
      "cta_h2": "Find The Visibility And Retention Constraint First",
      "outcome": "A connected hospitality growth system spanning visibility, guest acquisition, retention, revenue expansion and strategic development.",
      "proof": "<strong>Division alignment:</strong> This market is supported through <a href=\"/rivahospitality/\">Riva Hospitality Partners</a>, backed by Riva Strategies' shared capabilities. Search, maps, and AI discovery for this market are covered by <a href=\"/aio/\">RivaAIO</a>."
    },
    "local-field-services": {
      "name": "Local & Field Services",
      "title": "Field Service Growth Consulting | Riva Strategies",
      "desc": "Growth and operating systems for HVAC, plumbing, electrical, construction, landscaping, automotive and other service-area businesses.",
      "h1": "Field Service Growth Consulting",
      "lead": "Build a stronger local signal, convert more qualified demand and give the field operation systems that scale with the market.",
      "market_h2": "Built Around HVAC, Trades, And Field Service",
      "market_p": "HVAC, plumbing, and electrical, construction and specialty trades, landscaping and outdoor services, automotive service and repair, and facility and property services win work through local search, response speed, and the field operation behind the estimate.",
      "break_h2": "Where Field Service Growth Breaks Down",
      "break_p": "Google and local-search visibility are inconsistent. Response is slow and lead-to-booking conversion is weak. Dispatch, follow-up, and estimates are handled manually. Reputation growth is left to chance, and the owner is still carrying sales and operational knowledge.",
      "cap_h2": "One Local-Demand System For Response, Quoting, And Repeat Work",
      "cap_p": "The aim is a measurable local-demand engine connected to response, quoting, follow-up, reputation, and repeat-service systems.",
      "sub": [
        "HVAC, plumbing & electrical",
        "Construction & specialty trades",
        "Landscaping & outdoor services",
        "Automotive service & repair",
        "Facility and property services"
      ],
      "constraints": [
        "Inconsistent Google and local-search visibility",
        "Slow response and weak lead-to-booking conversion",
        "Dispatch, follow-up and estimates handled manually",
        "Reputation growth left to chance",
        "Owner carrying sales and operational knowledge"
      ],
      "cards": {
        "visibility": "Google and local-search visibility for the trades and service areas this market covers.",
        "demand": "Lead-to-booking conversion for calls and estimates, not demand that sits unanswered.",
        "systems": "Dispatch, follow-up, and estimates that are not handled manually, and knowledge that is not only in the owner's head.",
        "intelligence": "Reputation and repeat-service reporting tied to the jobs that were booked."
      },
      "method": [
        "Establish Google and local-search visibility, response time, lead-to-booking conversion, and where the owner is still the system.",
        "Design the response, quoting, follow-up, reputation, and repeat-service path, with an owner for each step.",
        "Build that path into the website, booking, dispatch, and estimate work the field team already does.",
        "Use booked work and repeat service, not click volume, to decide what to change."
      ],
      "faq_h2": "What Field Service Operators Ask First",
      "cta_h2": "Find The Local Visibility And Response Constraint First",
      "outcome": "A measurable local-demand engine connected to response, quoting, follow-up, reputation and repeat-service systems.",
      "proof": "<strong>Division alignment:</strong> This market is supported through <a href=\"/riva-service-partners/\">Riva Service Partners</a>, backed by Riva Strategies' shared capabilities. Google and local-search visibility for this market can be reviewed through <a href=\"/aio/\">RivaAIO</a>."
    },
    "manufacturing-logistics": {
      "name": "Manufacturing & Logistics",
      "title": "Manufacturing Growth Systems | Riva Strategies",
      "desc": "Business development, estimating, account growth and operating systems for manufacturers, distributors, logistics and industrial service companies.",
      "h1": "Manufacturing Growth Systems",
      "lead": "Build a stronger commercial system around complex work, long sales cycles and the operational knowledge that wins profitable accounts.",
      "market_h2": "Built Around Manufacturing, Distribution, And Logistics",
      "market_p": "Manufacturing and fabrication, distribution and supply, logistics and transportation, industrial services, and energy and infrastructure suppliers sell complex work over long cycles.",
      "break_h2": "Where Manufacturing And Logistics Growth Breaks Down",
      "break_p": "Estimating and opportunity knowledge are concentrated in veterans. Long-cycle follow-up is inconsistent. Capabilities are presented without buyer context. Account development is reactive, and commercial and operational data are disconnected.",
      "cap_h2": "One Industrial Growth System For Estimating, Accounts, And Delivery",
      "cap_p": "The result is a disciplined industrial growth system connecting market intelligence, estimating, business development, account expansion, and delivery knowledge.",
      "sub": [
        "Manufacturing & fabrication",
        "Distribution & supply",
        "Logistics & transportation",
        "Industrial services",
        "Energy and infrastructure suppliers"
      ],
      "constraints": [
        "Estimating and opportunity knowledge concentrated in veterans",
        "Long-cycle follow-up inconsistent",
        "Capabilities presented without buyer context",
        "Account development reactive",
        "Commercial and operational data disconnected"
      ],
      "cards": {
        "visibility": "Capabilities presented in the buyer's context, for fabrication, distribution, logistics, and industrial supply.",
        "demand": "Business development and account follow-up across a long cycle, not only when a bid appears.",
        "systems": "Estimating and delivery knowledge that is not held only by veterans.",
        "intelligence": "Commercial and operational data read together."
      },
      "method": [
        "Establish where estimating knowledge, follow-up, and account development break across the long cycle.",
        "Design the market, estimating, business-development, and account-expansion system.",
        "Build it with the people who estimate, sell, and deliver the work.",
        "Use account progress and delivery knowledge, not activity, to adjust the system."
      ],
      "faq_h2": "What Manufacturing And Logistics Operators Ask First",
      "cta_h2": "Find The Estimating And Account Constraint First",
      "outcome": "A disciplined industrial growth system connecting market intelligence, estimating, business development, account expansion and delivery knowledge.",
      "proof": "<strong>Division alignment:</strong> This market is supported through <a href=\"/services/\">Riva Strategies</a>, backed by Riva Strategies' shared capabilities. Industrial services and vendor access for this market are handled through <a href=\"/riva-service-partners/\">Riva Service Partners</a>."
    },
    "non-profit-education": {
      "name": "Non-Profit & Education",
      "title": "Non-Profit & Education Growth Systems | Riva Strategies",
      "desc": "Visibility, stakeholder engagement, fundraising, enrollment and operating systems for non-profits, associations and educational organizations.",
      "h1": "Non-Profit & Education Growth Systems",
      "lead": "Turn mission into clear stakeholder value, stronger participation and systems that protect impact as the organization grows.",
      "market_h2": "Built Around Non-Profits, Associations, And Education",
      "market_p": "Non-profit organizations, associations and memberships, higher and continuing education, workforce development, and community initiatives need the mission to read clearly to people outside the organization.",
      "break_h2": "Where Non-Profit And Education Growth Breaks Down",
      "break_p": "The mission is clear internally but vague to outside audiences. Stakeholder data is fragmented. Fundraising or enrollment campaigns are episodic. Programs are difficult to discover in search, and institutional knowledge is vulnerable to turnover.",
      "cap_h2": "One Mission-Aligned System For Visibility, Participation, And Knowledge",
      "cap_p": "The result is a mission-aligned system connecting visibility, stakeholder engagement, development, program growth, and organizational knowledge.",
      "sub": [
        "Non-profit organizations",
        "Associations & memberships",
        "Higher and continuing education",
        "Workforce development",
        "Community initiatives"
      ],
      "constraints": [
        "Mission clear internally but vague to outside audiences",
        "Stakeholder data fragmented",
        "Fundraising or enrollment campaigns episodic",
        "Programs difficult to discover in search",
        "Institutional knowledge vulnerable to turnover"
      ],
      "cards": {
        "visibility": "Programs and mission language that outside audiences can find, including in search.",
        "demand": "Stakeholder engagement, fundraising, or enrollment that is not only an episodic campaign.",
        "systems": "Stakeholder data and institutional knowledge that survive turnover.",
        "intelligence": "Development and program growth read against participation, not against activity alone."
      },
      "method": [
        "Establish where the mission is vague outside the organization, and which programs are difficult to discover in search.",
        "Design the visibility, stakeholder, fundraising or enrollment, and knowledge system around that constraint.",
        "Build it with the people who run programs, development, and enrollment.",
        "Use participation and program discovery, not campaign bursts, to adjust the system."
      ],
      "faq_h2": "What Non-Profit And Education Operators Ask First",
      "cta_h2": "Find The Discovery And Participation Constraint First",
      "outcome": "A mission-aligned system connecting visibility, stakeholder engagement, development, program growth and organizational knowledge.",
      "proof": "<strong>Division alignment:</strong> This market is supported through <a href=\"/services/\">Riva Strategies</a>, backed by Riva Strategies' shared capabilities. Programs that are difficult to discover in search can be reviewed through <a href=\"/aio/\">RivaAIO</a>. When the mission is vague to outside audiences, the public narrative is handled by <a href=\"/riva-pr/\">RivaPR</a>."
    },
    "professional-services": {
      "name": "Professional Services",
      "title": "Professional Services Growth Consulting | Riva Strategies",
      "desc": "Positioning, demand generation, client acquisition and delivery systems for consultancies, legal, accounting, engineering and other professional firms.",
      "h1": "Professional Services Growth Consulting",
      "lead": "Turn expertise into a clear market position, a dependable pipeline and a delivery model that does not depend on a few rainmakers.",
      "market_h2": "Built Around Consulting, Legal, Accounting, And Agencies",
      "market_p": "Consulting and advisory firms, legal and accounting practices, architecture and engineering, agencies and creative firms, and specialized B2B providers are hard to tell apart when the expertise stays with a few rainmakers.",
      "break_h2": "Where Professional Services Growth Breaks Down",
      "break_p": "Expertise is difficult for buyers to differentiate. Referrals produce an uneven pipeline. Business development is concentrated in senior leaders. Proposals and follow-up are inconsistent, and delivery knowledge is trapped in individuals.",
      "cap_h2": "One Expertise Platform For Pipeline, Proposals, And Delivery",
      "cap_p": "The result is a credible expertise platform connected to business development, qualification, proposals, delivery, and client-growth systems.",
      "sub": [
        "Consulting & advisory firms",
        "Legal & accounting practices",
        "Architecture & engineering",
        "Agencies & creative firms",
        "Specialized B2B providers"
      ],
      "constraints": [
        "Expertise difficult for buyers to differentiate",
        "Referrals producing an uneven pipeline",
        "Business development concentrated in senior leaders",
        "Proposals and follow-up inconsistent",
        "Delivery knowledge trapped in individuals"
      ],
      "cards": {
        "visibility": "A market position buyers can tell apart from other consultancies, firms, and agencies.",
        "demand": "Business development and a pipeline that does not depend only on referrals or senior leaders.",
        "systems": "Proposals, follow-up, and delivery knowledge that is not trapped in individuals.",
        "intelligence": "Qualification and client-growth reporting the firm can run without a few rainmakers."
      },
      "method": [
        "Establish how buyers see the expertise, where referrals are uneven, and which senior leaders still hold the pipeline.",
        "Design the position, qualification, proposal, follow-up, and delivery system around that constraint.",
        "Build it with the people who write proposals and deliver the work, not only the rainmakers.",
        "Use pipeline quality and client growth, not activity, to adjust the system."
      ],
      "faq_h2": "What Professional Services Firms Ask First",
      "cta_h2": "Find The Pipeline And Delivery Constraint First",
      "outcome": "A credible expertise platform connected to business development, qualification, proposal, delivery and client-growth systems.",
      "proof": "<strong>Division alignment:</strong> This market is supported through <a href=\"/services/\">Riva Strategies</a>, backed by Riva Strategies' shared capabilities. Where buyers cannot tell the expertise apart, the public explanation of that position is handled by <a href=\"/riva-pr/\">RivaPR</a>."
    },
    "real-estate-development": {
      "name": "Real Estate & Development",
      "title": "Real Estate Growth Consulting | Riva Strategies",
      "desc": "Market positioning, lead systems, stakeholder communications and operational infrastructure for real estate and development organizations.",
      "h1": "Real Estate Growth Consulting",
      "lead": "Clarify the opportunity, reach the right stakeholders and give every project a disciplined path from market interest to execution.",
      "market_h2": "Built Around Development, Brokerage, And Property Teams",
      "market_p": "Commercial development, residential communities, brokerage and advisory, property management, and architecture, construction, and project teams explain complex work to stakeholders over long cycles.",
      "break_h2": "Where Real Estate Growth Breaks Down",
      "break_p": "Complex offerings are explained generically. Long cycles have inconsistent stakeholder follow-up. Project information is fragmented across teams. Local market proof is underused, and reporting stops at lead volume.",
      "cap_h2": "One Market-Development System For Stakeholders And Projects",
      "cap_p": "The result is a market-development system connecting positioning, stakeholder demand, project communication, follow-up, and decision intelligence.",
      "sub": [
        "Commercial development",
        "Residential communities",
        "Brokerage & advisory",
        "Property management",
        "Architecture, construction & project teams"
      ],
      "constraints": [
        "Complex offerings explained generically",
        "Long cycles with inconsistent stakeholder follow-up",
        "Project information fragmented across teams",
        "Local market proof underused",
        "Reporting stops at lead volume"
      ],
      "cards": {
        "visibility": "Positioning that explains the specific project, not a generic property offer.",
        "demand": "Stakeholder demand and follow-up across a long cycle.",
        "systems": "Project information and communication that are not fragmented across teams.",
        "intelligence": "Reporting that goes past lead volume to the decisions the project needs."
      },
      "method": [
        "Establish how the offering is explained, where stakeholder follow-up drops, and which project facts are scattered.",
        "Design the positioning, stakeholder, project-communication, and follow-up system.",
        "Build it with the development, brokerage, property, and project teams who already hold the work.",
        "Use decision progress, not lead volume alone, to adjust the system."
      ],
      "faq_h2": "What Real Estate Operators Ask First",
      "cta_h2": "Find The Stakeholder Follow-Up Constraint First",
      "outcome": "A market-development system connecting positioning, stakeholder demand, project communication, follow-up and decision intelligence.",
      "proof": "<strong>Division alignment:</strong> This market is supported through <a href=\"/services/\">Riva Strategies</a>, backed by Riva Strategies' shared capabilities. Stakeholder communications for a public explanation of the project sit with <a href=\"/riva-pr/\">RivaPR</a>."
    },
    "retail-ecommerce": {
      "name": "Retail & E-Commerce",
      "title": "Retail & E-Commerce Growth Systems | Riva Strategies",
      "desc": "Customer acquisition, conversion, retention and operating systems for retailers, e-commerce brands and omnichannel businesses.",
      "h1": "Retail & E-Commerce Growth Systems",
      "lead": "Connect acquisition, merchandising, conversion and retention so growth creates customer value, not just more traffic.",
      "market_h2": "Built Around Specialty Retail, DTC, And Omnichannel Commerce",
      "market_p": "Specialty retail, direct-to-consumer brands, omnichannel operators, subscription commerce, and multi-location retail lose the value of a customer when acquisition, merchandising, conversion, and retention stay separate.",
      "break_h2": "Where Retail And E-Commerce Growth Breaks Down",
      "break_p": "Paid acquisition is disconnected from margin. Conversion and merchandising signals are weak. Customer data is fragmented across platforms. Retention and lifecycle communication are underbuilt, and inventory and marketing decisions are made in silos.",
      "cap_h2": "One Commerce System For Acquisition, Conversion, And Retention",
      "cap_p": "The result is an integrated commerce system that measures profitable demand, improves conversion, and compounds customer value.",
      "sub": [
        "Specialty retail",
        "Direct-to-consumer brands",
        "Omnichannel operators",
        "Subscription commerce",
        "Multi-location retail"
      ],
      "constraints": [
        "Paid acquisition disconnected from margin",
        "Weak conversion and merchandising signals",
        "Customer data fragmented across platforms",
        "Retention and lifecycle communication underbuilt",
        "Inventory and marketing decisions made in silos"
      ],
      "cards": {
        "visibility": "Merchandising and conversion signals for specialty, direct-to-consumer, subscription, and multi-location retail.",
        "demand": "Acquisition judged against margin, not against traffic alone.",
        "systems": "Customer data, retention, and lifecycle communication that are not split across platforms.",
        "intelligence": "Inventory and marketing decisions read from the same customer and margin picture."
      },
      "method": [
        "Establish where paid acquisition, conversion, merchandising, and retention diverge from margin.",
        "Design the commerce path that connects those decisions, including customer data and lifecycle communication.",
        "Build it across the retail and e-commerce surfaces the operator already sells on.",
        "Use profitable demand and customer value, not traffic, to redirect the work."
      ],
      "faq_h2": "What Retail And E-Commerce Operators Ask First",
      "cta_h2": "Find The Margin And Conversion Constraint First",
      "outcome": "An integrated commerce system that measures profitable demand, improves conversion and compounds customer value.",
      "proof": "<strong>Division alignment:</strong> This market is supported through <a href=\"/services/\">Riva Strategies</a>, backed by Riva Strategies' shared capabilities."
    },
    "technology-software": {
      "name": "Technology & Software",
      "title": "Technology Growth Consulting | Riva Strategies",
      "desc": "Go-to-market, demand, sales enablement, customer success and operating systems for software and technology companies.",
      "h1": "Technology Growth Consulting",
      "lead": "Translate technical capability into buyer relevance, a disciplined revenue motion and customer learning that improves the product.",
      "market_h2": "Built Around SaaS, Software, And Technology Services",
      "market_p": "B2B SaaS, vertical software, technology services, industrial technology, and AI and automation products need the technical offer translated into buyer outcomes and a revenue motion other people can run.",
      "break_h2": "Where Technology Growth Breaks Down",
      "break_p": "Technical value is not translated into buyer outcomes. Pipeline stages and qualification are unclear. Founder-led selling is difficult to transfer. Product, sales, and customer feedback are disconnected, and reporting emphasizes activity over adoption and revenue.",
      "cap_h2": "One Go-To-Market System For Demand, Sales, And Customer Learning",
      "cap_p": "The result is a go-to-market system connecting positioning, demand, sales, onboarding, customer success, and product intelligence.",
      "sub": [
        "B2B SaaS",
        "Vertical software",
        "Technology services",
        "Industrial technology",
        "AI and automation products"
      ],
      "constraints": [
        "Technical value not translated into buyer outcomes",
        "Pipeline stages and qualification unclear",
        "Founder-led selling difficult to transfer",
        "Product, sales and customer feedback disconnected",
        "Reporting emphasizes activity over adoption and revenue"
      ],
      "cards": {
        "visibility": "Positioning that states the buyer outcome, not only the technical capability.",
        "demand": "Demand and qualification with pipeline stages a team can run after the founder.",
        "systems": "Onboarding and customer success connected to product feedback.",
        "intelligence": "Reporting on adoption and revenue, not activity alone."
      },
      "method": [
        "Establish where the technical offer is unclear to buyers, and where selling still depends on the founder.",
        "Design the positioning, qualification, sales, onboarding, and customer-success path.",
        "Build it so product, sales, and customer feedback meet in one motion.",
        "Use adoption and revenue, not activity, to redirect the system."
      ],
      "faq_h2": "What Technology Companies Ask First",
      "cta_h2": "Find The Pipeline And Adoption Constraint First",
      "outcome": "A go-to-market system connecting positioning, demand, sales, onboarding, customer success and product intelligence.",
      "proof": "<strong>Division alignment:</strong> This market is supported through <a href=\"/services/\">Riva Strategies</a>, backed by Riva Strategies' shared capabilities."
    }
  },
  "pages": {
    "services": "<main><section class=\"hero\"><div class=\"wrap\"><div class=\"eyebrow\">Riva Capabilities</div><h1>Build The System The Constraint Actually Requires.</h1><p>Riva coordinates strategy, technology, marketing and operations around measurable business outcomes, not disconnected deliverables.</p><div class=\"actions\"><a class=\"button\" href=\"/contact/\">Discuss Your Constraint</a><a class=\"button light\" href=\"/services/#audits\">Compare the Audits</a></div></div></section>\n<section class=\"section soft\" id=\"audits\"><div class=\"wrap\"><div class=\"eyebrow\">Start With Clarity</div><h2>Two Audits. Two Levels Of Diagnosis.</h2><div class=\"grid two\"><div class=\"card\"><h3>Digital Visibility Audit</h3><p><a href=\"/aio/\">Search and AI discovery</a>, Google Business Profile, website structure, reputation, citations, analytics and digital asset ownership.</p></div><div class=\"card\"><h3>Growth Systems Audit</h3><p>Acquisition, conversion, retention, technology, automation, reporting, revenue expansion and operating constraints.</p></div></div></div></section>\n<section class=\"section\"><div class=\"wrap\"><div class=\"eyebrow\">Shared Capabilities</div><h2>Specialists Organized Around The Outcome.</h2><p class=\"section-intro\">Each engagement uses only the capabilities the diagnosis supports.</p><div class=\"grid two\"><div class=\"card\"><h3>Search &amp; Discovery</h3><p>Technical search, local visibility, business profiles and AI discovery.</p></div><div class=\"card\"><h3>Content &amp; Authority</h3><p>Useful expertise, proof and publishing systems that build trust.</p></div><div class=\"card\"><h3>Paid Acquisition</h3><p>Measured demand generation tied to qualified opportunities.</p></div><div class=\"card\"><h3>AI &amp; Automation</h3><p>Responsible workflows that reduce friction and improve response.</p></div><div class=\"card\"><h3>Systems Development</h3><p>Processes, knowledge and operating workflows designed to scale.</p></div><div class=\"card\"><h3>Web &amp; Infrastructure</h3><p>Fast, accessible digital infrastructure that supports the ecosystem.</p></div><div class=\"card\"><h3>Reputation</h3><p>Review, trust and credibility systems that compound over time.</p></div><div class=\"card\"><h3>Analytics &amp; Reporting</h3><p>Decision-ready measurement, not activity without context.</p></div><div class=\"card\"><h3>Creative &amp; Brand</h3><p>Identity, messaging, photography, video and design.</p></div><div class=\"card\"><h3>Growth Strategy</h3><p>Priorities organized around the highest-return constraint.</p></div></div></div></section>\n<section class=\"section blue\" id=\"protocols\"><div class=\"wrap\"><div class=\"eyebrow\">Protocols</div><h2>Repair What Is Broken. Then Build What Lasts.</h2><div class=\"grid two\"><div class=\"card dark\"><h3>Riva Recovery Protocol</h3><p>Restore ownership, consistency, authority, visibility and measurement when the digital and operating foundation has become fragmented.</p></div><div class=\"card dark\"><h3>Riva Business Operating System</h3><p>Connect company knowledge, departmental systems, AI, automation, training and continuous improvement into one durable operating foundation.</p></div></div></div></section>\n<section class=\"section\"><div class=\"wrap\"><div class=\"eyebrow\">Engagement Stages</div><h2>Discover → Engineer → Execute → Optimize</h2><div class=\"grid four\"><div class=\"card\"><span class=\"number\">1</span><h3>Discover</h3><p>Facts, ownership, baseline and priority.</p></div><div class=\"card\"><span class=\"number\">2</span><h3>Engineer</h3><p>Strategy, system, responsibilities and measurement.</p></div><div class=\"card\"><span class=\"number\">3</span><h3>Execute</h3><p>Build, launch, training and adoption.</p></div><div class=\"card\"><span class=\"number\">4</span><h3>Optimize</h3><p>Performance, learning and continuous improvement.</p></div></div></div></section>\n<section class=\"cta\"><div class=\"wrap\"><h2>Stop Funding Symptoms.</h2><p>Start with the facts, isolate the constraint and invest in the system that removes it.</p><p class=\"section-intro\">That work is applied in <a href=\"/industries/hospitality-food-service/\">Hospitality &amp; Food Service</a>, <a href=\"/industries/local-field-services/\">Local &amp; Field Services</a>, <a href=\"/industries/professional-services/\">Professional Services</a>, <a href=\"/industries/retail-ecommerce/\">Retail &amp; E-Commerce</a>, <a href=\"/industries/real-estate-development/\">Real Estate &amp; Development</a>, <a href=\"/industries/healthcare-medical/\">Healthcare &amp; Medical</a>, <a href=\"/industries/technology-software/\">Technology &amp; Software</a>, <a href=\"/industries/manufacturing-logistics/\">Manufacturing &amp; Logistics</a>, <a href=\"/industries/financial-services/\">Financial Services</a>, and <a href=\"/industries/non-profit-education/\">Non-Profit &amp; Education</a>.</p><div class=\"actions\" style=\"justify-content:center\"><a class=\"button\" href=\"/contact/\">Start a Conversation</a><a class=\"button outline\" href=\"/industries/\">Explore Industries</a></div></div></section></main>",
    "faq": "<main><section class=\"hero light\"><div class=\"wrap\"><div class=\"eyebrow\">Frequently Asked Questions</div><h1>Straight Answers Before The First Conversation.</h1><p>How Riva diagnoses constraints, structures engagements and supports implementation.</p></div></section><section class=\"section soft faq\"><div class=\"wrap\"><details><summary>What does Riva Strategies do?</summary><p>Riva Strategies combines strategy, technology, marketing, AI, automation and business systems to remove the constraint limiting growth. Work is organized through three divisions and delivered through the Discover, Engineer, Execute and Optimize stages.</p></details><details><summary>What is the difference between the two audits?</summary><p>The Digital Visibility Audit focuses on <a href=\"/aio/\">search and AI discovery</a>, business profiles, website structure, reputation, citations, analytics and digital ownership. The Growth Systems Audit examines the broader acquisition, conversion, retention, technology, reporting, revenue and operating system.</p></details><details><summary>What are Riva&#x27;s three divisions?</summary><p><a href=\"/rivahospitality/\">Riva Hospitality Partners</a> supports <a href=\"/industries/hospitality-food-service/\">hospitality operators</a>. <a href=\"/riva-service-partners/\">Riva Service Partners</a> supports <a href=\"/industries/local-field-services/\">local and field service businesses</a>. <a href=\"/riva-reps/\">Riva Represents</a> handles strategic representation, partnerships and market development.</p></details><details><summary>Do you implement or only advise?</summary><p>Both. Riva can diagnose and engineer the system, support implementation, train the people responsible for it and establish the measurement and optimization rhythm.</p></details><details><summary>What are the engagement stages?</summary><p>Discover establishes the facts and priority. Engineer designs the system. Execute builds and deploys it. Optimize uses performance data to improve it.</p></details><details><summary>Do you provide individual marketing services?</summary><p>Riva has capabilities across search, content, paid acquisition, web infrastructure, reputation, analytics, creative, automation and systems development. They are deployed around a business constraint rather than sold as disconnected tactics.</p></details><details><summary>Where does Riva Strategies work?</summary><p>Riva is based in the Houston–Gulf Coast region, works onsite across its service area and supports qualified organizations throughout Texas and across the United States.</p></details><details><summary>Do you work with multi-location organizations?</summary><p>Yes. Riva helps establish shared standards, location-level visibility, reporting, ownership and repeatable systems without ignoring local market differences.</p></details><details><summary>Who is a strong fit?</summary><p>Established, operator-led organizations with a real growth or operating constraint, leadership willing to share the facts and a commitment to implementing the system, not simply buying more activity.</p></details><details><summary>How do we begin?</summary><p>Start with a conversation. Riva will determine whether the Digital Visibility Audit, Growth Systems Audit, a division-specific engagement or another route is the responsible first step.</p></details></div></section><section class=\"cta\"><div class=\"wrap\"><h2>Still Deciding Where To Begin?</h2><p>We will identify the responsible next step before recommending a scope.</p><div class=\"actions\" style=\"justify-content:center\"><a class=\"button\" href=\"/contact/\">Talk With Riva</a><a class=\"button outline\" href=\"/services/#audits\">Compare the Audits</a></div></div></section></main>",
    "privacy": "<main><section class=\"hero light\"><div class=\"wrap\"><div class=\"eyebrow\">Legal</div><h1>Privacy Policy</h1><p>Effective June 5, 2026</p></div></section><section class=\"section\"><div class=\"wrap\" style=\"max-width:820px\"><h2>Information We Collect</h2><p class=\"section-intro\">Riva Strategies may collect information you voluntarily provide, including your name, email address, phone number, company information, website address and the details included with an inquiry.</p><h2>How Information Is Used</h2><p class=\"section-intro\">Information may be used to respond to inquiries, provide requested audits or consultations, schedule conversations, deliver agreed communications and improve our services.</p><h2>Information Sharing</h2><p class=\"section-intro\">Riva Strategies does not sell personal information. Information may be shared with service providers when necessary to operate our systems or deliver an agreed service, subject to appropriate safeguards.</p><h2>Data Security</h2><p class=\"section-intro\">We use reasonable administrative and technical safeguards. No internet transmission or storage method can be guaranteed completely secure.</p><h2>Your Choices</h2><p class=\"section-intro\">You may request access, correction or deletion of information you submitted, or ask to stop non-transactional communications.</p><h2>Contact</h2><p class=\"section-intro\">Riva Strategies · Houston Gulf Coast region · <a href=\"mailto:growth@rivastrategies.com\">growth@rivastrategies.com</a> · <a href=\"tel:+18329050570\">832-905-0570</a></p></div></section></main>"
  },
  "meta": {
    "services": {
      "title": "Growth Strategy, Technology & Systems | Riva Strategies",
      "desc": "Explore Riva Strategies audits, growth capabilities, recovery and operating-system protocols, implementation stages and specialized market divisions.",
      "path": "/services/"
    },
    "faq": {
      "title": "Frequently Asked Questions | Riva Strategies",
      "desc": "Straight answers about Riva Strategies, its audits, divisions, capabilities, four-stage method, implementation model and service area.",
      "path": "/faq/"
    },
    "privacy": {
      "title": "Privacy Policy | Riva Strategies",
      "desc": "How Riva Strategies collects, uses and protects information submitted through its website and business inquiry channels.",
      "path": "/privacy-policy/"
    }
  },
  "faqs": [
    [
      "What does Riva Strategies do?",
      "Riva Strategies combines strategy, technology, marketing, AI, automation and business systems to remove the constraint limiting growth. Work is organized through three divisions and delivered through the Discover, Engineer, Execute and Optimize stages."
    ],
    [
      "What is the difference between the two audits?",
      "The Digital Visibility Audit focuses on search and AI discovery, business profiles, website structure, reputation, citations, analytics and digital ownership. The Growth Systems Audit examines the broader acquisition, conversion, retention, technology, reporting, revenue and operating system."
    ],
    [
      "What are Riva's three divisions?",
      "Riva Hospitality Partners supports hospitality operators. Riva Service Partners supports local and field service businesses. Riva Represents handles strategic representation, partnerships and market development."
    ],
    [
      "Do you implement or only advise?",
      "Both. Riva can diagnose and engineer the system, support implementation, train the people responsible for it and establish the measurement and optimization rhythm."
    ],
    [
      "What are the engagement stages?",
      "Discover establishes the facts and priority. Engineer designs the system. Execute builds and deploys it. Optimize uses performance data to improve it."
    ],
    [
      "Do you provide individual marketing services?",
      "Riva has capabilities across search, content, paid acquisition, web infrastructure, reputation, analytics, creative, automation and systems development. They are deployed around a business constraint rather than sold as disconnected tactics."
    ],
    [
      "Where does Riva Strategies work?",
      "Riva is based in the Houston–Gulf Coast region, works onsite across its service area and supports qualified organizations throughout Texas and across the United States."
    ],
    [
      "Do you work with multi-location organizations?",
      "Yes. Riva helps establish shared standards, location-level visibility, reporting, ownership and repeatable systems without ignoring local market differences."
    ],
    [
      "Who is a strong fit?",
      "Established, operator-led organizations with a real growth or operating constraint, leadership willing to share the facts and a commitment to implementing the system, not simply buying more activity."
    ],
    [
      "How do we begin?",
      "Start with a conversation. Riva will determine whether the Digital Visibility Audit, Growth Systems Audit, a division-specific engagement or another route is the responsible first step."
    ]
  ],
  "catalog": [
    "Digital Visibility Audit",
    "Growth Systems Audit",
    "Search & Discovery",
    "Content & Authority",
    "Paid Acquisition",
    "AI & Automation",
    "Systems Development",
    "Web & Infrastructure",
    "Reputation",
    "Analytics & Reporting",
    "Creative & Brand",
    "Growth Strategy",
    "Recovery Protocol",
    "Business Operating System"
  ]
}""")


def esc(value):
    return html.escape(value, quote=False)


def head(title, description, path, schema, image=None, metricool=False, css_query=""):
    url = BASE + path
    depth = len([part for part in path.strip("/").split("/") if part])
    asset_prefix = "../" * depth
    image = image or f"{BASE}/og-share.jpg"
    return f"""<head>
  <script src="/assets/consent.js"></script>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(description)}" />
  <meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1" />
  <link rel="canonical" href="{url}" />
  <link rel="icon" href="/favicon.ico" sizes="any" />
  <link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png" />
  <link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png" />
  <meta property="og:type" content="website" />
  <meta property="og:site_name" content="Riva Strategies" />
  <meta property="og:title" content="{esc(title)}" />
  <meta property="og:description" content="{esc(description)}" />
  <meta property="og:url" content="{url}" />
  <meta property="og:image" content="{image}" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="630" />
  <meta property="og:image:alt" content="Riva Strategies" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{esc(title)}" />
  <meta name="twitter:description" content="{esc(description)}" />
  <meta name="twitter:image" content="{image}" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&amp;display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="{asset_prefix}assets/site.css{css_query}" />
  <script type="application/ld+json">{json.dumps(schema, ensure_ascii=False, indent=2)}</script>
</head>"""


def header(active="", mobile_contact="/contact/"):
    links = [("Home", "/", "home"), ("Services", "/services/", "services"), ("Industries", "/industries/", "industries"), ("FAQ", "/faq/", "faq")]
    desktop = "".join(
        f'<a href="{url}" class="{"active" if key == active else ""}">{label}</a>'
        for label, url, key in links
    )
    mobile = "".join(f'<a href="{url}">{label}</a>' for label, url, _ in links)
    return f"""<header class="site-header"><div class="wrap nav">
  <a class="brand" href="/"><img src="/images/Untitled Design - 1 - Edited.png" alt="Riva Strategies" width="1716" height="629" /></a>
  <nav class="nav-links" aria-label="Primary navigation">{desktop}<a class="button" href="/contact/">Start A Conversation</a></nav>
  <button class="mobile-toggle" type="button" aria-label="Open menu" aria-expanded="false">☰</button>
</div><nav class="mobile-nav" aria-label="Mobile navigation">{mobile}<a href="{mobile_contact}">Start A Conversation</a></nav></header>"""


def footer(contact_href="/contact/"):
    return f"""<footer class="site-footer"><div class="wrap">
  <div class="footer-grid">
    <div><h3>Riva Strategies</h3><p>Strategy, technology, marketing and business systems for organizations ready to remove constraints and build durable growth.</p><div class="local-note"><span>⌖</span><span>Based in the Houston–Gulf Coast region. Serving clients throughout Texas and across the United States.</span></div></div>
    <div><h3>Divisions</h3><ul><li><a href="/rivahospitality/">Riva Hospitality Partners</a></li><li><a href="/riva-service-partners/">Riva Service Partners</a></li><li><a href="/riva-reps/">Riva Represents</a></li></ul></div>
    <div><h3>Start Here</h3><ul><li><a href="/services/#audits">Digital Visibility Audit</a></li><li><a href="/services/#audits">Growth Systems Audit</a></li><li><a href="/services/#protocols">Recovery Protocol</a></li><li><a href="/services/#protocols">Business Operating System</a></li></ul></div>
    <div><h3>Connect</h3><ul><li><a href="tel:+18329050570">{PHONE}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="{contact_href}">Contact Riva</a></li><li><a href="/press/">Press Releases</a></li><li><a href="/privacy-policy/">Privacy Policy</a></li><li><a href="/terms/">Terms Of Service</a></li><li><a href="/accessibility/">Accessibility Statement</a></li><li><button type="button" data-cookie-settings>Cookie Settings</button></li></ul></div>
  </div>
  <div class="footer-bottom"><span>© 2026 Riva Strategies. All rights reserved.</span><span>Houston–Gulf Coast · Texas · United States</span></div>
</div></footer>
<script>
const toggle=document.querySelector('.mobile-toggle'),mobile=document.querySelector('.mobile-nav');
if(toggle&&mobile)toggle.addEventListener('click',()=>{{const open=mobile.classList.toggle('open');toggle.setAttribute('aria-expanded',String(open));}});
if(location.protocol==='file:'){{const marker='/riva-strategies-live/';const at=location.pathname.indexOf(marker);if(at!==-1){{const root=location.pathname.slice(0,at+marker.length);document.querySelectorAll('a[href^="/"]').forEach(a=>{{const raw=a.getAttribute('href');const parts=raw.split('#');let target=root+parts[0].slice(1);if(!parts[0]||parts[0].endsWith('/'))target+='index.html';a.href='file://'+target+(parts[1]?'#'+parts[1]:'');}});document.querySelectorAll('[src^="/"]').forEach(el=>{{el.src='file://'+root+el.getAttribute('src').slice(1);}});}}}}
</script>"""


def page_schema(title, description, path, kind="WebPage"):
    url = BASE + path
    return {"@context": "https://schema.org", "@graph": [
        {
            "@type": "Organization",
            "@id": ORG,
            "name": "Riva Strategies",
            "url": BASE + "/",
            "telephone": "+1-832-905-0570",
            "description": "Strategy, technology, marketing and business systems for organizations ready to remove growth constraints.",
            "areaServed": [
                {"@type": "AdministrativeArea", "name": "Houston–Gulf Coast region"},
                {"@type": "State", "name": "Texas"},
                {"@type": "Country", "name": "United States"},
            ],
            "sameAs": ["https://www.facebook.com/rivastrategies", "https://x.com/RivaStrategies"],
        },
        {
            "@type": kind,
            "@id": url + "#webpage",
            "url": url,
            "name": title,
            "description": description,
            "inLanguage": "en-US",
            "isPartOf": {"@id": BASE + "/#website"},
            "about": {"@id": ORG},
        },
    ]}


def shell(title, description, path, schema, active, main, mobile_contact="/contact/", footer_contact="/contact/", image=None, metricool=False, css_query=""):
    if 'id="main"' not in main:
        if main.startswith("<main>"):
            main = '<main id="main">' + main[len("<main>"):]
        elif main.startswith("<main "):
            main = '<main id="main" ' + main[len("<main "):]
    document = (
        "<!DOCTYPE html>\n<html lang=\"en\">\n"
        + head(title, description, path, schema, image=image, metricool=metricool, css_query=css_query)
        + "\n<body>\n<a class=\"skip\" href=\"#main\">Skip To Main Content</a>\n"
        + header(active, mobile_contact)
        + main
        + footer(footer_contact)
        + "\n</body>\n</html>\n"
    )
    return document


def industry_page(slug, data):
    path = f"/industries/{slug}/"
    url = BASE + path
    faq = [
        (f"What does Riva Strategies improve for {data['name'].lower()} organizations?", data["outcome"]),
        ("Do you provide strategy only?", "No. Riva can diagnose the constraint, engineer the system, support execution and establish the reporting and operating rhythm needed to improve it."),
        ("Where does Riva work?", "Riva Strategies is based in the Houston–Gulf Coast region, works onsite across its service area, and supports qualified organizations throughout Texas and across the United States."),
    ]
    schema = page_schema(data["title"], data["desc"], path)
    schema["@graph"].extend([
        {
            "@type": "BreadcrumbList",
            "@id": url + "#breadcrumb",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
                {"@type": "ListItem", "position": 2, "name": "Industries", "item": BASE + "/industries/"},
                {"@type": "ListItem", "position": 3, "name": data["name"], "item": url},
            ],
        },
        {
            "@type": "Service",
            "@id": url + "#service",
            "name": data["name"] + " Growth Systems",
            "provider": {"@id": ORG},
            "areaServed": {"@type": "Country", "name": "United States"},
            "description": data["outcome"],
            "audience": {"@type": "BusinessAudience", "audienceType": data["name"]},
        },
        {
            "@type": "FAQPage",
            "@id": url + "#faq",
            "mainEntity": [
                {"@type": "Question", "name": question, "acceptedAnswer": {"@type": "Answer", "text": answer}}
                for question, answer in faq
            ],
        },
    ])
    cards = data["cards"]
    methods = data["method"]
    main = f"""<main id="main">
<div class="wrap breadcrumb"><a href="/">Home</a> / <a href="/industries/">Industries</a> / {esc(data['name'])}</div>
<section class="hero"><div class="wrap"><div class="eyebrow">Industry Growth Systems</div><h1>{esc(data['h1'])}</h1><p>{esc(data['lead'])}</p><div class="actions"><a class="button" href="/contact/">Discuss Your Constraint</a><a class="button light" href="/industries/">All Industries</a></div></div></section>
<section class="section soft"><div class="wrap"><div class="eyebrow">The Market</div><h2>{esc(data['market_h2'])}</h2><p class="section-intro">{esc(data['market_p'])}</p><div class="chips">{''.join(f'<span class="chip">{esc(item)}</span>' for item in data['sub'])}</div></div></section>
<section class="section"><div class="wrap split"><div><div class="eyebrow">Common Constraints</div><h2>{esc(data['break_h2'])}</h2><p class="section-intro">{esc(data['break_p'])}</p></div><ul class="list">{''.join(f'<li>{esc(item)}</li>' for item in data['constraints'])}</ul></div></section>
<section class="section blue"><div class="wrap"><div class="eyebrow">Shared Capabilities</div><h2>{esc(data['cap_h2'])}</h2><p class="section-intro">{esc(data['cap_p'])}</p><div class="grid four"><div class="card dark"><h3>Visibility</h3><p>{esc(cards['visibility'])}</p></div><div class="card dark"><h3>Demand</h3><p>{esc(cards['demand'])}</p></div><div class="card dark"><h3>Systems</h3><p>{esc(cards['systems'])}</p></div><div class="card dark"><h3>Intelligence</h3><p>{esc(cards['intelligence'])}</p></div></div></div></section>
<section class="section"><div class="wrap"><div class="eyebrow">Riva Method</div><h2>Discover → Engineer → Execute → Optimize</h2><div class="grid four"><div class="card"><span class="number">1</span><h3>Discover</h3><p>{esc(methods[0])}</p></div><div class="card"><span class="number">2</span><h3>Engineer</h3><p>{esc(methods[1])}</p></div><div class="card"><span class="number">3</span><h3>Execute</h3><p>{esc(methods[2])}</p></div><div class="card"><span class="number">4</span><h3>Optimize</h3><p>{esc(methods[3])}</p></div></div><div class="proof" style="margin-top:34px">{data['proof']}</div></div></section>
<section class="section soft faq"><div class="wrap"><div class="eyebrow">Questions</div><h2>{esc(data['faq_h2'])}</h2>{''.join(f'<details><summary>{esc(question)}</summary><p>{esc(answer)}</p></details>' for question, answer in faq)}</div></section>
<section class="cta"><div class="wrap"><h2>{esc(data['cta_h2'])}</h2><p>{esc(data['outcome'])}</p><div class="actions" style="justify-content:center"><a class="button" href="/contact/">Start A Conversation</a><a class="button outline" href="/services/#audits">Compare Riva Audits</a></div></div></section>
</main>"""
    document = (
        "<!DOCTYPE html>\n<html lang=\"en\">\n"
        + head(data["title"], data["desc"], path, schema)
        + "\n<body>\n<a class=\"skip\" href=\"#main\">Skip To Main Content</a>\n"
        + header("industries")
        + main
        + footer()
        + "</body>\n</html>\n"
    )
    return document


def build_services():
    meta = DATA["meta"]["services"]
    schema = page_schema(meta["title"], meta["desc"], meta["path"], "CollectionPage")
    schema["@graph"].append({
        "@type": "OfferCatalog",
        "@id": BASE + meta["path"] + "#catalog",
        "name": "Riva Strategies capabilities",
        "provider": {"@id": ORG},
        "itemListElement": [
            {"@type": "Offer", "itemOffered": {"@type": "Service", "name": name}}
            for name in DATA["catalog"]
        ],
    })
    return shell(meta["title"], meta["desc"], meta["path"], schema, "services", DATA["pages"]["services"], metricool=True, css_query="?v=20261121-logo-ratio")


def build_faq():
    meta = DATA["meta"]["faq"]
    schema = page_schema(meta["title"], meta["desc"], meta["path"], "FAQPage")
    schema["@graph"][1]["mainEntity"] = [
        {"@type": "Question", "name": question, "acceptedAnswer": {"@type": "Answer", "text": answer}}
        for question, answer in DATA["faqs"]
    ]
    return shell(meta["title"], meta["desc"], meta["path"], schema, "faq", DATA["pages"]["faq"], metricool=True)


PRIVACY_MAIN = """<main id="main"><section class="hero light"><div class="wrap"><div class="eyebrow">Legal</div><h1>Privacy Policy</h1><p>Last Updated December 30, 2026</p></div></section><section class="section"><div class="wrap" style="max-width:820px"><p class="section-intro">This policy describes how Riva Strategies collects, uses, and shares information on rivastrategies.com, including Riva Service Partners, Riva Hospitality Partners, Riva Represents, RivaPR, and RivaAIO. Riva Strategies is a service-area business serving Greater Houston, the Texas Gulf Coast, and Texas, and it also supports clients elsewhere in the United States.</p><h2>Information You Give Us</h2><p class="section-intro">The growth systems review form on the home page asks for your name, work email, company, website (optional), primary focus, and notes. The contact page form asks for your name, work email, company, website (optional), phone (optional), primary growth constraint, division or industry, current marketing and sales systems, what is happening right now, the outcome you want, timing (optional), and preferred contact method (optional). The RivaAIO subscription request form at /aio/ asks for your full name, work email, company, website, annual company revenue band, plan interest, priority services and markets, and an optional note about what you want to improve. Hidden honeypot fields are used only to reduce spam. Campaign IDs and campaign parameters such as UTM values may be stored with the request so Riva can see which page or campaign produced it. These forms do not activate a subscription or take a payment.</p><p class="section-intro">When you submit one of these forms, the details are sent to a Riva lead endpoint. The endpoint emails the request only to Riva at jordan@rivastrategies.com and stores the submission in Cloudflare storage so Riva can review it. If you email growth@rivastrategies.com or pr@rivastrategies.com, or call 832-905-0570, we receive what you choose to send or say.</p><h2>Analytics That Load Only After Accept</h2><p class="section-intro">Google Tag Manager (container GTM-N6K5CFV7), Google Analytics 4 (measurement ID G-X7VPW9LP87), and Metricool (tracker.metricool.com) load only after you click Accept. Tag Manager is what loads Google Analytics 4. Those tools receive online identifiers, an approximate location derived from your IP address, device and browser data, pages viewed, and events such as a successful growth-review submission when consent allows. Riva Service Partners pages use a separate Metricool site identifier from the rest of rivastrategies.com. Decline, withdrawal, and a browser Global Privacy Control signal keep all three unloaded.</p><h2>Hosting And Page Delivery</h2><p class="section-intro">GitHub Pages hosts the site and receives standard server logs, including IP address, user agent, and the requested page. Google Fonts delivers typefaces. The industries page and the page-not-found page also load Tailwind from a content-delivery network and Lucide icons from unpkg. Those requests transmit your IP address so the files can be delivered. They are not advertising tags. Your cookie choice is stored in this browser in localStorage under the key riva-consent for 180 days and is not sent to a Riva server. Form submissions are processed by a Cloudflare Worker and stored in Cloudflare D1.</p><h2>How We Use Information</h2><p class="section-intro">We use information to respond to inquiries, evaluate RivaAIO requests, prepare proposals and agreements, deliver requested work, operate and secure the site, measure visits when you allow analytics, and keep ordinary business and accounting records.</p><h2>How We Share Information</h2><p class="section-intro">Riva Strategies does not sell personal information. Analytics tools run only with consent and are the only website tools that can support measurement of visits. We share information with these processors for the purpose described: GitHub Pages, for hosting; Cloudflare, for the lead endpoint, email delivery of form submissions to Riva, and D1 storage of those submissions; Google, for Google Fonts and, after Accept, Google Tag Manager and Google Analytics 4; Metricool, after Accept; Intuit QuickBooks, if you later accept a recurring-payment invitation for RivaAIO (card details are entered on QuickBooks, not on this site); your own email provider, when you send a message; and the Tailwind and unpkg networks, for styling and icons on the pages that use them. We may also share information if the law requires it or to protect the rights and safety of Riva, our clients, or others.</p><h2>Cookies And Consent</h2><p class="section-intro">The site does not need a tracking cookie to operate. Your choice is stored in localStorage for 180 days. Non-essential cookies, including Google Analytics cookies such as _ga and _gid and identifiers set by Metricool, are set only after you click Accept. Cookie Settings in the footer of every page lets you change or withdraw that choice. Decline and withdrawal stop further loading and clear the non-essential cookies this site can delete in this browser. Cookies stored on another company's domain can be removed in your browser settings. If your browser sends Global Privacy Control, we treat that signal as a decline of non-essential tracking and of any sale or sharing for targeted advertising.</p><h2>How Long We Keep Information</h2><p class="section-intro">A consent choice stays in your browser for 180 days, or until you change it or clear site data. Form submissions stored in Cloudflare D1 and the related email copies are kept as long as needed to respond, to provide the service you asked for, and to meet accounting or legal duties. Email inquiries are kept on the same basis. RivaAIO request records are kept through review and scoping and, if you subscribe, through the service and ordinary accounting retention. Google Analytics 4 and Metricool keep measurement data under their own settings. Withdrawing consent stops new collection from this browser. It does not erase copies already stored in those accounts.</p><h2>Your Rights</h2><p class="section-intro">You may ask to access, correct, or delete personal information you submitted, and you may ask us to stop non-transactional emails. You may withdraw analytics consent at any time with Cookie Settings. Where a state privacy law applies, including in Texas, you may also appeal a denial of a privacy request. We will not discriminate against you for making a request. Email jordan@rivastrategies.com. We will respond, and we may ask for enough information to confirm the request is yours.</p><h2>Children</h2><p class="section-intro">This site is not directed to children under 13, and we do not knowingly collect personal information from them. If you believe a child submitted personal information, email jordan@rivastrategies.com and we will delete it.</p><h2>Security</h2><p class="section-intro">We use reasonable administrative and technical safeguards. No internet transmission or storage method is completely secure.</p><h2>Changes To This Policy</h2><p class="section-intro">We will post updates on this page and change the effective date. This policy was last updated on December 30, 2026.</p><h2>Contact</h2><p class="section-intro">Riva Strategies. Service area: Greater Houston, the Texas Gulf Coast, and Texas. Privacy requests: <a href="mailto:jordan@rivastrategies.com">jordan@rivastrategies.com</a>. Business inquiries: <a href="mailto:growth@rivastrategies.com">growth@rivastrategies.com</a>. Phone: <a href="tel:+18329050570">832-905-0570</a>.</p></div></section></main>"""


def build_privacy():
    meta = DATA["meta"]["privacy"]
    schema = page_schema("Privacy Policy | Riva Strategies", meta["desc"], meta["path"], "WebPage")
    image = BASE + "/assets/v2/og-riva-strategies.jpg"
    return shell(
        "Privacy Policy | Riva Strategies",
        meta["desc"],
        meta["path"],
        schema,
        "",
        PRIVACY_MAIN,
        mobile_contact="/#contact",
        footer_contact="/#contact",
        image=image,
    )


def main():
    for slug, data in DATA["industries"].items():
        destination = ROOT / "industries" / slug / "index.html"
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(industry_page(slug, data), encoding="utf-8")
    for rel, builder in (
        ("services/index.html", build_services),
        ("faq/index.html", build_faq),
        ("privacy-policy/index.html", build_privacy),
    ):
        destination = ROOT / rel
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(builder(), encoding="utf-8")


if __name__ == "__main__":
    main()
