# Reference review: references.tex (academic and institutional lists) and in-text citations in body_final.tex

Checked 11 Dec 2026 against publisher, repository, RePEc, arXiv, court and regulator pages, using WebSearch and WebFetch. evidence.tex is out of scope. No files were edited.

Severity: ERROR = wrong bibliographic fact or an orphan or missing reference. MINOR = incomplete or outdated detail, a missing subtitle, a style inconsistency, or a characterisation that should be toned down.

## A. Bibliographic problems in references.tex

1. **Cutolo and Kenney (2021): the title is wrong. ERROR**
   - Current: `Platform-dependent entrepreneurs: Power asymmetries, risks, and uncertainties in the platform economy. Academy of Management Perspectives, 35(4), 584–605.`
   - Corrected: `Platform-dependent entrepreneurs: Power asymmetries, risks, and strategies in the platform economy. Academy of Management Perspectives, 35(4), 584–605. \url{https://doi.org/10.5465/amp.2019.0103}`
   - Source: https://cris.unibo.it/handle/11585/767704 (title, 35(4), 584–605, DOI). Also https://brie.berkeley.edu/publications/platform-dependent-entrepreneurs-power-asymmetries-risks-and-strategies-platform

2. **EBU and BBC (2025): this entry is not cited anywhere. ERROR**
   - Current: `\item EBU and BBC (21–22 Oct 2025). News Integrity in AI Assistants: An international PSM study (report and press release).`
   - No mention of "EBU", "BBC (21" or "News Integrity" appears in body_final.tex, tables.tex, appendix.tex or main.tex. Either cite it in the text or delete the entry.
   - If you keep it, there is also a title problem. The EBU report page gives the title as "News Integrity in AI Assistants" with the date 22 October 2025. "An international PSM study" is the title of a related talk on the same page, not a subtitle of the report.
   - Corrected (if kept): `EBU and BBC (22 Oct 2025). News Integrity in AI Assistants (report; press release 21–22 Oct 2025).`
   - Source: https://www.ebu.ch/research/open/report/news-integrity-in-ai-assistants

3. **Hadfield and Koh (2025): the chapter has since been published. MINOR**
   - Current: `Hadfield, G. K. and Koh, A. (2025). An economy of AI agents. Chapter prepared for the NBER volume The Economics of Transformative AI. arXiv:2509.01063.`
   - Corrected: `Hadfield, G. K. and Koh, A. (2026). An economy of AI agents. In A. Agrawal, E. Brynjolfsson and A. Korinek (eds.), The Economics of Transformative AI (pp. 119–138). Chicago: University of Chicago Press (NBER). arXiv:2509.01063.`
   - The book is dated March 2026 by the University of Chicago Press. The NBER chapter record gives 2025. If you change the year to 2026, also change "Hadfield and Koh, 2025" in body_final.tex, lines 5 and 29. Keeping 2025 is defensible if you cite the arXiv or NBER chapter version.
   - Sources: https://econpapers.repec.org/RePEc:nbr:nberbk:agra-5 (table of contents with pages 119–138); https://ideas.repec.org/b/ucp/bknber/9780226854083.html (editors, University of Chicago Press, March 2026); https://econpapers.repec.org/RePEc:nbr:nberch:15305

4. **Shahidi et al. (2025): the chapter number cannot be confirmed and the published details are missing. MINOR**
   - Current: `NBER Working Paper 34468; chapter 6 in The Economics of Transformative AI.`
   - Corrected: `NBER Working Paper 34468. Also in A. Agrawal, E. Brynjolfsson and A. Korinek (eds.), The Economics of Transformative AI (pp. 145–165). Chicago: University of Chicago Press (NBER), 2026.`
   - The RePEc table of contents gives pages, not chapter numbers. Using pages avoids the "chapter 6" claim, which I could not confirm. Authors, their order and the title are correct.
   - Sources: https://ideas.repec.org/p/nbr/nberwo/34468.html; https://ideas.repec.org/h/nbr/nberch/15309.html; https://econpapers.repec.org/RePEc:nbr:nberbk:agra-5

