# Which Outcome Did the Market Forecast? Contract Rules and the Evaluation of Prediction Markets

*Research Note*

## Abstract

Evaluations of prediction markets often bring together contracts from several venues and score their prices against a common outcome. A venue can settle a contract correctly even when that outcome would be the wrong benchmark for its price. We develop a documentary method for assessing benchmark eligibility. We first assess written-rule determinacy by asking which facts and institutional decisions fix the amount payable under a given contract version. We then compare that amount with the outcome an evaluator proposes to score. We apply it to purposively selected contracts on two exchanges and to the complete set of high-confidence pairs retrieved from a portfolio of 19,500 contracts. An observed difference in amounts rules out substitution for a common binary target. Agreement at settlement provides weaker evidence. All eleven retrieved pairs agreed at their observed endpoints, although one pair would pay different amounts in a history admitted by its two rules. The analysis identifies contracts that can enter an evaluation, contracts that address another target, and cases in which the public evidence leaves eligibility unresolved.

**Keywords** prediction markets, forecast evaluation, information quality, representation, contract design, adjudication

## 1. Introduction

When *The Washington Post* evaluated prediction markets in the 2026 U.S. primaries, its reporters had to decide what a successful election forecast meant. In a top-two primary, they counted candidates who advanced and excluded markets on finishing order.[^newsroom] Consider Steve Hilton, who finished second in California’s gubernatorial primary. A Polymarket contract on his advancement resolved YES. A Kalshi contract on his finishing first settled at zero. The certified finishing order therefore assigns Hilton two different success labels, each correct for the question asked. Scoring the first-place price against advancement would assign it a realized label of one even though the claim settled at zero.

This distinction matters wherever a user brings prices produced by different information systems into one evaluation. It can be easy to overlook even when the matched contracts have been read. Gebele and Matthes (2026) recount a weather comparison in which both their model and a human reviewer missed that the contracts referred to different New York weather stations. Conversely, differently structured contracts can support a common forecast. Gruca and Rietz (2026) combined claims on congressional seat counts to compare the Iowa Electronic Markets with Kalshi.[^control] A blanket requirement that contract texts be identical would discard informative comparisons. Admitting every contract that names the same event would change the object being forecast.

*Under what conditions can an evaluator score contracts about the same event against a common outcome, and what evidence establishes that correspondence?* We start with *written-rule determinacy*. Given a particular rule version and specified facts, what else would someone need to know to determine the payment? An official result may suffice. A reference price, a judgment about admissible evidence, or an earlier edition of the rule may still be needed. We then compare the promised payment with the evaluator’s target over the histories relevant to the task. This distinguishes a reason to exclude a contract from a reason to suspend judgment about it.

We examine this decision using contract records, dated rules and independently documented events. The California comparison shows what changes when the target is specified. A set of eleven highly ranked candidate pairs supplies a harder test. Every pair agreed at its realized endpoint, including a monetary-policy pair whose rules select different outcomes in a plausible alternative history. Other cases bring out what can be learned when a venue pays a fraction, delegates a decision, or changes the terms for early determination. Together they place a boundary around a familiar claim about prediction markets. A price can be informative about an event even when scoring it directly as the probability of that event would evaluate a different forecast.

## 2. From a public event to a forecast target

An election result and the right attached to a traded position are different objects of representation. Lee (1984) distinguished identification from predication in information systems and treated a security as a conditional obligation. Identifying the election establishes a common referent. The contract still specifies what must occur, by when, according to whom, and what amount then becomes payable. These choices give two databases that accurately record their own contracts considerable latitude to represent different claims about the same event. They also give the evaluator a practical use for the distinction between representational completeness and the particular states that a representation can distinguish (Wand and Weber 1993).

Figure 1 follows a public history through two decisions. The evaluator defines a benchmark, such as advancement, and applies it to the certified result. The exchange implements the rule that creates the financial claim. Let the benchmark be a binary label $y(h)$ for a history $h$. For a rule version $v$, consider the set of normalized YES amounts consistent with that rule, the available facts about $h$, and the institutional inputs the rule admits. A singleton means that those inputs fix the amount. We assess *written-rule determinacy* before supplying the venue’s recorded outcome. That outcome would otherwise make the assessment circular. A rule can specify a unique fraction. A rule that refers to a future committee judgment can be precise about who decides while leaving the amount open to an observer today.

![Figure 1. How a public event becomes a benchmark label and a contractual payment. The evaluator chooses the achievement to score. The exchange applies the rule and any required institutional input. The price attaches to the claim on the right. Interpreting it as a probability of the event on the left also requires assumptions about pricing.](figures/note-concepts.svg)

