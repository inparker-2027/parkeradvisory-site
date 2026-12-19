# Common Measure sample issue, v6 (editorial pass, 19 Dec 2026). American spelling; figures as in The Economist
# ($20bn, 51%); dates as 22 November 2026. [key] marks a citation. Captions: text, then "Source:" and credit.
# Each section: kicker, headline, standfirst (the bottom line), then the reporting, then analysis.
TITLE = "After Antalya and Yerevan, the decisions that will move money in 2027"
DEK = ("The climate and biodiversity talks agreed little. Reporting deadlines, Indonesia's nickel quotas and "
       "lenders' rules on consent will matter more to budgets and bids.")
KICKER = "Common Measure &middot; Sample issue &middot; December 2026"
SUBJECT = "After Antalya and Yerevan, the decisions that will move money in 2027"

LEDE = [
    "At 7:33 on a Sunday evening in Antalya, Murat Kurum closed the UN climate conference he had chaired for two "
    "weeks. There was no main agreement to adopt. Kurum left the deadlock, in his words, to &ldquo;the judgement "
    "of the entire world and humanity.&rdquo;[enb22]",
    "Three weeks earlier, the UN biodiversity conference in Yerevan had ended with nearly 50 decisions.[nm] Its "
    "fund for payments from companies that use genetic data had drawn pledges of $10,565.[cb17]",
    "Most coverage stopped there. Yet the decisions that will shape budgets and bids next year were made in "
    "the fine print, and each rests on a number that stands in for something harder to count.",
]

EDNOTE = [
    "This is a sample of Common Measure, a brief my firm will send every two weeks. It follows the decisions that "
    "move money and rules in climate, conservation, development finance and aid, and it asks what the numbers "
    "behind those decisions leave out.",
    "I have seen these processes from both ends: as a U.S. negotiator at the UN climate talks, and as an "
    "anthropologist in Raja Ampat, where the reefs and forests those talks aim to protect are governed by rules "
    "of their own. This issue looks at what Antalya and Yerevan left in the fine print. Replies come straight to me.",
]
EDSIGN = "Ian Parker"

BRIEF = [
    ("Climate", "COP31 adopted no main text. Its reporting and design deadlines will occupy ministries through 2028."),
    ("Nature", "The Cali Fund holds pledges of $10,565 against a $150m payout threshold. Expect benefit-sharing to arrive through national law."),
    ("Nickel", "Jakarta plans to cut the 2027 ore quota to 225-250m tonnes. Ore imports are up 51%, so buyers' due diligence must reach the Philippines and the Pacific."),
    ("Lenders", "The IFC is rewriting its Performance Standards, the template for private project finance. Community support may become the borrower's obligation."),
    ("Aid", "Aid from OECD donors fell 23% in 2025, the largest drop on record. The UN's 2027 humanitarian appeal seeks $37bn."),
]
CRED = ("Ian Parker is the principal of Parker Global Advisory. He advised the World Bank on social development "
        "and safeguards from 2008 to 2014, served as a U.S. Foreign Service economic officer, and was lead U.S. "
        "negotiator on the workplan of the UN climate convention's Indigenous peoples platform.")