5. **Doty and Glick (1994): the subtitle is missing. MINOR**
   - Current: `Typologies as a unique form of theory building. Academy of Management Review`
   - Corrected: `Typologies as a unique form of theory building: Toward improved understanding and modeling. Academy of Management Review`
   - Volume, issue and pages (19(2), 230–251) are correct.
   - Source: https://acnpsearch.tweb-dev.unibo.it/singlejournalindex/40946005 (search result title and 19(2), 230–251)

6. **Gioia, Corley and Hamilton (2013): the subtitle is missing. MINOR**
   - Current: `Seeking qualitative rigor in inductive research. Organizational Research Methods`
   - Corrected: `Seeking qualitative rigor in inductive research: Notes on the Gioia methodology. Organizational Research Methods`
   - 16(1), 15–31 is correct.
   - Source: https://pure.psu.edu/en/publications/seeking-qualitative-rigor-in-inductive-research-notes-on-the-gioi/

7. **Tiwana, Konsynski and Bush (2010): the published title has a prefix. MINOR, optional**
   - Current: `Platform evolution: Coevolution of platform architecture, governance, and environmental dynamics.`
   - Corrected: `Research commentary—Platform evolution: Coevolution of platform architecture, governance, and environmental dynamics.`
   - Many citations drop the prefix. Everything else, including the DOI, is correct.
   - Source: https://ideas.repec.org/a/inm/orisre/v21y2010i4p675-687.html

8. **Kolt (2026): the issue number is missing. MINOR**
   - Current: `Kolt, N. (2026). Governing AI agents. Notre Dame Law Review, 101, 335.`
   - Corrected: `Kolt, N. (2026). Governing AI agents. Notre Dame Law Review, 101(1), 335.`
   - The journal page cites "101 Notre Dame L. Rev. 335 (2026)", and its breadcrumb places the article in Issue 1. Check the issue against the PDF before adding it. Volume, first page and year are correct. The published PDF is at https://ndlawreview.org/wp-content/uploads/2026/08/Kolt_101.335.pdf
   - Source: https://ndlawreview.org/governing-ai-agents/

9. **Krippendorff (2018): imprint year and place. MINOR, optional**
   - Current: `Krippendorff, K. (2018). Content Analysis: An Introduction to Its Methodology (4th ed.). Thousand Oaks, CA: Sage.`
   - Sage dates the 4th edition May 2018, but the imprint and library records read Los Angeles: SAGE, ©2019. Either year is defensible. For an imprint-exact entry, use `(2019) ... Los Angeles: Sage.` and change "Krippendorff, 2018" in the body (lines 129 and 133).
   - Sources: https://www.sagepub.com/en-us/nam/content-analysis/book258450; https://search.worldcat.org/oclc/1019840156; https://ci.nii.ac.jp/ncid/BB27045270?l=en

10. **Longpre et al. (2024): proceedings details are missing. MINOR, optional**
    - Current: `Advances in Neural Information Processing Systems 37, Datasets and Benchmarks Track. arXiv:2407.14933.`
    - Corrected: `Advances in Neural Information Processing Systems 37, Datasets and Benchmarks Track, 108042–108087. \url{https://doi.org/10.52202/079017-3431}`
    - Source: https://proceedings.neurips.cc/paper_files/paper/2024/hash/c3738949a80306cc48a8ea8ba0560f9d-Abstract.html

11. **American Bar Association (2026): the named author is missing. MINOR**
    - Current: `American Bar Association, Litigation Section (2026). Ninth Circuit holds human user, not developer of AI agent, responsible for websites accessed.`
    - Corrected: `Jenkin, R. A. (2026). Ninth Circuit holds human user, not developer of AI agent, responsible for websites accessed. American Bar Association, Litigation Section, Privacy & Data Security newsletter.`
    - The page shows no publication date. If you change the author, change "American Bar Association, 2026" in body line 248 to match.
    - Source: the URL already in the entry (americanbar.org ... ninth-circuit-holds-human-user-not-developer-ai-agent-responsible-websites-accessed/)