Conditional uniqueness has direct precedents. Nechepurenko (2026a) distinguishes the first time public evidence fixes a payout from the time it remains fixed through subsequent versions. Adegbenro (2026) includes settlement determinacy in an ordinal measure of how readily a contract can be resolved. We use a narrower empirical assessment. We name the input that would settle a particular coding decision and ask whether it is recoverable independently. A missing copy of the governing text, a missing value for a named price and an outstanding authorized decision call for different evidence. None can be diagnosed by counting ambiguous words. Milton, Rajapakse, and Weber (2012) show why clarity matters for detecting defects in conceptual models. Here even a clear instruction to consult a particular institution may leave a payment undecided.

The next question concerns correspondence across histories. A unit binary contract is directly eligible for a probability forecast of $y$ when its payment equals $y(h)$ throughout the domain the evaluation covers. For that purpose, a single separating history suffices to exclude a contract from unrestricted substitution. Agreement in one history establishes only that observation. An analyst can narrow the domain or combine claims if the restriction or transformation is justified independently.[^domain] Translating a field into common units can preserve its meaning (Goh et al. 1999). Translating an entitlement to first place into an entitlement to advancement would require evidence about the additional rank. Goodhue, Wybo, and Kirsch (1992) related the benefits and costs of integration to interdependence across organizational units. The corresponding unit of analysis here is a contract *in relation to a use*. The requirements for retrieving an exchange’s final outcome differ from those for using its price to grade a forecast.

Written rules also assign authority. In the account of digital mediation developed by Recker et al. (2021), information systems help constitute the relation that a representation makes available for action. Eriksson and Öhlund (2024) show how institutional arrangements give a digital record standing. For a traded claim, the choice of a news organization, an exchange committee or an oracle procedure can make an evidentiary input part of the entitlement itself. The allocation of decision rights, central to platform governance (Tiwana, Konsynski, and Bush 2010), thus enters the forecast-evaluation problem at the point where a public observation becomes a payable outcome.

## 3. Data and method

### 3.1 Data and selection

We used public Kalshi market and series records and Polymarket Gamma market and event records from archives labeled September 10, 2026. The retained portfolio contains 19,500 contracts. Kalshi contributed 12,251 contracts from 120 high-volume series after two records with missing titles were removed. The Polymarket retrieval retained 8,000 closed markets in descending volume after a historical filter for sports. Removing 751 records with unsupported outcome labels left 7,249. The filter also excluded some nonsports contracts that carried a game-start field, including the suit and March minerals markets. The rejected records and the exact division between filtering and the sampling cap cannot be recovered. The two portfolios therefore cover different selected populations. Table 1 specifies how each observation entered the study.

**Table 1. Data, selection and units of analysis**

| Evidence | Selection and period | Unit and use |
|:---|:---|:---|
| Venue portfolio | September 2026 archive. Selected Kalshi series and volume-ranked Polymarket records | 19,500 contracts. Descriptive and supplementary model sample |
| Documentary exhibits | Four purposive episodes with outcomes known during case construction. Independent event and rule sources cover 2025–2026 | Seven distinct contracts, five in the portfolio. Trace conditions, amounts and authority |
| Retrieval comparison | All eleven high-confidence pairs in the retained matching output, drawn from five event-ID pairings | Eleven pairs. Compare rules and endpoints. Nine IDs also occur in the earlier eleven-pair manual inventory |
| California check | Eight first-place contracts and two advancement contracts in the retained families. Intersect by candidate | Two shared candidates. Apply the same advancement benchmark to the certified rank of each |
| New Jersey chronology | One Democratic pair within the eleven, with dated product filings, venue records and state documents | One pair. Distinguish the permissible procedure, recorded closure or settlement, and inauguration |

The documentary exhibits were selected to examine qualifying conditions, amounts and the role of decision authority. California’s Hilton pair appeared as a probable match. The two Khamenei contracts were both in the portfolio, but the Polymarket counterpart was absent from the July Kalshi contract’s three retrieved candidates. The two minerals contracts came from identified event pages, and the suit exhibit from a single identified market. The March minerals market and the suit market are absent from the core portfolio. For these purposive cases the selection record cannot recover a prospectively specified sampling frame or independent outcome-blind judgments. For each Kalshi contract we retrieved the three closest Polymarket questions by cosine similarity on word and two-word TF–IDF features. A high-confidence pair required title-token overlap of at least 0.60, numerical overlap of at least 0.50, dates within 45 days, and no flagged predicate conflict. These are retrieval criteria. We use all eleven qualifying pairs as a separate check within that stratum. They do not measure the matching procedure’s recall.