SECTIONS = [
  dict(id="climate", kicker="Climate", title="Climate talks in Antalya end without a deal but leave ministries two years of deadlines", blocks=[
    ("photo", "cop29-negotiation-hall.jpg", "A negotiating room with screens and delegate seats",
     "Seats set for a dialogue of the Local Communities and Indigenous Peoples Platform at COP29, Baku, 2024.",
     "Photograph: Ian Parker"),
    ("p", "The main text fell over fossil fuels. The European Union told delegates it would not endorse an "
          "&ldquo;Antalya pact&rdquo; that did not even mention them. Panama, Norway, Vanuatu, Belize and the "
          "Marshall Islands rejected the draft outright. Juan Carlos Navarro, Panama's environment minister, told "
          "reporters that the COP had become &ldquo;an exercise in futility.&rdquo;[cb31] Draft decisions on the "
          "Mitigation Work Programme fell too, which leaves its future unclear.[enbsum]"),
    ("p", "Adaptation finance came out worse. The proposal to triple it to $120bn a year was dropped from the cover "
          "decision, and the final adaptation decision sets no figure or baseline. Governments agreed only to a "
          "taskforce on indicators for the global goal on adaptation.[cb31]"),
    ("p", "The technical work survived. Governments extended the just transition work program for three years and "
          "agreed to build a just transition mechanism in stages, for adoption at COP32 in Ethiopia in November "
          "2027. The second global stocktake has begun and runs to November 2028. Each government's second Biennial "
          "Transparency Report is due on 31 December.[unfccc]"),
    ("p", "For ministries, that means two years of deadlines, and the governments that table specific text will "
          "shape the new mechanism. Carbon-market "
          "developers, meanwhile, have lobbied for looser rules under Article 6.4. Andrea Bonzanni of IETA, the "
          "carbon-trading association, said the market was &ldquo;failing to attract investment.&rdquo; A 14 "
          "November draft asked the supervisory body to check that safeguards did not compound into excessive "
          "costs. We have not yet seen the adopted text.[cb31] In our experience, carbon projects founder more often on land tenure and community consent than on accounting."),
  ]),
  dict(id="biodiversity", kicker="Biodiversity", title="Yerevan puts off nature finance, and a levy on genetic data has raised $10,565", blocks=[
    ("p", "COP17 closed on 31 October with the Yerevan Pathway, its answer to the first global review of the "
          "Kunming-Montreal biodiversity framework. The review found the world off track on 22 of the framework's "
          "23 targets. Developed countries missed their pledge to provide at least $20bn a year for nature by 2025, "
          "and governments put off a decision on a new fund until COP18 in 2028. Oscar Soria of the Common Initiative, "
          "a policy group, saw &ldquo;no movement&rdquo; toward one.[cb17]"),
    ("chart", "cm-dec2026-gbf-targets.png", "Chart: the world is off track on 22 of 23 biodiversity targets", "gbf",
     "The world is off track on 22 of the 23 Kunming-Montreal targets. Source: first global review, as reported "
     "by Carbon Brief.[cb17] Chart: Parker Global Advisory."),
    ("p", "The Cali Fund shows the gap in miniature. It asks companies that profit from digital sequence information "
          "to pay 0.1% of their revenue or 1% of their profit. When COP17 ended, pledges came to $10,565 and no "
          "large company had paid. The fund can make exceptional payouts only once it holds $150m, about 14,000 "
          "times what has been pledged. June Rubis, who represents Asia's Indigenous peoples and local communities "
          "on the fund's steering committee, said business had spent two years stalling. Siva Thambisetty, a law "
          "professor at the London School of Economics, put it more bluntly: the fund is &ldquo;on life "
          "support.&rdquo;[cb17]"),
    ("chart", "cm-dec2026-cali-fund.png", "Chart: Cali Fund pledges of $10,565 against a $150m payout threshold", "cali",
     "Cali Fund pledges against its payout threshold and the missed 2025 nature-finance pledge, log scale. "
     "Source: Carbon Brief.[cb17] Chart: Parker Global Advisory."),
    ("p", "Indigenous peoples gained ground on procedure. The convention's permanent body on Indigenous peoples and "
          "local communities adopted its working rules: governments will nominate one co-chair, and Indigenous and "
          "local community organizations the other. Jennifer Corpuz of the International Indigenous Forum on "
          "Biodiversity, who co-chaired the talks on the body, called the result &ldquo;historic.&rdquo;[cb17]"),
    ("photo", "sasi-sign-kofiau.jpg", "Sign marking a customary sasi closure on Kofiau, Raja Ampat",
     "<i>Lokasi Sasi Masyarakat</i> (community sasi site), reads a sign on Kofiau, Raja Ampat. The closure covers "
     "<i>ikan</i>, <i>teripang</i>, <i>udang</i> and <i>lola-pia-pia</i>: fish, sea cucumber, shrimp and trochus shells.",
     "Photograph: Ian Parker"),
    ("p", "We expect governments to stop waiting for voluntary payments and to write benefit-sharing into national "
          "law and procurement terms. The levy also assumes that the value of genetic knowledge can be priced as a "
          "share of revenue. Customary systems such as sasi, which close reefs and groves by season, reckon value "
          "differently. In Maluku the practice is more than 400 years old; it is still active on most islands and "
          "fading on others.[harkes] It is easy to romanticize. Charles Zerner showed how officials and conservation "
          "groups recast sasi as &ldquo;customary environmental law&rdquo; to suit their own programs.[zerner] A "
          "firm that claims biodiversity gains on customary land needs an accurate account of who holds which rights "
          "before it signs a benefit-sharing agreement."),
  ]),
  dict(id="nickel", kicker="Critical minerals", title="Indonesia cuts its nickel quota to lift prices, and smelters look to the Philippines and the Pacific for ore", blocks=[
    ("p", "Jakarta wants a higher nickel price and is cutting supply to get it. On 1 December, Tri Winarno, the energy "
          "ministry's director general of minerals and coal, told reporters in Jakarta that he expects the 2027 "
          "ore quota to be 225-250 million tonnes. The approved quota for 2026 was 372 million tonnes,[smm] slightly "
          "below the roughly 379 million of 2025.[sp26] The ministry wants $18,000-19,000 a tonne on the London Metal Exchange. The three-month contract closed at "
          "$15,336 on 8 December.[crux]"),
    ("chart", "cm-dec2026-nickel-quota.png", "Chart: Indonesia's nickel ore quota, 2025 to 2027", "quota",
     "Indonesia's nickel ore quota (RKAB), million wet tonnes; 2027 is the ministry's expected range. Sources: "
     "S&amp;P Global; APNI; ESDM.[sp26][smm][argus] Chart: Parker Global Advisory."),
    ("p", "The cut may bite less than it appears, because quotas have long run ahead of what miners actually dig. "
          "A year ago Joenelle Donato, a nickel analyst at S&amp;P Global, said producers had secured quotas "
          "&ldquo;beyond their actual production capacity,&rdquo; which inflated the market's sense of supply.[spdec] "
          "The smelters still need ore. Indonesia imported 18.85 million tonnes in the first ten months of 2026, 51% "
          "more than a year earlier, and the Philippines supplied nearly 97% of it. On 11 December Winarno said "
          "smelters may import from any country, since imports stretch Indonesia's own reserves.[mysteel] Three days "
          "earlier, after a hearing at the House of Representatives, Arif Perdana Kusumah, who chairs the Indonesian "
          "Nickel Industry Forum, had named the Solomon Islands and New Caledonia as other possible suppliers.[ibp]"),
    ("chart", "cm-dec2026-nickel-imports-price.png", "Chart: ore imports and the nickel price against Jakarta's target", "price",
     "Nickel ore imports, January to October, and the LME price against Jakarta's target band. The 2025 import "
     "figure is derived from the reported growth rate. Sources: Mysteel; Crux Investor.[mysteel][crux] Chart: "
     "Parker Global Advisory."),
    ("photo", "karst-misool.jpg", "Karst islands off Misool, Raja Ampat",
     "Karst islands off Misool, Raja Ampat, 2014.",
     "Photograph: Ian Parker"),
    ("p", "In Raja Ampat itself the dispute goes on. In June 2025 the energy minister, Bahlil Lahadalia, revoked "
          "four of the five nickel permits there,[mong8] then allowed the state-owned PT Gag Nikel to resume mining on Gag Island.[jp] "
          "Greenpeace has reported that three companies have taken steps toward new licenses there, two for "
          "nickel and one for coal.[gp] From 20 to 23 August this year, representatives "
          "of 20 Indigenous subtribes met on Arborek island. Their resolution opposes extraction that damages the "
          "islands' land, sea and culture, and says the people's future is &ldquo;not determined by efforts to "
          "extract what lies beneath the earth.&rdquo; Charles Imbir, director of Institut USBA, which co-organized "
          "the meeting with Raja Ampat's customary senate forum and Greenpeace Indonesia, warned there of the divisions mining "
          "had already caused.[mong9]"),
    ("photo", "hero-dampier.jpg", "Fishing jetty in the Dampier Strait, Raja Ampat",
     "A fishing jetty in the Dampier Strait, Raja Ampat.",
     "Photograph: Ian Parker"),
    ("p", "Lower quotas make ore from new places worth more, and many of those places are small islands held under "
          "customary tenure. Anna Tsing's ethnography of Kalimantan showed that maps, permits and expectations make "
          "a resource frontier before any machinery arrives.[tsing] In Sulawesi, Tania Murray Li found that a "
          "commodity boom can divide neighbors and relatives as deeply as any outside company.[li] That makes the "
          "Arborek resolution, which brought 20 subtribes to one position, worth noting. Stuart Kirsch has documented "
          "how mining companies answer critics with science and sustainability claims,[kirsch] and nickel buyers "
          "should expect the same from their suppliers. Battery makers and lenders that audit only Indonesian "
          "permits will need to trace consent to the clan and the village. That holds in Raja Ampat and on any "
          "island that becomes a new source of ore."),
  ]),
  dict(id="safeguards", kicker="Development finance", title="The IFC is rewriting the rules much of project finance follows, and community consent may become the borrower's job", blocks=[
    ("p", "The IFC and MIGA, the World Bank Group's private-sector arms, are reviewing their Sustainability "
          "Framework for the first time since 2012. The dialogue phase closes this month, with a summary to "
          "follow.[ifc] Two rounds of public consultation on a draft are planned before a final text in 2028.[willis] "
          "The Asian Development Bank has already replaced its Safeguard Policy Statement with an Environmental and "
          "Social Framework, which took effect on 1 January 2026.[adb]"),
    ("p", "Civil society groups want specific changes. Early this year, more than 30 organizations endorsed a "
          "submission drafted by Inclusive Development International. It asks the IFC to prohibit forced evictions "
          "rather than merely avoid them, to require &ldquo;no-go zones&rdquo; in project footprints, and "
          "to back land restoration with bonds or withheld disbursements.[idi] In May, Inclusive Development International asked the IFC to "
          "make Broad Community Support a requirement of the Performance Standards. For now the commitment sits "
          "only in the IFC's own policy, which binds the IFC but not the companies it finances.[idiletter]"),
    ("photo", "liberia-consultation.jpg", "Participants in a meeting around a conference table in Monrovia",
     "A consultation meeting in Monrovia, Liberia.",
     "Photograph: Ian Parker"),
    ("p", "The Performance Standards underpin the Equator Principles that commercial banks apply to project "
          "finance,[ifcar] so a change at the IFC tends to reach private lenders as well. If community support "
          "becomes the borrower's obligation, sponsors will have to document it project by project. Marilyn "
          "Strathern's warning applies: &ldquo;when a measure becomes a target, it ceases to be a good "
          "measure.&rdquo;[strathern] A consent requirement can shrink into a folder of signatures. Companies with "
          "mining, agribusiness or energy projects in preparation should build a credible record now and comment on "
          "the draft when it appears."),
  ]),
  dict(id="noted", kicker="Aid and research", title="Aid fell a record 23% in 2025 as UN appeals grew and U.S. research funding came under pressure", blocks=[
    ("p", "Aid from OECD donors fell 23.1% in 2025, to $174.3bn, the largest drop on record. "
          "American aid fell 56.9% and accounted for about three-quarters of the decline. Humanitarian aid fell "
          "35.8%, to $15.5bn.[oecd] The OECD expects a further fall of 6.9% in 2026 and a cut of "
          "about 31% in core funding to UN organizations between 2024 and 2026. Donors once used multilateral "
          "channels to cushion bilateral cuts; now multilateral aid is falling too.[oecdproj]"),
    ("anim", "cm-dec2026-oda", "Animated chart: annual change in net official development assistance, 2024 to 2026",
     "Annual change in net official development assistance from OECD donors; 2026 is a projection. Source: "
     "OECD.[oecdproj] Chart: Parker Global Advisory."),
    ("p", "The UN's appeal for 2027 seeks $37bn to reach 148 million people in 41 "
          "countries.[ap] The 2026 appeal, for $33bn,[nrc] was about 45% funded by early December, leaving 31 "
          "million of its intended recipients without help. &ldquo;We cannot reform our way out of a global failure "
          "of solidarity,&rdquo; wrote Tom Fletcher, the UN's emergency relief coordinator.[afp] Olivia Singer of ACAPS, "
          "an analysis group in London, notes in The New Humanitarian that the plans count 234 million people in "
          "need, 8% fewer than a year ago. Hunger and problems of access, she adds, have not eased. She traces the drop "
          "to narrower counting rules: districts below a set severity level are left out.[tnh] A smaller count can "
          "mean a narrower definition, not less need."),
    ("chart", "cm-dec2026-humanitarian.png", "Chart: UN humanitarian appeals for 2026 and 2027", "hum",
     "UN Global Humanitarian Overview appeals, and the share of the 2026 appeal funded by early December. "
     "Sources: Norwegian Refugee Council; AFP; AP.[nrc][afp][ap] Chart: Parker Global Advisory."),
    ("p", "The White House's 2027 budget request would abolish the National "
          "Science Foundation's directorate for social, behavioral and economic sciences[aps] and sharply cut the "
          "Institute of Education Sciences.[aera] Senate appropriators rejected the abolition in November,[aipsen] "
          "but NSF has already removed the directorate from its graduate fellowship program.[aipgrfp]"),
    ("p", "Less aid means more bidders for each grant and contract. Proposals that show real local support will "
          "stand out. Researchers who relied on federal grants are likely to turn to foundations and European funders."),
  ]),
  dict(id="fieldnotes", kicker="Field notes", title="Companies are not paying the Cali Fund because it asks them to pay no one in particular", blocks=[
    ("p", "Most explanations for the Cali Fund's near-empty account are economic. Payment is voluntary, the rate is "
          "a convention rather than a price, and no company wants to pay while its rivals do not. All true. An "
          "anthropologist would ask something the economic account skips: what relationship is the payment meant "
          "to express?"),
    ("p", "A century ago, Marcel Mauss argued that there is no free gift. Giving creates obligations to receive and "
          "to repay, and those obligations bind people into lasting relationships.[mauss] The Cali Fund asks "
          "companies to pay into a multilateral pool. A company that pays at the indicative rate can receive a "
          "certificate in return.[cb17] It has no counterpart it can name and no one it must face again. The "
          "request carries little social force."),
    ("p", "Rules over land and sea in eastern Indonesia work on other terms. In Raja Ampat, your correspondent found "
          "during fieldwork that people weighed rules for reefs and forests against obligations to kin, church teaching and forest "
          "spirits, and they combined rules that seemed incompatible.[parker] A rule held because particular people "
          "stood behind it and could be held to account."),
    ("p", "The lesson for anyone designing benefit-sharing is practical. Payments that move through a relationship, "
          "with a named counterpart, a record of who agreed and a visible return, are more likely to be made and "
          "kept. Before signing a benefit-sharing agreement, a company should ask Mauss's question: who is giving to "
          "whom, and what do they owe each other afterward? Most of our advisory work starts there."),
    ("p", "Coming in Field notes: what an AI summary of community grievances leaves out, how humanitarian "
          "counts of &ldquo;people in need&rdquo; are made, and how experienced negotiators read a room."),
  ]),
]