12. **FindLaw (2026): the author is missing. MINOR**
    - Current: `FindLaw (25 Aug 2026). Legal fight between Amazon and Perplexity could shape AI agent shoppers`
    - Corrected: `Yona, K. (25 Aug 2026). Legal fight between Amazon and Perplexity could shape AI agent shoppers. FindLaw`
    - The article confirms the en banc petition date of 18 Aug 2026. If you change the author, change "FindLaw, 25 Aug 2026" in body line 248 to match.
    - Source: https://www.findlaw.com/?p=215749 (the same article as the URL in the entry)

13. **Amazon v. Perplexity (opinion of 4 Aug 2026): the URL is the copy filed on the district court docket. MINOR, optional**
    - Current: `\url{https://storage.courtlistener.com/recap/gov.uscourts.cand.459191/gov.uscourts.cand.459191.114.0.pdf}`
    - The content is correct: the published Ninth Circuit opinion, No. 26-1444, filed 4 Aug 2026, vacating and remanding. The file, however, is ECF entry 114 in N.D. Cal. No. 3:25-cv-09514-MMC. Either say "(copy filed in N.D. Cal. docket, No. 3:25-cv-09514-MMC, ECF 114)" or use the appellate copy: https://www.courthousenews.com/wp-content/uploads/2026/08/amazon-v-perplexity-ninth-circuit-opinion.pdf
    - Sources: the two PDFs above. The order denying rehearing en banc of 10 Sep 2026 is verified at the courthousenews URL in the entry, and it states that "no judge requested a vote".

14. **DOIs are given for some articles and not others. MINOR, style**
    - Some entries have DOIs and others do not. Verified DOIs that could be added:
      - Boudreau 2010: 10.1287/mnsc.1100.1215
      - Cusumano et al. 2021: 10.1093/icc/dtab052
      - Eisenmann et al. 2011: 10.1002/smj.935
      - Gawer 2021: 10.1016/j.lrp.2020.102045
      - Gawer and Harracá 2025: 10.1016/j.respol.2025.105300
      - Jacobides et al. 2018: 10.1002/smj.2904
      - Jacobides et al. 2024: 10.1016/j.respol.2023.104906
      - Karhu et al. 2018: 10.1287/isre.2018.0786
      - Parker and Van Alstyne 2018: 10.1287/mnsc.2017.2757
      - Cutolo and Kenney: see item 1
    - Sources: the RePEc and IDEAS pages listed under section C.

## B. In-text characterisations in body_final.tex

15. **Eisenmann, Parker and Van Alstyne (2011): envelopment is stretched in two places. MINOR**
    - Current (line 5): `Seen as an intermediary that captures the customer relationship, it threatens envelopment and should be shut out (Eisenmann, Parker and Van Alstyne, 2011).`
    - Current (line 295): `the envelopment literature (Eisenmann, Parker and Van Alstyne, 2011) describes the logic of agents that take the customer relationship or the complementors’ output without attribution.`
    - In EPV, envelopment is a platform provider entering a target's market by bundling the target's functionality into its own multi-platform offer, using shared users and components. The paper does not discuss intermediaries, attribution or complementors' output, and it does not prescribe shutting the attacker out.
    - Suggested (line 5): `Seen as an intermediary that captures the customer relationship, it resembles a platform poised to envelop the incumbent by bundling its functionality (Eisenmann, Parker and Van Alstyne, 2011), which argues for shutting it out.`
    - Suggested (line 295): `the envelopment literature (Eisenmann, Parker and Van Alstyne, 2011) suggests the logic that applies to agents that take the customer relationship or the complementors’ output without attribution.`
    - Source: https://hbswk.hbs.edu/item/platform-envelopment