### 3.2 Event evidence, rules and payment amounts

For each exhibit we recorded the contract identifier, rule version available to us, achievement, time window, evidence source, exceptions and unit of payment. We obtained election outcomes from certified results, the signing date from government accounts and the timing of the photographed appearance from the Ukrainian presidency. We distinguished a stated rule from an exchange’s retrospective application of it. A market summary has limited historical authority if a dated product amendment also governs. A subsequent update timestamp is likewise insufficient to date a change in wording.[^archive]

We normalized the YES amount to a maximum payment of one. Kalshi directly reports the settlement amount for both of its contracts in the four documentary exhibits. For each of five Polymarket contracts, we required a closed market, a resolved status, and an exact zero–one endpoint vector aligned with the named YES and NO outcomes. These data imply the unit amount attached to the outcome. For the suit contract we additionally linked the question, condition and ordered token identifiers to a pinned Polygon protocol record. The other four Polymarket amounts have endpoint evidence alone. The records do not measure a holder’s redemption, fees or reimbursement.

### 3.3 Assessment

We first read the rule without using its final payment as an input. Where a certified rank fixed the outcome, we applied the rank. Where another institutional judgment or price was needed, we recorded what was missing. We next compared conditions across contracts. A separating history states enough facts about deadlines, admissible evidence and relevant exceptions to make the two amounts different. We distinguished observed histories from hypothetical ones and a demonstrated difference between two rules from an unresolved assessment of a single rule. Finally, we compared each eligible claim with an external benchmark explicitly defined by the evaluator. We report the decision and the evidence that could change it.

The portfolio provides a separate descriptive check on the limits of rule-text measures. We estimated the association between rule-text specificity and log-one-plus trading volume, standardizing both within venue and adjusting for text length, venue, category, opening year and observed exposure and clustering uncertainty by contract family. This analysis concerns the distribution of textual cues and activity in the retained portfolio. An index score does not supply an absent reference value or establish the meaning of an exchange’s judgment. Estimation details and contrasts with related measures are in the supplement.

## 4. Which contracts qualify for a common benchmark?

### 4.1 Changing the achievement changes the label

California certifies each candidate’s votes. Under its top-two primary system, an untied finish in either of the first two positions suffices for advancement. The Kalshi family pays on first place, with a proportional payment for an exact tie. The Polymarket family asks who advances. Xavier Becerra finished first with 28.0% of the vote, Hilton second with 24.6%, and Tom Steyer third with 22.8%.[^california] Only Hilton and Steyer appeared in both retained families. Their two ranks let us distinguish a realized difference from a misleadingly reassuring agreement.

![Figure 2. YES amounts under two California primary rules. Cells show amounts per unit claim for ordinary untied finishes when the top two advance. Dotted markers identify the two candidates in both archives. Ties, withdrawal, cancellation and exceptional advancement are outside the illustrated domain.](figures/note-ranks.svg)

For Hilton, the Kalshi amount was zero and the Polymarket endpoint implied one. For Steyer, both indicated zero. Yet Steyer’s first-place contract was equally unsuitable for an unrestricted advancement benchmark. Third place happened to satisfy neither condition. For a Brier score, Hilton’s first-place probability $p$ would receive a loss of $p^2$ against its own outcome and $(1-p)^2$ against the advancement label. The label changes which forecast is being evaluated even before its numerical effect can be measured. Excluding the first-place family follows from the target specified in advance. Excluding only records that disagree with the realized advancement label would select forecast observations using the outcome being scored. Here the titles already reveal the distinction. The methodological gain comes from showing what that distinction does to the evaluation.

### 4.2 A common public fact can leave the amount open

After Iranian state media confirmed Ali Khamenei’s death, both venues could recognize that he had left office. The Polymarket contract on loss of position or capacity to perform its duties resolved YES. Kalshi’s July departure contract had a separate provision for a departure due solely to death. It specified a price-based allocation and authorized a binding committee determination if the reference price was unavailable, illogical or unfair. The product was listed as binary and recorded a scalar settlement of 0.45. Accepting death as the realized public event fixes the binary departure label. It leaves the relevant pre-death price and possible committee application to be established independently.[^death]

![Figure 3. YES amounts per unit claim in the four documentary exhibits. Filled squares indicate a Kalshi settlement value. Open circles indicate a resolved Polymarket endpoint. The diamond marks the one endpoint corroborated by the conditional-token payout. The two minerals amounts refer to successive contracts.](figures/note-amounts.svg)