DATES = [
    ("2026-12-31", "31 Dec 2026", "Second Biennial Transparency Reports due under the Paris Agreement", "unfccc"),
    ("2027-01-11", "11-22 Jan 2027", "First Conference of the Parties to the High Seas Treaty, UN Headquarters, New York", "unepfi"),
    ("2027-11-01", "Nov 2027", "COP32 in Ethiopia; just transition mechanism due for adoption", "cb31"),
    ("2028-01-01", "2028", "CBD COP18 on biodiversity finance; IFC framework due; COP33 closes the second global stocktake", "cb17"),
]

# key: (full Chicago note, short form)
SOURCES = {
 "enb22": ('Earth Negotiations Bulletin, "Antalya UN Climate Change Conference (COP31): Highlights for 22 November 2026," IISD, https://enb.iisd.org/antalya-un-climate-change-conference-cop31-22Nov2026.', 'Earth Negotiations Bulletin, "Highlights for 22 November 2026."'),
 "nm": ('Haritha John and Maria Teresa Raju, "COP17 Adopts Yerevan Pathway as Countries Struggle to Meet Global Biodiversity Targets," <i>The News Minute</i>, accessed December 19, 2026, https://www.thenewsminute.com/news/cop17-adopts-yerevan-pathway-as-countries-struggle-to-meet-global-biodiversity-targets.', 'John and Raju, "COP17 Adopts Yerevan Pathway."'),
 "cb17": ('Aruna Chandrasekhar et al., "COP17: Key Outcomes Agreed at the UN Biodiversity Conference in Yerevan," <i>Carbon Brief</i>, October 31, 2026, https://www.carbonbrief.org/cop17-key-outcomes-agreed-at-the-un-biodiversity-conference-in-yerevan. The finding on 22 of 23 targets is from the convention\'s global review, as reported there.', 'Chandrasekhar et al., "COP17: Key Outcomes."'),
 "unfccc": ('UNFCCC, "COP31 Delivers Progress That Advances Implementation of the Paris Agreement, but Stalls on Range of Key Issues," UN Climate Change News, November 23, 2026, https://unfccc.int/node/665908.', 'UNFCCC, "COP31 Delivers Progress."'),
 "cb31": ('Simon Evans et al., "COP31: Key Outcomes Agreed at the UN Climate Talks in Antalya," <i>Carbon Brief</i>, November 23, 2026, https://www.carbonbrief.org/cop31-key-outcomes-agreed-at-the-un-climate-talks-in-. The Article 6.4 language cited is from a 14 November draft.', 'Evans et al., "COP31: Key Outcomes."'),
 "enbsum": ('Earth Negotiations Bulletin, "Summary Report: UN Climate Change Conference, Antalya, November 2026," IISD, November 24, 2026, https://enb.iisd.org/antalya-un-climate-change-conference-cop31-summary.', 'Earth Negotiations Bulletin, "Summary Report."'),
 "harkes": ('Ingvild Harkes and Irene Novaczek, "Institutional Resilience of Sasi Laut, a Fisheries Management System in Indonesia" (conference paper, 2000), Digital Library of the Commons, Indiana University, https://dlc.dlib.indiana.edu/dlc/handle/10535/2314. See also Harkes and Novaczek, "Presence, Performance, and Institutional Resilience of Sasi, a Traditional Management Institution in Central Maluku, Indonesia," <i>Ocean &amp; Coastal Management</i> 45, no. 4-5 (2002): 237-60, https://doi.org/10.1016/S0964-5691(02)00057-1.', 'Harkes and Novaczek, "Institutional Resilience of Sasi Laut."'),
 "smm": ('SMM, "Indonesia Eyes 225-250 Million mt Nickel Ore Quota for 2027," December 1, 2026, https://news.metal.com/newscontent/W7QL3CRB5WSK6DLWZUWYBSHK5N4T4RAJTYMJO3A-smm-nickel-flash-indonesia-eyes-225%E2%80%93250-million-mt-nickel-ore-quota-for-2027. The 2026 figure of 372 million wet tonnes is from the Indonesian Nickel Miners Association (APNI), in SMM\'s related analysis on the same page.', 'SMM, "Indonesia Eyes 225-250 Million mt."'),
 "sp26": ('S&amp;P Global Market Intelligence, "Indonesia Finalizing Reduced Nickel Ore Output Target for 2026," January 2026, https://www.spglobal.com/market-intelligence/en/news-insights/articles/2026/1/indonesia-finalizing-reduced-nickel-ore-output-target-for-2026-97045526.', 'S&amp;P Global, "Reduced Nickel Ore Output Target."'),
 "crux": ('Ryan Charles, "Indonesia Plans Nickel Ore Quota Cut to Lift Prices Toward $18,000," Crux Investor, December 9, 2026, https://www.cruxinvestor.com/posts/indonesia-plans-nickel-ore-quota-cut-to-lift-prices-toward-18-000. The May 2026 price of about $20,000 is from Climate Home News, "Indonesia\'s Nickel Production Cuts Are Not Enough to Create a Sustainable Industry," August 24, 2026, https://climatechangenews.com/2026/08/24/indonesias-nickel-production-cuts-are-not-enough-to-create-a-sustainable-industry.', 'Charles, "Nickel Ore Quota Cut."'),
 "spdec": ('Anthony Barich and Gaurang Dholakia, "Indonesia Navigates Nickel Market with Output Cuts, Policy Shifts," S&amp;P Global Commodity Insights, December 29, 2025, https://www.spglobal.com/energy/en/news-research/latest-news/metals/122925-indonesia-navigates-nickel-market-with-output-cuts-policy-shifts.', 'Barich and Dholakia, "Output Cuts, Policy Shifts."'),
 "mysteel": ('Mysteel, "Indonesia\'s ESDM: Smelters Are Free to Import Nickel Ore to Extend Domestic Resource Life," December 11, 2026, https://www.mysteel.net/news/5153053-flash-indonesias-esdm-smelters-are-free-to-import-nickel-ore-to-extend-domestic-resource-life. Import figures are from Statistics Indonesia (BPS); the chart\'s 2025 figure is derived from the reported 51.22% rise.', 'Mysteel, "Smelters Are Free to Import."'),
 "ibp": ('Julian Isaac, "Indonesia\'s Nickel Quota Cuts Push Smelters to Seek Ore from Pacific Suppliers," <i>Indonesia Business Post</i>, December 10, 2026, https://indonesiabusinesspost.com/8035/energy-and-resources/indonesia-s-nickel-quota-cuts-push-smelters-to-seek-ore-from-pacific-suppliers.', 'Isaac, "Nickel Quota Cuts Push Smelters."'),
 "mong8": ('Hans Nicholas Jong, "Mining Threat Persists in Raja Ampat, Indonesia\'s \'Amazon of the Seas\'," <i>Mongabay</i>, August 4, 2026, https://news.mongabay.com/2026/08/mining-threat-persists-in-raja-ampat-indonesias-amazon-of-the-seas/.', 'Jong, "Mining Threat Persists in Raja Ampat."'),
 "jp": ('"Raja Ampat\'s Gag Nikel Resumes Mining Operations," <i>The Jakarta Post</i>, September 9, 2025, https://www.thejakartapost.com/business/2025/09/09/raja-ampats-gag-nikel-resumes-mining-operations.html.', '"Gag Nikel Resumes Mining Operations."'),
 "gp": ('Greenpeace Southeast Asia, "Greenpeace Clarifies Findings on the Raja Ampat\'s Nickel Report," August 16, 2026, https://www.greenpeace.org/southeastasia/press/69207/greenpeace-clarifies-findings-on-the-raja-ampats-nickel-report/. The original report, <i>Unprotected Paradise</i>, appeared in July 2026.', 'Greenpeace Southeast Asia, "Greenpeace Clarifies Findings."'),
 "mong9": ('Hans Nicholas Jong, "In Indonesia, 20 Indigenous Subtribes Seek Common Ground amid Mining Divisions," <i>Mongabay</i>, September 1, 2026, https://news.mongabay.com/2026/09/in-indonesia-20-indigenous-subtribes-seek-common-ground-amid-mining-divisions/.', 'Jong, "20 Indigenous Subtribes Seek Common Ground."'),
 "fulcrum": ('"Indonesia\'s Nickel Strategy Needs to Grow the Pie, Not Divide It," <i>Fulcrum</i> (ISEAS-Yusof Ishak Institute), September 7, 2026, https://fulcrum.sg/article/commentaries/indonesias-nickel-strategy-needs-to-grow-the-pie-not-divide-it/.', '"Grow the Pie, Not Divide It."'),
 "parker": ('Ian Nicholas Parker, "Value Differences and Processes of Value Commensuration in Raja Ampat, West Papua" (PhD diss., University of California, San Diego, 2021), https://escholarship.org/uc/item/6v93z2wj.', 'Parker, "Value Differences."'),
 "adb": ('Asian Development Bank, "What\'s New in ADB\'s Environmental and Social Framework?," https://www.adb.org/sites/default/files/institutional-document/1155291/whats-new-adb-esf.pdf.', 'Asian Development Bank, "What\'s New."'),
 "ifc": ('International Finance Corporation, "Update of IFC\'s Sustainability Framework," accessed December 19, 2026, https://ifc.org/en/what-we-do/sector-expertise/sustainability/policies-and-standards/update-of-ifc-s-sustainability-framework.', 'IFC, "Update of IFC\'s Sustainability Framework."'),
 "willis": ('Dan Willis, "IFC Launches Landmark ESG Review for $4.5tn Emerging Market Investments," <i>FinTech Global</i>, April 22, 2025, https://fintech.global/?p=197939.', 'Willis, "IFC Launches Landmark ESG Review."'),
 "idi": ('Inclusive Development International, "A Stronger Sustainability Framework at the International Finance Corporation," accessed December 19, 2026, https://www.inclusivedevelopment.net/?p=39298.', 'Inclusive Development International, "A Stronger Sustainability Framework."'),
 "idiletter": ('Inclusive Development International, "Incorporation of a New Broad Community Support Requirement in the Updated Performance Standards," letter to the IFC Sustainability Framework Review Team, May 15, 2026, https://www.inclusivedevelopment.net/wp-content/uploads/2026/06/Stakeholder-Engagement-and-Broad-Community-Support-May-15-2026-1.pdf.', 'Inclusive Development International, letter, May 15, 2026.'),
 "ifcar": ('International Finance Corporation, <i>IFC Annual Report 2024: Sustainability</i>, https://ifc.org/content/dam/ifc/doc/2024/ifc-annual-report-2024-sustainability.pdf.', 'IFC, <i>Annual Report 2024: Sustainability</i>.'),
 "espeland": ('Wendy Nelson Espeland and Mitchell L. Stevens, "Commensuration as a Social Process," <i>Annual Review of Sociology</i> 24 (1998): 313-43, https://doi.org/10.1146/annurev.soc.24.1.313.', 'Espeland and Stevens, "Commensuration as a Social Process."'),
 "argus": ('Argus Media, "Indonesia to Cut Nickel Mining Quota in 2026," February 11, 2026, https://www.argusmedia.com/en/news-and-insights/latest-market-news/2787275-indonesia-to-cut-nickel-mining-quota-in-2026. Source of the initial 2026 target of 260-270 million tonnes.', 'Argus Media, "Indonesia to Cut Nickel Mining Quota."'),
 "zerner": ('Charles Zerner, "Through a Green Lens: The Construction of Customary Environmental Law and Community in Indonesia\'s Maluku Islands," <i>Law &amp; Society Review</i> 28, no. 5 (1994): 1079-1122, https://doi.org/10.2307/3054024.', 'Zerner, "Through a Green Lens."'),
 "tsing": ('Anna Lowenhaupt Tsing, <i>Friction: An Ethnography of Global Connection</i> (Princeton, NJ: Princeton University Press, 2005), https://doi.org/10.1515/9781400830596.', 'Tsing, <i>Friction</i>.'),
 "li": ('Tania Murray Li, <i>Land\'s End: Capitalist Relations on an Indigenous Frontier</i> (Durham, NC: Duke University Press, 2014), https://doi.org/10.1215/9780822376460.', 'Li, <i>Land\'s End</i>.'),
 "kirsch": ('Stuart Kirsch, <i>Mining Capitalism: The Relationship between Corporations and Their Critics</i> (Oakland: University of California Press, 2014), https://doi.org/10.1525/9780520957596.', 'Kirsch, <i>Mining Capitalism</i>.'),
 "strathern": ('Marilyn Strathern, "\'Improving Ratings\': Audit in the British University System," <i>European Review</i> 5, no. 3 (1997): 305-21, https://doi.org/10.1002/(SICI)1234-981X(199707)5:3%3C305::AID-EURO184%3E3.0.CO;2-4.', 'Strathern, "Improving Ratings."'),
 "merry": ('Sally Engle Merry, <i>The Seductions of Quantification: Measuring Human Rights, Gender Violence, and Sex Trafficking</i> (Chicago: University of Chicago Press, 2016), https://doi.org/10.7208/chicago/9780226261317.001.0001.', 'Merry, <i>Seductions of Quantification</i>.'),
 "tett": ('Gillian Tett, <i>Anthro-Vision: A New Way to See in Business and Life</i> (New York: Avid Reader Press, 2021).', 'Tett, <i>Anthro-Vision</i>.'),
 "oecd": ('OECD, "A Historic Decline in Foreign Aid: Preliminary 2025 ODA Data," April 2026, https://www.oecd.org/en/data/insights/data-explainers/2026/04/a-historic-decline-in-foreign-aid-preliminary-2025-oda-data.html.', 'OECD, "A Historic Decline in Foreign Aid."'),
 "oecdproj": ('OECD, <i>ODA Projections for 2026 and the Near Term</i>, June 19, 2026, https://www.oecd.org/en/publications/oda-projections-for-2026-and-the-near-term_d7c74fa2-en/full-report.html.', 'OECD, <i>ODA Projections for 2026</i>.'),
 "ap": ('Associated Press, "UN Appeals for $37 Billion to Tackle Humanitarian Crises in Middle East, Sudan and Ukraine," December 7, 2026, https://ny1.com/nyc/all-boroughs/ap-top-news/2026/12/07/un-appeals-for-37-billion-to-tackle-humanitarian-crises-in-middle-east-sudan-and-ukraine.', 'Associated Press, "UN Appeals for $37 Billion."'),
 "tnh": ('"Five Expert Takes on the UN\'s 2027 Humanitarian Response Plans," <i>The New Humanitarian</i>, December 2026, https://www.thenewhumanitarian.org/node/264666. The count of people in need and the point on severity thresholds are from Olivia Singer of ACAPS. Edited by Irwin Loy; published December 8, 2026.', '"Five Expert Takes."'),
 "aps": ('"NSF Lags as Trump Proposes Cuts," <i>APS News</i> (from AIP FYI), April 2026, https://www.aps.org/apsnews/2026/04/nsf-lags-trump-proposes-cuts.', '"NSF Lags as Trump Proposes Cuts."'),
 "aera": ('American Educational Research Association, "President\'s FY 2027 Budget Request Proposes Deep Cuts to Education Research and Statistics," April 2026, https://www.aera.net/tabid/22303/mid/55971/default.aspx.', 'AERA, "FY 2027 Budget Request."'),
 "aipsen": ('AIP FYI, "Senate Science Funding Proposals Revealed," November 13, 2026, https://www.aip.org/fyi/senate-science-funding-proposals-revealed.', 'AIP FYI, "Senate Science Funding Proposals."'),
 "aipgrfp": ('AIP FYI, "NSF Graduate Research Fellowships Expected to Fall Next Year," August 28, 2026, https://www.aip.org/fyi/nsf-graduate-research-fellowships-expected-to-fall-next-year.', 'AIP FYI, "NSF Graduate Research Fellowships."'),
 "aaa": ('American Anthropological Association, "2026 AAA Annual Meeting: On the Verge," https://americananthro.org/event/2026-aaa-annual-meeting-on-the-verge/. The theme description also appears on the Harvard Culture, Cognition, and Coevolution Lab events page, https://coevolution.fas.harvard.edu/event/american-anthropological-association-2026.', 'AAA, "On the Verge."'),
 "nrc": ('Norwegian Refugee Council, "2026: Millions in Need Will Not Get Aid Unless Global Solidarity Revived," December 2025, https://www.nrc.no/news/2025/december/2026-millions-in-need-will-not-get-aid-unless-global-solidarity-revived.', 'Norwegian Refugee Council, "2026: Millions in Need."'),
 "afp": ('Agence France-Presse, "UN Appeals for $37bn to Cover Vital Humanitarian Aid," <i>Modern Ghana</i>, December 2026, https://www.modernghana.com/news/1551465/un-appeals-for-37bn-to-cover-vital-humanitarian.html.', 'AFP, "UN Appeals for $37bn."'),
 "mauss": ('Marcel Mauss, <i>The Gift: The Form and Reason for Exchange in Archaic Societies</i>, trans. W. D. Halls (London: Routledge, 1990; first published 1925).', 'Mauss, <i>The Gift</i>.'),
 "unepfi": ('UNEP Finance Initiative, briefing on the first Conference of the Parties to the High Seas Treaty, accessed December 19, 2026, https://www.unepfi.org/?p=126433.', 'UNEP Finance Initiative, High Seas Treaty briefing.'),
}