16. **Karhu, Gustafsson and Lyytinen (2018): the actors are forkers, not complementors. MINOR**
    - Current (line 315): `with attention to how complementors use boundary resources against the platform (Karhu, Gustafsson and Lyytinen, 2018)`
    - The actors in Karhu et al. are hostile forkers, that is rival firms that bypass Google's controls to build competing platforms from Android's shared resources. They are not complementors. Line 19 ("outsiders, in turn, can use the same resources to contest the platform’s control") is accurate.
    - Suggested: `with attention to how outsiders can turn boundary resources against the platform (Karhu, Gustafsson and Lyytinen, 2018)`
    - Source: https://ideas.repec.org/a/inm/orisre/v29y2018i2p479-497.html

17. **Hadfield and Koh (2025) and Shahidi et al. (2025): neither chapter builds a model. MINOR**
    - Current (line 29): `Economists have begun to model markets in which agents search, negotiate and contract for their principals`
    - Hadfield and Koh write a survey and research agenda: "to stimulate research in this area rather than to be comprehensive". They build no model of their own and touch on platform power only lightly. Shahidi et al. give a conceptual framework of demand, supply and market design with AI agents.
    - Suggested: `Economists have begun to analyse markets in which agents search, negotiate and contract for their principals`
    - Sources: https://arxiv.org/html/2509.01063v1; https://ideas.repec.org/p/nbr/nberwo/34468.html

18. **Cusumano, Gawer and Yoffie (2021): the citation emphasises the wrong point. MINOR**
    - Current (line 33): `Platforms decide unilaterally who may participate and how, and these choices increasingly meet public regulation (Cusumano, Gawer and Yoffie, 2021).`
    - The paper is about self-regulation by platforms, often in coalitions of firms, under a credible threat of government regulation. It is not about unilateral decisions on participation.
    - Suggested: `Platforms regulate their own ecosystems, and this self-regulation increasingly operates under the threat of government regulation (Cusumano, Gawer and Yoffie, 2021).`
    - Source: https://ideas.repec.org/a/oup/indcch/v30y2021i5p1259-1285..html

19. **Chan et al. (2024): this paper does not classify agents. MINOR**
    - Current (line 11): `Work on AI agents classifies them mainly by autonomy, capability and the safeguards they require (Shavit et al., 2023; Chan et al., 2024)`
    - Shavit et al. characterise degrees of "agenticness" and propose safeguards. Chan et al. propose visibility measures (agent identifiers, real-time monitoring, activity logs) and do not classify agents. Line 29 ("identification, monitoring and accountability") describes both papers accurately.
    - Suggested: `Work on AI agents characterises them mainly by autonomy and capability and by the safeguards they require (Shavit et al., 2023; Chan et al., 2024)`
    - Sources: https://cdn.openai.com/papers/practices-for-governing-agentic-ai-systems.pdf; https://arxiv.org/html/2401.13138v6

20. **Eaton et al. (2015): tuning is distributed, not done by owners alone. MINOR, optional**
    - Current (line 19): `Platform owners expose application programming interfaces, software development kits, policies and terms to outsiders, and tune these resources over time to balance control against external contribution (Ghazawneh and Henfridsson, 2013; Eaton et al., 2015)`
    - Eaton et al.'s point is that boundary resources are tuned in a distributed way, through accommodations and rejections among many actors, not by the owner alone.
    - Suggested: replace `and tune these resources over time` with `and these resources are tuned over time, by owners and outsiders alike,`
    - Source: https://wrap.warwick.ac.uk/98522

## C. Coverage check

- All 37 academic entries are cited in body_final.tex. No academic work is cited in the text without an entry. Author names and years in the text match the list in every case. Institutional entries: 14 of 15 are cited; the EBU and BBC entry is not (item 2).

## D. Verified OK

These entries match the sources on authors, their order, year, title, venue, volume, issue, pages and DOI where given, and the in-text use is a fair characterisation unless an item above says otherwise.