Treating 0.45 as a forecast that there was a 45% chance Khamenei had died would misread a settlement amount as a belief. Treating the contract price before his death as a direct forecast of departure would also require a model of payment under the death clause. The two contracts differ in deadlines and exceptions as well, so they cannot identify the price effect of the clause. Although the Kalshi portfolio includes six scalar settlements, five are maturities of the Khamenei series. They offer little independent information about the prevalence of such events.

The minerals contracts illustrate a different limitation. Seok, Lee, and Wang (2026) study the same March U.S.–Ukraine market, interpret its resolution as an oracle governance failure, and examine subsequent wallet exit. The March contract allowed a qualifying public announcement of a rare-earth agreement. The April contract required a minerals agreement to be signed or formally adopted. Both resolved YES. The April 30 signature independently supports the later milestone. The March 11 joint statement expressed the parties’ intention to conclude an agreement. It leaves open whether a qualifying bilateral announcement occurred in the earlier window.[^minerals] Using the April signature to validate the March response would answer the wrong historical question. Equally, both endorsements could be correct if the earlier announcement and later signature each occurred within their respective windows.

### 4.3 When the authority is part of the outcome

A photograph may establish that a head of state appeared at a particular event while leaving a contract’s evidentiary criterion open. A Polymarket contract on Volodymyr Zelenskyy wearing a suit required authentic images taken and released in a specified period and assigned the determination to a consensus of credible reporting. The question creator acknowledged a dispute on May 29, 2025. The Ukrainian presidency documented a photographed appearance on June 24. On July 1 the creator reported that the named consensus had not confirmed a qualifying appearance. The ordering matters. The June photograph cannot account for the earlier dispute.[^suit]

The exchange record implies NO. The protocol independently records zero for the YES token and one for the NO token. Its question also specifies a possible half payment for an unknown answer. The evidence supports the available option and the realized zero. It does not show that the half payment was proposed or what triggered each challenge. A study of adjudicated payouts can use zero as the observed YES amount. The encoded half payment matters if that study also proposes to interpret prices as binary probabilities. A study that proposes to score forecasts of an independent garment classification would need a separate classification standard and evidence that it corresponds to the contract’s reporting criterion.

The New Jersey gubernatorial market shows how the relevant authority can change while the title stays informative about the underlying election. Polymarket asked whether Mikie Sherrill would win. Its terms allowed agreement among three named news organizations and provided a certification fallback. Kalshi’s title named the same candidate and office. Its market summary selected the party of the person sworn in. Read alone, that summary suggests a later benchmark date. The exchange’s product amendment, effective October 31, 2025, authorized earlier determination under specified media-call conditions.[^jersey]

![Figure 4. New Jersey gubernatorial election and contract chronology. Lanes distinguish the rule version, each venue’s recorded timestamp and the public event. Successive rows are dated observations and are spaced equally for legibility. The October 2025 amendment was filed November 3 with an October 31 effective date.](figures/note-timeline.svg)

New Jersey certified Sherrill as the winner of the November 4 election.[^oath] The Gamma record closed November 5 at 05:35 UTC. Kalshi recorded settlement November 7 at 03:18 UTC, 74 calendar days before she took office on January 20. Kalshi recorded one, and the Polymarket endpoint implied one. The dates establish that linking Kalshi’s settlement timestamp to inauguration would misdate the institutional event. The amendment establishes how an earlier determination was permissible. The market record leaves open which route the exchange invoked. That distinction matters for comparisons of settlement speed, even when it leaves a particular winner label unchanged.

### 4.4 Agreement across the retrieved pairs

All eleven high-confidence pairs had the same final YES amount across venues. The five underlying event pairings concern New Jersey, the Florida and Texas primaries, attendance at the State of the Union, and Federal Reserve rate cuts. The earlier manual inventory also had eleven rows, but only nine exact pair identifiers are shared. Its zero- and four-cut pairs are replaced by five- and six-cut pairs. Both replacements ended at zero. The five-cut rules differed in horizon. The six-cut rules also differed in their treatment of the upper tail.

Kalshi specified exactly six quarter-point units during calendar 2024. Polymarket specified at least six by the December meeting. The Fed delivered four units in all.[^fed] In that history, checking that the endpoints agree adds no evidence about the difference at the upper tail. Suppose instead that the Fed had reduced rates by 50, 50 and 75 basis points at scheduled meetings by December, with no other changes over the two windows. Seven units would satisfy the Polymarket condition and leave the Kalshi payment at zero. This is a hypothetical separation under the supplied rules. It suffices to reject unrestricted substitution even though the retrieval procedure classified the predicates as compatible. The full crosswalk records the narrower conditions for each of the eleven pairs.

## 5. Discussion

The analyst’s operation determines how much evidence a comparison requires. Retrieving the amount recorded for an identified position calls for reliable evidence of settlement and token orientation. Using that position’s price as a forecast of another outcome adds a claim about what the contract would pay in histories that did not occur. Figure 5 shows how that extra claim can fail. The two rules agree for the realized four cuts and for exactly six. The seven-cut history reveals why the exact-six contract is ineligible for a threshold benchmark. Repeated agreement within the shared part of the schedules cannot identify what happens outside it.

![Figure 5. From a shared endpoint to a test of benchmark eligibility. Panel A marks every pair in the high-confidence stratum. Panel B holds each cut history fixed across the six-cut contracts. Apart from the observed four units, columns are counterfactual. Assume scheduled quarter-point-equivalent reductions by the December meeting and no other changes in either window. For a benchmark of at least six cuts, the exact-six contract fails at seven. Values are YES amounts per unit claim.](figures/note-mechanism.svg)

### 5.1 What forecast evaluation adds to semantic matching

Several studies already identify semantic relations or reconstruct how a prediction market reaches a decision. Table 2 distinguishes their analytical operations. Gebele and Matthes (2026) define binary equivalence and subset relations for cross-platform arbitrage and document the station mismatch described above. Nechepurenko (2026c) requires aligned payoffs and version coverage when comparing finality across venues. His separate lifecycle analysis distinguishes oracle decisions from settlement (Nechepurenko 2026b). Capponi, Gliozzo, and Zhu (2026) evaluate settlement relations in their September version and signed price comovement in their October revision. Two related contracts can move together and remain ineligible for direct scoring against a single binary event.

**Table 2. Closest research and the decision supported by its evidence**

| Study | Decision and evidence | What follows |
|:---|:---|:---|
| Gebele and Matthes (2026) | Match binary claims across venues using rule semantics and execution data | Establish equivalence or inclusion for arbitrage. A missed station mismatch changes the relation |
| Nechepurenko (2026a, 2026c) | Reconstruct admissible settlements and compare decision and finality clocks across versions | Public decidability and comparable finality require appropriate version and endpoint support |
| Capponi, Gliozzo, and Zhu (2026) | Evaluate proposed market relationships against settlement in v3 and returns in v4 | Settlement compatibility and signed comovement support different uses of related markets |
| Seok, Lee, and Wang (2026) and G. Wang (2026) | Study wallet exit after a disputed resolution and prices during adjudication disputes, respectively | Participation and pricing can respond to institutional decisions. These studies observe those outcomes directly |
| This study | Compare independently specified scoring labels with versioned claims, realized amounts and separating histories | Admit a claim for a stated target, exclude it, or identify the institutional input that leaves the assessment unresolved |

Why would a data feed that accurately reports every settlement still yield a flawed evaluation? For Burton-Jones and Grange (2013), a representation serves its purpose when it supports informed action. Lauterbach et al. (2020) show how the need to understand a system’s representational structure varies across tasks. Wang and Strong (1996) distinguish the accuracy of data from their suitability for the consumer’s task. A market data feed makes a locally valid value portable at low cost. What it generally leaves to the user is the decision about whether a particular entitlement travels with the proposed interpretation. Recording additional metadata helps only if the fields preserve the distinction needed for that decision. An outcome field called YES cannot by itself distinguish winning an election, advancing, or becoming entitled to a payment under an early-decision procedure.

The distinction also specifies the reach of a successful assessment. Wolfers and Zitzewitz (2004) show that different payment schedules elicit different forecast quantities. Jian and Sami (2012) show experimentally that trading mechanisms and information distribution affect aggregation even when the target is specified. Documenting benchmark eligibility addresses the object to which a price refers. Assessing calibration still requires observations of prices at relevant times, a probability interpretation, and a suitable set of outcomes. Wang (2026) could examine dispute-window prices because he observed trading during disputes and separately evaluated rule-implied outcomes. Our suit record supports an account of authority and chronology. It supplies no estimate of what traders anticipated.

### 5.2 Decisions supported by the evidence