- Adner (2017), JOM 43(1) 39–58, DOI correct (online Nov 2016). https://www.scilit.net/publications/7fa6a869acdc350f2547dd4ee7fe0061
- Allouah, Besbes, Figueroa, Kanoria, Kumar (2025), arXiv:2508.02630. The text's claims (demand concentrated on a few products, shares reshuffled when models are updated) match the abstract. https://arxiv.org/abs/2508.02630v3
- Baird and Maruping (2021), MISQ 45(1) 315–341. https://aisel.aisnet.org/misq/vol45/iss1/12
- Bernheim and Whinston (1986), Econometrica 54(4) 923–942. https://econometricsociety.org/publications/econometrica/1986/07/01/common-agency
- Boudreau (2010), Management Science 56(10) 1849–1872. https://econpapers.repec.org/RePEc:inm:ormnsc:v:56:y:2010:i:10:p:1849-1872
- Boudreau and Hagiu (2009), chapter 7 in Gawer (ed.), Edward Elgar. The text's "private regulators … non-price instruments" matches. https://ideas.repec.org/h/elg/eechap/13257_7.html; https://ideas.repec.org/p/hbs/wpaper/09-061.html
- Chan et al. (2024), FAccT ’24, 958–973, DOI 10.1145/3630106.3658948. https://cris.huji.ac.il/en/publications/visibility-into-ai-agents/; https://arxiv.org/html/2401.13138v6
- Constantinides, Henfridsson, Parker (2018), ISR 29(2) 381–400. https://econpapers.repec.org/RePEc:inm:orisre:v:29:y:2018:i:2:p:381-400
- Cusumano, Gawer, Yoffie (2021), ICC 30(5) 1259–1285. Bibliographic details correct; see item 18 for the characterisation. https://ideas.repec.org/a/oup/indcch/v30y2021i5p1259-1285..html
- Eaton, Elaluf-Calderwood, Sørensen, Yoo (2015), MISQ 39(1) 217–243, DOI correct. https://wrap.warwick.ac.uk/98522
- Eisenmann, Parker, Van Alstyne (2011), SMJ 32(12) 1270–1285. Bibliographic details correct; see item 15 for the characterisation. https://academicnewsletter.sufe.edu.cn/info/378948
- Gawer (2021), LRP 54(5) 102045. https://spiral.imperial.ac.uk/entities/publication/ba844a11-2b3c-489e-b6ab-efcdb4f97253
- Gawer and Harracá (2025), Research Policy 54(8) 105300. https://ideas.repec.org/a/eee/respol/v54y2025i8s0048733325001295.html
- Ghazawneh and Henfridsson (2013), ISJ 23(2) 173–192, DOI correct. https://wrap.warwick.ac.uk/67677
- Gilardi, Alizadeh, Kubli (2023), PNAS 120(30) e2305016120, DOI correct. https://pmc.ncbi.nlm.nih.gov/articles/PMC10372638
- Gorwa (2019), ICS 22(6) 854–871, DOI correct. https://demtech.oii.ox.ac.uk/research/posts/what-is-platform-governance/
- Harracá, Castelló, Gawer (2023), BEQ 33(3) 440–472. https://ideas.repec.org/a/cup/buetqu/v33y2023i3p440-472_2.html
- Jacobides, Cennamo, Gawer (2018), SMJ 39(8) 2255–2276. https://ideas.repec.org/a/bla/stratm/v39y2018i8p2255-2276.html
- Jacobides, Cennamo, Gawer (2024), Research Policy 53(1) 104906. https://ideas.repec.org/a/eee/respol/v53y2024i1s0048733323001907.html
- Karhu, Gustafsson, Lyytinen (2018), ISR 29(2) 479–497. Bibliographic details correct; see item 16. https://ideas.repec.org/a/inm/orisre/v29y2018i2p479-497.html
- Kundisch et al. (2022), BISE 64(4) 421–439, DOI correct, seven authors in the correct order. https://ideas.repec.org/a/spr/binfse/v64y2022i4d10.1007_s12599-021-00723-x.html
- Nickerson, Varshney, Muntermann (2013), EJIS 22(3) 336–359, DOI correct. https://ideas.repec.org/a/taf/tjisxx/v22y2013i3p336-359.html
- Parker and Van Alstyne (2018), Management Science 64(7) 3015–3032. https://econpapers.repec.org/RePEc:inm:ormnsc:v:64:y:2018:i:7:p:3015-3032
- Parker, Van Alstyne, Jiang (2017), MISQ 41(1) 255–266, DOI 10.25300/MISQ/2017/41.1.13 correct. https://misq.org/platform-ecosystems-how-developers-invert-the-firm.html
- Rietveld and Schilling (2021), JOM 47(6) 1528–1563, DOI correct. https://www.mgmt.ucl.ac.uk/sites/default/files/profile_cvs/CV%20JRietveld%201024.pdf
- Shavit, Agarwal, Brundage et al. (2023), OpenAI white paper. The three lead authors are listed in order. https://cdn.openai.com/papers/practices-for-governing-agentic-ai-systems.pdf
- Wareham, Fox, Cano Giner (2014), Org Sci 25(4) 1195–1215, DOI correct. https://econpapers.repec.org/RePEc:inm:ororsc:v:25:y:2014:i:4:p:1195-1215
- Zhu and Liu (2018), SMJ 39(10) 2618–2642, DOI correct. https://econpapers.repec.org/RePEc:bla:stratm:v:39:y:2018:i:10:p:2618-2642
- Amazon.com Services v. Perplexity AI, No. 26-1444, 9th Cir., order denying rehearing en banc of 10 Sep 2026. https://www.courthousenews.com/wp-content/uploads/2026/09/amazon-perplexity-no-rehearing.pdf
- Amazon.com Services v. Perplexity AI, No. 26-1444, 9th Cir., opinion of 4 Aug 2026. Content verified; see item 13 for the URL. The body's description of the holding is accurate.
- CMA (10 Oct 2025), SMS designation of Google in general search. https://www.gov.uk/government/news/cma-confirms-google-has-strategic-market-status-in-search-services
- CMA (3 Jun 2026), publisher conduct requirement. The opt-out from AI Overviews and fine-tuning, attribution with clear links, and the nine months for implementation all match. https://www.gov.uk/government/news/cma-secures-fairer-deal-for-publishers-and-improves-google-search-services-in-uk
- Regulation (EU) 2022/1925 (DMA), OJ L 265, 12 Oct 2022.
- Regulation (EU) 2024/1689 (AI Act), OJ L, 12 Jul 2024.
- Regulation (EU) 2026/1744, adopted 8 Jul 2026, published in the OJ on 24 Jul 2026. The body's claim of a transitional period to 2 Dec 2026 for the Article 50(2) marking duty matches. https://www.cuatrecasas.com/en/global/intellectual-property/art/digital-omnibus-ai-has-been-published; https://eur-lex.europa.eu/eli/reg/2026/1744/oj
- hiQ Labs v. LinkedIn, 31 F.4th 1180 (9th Cir. 2022). https://en.wikipedia.org/wiki/HiQ_Labs_v._LinkedIn
- Van Buren v. United States, 593 U.S. 374 (2021).
- Koster, Illyes, Zeller, Sassman (2022), RFC 9309, DOI 10.17487/RFC9309. https://www.rfc-editor.org/info/rfc9309
- OECD (2026a), OECD AI Papers No. 56, DOI 10.1787/396cf758-en. https://ideas.repec.org/p/oec/comaaa/56-en.html
- OECD (2026b), DAF/COMP(2026)11, Secretariat background note dated 6 Nov 2026, for the 150th Competition Committee meeting (8–9 Dec 2026). It covers consumer choice and intermediation (sections 4.1 and 4.2), so the body's use is fair. https://one.oecd.org/document/DAF/COMP(2026)11/en/pdf
- Other in-text uses checked and found fair: Adner; Baird and Maruping; Bernheim and Whinston; Boudreau (2010); Doty and Glick; Gawer (2021); Gawer and Harracá; Gilardi et al.; Gorwa; Harracá et al.; Jacobides et al. (2018, 2024); Kolt; Krippendorff (0.667 and 0.80 thresholds); Kundisch et al.; Longpre et al.; Nickerson et al.; Parker and Van Alstyne; Parker, Van Alstyne and Jiang; Tiwana et al.; Wareham et al.; Zhu and Liu.