Table 3 illustrates how to record an eligibility judgment in a forecast evaluation. The distinction between an exclusion and an unresolved assessment has consequences for reporting. An exact-six forecast belongs in an evaluation of exactly six cuts. A missing March announcement instead leaves a factual question that new evidence could settle. A comparison can also be admitted for a defined operation or domain. A portfolio of mutually exclusive claims can reproduce a target when the component schedules cover it and the treatment of residual outcomes is stated. The transformed forecast and its assumptions then become the observation used in the evaluation.

**Table 3. Eligibility depends on the specified target and the available evidence**

| Proposed benchmark | Evidence or initially plausible reading | Supported decision |
|:---|:---|:---|
| Candidate advances in the California primary | Certified rank determines advancement. Hilton’s advancement endpoint implies one. His first-place settlement is zero | Admit the advancement claim on the ordinary top-two domain. Exclude first place, including the agreeing Steyer observation |
| At least six cuts by the December meeting | Both six-cut positions ended at zero. Seven in-window units separate the two rules | Use the threshold claim for this target. Exclude the exact-count claim from unrestricted substitution |
| Actual departure from office | Death is established. Kalshi’s July rule introduces a price or committee allocation and records 0.45 | Exclude the July claim from direct binary scoring. The independently implied fractional amount remains unresolved |
| In-window March agreement announcement | March endpoint implies one. The April signature supports the later signed-deal claim | Withhold an independent March label until evidence of a qualifying announcement or admissible reporting is available |
| Adjudicated payout on the clothing claim | Reporting criterion, creator updates and linked protocol decision establish a zero for YES | Use zero as the observed YES amount. The encoded half payment prevents unrestricted binary scoring |

For an evaluator, a compact record of the target, rule date, decisive clause, evidence and disposition makes it possible to revisit a decision when new historical material appears. For an exchange, exposing the link between the brief market question and the applicable rule version would help downstream users distinguish payment terms from descriptive labels. The New Jersey case identifies a narrower practical need. Retaining a dated indication of the procedure used would resolve a historical question that the exchange’s summary and final amount together leave open.

### 5.3 Scope

These are retrospective documentary findings. We can demonstrate that assigning a particular benchmark to a particular contract changes the interpretation of a forecast. We cannot estimate how frequently evaluators make that assignment or how much the method improves their accuracy. The venue portfolios have different sampling frames. The small number of case families, known outcomes during selection and incomplete historical rule versions limit generalization. The retained price histories contain fourteen daily observations across two pairs with usable histories on both venues. Their source timestamps are available, but asynchronous observations and forward filling preclude a synchronized executable-price comparison.

The supplementary activity model gives a coefficient of −0.1243 (family-clustered SE 0.0411) for the text index. Within-family specifications have confidence intervals that include zero. Mahrous and Di Pietro (2026) report a positive activity association for a different specificity measure in a different population. Neither association validates a rule’s determinacy given particular facts. A prospective evaluation would require a prespecified contract frame, raters who do not know final outcomes, and an independently supported benchmark. The present contribution is the decision that such an evaluation would ask its raters to make, including the circumstances in which the available evidence supports abstention.

[^newsroom]: Merrill, Shapiro, and Alfaro (June 23, 2026) report examining 1,276 Kalshi candidate markets across 344 primaries and 829 Polymarket markets across 152 primaries through June 18. Their methods explicitly distinguish advancement from finishing order. We apply that published criterion to Hilton. The reporters give no indication that they scored him incorrectly. [Newsroom methodology](https://www.washingtonpost.com/politics/2026/06/23/why-prediction-markets-election-picks-are-useful-even-when-they-seem-wrong/)

[^control]: Gruca and Rietz (2026, Table 1 and n. 9) add two Republican-majority positions. In their comparison of joint control, they distribute the Iowa market’s residual weight proportionally across the two outcomes with a Democratic Senate, conditional on expected caucusing by independents. Seat counts and the party of the chamber’s presiding officer can still differ.

[^domain]: A restricted domain must be part of the evaluation design. Restricting afterwards to observations on which both contracts happened to agree uses the realized labels to decide which forecasts to test.

[^archive]: Three of 7,249 Gamma market records, and parent events attached to 287 of those 7,249 records, carry September 11 update dates. The latter comprise 98 of 2,634 distinct parent events. These fields do not identify which text changed. Keyword-based category assignment was necessary for 7,192 Polymarket records.

[^california]: California’s Secretary of State reports each candidate’s count and vote share in the June 2 Statement of Vote, summary p. 6. The certified first-place candidate helps establish the ranking even though his advancement contract was outside the retained Polymarket family. [Certified results](https://elections.cdn.sos.ca.gov/sov/2026-primary/sov/06-sov-summary.pdf)

[^death]: The March 5 complaint in *Risch v. KalshiEX* alleges that buyers in the same series relied on abbreviated conditions and disputed the death allocation. The plaintiffs identify March and April maturities. Their pleadings document a dispute over how the exception was presented. They do not establish liability or a July holder’s receipts. The contemporaneous report of Iranian state media’s confirmation is dated March 1. [Complaint, ¶¶30–46](https://truthinadvertising.org/wp-content/uploads/2026/02/Risch-v-Kalshi-complaint.pdf) · [Contemporaneous report](https://apnews.com/article/5b13b69b708c4ed38e8f95f5fb41a597)

[^minerals]: The earlier Gamma record closed on March 25 UTC. Its rule ran through March 31, the shock date used by Seok, Lee, and Wang (2026). They report an eight-week exit difference of 5.3 percentage points between exposed and matched wallets. The Treasury dates the signature to April 30, and the later market closed May 4. These dates locate different actions. [March 11 joint statement](https://www.president.gov.ua/en/news/spilna-zayava-za-pidsumkami-zustrichi-delegacij-ukrayini-ta-96553) · [April 30 signing](https://home.treasury.gov/news/press-releases/sb0126)

[^suit]: The presidency dates the appearance but does not independently classify the clothing. The pinned Polygon state at block 95,596,076 links the question to the ordered positions. Two dated creator updates survive. The archived historical log request did not return the full sequence of transactions, so the precise reasons for the challenges remain unrecovered. [Presidency’s account](https://www.president.gov.ua/en/news/vidbulasya-audiyenciya-prezidenta-ukrayini-v-korolya-niderla-98637) · [Market record](https://gamma-api.polymarket.com/markets/546814)

[^jersey]: Kalshi described members’ demand for earlier access to capital. Its rule permitted acceleration after four of eight designated outlets called the same outcome, subject to no conflicting call and 48 hours without retraction. Four outlets published calls during the evening of November 4. Those publications do not identify the exchange’s decision, the complete history of retractions, or how much capital was released. A March 2026 filing subsequently removed the 48-hour wait. [Original terms, Appendix A](https://assets.kalshi.com/regulatory/product-certifications/GOVPARTY.pdf) · [2025 amendment, pp. 1–3 and 34–36](https://www.cftc.gov/sites/default/files/filings/orgrules/25/11/rules11032531965.pdf) · [2026 amendment, pp. 27–30](https://www.cftc.gov/sites/default/files/filings/orgrules/26/03/rules03042640277.pdf)

[^oath]: New Jersey’s Division of Elections records the official vote by county. The state’s Department of Children and Families dates the new governor’s oath to January 20, 2026. November 7 UTC was still November 6 local time when Kalshi recorded settlement. [Certified election](https://www.nj.gov/state/elections/assets/pdf/election-results/2025/2025-official-general-results-governor.pdf) · [State record of the oath, p. 1](https://www.nj.gov/dcf/documents/childdata/njfederal/2027.APSR.pdf)

[^fed]: The Federal Reserve reduced the target range by 50 basis points in September 2024, 25 in November and 25 in December. Each reduction contributes quarter-point units under the archived question rules. The two exact strikes are encoded with equal lower and upper bounds on Kalshi. [Federal Reserve’s 2024 record](https://www.federalreserve.gov/monetarypolicy/openmarket.htm#2024)

## References

Adegbenro A (2026) What Prediction Markets Can See: Market Formation, Settlement Legibility, and the Geography of Tradable Uncertainty in Africa and Latin America. arXiv:2606.17503v1. [Source](https://arxiv.org/abs/2606.17503v1)

Burton-Jones A, Grange C (2013) From Use to Effective Use: A Representation Theory Perspective. *Information Systems Research* 24(3), 632–658. [Source](https://doi.org/10.1287/isre.1120.0444)

Capponi A, Gliozzo A, Zhu B (2026) Agentic AI for Clustering and Relationship Discovery in Prediction Markets. arXiv:2512.02436. September version with semantic trading in the title and October revision. [v3](https://arxiv.org/abs/2512.02436v3) · [v4](https://arxiv.org/abs/2512.02436v4)

Eriksson O, Öhlund S-E (2024) Digital Institutionalization: The Case of E-Prescribing. *Journal of the Association for Information Systems* 25(3), 569–593. [Source](https://doi.org/10.17705/1jais.00845)

Gebele J, Matthes F (2026) Semantic Non-Fungibility and Violations of the Law of One Price in Prediction Markets. arXiv:2601.01706v1. [Source](https://arxiv.org/abs/2601.01706v1)

Goh CH, Bressan S, Madnick S, Siegel M (1999) Context Interchange: New Features and Formalisms for the Intelligent Integration of Information. *ACM Transactions on Information Systems* 17(3), 270–293. [Source](https://doi.org/10.1145/314516.314520)

Goodhue DL, Wybo MD, Kirsch LJ (1992) The Impact of Data Integration on the Costs and Benefits of Information Systems. *MIS Quarterly* 16(3), 293–311. [Source](https://doi.org/10.2307/249530)

Gruca T, Rietz TA (2026) Forecasting 2026 Congressional Control: A Comparison of IEM and Kalshi Prediction Markets. *PS: Political Science & Politics*. Accepted manuscript, published online October 15. [Source](https://doi.org/10.1017/S1049096526103023)

Jian L, Sami R (2012) Aggregation and Manipulation in Prediction Markets: Effects of Trading Mechanism and Information Distribution. *Management Science* 58(1), 123–140. [Source](https://doi.org/10.1287/mnsc.1110.1404)

Lauterbach J, Mueller B, Kahrau F, Maedche A (2020) Achieving Effective Use When Digitalizing Work: The Role of Representational Complexity. *MIS Quarterly* 44(3), 1023–1048. [Source](https://doi.org/10.25300/MISQ/2020/14583)

Lee RM (1984) Information System Semantics (A Logic-Based Approach). *Journal of Management Information Systems* 1(2), 18–44. [Source](https://doi.org/10.1080/07421222.1984.11517702)

Mahrous A, Di Pietro R (2026) What Prediction-Market Contracts Reveal at Launch: Trading Volume and Dispute Risk. *Proceedings of the 7th ACM International Conference on AI in Finance*, 534–541. [Source](https://doi.org/10.1145/3858063.3858742)

Milton SK, Rajapakse J, Weber R (2012) Ontological Clarity, Cognitive Engagement, and Conceptual Model Quality Evaluation: An Experimental Investigation. *Journal of the Association for Information Systems* 13(9), 657–694. [Source](https://doi.org/10.17705/1jais.00307)

Nechepurenko M (2026a) From Public Evidence to Contractual Outcome: First and Stable Decidability on Kalshi. arXiv:2609.16642v1. [Source](https://arxiv.org/abs/2609.16642v1)

Nechepurenko M (2026b) Resolution Is Not Settlement, Part I: Oracle Adjudication and Semantic Governance on Polymarket. arXiv:2609.15368v1. [Source](https://arxiv.org/abs/2609.15368v1)

Nechepurenko M (2026c) Two Models of Event Finality: Functional Alignment, Contestability, and Empirical Comparability on Polymarket and Kalshi. arXiv:2610.00183v1. [Source](https://arxiv.org/abs/2610.00183v1)

Recker J, Lukyanenko R, Jabbari Sabegh MA, Samuel BM, Castellanos A (2021) From Representation to Mediation: A New Agenda for Conceptual Modeling Research in a Digital World. *MIS Quarterly* 45(1), 269–300. [Source](https://doi.org/10.25300/MISQ/2021/16027)

Seok S, Lee D, Wang J (2026) When Decentralized Market Centralized: The Oracle Failure in Prediction Market. *ICIS 2026 Proceedings*, Blockchain, DLT, and Fintech, paper 2. [Source](https://aisel.aisnet.org/icis2026/fintech/fintech/2/)

Tiwana A, Konsynski B, Bush AA (2010) Research Commentary—Platform Evolution: Coevolution of Platform Architecture, Governance, and Environmental Dynamics. *Information Systems Research* 21(4), 675–687. [Source](https://doi.org/10.1287/isre.1100.0323)

Wand Y, Weber R (1993) On the Ontological Expressiveness of Information Systems Analysis and Design Grammars. *Information Systems Journal* 3(4), 217–237. [Source](https://doi.org/10.1111/j.1365-2575.1993.tb00127.x)

Wang G (2026) Do Prediction Markets Price Events or Adjudication? Evidence from the Disputed Polymarket Markets. *Economics Letters* 268, 113176. [Source](https://doi.org/10.1016/j.econlet.2026.113176)

Wang RY, Strong DM (1996) Beyond Accuracy: What Data Quality Means to Data Consumers. *Journal of Management Information Systems* 12(4), 5–33. [Source](https://doi.org/10.1080/07421222.1996.11518099)

Wolfers J, Zitzewitz E (2004) Prediction Markets. *Journal of Economic Perspectives* 18(2), 107–126. [Source](https://doi.org/10.1257/0895330041371321)
