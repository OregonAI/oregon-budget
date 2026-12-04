# Unresolved agencies

_Generated 2026-12-04 by `python3 src/build_joins.py --unresolved-report`. Do not edit by hand._

**49 appropriations** across **9 distinct names** come from bills that overlap the FY2019–FY2026 expenditure mirror (wholly or in part — a biennium the mirror holds only one fiscal year of counts) and have an Enrolled document on file, but name a recipient that does not resolve against the sibling registry's `das_agency_number`, so no join was built for that recipient. A bill that names several recipients (oregon-budget#85) is counted once for each one that does not resolve, and still has a join for each one that does: 47 of these are on a bill that was joined to other recipients. Sections 1-4 below list ONLY such bills and recipients; a bill with no Enrolled document on file is listed in section 0 and never here, because no agency mapping would give it a join.

Resolution is deliberately exact-only. A near-match attaches an appropriation to the wrong agency and the result reads as a finding — which is how the *Legislative* Revenue Office once got matched to the Department of Revenue. Everything below stays unjoined until a human confirms it.

## 0. No Enrolled document on file — no join, by decision

**465 appropriations.** Reason: **no Enrolled document on file**. The legislature mirror has no Enrolled document on file for this measure. The mirror keeps only Introduced and Enrolled documents and drops every other version, so this section does not say how far any of these bills got, only that no Enrolled document is on file for it. An Enrolled document means the bill passed both chambers. A join stating that a bill "appropriates" to an agency, beside the agency's real spending, would state something the mirror gives no sign of (owner decision, oregon-budget#84). Each bill's appropriation document stays in `bills/`, says so at the top, and carries `enrolled: false`. Only sessions listed in `_meta/closed-sessions.yml` are counted here. By session: 2017R1 60, 2019R1 82, 2020R1 6, 2020S1 1, 2021R1 59, 2022R1 7, 2023R1 99, 2024R1 12, 2025R1 135, 2026R1 4. Counted over the bills whose biennium overlaps the FY2019–FY2026 mirror; a bill with no resolvable agency is listed here too, under the one reason that does not depend on the registry.

| appropriation document | recipient the bill names | documents on file | resolves in registry |
|---|---|---|---|
| `appropriations-2017r1-hb2026` | Department of Justice | Introduced | yes |
| `appropriations-2017r1-hb2043` | State Department of Agriculture | Introduced | yes |
| `appropriations-2017r1-hb2185` | Higher Education Coordinating Commission | Introduced | yes |
| `appropriations-2017r1-hb2408` | Oregon Health Authority | Introduced | yes |
| `appropriations-2017r1-hb2496` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2017r1-hb2528` | Department of Education | Introduced | yes |
| `appropriations-2017r1-hb2531` | State Workforce Investment Board | Introduced | no |
| `appropriations-2017r1-hb2547` | Department of Human Services | Introduced | yes |
| `appropriations-2017r1-hb2655` | Department of Human Services | Introduced | yes |
| `appropriations-2017r1-hb2707` | Water Resources Department | Introduced | yes |
| `appropriations-2017r1-hb2725` | Department of Environmental Quality | Introduced | yes |
| `appropriations-2017r1-hb2881` | Department of Human Services | Introduced | yes |
| `appropriations-2017r1-hb2895` | Department of Education | Introduced | yes |
| `appropriations-2017r1-hb2950` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2017r1-hb2954` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2017r1-hb2959` | Department of Human Services | Introduced | yes |
| `appropriations-2017r1-hb2984` | Oregon Watershed Enhancement Board | Introduced | yes |
| `appropriations-2017r1-hb3128` | State Forestry Department | Introduced | yes |
| `appropriations-2017r1-hb3151` | State Forestry Department | Introduced | yes |
| `appropriations-2017r1-hb3182` | Department of Transportation | Introduced | yes |
| `appropriations-2017r1-hb3230` | Department of Transportation | Introduced | yes |
| `appropriations-2017r1-hb3235` | State Department of Agriculture | Introduced | yes |
| `appropriations-2017r1-hb3373` | Housing and Community Services Department | Introduced | yes |
| `appropriations-2017r1-hb3433` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2017r1-hb5046` | — | Introduced | — |
| `appropriations-2017r1-hb5047` | — | Introduced | — |
| `appropriations-2017r1-hb5048` | — | Introduced | — |
| `appropriations-2017r1-hb5049` | — | Introduced | — |
| `appropriations-2017r1-hb5050` | — | Introduced | — |
| `appropriations-2017r1-hb5051` | — | Introduced | — |
| `appropriations-2017r1-hb5052` | — | Introduced | — |
| `appropriations-2017r1-sb1029` | Oregon Health Authority | Introduced | yes |
| `appropriations-2017r1-sb1064` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2017r1-sb139` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2017r1-sb141` | Department of Education | Introduced | yes |
| `appropriations-2017r1-sb242` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2017r1-sb280` | Department of Education | Introduced | yes |
| `appropriations-2017r1-sb281` | Oregon Ocean Science Trust | Introduced | no |
| `appropriations-2017r1-sb283` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2017r1-sb285` | Higher Education Coordinating Commission | Introduced | yes |
| `appropriations-2017r1-sb320` | Oregon Military Department | Introduced | yes |
| `appropriations-2017r1-sb383` | Department of Environmental Quality | Introduced | yes |
| `appropriations-2017r1-sb5546` | — | Introduced | — |
| `appropriations-2017r1-sb5547` | — | Introduced | — |
| `appropriations-2017r1-sb5548` | — | Introduced | — |
| `appropriations-2017r1-sb5549` | — | Introduced | — |
| `appropriations-2017r1-sb5550` | — | Introduced | — |
| `appropriations-2017r1-sb5551` | — | Introduced | — |
| `appropriations-2017r1-sb5552` | — | Introduced | — |
| `appropriations-2017r1-sb610` | Higher Education Coordinating Commission | Introduced | yes |
| `appropriations-2017r1-sb635` | State Forestry Department | Introduced | yes |
| `appropriations-2017r1-sb653` | Higher Education Coordinating Commission | Introduced | yes |
| `appropriations-2017r1-sb671` | Department of Education | Introduced | yes |
| `appropriations-2017r1-sb672` | Department of Education | Introduced | yes |
| `appropriations-2017r1-sb673` | Higher Education Coordinating Commission | Introduced | yes |
| `appropriations-2017r1-sb674` | Higher Education Coordinating Commission | Introduced | yes |
| `appropriations-2017r1-sb692` | Public Defense Services Commission | Introduced | yes |
| `appropriations-2017r1-sb771` | Water Resources Department | Introduced | yes |
| `appropriations-2017r1-sb805` | Higher Education Coordinating Commission | Introduced | yes |
| `appropriations-2017r1-sb806` | Oregon Business Development Department | Introduced | yes |
| `appropriations-2019r1-hb2212` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2019r1-hb2214` | Higher Education Coordinating Commission | Introduced | yes |
| `appropriations-2019r1-hb2229` | Department of Education | Introduced | yes |
| `appropriations-2019r1-hb2302` | Department of Human Services | Introduced | yes |
| `appropriations-2019r1-hb2350` | Housing and Community Services Department | Introduced | yes |
| `appropriations-2019r1-hb2365` | State Forestry Department | Introduced | yes |
| `appropriations-2019r1-hb2376` | State Parks and Recreation Department | Introduced | yes |
| `appropriations-2019r1-hb2383` | Department of Revenue | Introduced | yes |
| `appropriations-2019r1-hb2384` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2019r1-hb2442` | State Department of Agriculture | Introduced | yes |
| `appropriations-2019r1-hb2562` | Department of Education | Introduced | yes |
| `appropriations-2019r1-hb2570` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2019r1-hb2586` | Housing and Community Services Department | Introduced | yes |
| `appropriations-2019r1-hb2594` | Higher Education Coordinating Commission | Introduced | yes |
| `appropriations-2019r1-hb2642` | Higher Education Coordinating Commission | Introduced | yes |
| `appropriations-2019r1-hb2650` | Oregon Military Department | Introduced | yes |
| `appropriations-2019r1-hb2729` | Oregon Watershed Enhancement Board | Introduced | yes |
| `appropriations-2019r1-hb2810` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2019r1-hb2819` | Water Resources Department | Introduced | yes |
| `appropriations-2019r1-hb2832` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2019r1-hb2856` | Water Resources Department | Introduced | yes |
| `appropriations-2019r1-hb2905` | Department of Education | Introduced | yes |
| `appropriations-2019r1-hb2934` | Oregon Business Development Department | Introduced | yes |
| `appropriations-2019r1-hb2945` | Oregon Health Authority | Introduced | yes |
| `appropriations-2019r1-hb2963` | Department of Human Services | Introduced | yes |
| `appropriations-2019r1-hb2979` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2019r1-hb3016` | State Department of Fish and Wildlife | Introduced | yes |
| `appropriations-2019r1-hb3082` | State Department of Agriculture | Introduced | yes |
| `appropriations-2019r1-hb3170` | Oregon Health Authority | Introduced | yes |
| `appropriations-2019r1-hb3243` | State Parks and Recreation Department | Introduced | yes |
| `appropriations-2019r1-hb3326` | Department of Environmental Quality | Introduced | yes |
| `appropriations-2019r1-hb3378` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2019r1-hb3408` | Department of Environmental Quality | Introduced | yes |
| `appropriations-2019r1-hb5044` | Oregon Climate Authority | Introduced | no |
| `appropriations-2019r1-hb5049` | — | Introduced | — |
| `appropriations-2019r1-hb5051` | — | Introduced | — |
| `appropriations-2019r1-hb5052` | — | Introduced | — |
| `appropriations-2019r1-hb5053` | — | Introduced | — |
| `appropriations-2019r1-hb5054` | — | Introduced | — |
| `appropriations-2019r1-hb5055` | — | Introduced | — |
| `appropriations-2019r1-sb1028` | Department of State Police | Introduced | yes |
| `appropriations-2019r1-sb1031` | Department of Environmental Quality | Introduced | yes |
| `appropriations-2019r1-sb173` | Oregon Health Authority | Introduced | yes |
| `appropriations-2019r1-sb174` | Department of Human Services | Introduced | yes |
| `appropriations-2019r1-sb255` | Higher Education Coordinating Commission | Introduced | yes |
| `appropriations-2019r1-sb257` | Higher Education Coordinating Commission | Introduced | yes |
| `appropriations-2019r1-sb258` | Oregon Business Development Department | Introduced | yes |
| `appropriations-2019r1-sb260` | State Department of Fish and Wildlife | Introduced | yes |
| `appropriations-2019r1-sb261` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2019r1-sb264` | Youth Development Division | Introduced | no |
| `appropriations-2019r1-sb265` | Department of Education | Introduced | yes |
| `appropriations-2019r1-sb266` | Higher Education Coordinating Commission | Introduced | yes |
| `appropriations-2019r1-sb344` | State Workforce and Talent Development Board | Introduced | no |
| `appropriations-2019r1-sb345` | Higher Education Coordinating Commission | Introduced | yes |
| `appropriations-2019r1-sb351` | Department of Education | Introduced | yes |
| `appropriations-2019r1-sb352` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2019r1-sb436` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2019r1-sb511` | Water Resources Department | Introduced | yes |
| `appropriations-2019r1-sb513` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2019r1-sb536` | State Department of Agriculture | Introduced | yes |
| `appropriations-2019r1-sb5505` | — | Introduced | — |
| `appropriations-2019r1-sb5507` | Emergency Board | Introduced | no |
| `appropriations-2019r1-sb552` | Department of Education | Introduced | yes |
| `appropriations-2019r1-sb5546` | — | Introduced | — |
| `appropriations-2019r1-sb5547` | — | Introduced | — |
| `appropriations-2019r1-sb5548` | — | Introduced | — |
| `appropriations-2019r1-sb5549` | — | Introduced | — |
| `appropriations-2019r1-sb5550` | — | Introduced | — |
| `appropriations-2019r1-sb5551` | — | Introduced | — |
| `appropriations-2019r1-sb651` | Oregon Military Department | Introduced | yes |
| `appropriations-2019r1-sb678` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2019r1-sb709` | Higher Education Coordinating Commission | Introduced | yes |
| `appropriations-2019r1-sb710` | Department of Education | Introduced | yes |
| `appropriations-2019r1-sb739` | Higher Education Coordinating Commission | Introduced | yes |
| `appropriations-2019r1-sb741` | State Department of Agriculture | Introduced | yes |
| `appropriations-2019r1-sb756` | Department of Environmental Quality | Introduced | yes |
| `appropriations-2019r1-sb812` | Oregon Watershed Enhancement Board | Introduced | yes |
| `appropriations-2019r1-sb844` | Higher Education Coordinating Commission | Introduced | yes |
| `appropriations-2019r1-sb897` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2019r1-sb904` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2019r1-sb941` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2019r1-sb949` | Higher Education Coordinating Commission | Introduced | yes |
| `appropriations-2020r1-hb4032` | Oregon Health Authority | Introduced | yes |
| `appropriations-2020r1-hb4070` | Department of Environmental Quality | Introduced | yes |
| `appropriations-2020r1-hb4120` | Department of Human Services | Introduced | yes |
| `appropriations-2020r1-hb4141` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2020r1-hb5204` | — | Introduced | — |
| `appropriations-2020r1-sb1554` | Higher Education Coordinating Commission | Introduced | yes |
| `appropriations-2020s1-hb5211` | — | Introduced | — |
| `appropriations-2021r1-hb2230` | Long Term Care Ombudsman | Introduced | yes |
| `appropriations-2021r1-hb2257` | Water Resources Department | Introduced | yes |
| `appropriations-2021r1-hb2271` | Department of Justice | Introduced | yes |
| `appropriations-2021r1-hb2340` | Department of Human Services | Introduced | yes |
| `appropriations-2021r1-hb2412` | Higher Education Coordinating Commission | Introduced | yes |
| `appropriations-2021r1-hb2608` | Department of Education | Introduced | yes |
| `appropriations-2021r1-hb2661` | State Department of Fish and Wildlife | Introduced | yes |
| `appropriations-2021r1-hb2662` | Department of Education | Introduced | yes |
| `appropriations-2021r1-hb2663` | State Forestry Department | Introduced | yes |
| `appropriations-2021r1-hb2667` | State Forestry Department | Introduced | yes |
| `appropriations-2021r1-hb2668` | Water Resources Department | Introduced | yes |
| `appropriations-2021r1-hb2669` | Bureau of Labor and Industries | Introduced | yes |
| `appropriations-2021r1-hb2670` | Office of Child Care | Introduced | no |
| `appropriations-2021r1-hb2790` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2021r1-hb2791` | Department of Human Services | Introduced | yes |
| `appropriations-2021r1-hb2793` | Department of Education | Introduced | yes |
| `appropriations-2021r1-hb2795` | State Forestry Department | Introduced | yes |
| `appropriations-2021r1-hb2805` | Department of Revenue | Introduced | yes |
| `appropriations-2021r1-hb2833` | Department of Human Services | Introduced | yes |
| `appropriations-2021r1-hb2892` | Department of State Police | Introduced | yes |
| `appropriations-2021r1-hb2900` | Bureau of Labor and Industries | Introduced | yes |
| `appropriations-2021r1-hb2907` | Higher Education Coordinating Commission | Introduced | yes |
| `appropriations-2021r1-hb2952` | Department of Human Services | Introduced | yes |
| `appropriations-2021r1-hb2977` | Oregon Health Authority | Introduced | yes |
| `appropriations-2021r1-hb3090` | Department of Environmental Quality | Introduced | yes |
| `appropriations-2021r1-hb3105` | Water Resources Department | Introduced | yes |
| `appropriations-2021r1-hb3158` | State Department of Agriculture | Introduced | yes |
| `appropriations-2021r1-hb3276` | Department of Human Services | Introduced | yes |
| `appropriations-2021r1-hb3281` | State Parks and Recreation Department | Introduced | yes |
| `appropriations-2021r1-hb3287` | State Department of Geology and Mineral Industries | Introduced | yes |
| `appropriations-2021r1-hb3288` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2021r1-hb3395` | Department of Human Services | Introduced | yes |
| `appropriations-2021r1-hb3405` | Department of Education | Introduced | yes |
| `appropriations-2021r1-hb5044` | — | Introduced | — |
| `appropriations-2021r1-hb5045` | — | Introduced | — |
| `appropriations-2021r1-hb5046` | — | Introduced | — |
| `appropriations-2021r1-hb5047` | — | Introduced | — |
| `appropriations-2021r1-hb5048` | — | Introduced | — |
| `appropriations-2021r1-hb5049` | — | Introduced | — |
| `appropriations-2021r1-sb207` | Office of the Governor | Introduced | yes |
| `appropriations-2021r1-sb227` | Department of Education | Introduced | yes |
| `appropriations-2021r1-sb345` | Youth Development Division | Introduced | no |
| `appropriations-2021r1-sb349` | Department of Education | Introduced | yes |
| `appropriations-2021r1-sb351` | Higher Education Coordinating Commission | Introduced | yes |
| `appropriations-2021r1-sb354` | Higher Education Coordinating Commission | Introduced | yes |
| `appropriations-2021r1-sb363` | Oregon Military Department | Introduced | yes |
| `appropriations-2021r1-sb445` | Department of Education | Introduced | yes |
| `appropriations-2021r1-sb5548` | — | Introduced | — |
| `appropriations-2021r1-sb5549` | — | Introduced | — |
| `appropriations-2021r1-sb5550` | — | Introduced | — |
| `appropriations-2021r1-sb5551` | — | Introduced | — |
| `appropriations-2021r1-sb5552` | — | Introduced | — |
| `appropriations-2021r1-sb5553` | — | Introduced | — |
| `appropriations-2021r1-sb5554` | — | Introduced | — |
| `appropriations-2021r1-sb5555` | — | Introduced | — |
| `appropriations-2021r1-sb642` | State Department of Agriculture | Introduced | yes |
| `appropriations-2021r1-sb718` | Department of Human Services | Introduced | yes |
| `appropriations-2021r1-sb826` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2021r1-sb841` | Department of Justice | Introduced | yes |
| `appropriations-2022r1-hb4040` | Oregon Business Development Department | Introduced | yes |
| `appropriations-2022r1-hb4112` | Department of Education | Introduced | yes |
| `appropriations-2022r1-hb4127` | State Department of Agriculture | Introduced | yes |
| `appropriations-2022r1-hb4130` | Department of Transportation | Introduced | yes |
| `appropriations-2022r1-hb4154` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2022r1-sb1540` | Department of State Police | Introduced | yes |
| `appropriations-2022r1-sb1573` | State Forestry Department | Introduced | yes |
| `appropriations-2023r1-hb2166` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2023r1-hb2175` | Department of Education | Introduced | yes |
| `appropriations-2023r1-hb2187` | State Forestry Department | Introduced | yes |
| `appropriations-2023r1-hb2188` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2023r1-hb2191` | State Parks and Recreation Department | Introduced | yes |
| `appropriations-2023r1-hb2194` | State Department of Agriculture | Introduced | yes |
| `appropriations-2023r1-hb2306` | Department of State Police | Introduced | yes |
| `appropriations-2023r1-hb2391` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2023r1-hb2392` | Department of Justice | Introduced | yes |
| `appropriations-2023r1-hb2454` | Housing and Community Services Department | Introduced | yes |
| `appropriations-2023r1-hb2459` | Oregon Business Development Department | Introduced | yes |
| `appropriations-2023r1-hb2464` | Oregon Health Authority | Introduced | yes |
| `appropriations-2023r1-hb2474` | Public Defense Services Commission | Introduced | yes |
| `appropriations-2023r1-hb2485` | Higher Education Coordinating Commission | Introduced | yes |
| `appropriations-2023r1-hb2532` | State Department of Fish and Wildlife | Introduced | yes |
| `appropriations-2023r1-hb2544` | Oregon Health Authority | Introduced | yes |
| `appropriations-2023r1-hb2588` | State Fire Marshal | Introduced | yes |
| `appropriations-2023r1-hb2608` | Oregon Health Authority | Introduced | yes |
| `appropriations-2023r1-hb2613` | Department of Environmental Quality | Introduced | yes |
| `appropriations-2023r1-hb2635` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2023r1-hb2651` | Oregon Health Authority | Introduced | yes |
| `appropriations-2023r1-hb2726` | Early Learning Division of the Department of Education | Introduced | yes |
| `appropriations-2023r1-hb2743` | Oregon Health Authority | Introduced | yes |
| `appropriations-2023r1-hb2799` | Department of Transportation | Introduced | yes |
| `appropriations-2023r1-hb2858` | Department of Land Conservation and Development | Introduced | yes |
| `appropriations-2023r1-hb2891` | Oregon Patient Safety Commission | Introduced | no |
| `appropriations-2023r1-hb2907` | State Department of Agriculture | Introduced | yes |
| `appropriations-2023r1-hb2908` | Oregon Business Development Department | Introduced | yes |
| `appropriations-2023r1-hb2909` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2023r1-hb2910` | Oregon Business Development Department | Introduced | yes |
| `appropriations-2023r1-hb2916` | State Marine Board | Introduced | yes |
| `appropriations-2023r1-hb2918` | Oregon Health Authority | Introduced | yes |
| `appropriations-2023r1-hb2933` | Department of Justice | Introduced | yes |
| `appropriations-2023r1-hb2938` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2023r1-hb2983` | — | Introduced | — |
| `appropriations-2023r1-hb3000` | Department of Transportation | Introduced | yes |
| `appropriations-2023r1-hb3034` | Department of Transportation | Introduced | yes |
| `appropriations-2023r1-hb3045` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2023r1-hb3113` | Department of Transportation | Introduced | yes |
| `appropriations-2023r1-hb3130` | Water Resources Department | Introduced | yes |
| `appropriations-2023r1-hb3138` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2023r1-hb3177` | Department of Education | Introduced | yes |
| `appropriations-2023r1-hb3185` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2023r1-hb3189` | State Department of Agriculture | Introduced | yes |
| `appropriations-2023r1-hb3222` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2023r1-hb3247` | Higher Education Coordinating Commission | Introduced | yes |
| `appropriations-2023r1-hb3255` | Higher Education Coordinating Commission | Introduced | yes |
| `appropriations-2023r1-hb3274` | Higher Education Coordinating Commission | Introduced | yes |
| `appropriations-2023r1-hb3282` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2023r1-hb3291` | State Department of Fish and Wildlife | Introduced | yes |
| `appropriations-2023r1-hb3323` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2023r1-hb3366` | Oregon Watershed Enhancement Board | Introduced | yes |
| `appropriations-2023r1-hb3416` | Oregon Business Development Department | Introduced | yes |
| `appropriations-2023r1-hb3466` | Oregon Business Development Department | Introduced | yes |
| `appropriations-2023r1-hb3488` | Housing and Community Services Department | Introduced | yes |
| `appropriations-2023r1-hb3516` | Department of Transportation | Introduced | yes |
| `appropriations-2023r1-hb3547` | Department of Human Services | Introduced | yes |
| `appropriations-2023r1-hb3613` | Department of Transportation | Introduced | yes |
| `appropriations-2023r1-hb3627` | Department of Education | Introduced | yes |
| `appropriations-2023r1-hb5050` | — | Introduced | — |
| `appropriations-2023r1-hb5051` | — | Introduced | — |
| `appropriations-2023r1-hb5052` | — | Introduced | — |
| `appropriations-2023r1-hb5053` | — | Introduced | — |
| `appropriations-2023r1-sb1003` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2023r1-sb1006` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2023r1-sb200` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2023r1-sb281` | Department of Education | Introduced | yes |
| `appropriations-2023r1-sb419` | Department of Human Services | Introduced | yes |
| `appropriations-2023r1-sb431` | Department of Transportation | Introduced | yes |
| `appropriations-2023r1-sb458` | Higher Education Coordinating Commission | Introduced | yes |
| `appropriations-2023r1-sb471` | State Department of Agriculture | Introduced | yes |
| `appropriations-2023r1-sb5547` | — | Introduced | — |
| `appropriations-2023r1-sb5548` | — | Introduced | — |
| `appropriations-2023r1-sb5549` | — | Introduced | — |
| `appropriations-2023r1-sb5550` | — | Introduced | — |
| `appropriations-2023r1-sb5551` | — | Introduced | — |
| `appropriations-2023r1-sb564` | Oregon Health Authority | Introduced | yes |
| `appropriations-2023r1-sb590` | Department of Justice | Introduced | yes |
| `appropriations-2023r1-sb600` | Higher Education Coordinating Commission | Introduced | yes |
| `appropriations-2023r1-sb612` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2023r1-sb621` | Oregon Health Authority | Introduced | yes |
| `appropriations-2023r1-sb627` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2023r1-sb653` | State Forestry Department | Introduced | yes |
| `appropriations-2023r1-sb679` | State Parks and Recreation Department | Introduced | yes |
| `appropriations-2023r1-sb680` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2023r1-sb696` | Department of Justice | Introduced | yes |
| `appropriations-2023r1-sb753` | State Forestry Department | Introduced | yes |
| `appropriations-2023r1-sb815` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2023r1-sb828` | State Department of Agriculture | Introduced | yes |
| `appropriations-2023r1-sb829` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2023r1-sb841` | Housing and Community Services Department | Introduced | yes |
| `appropriations-2023r1-sb860` | Housing and Community Services Department | Introduced | yes |
| `appropriations-2023r1-sb863` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2023r1-sb885` | State Library | Introduced | yes |
| `appropriations-2023r1-sb899` | Invasive Species Council | Introduced | no |
| `appropriations-2023r1-sb924` | Legislative Assembly | Introduced | yes |
| `appropriations-2023r1-sb948` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2023r1-sb982` | Oregon Health Authority | Introduced | yes |
| `appropriations-2023r1-sb983` | Department of Education | Introduced | yes |
| `appropriations-2024r1-hb4041` | Oregon Business Development Department | Introduced | yes |
| `appropriations-2024r1-hb4060` | Oregon Watershed Enhancement Board | Introduced | yes |
| `appropriations-2024r1-hb4105` | Oregon Health Authority | Introduced | yes |
| `appropriations-2024r1-hb4110` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2024r1-hb4123` | Department of Justice | Introduced | yes |
| `appropriations-2024r1-hb4124` | Oregon Business Development Department | Introduced | yes |
| `appropriations-2024r1-hb4131` | Housing and Community Services Department | Introduced | yes |
| `appropriations-2024r1-hb4158` | Oregon Business Development Department | Introduced | yes |
| `appropriations-2024r1-sb1512` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2024r1-sb1570` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2024r1-sb1582` | Oregon Business Development Department | Introduced | yes |
| `appropriations-2024r1-sb1592` | Higher Education Coordinating Commission | Introduced | yes |
| `appropriations-2025r1-hb2030` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2025r1-hb2043` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2025r1-hb2164` | State Department of Agriculture | Introduced | yes |
| `appropriations-2025r1-hb2165` | Water Resources Department | Introduced | yes |
| `appropriations-2025r1-hb2167` | Higher Education Coordinating Commission | Introduced | yes |
| `appropriations-2025r1-hb2257` | Oregon Business Development Department | Introduced | yes |
| `appropriations-2025r1-hb2401` | Higher Education Coordinating Commission | Introduced | yes |
| `appropriations-2025r1-hb2405` | Department of Corrections | Introduced | yes |
| `appropriations-2025r1-hb2408` | Higher Education Coordinating Commission | Introduced | yes |
| `appropriations-2025r1-hb2527` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2025r1-hb2531` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2025r1-hb2532` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2025r1-hb2543` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2025r1-hb2546` | Higher Education Coordinating Commission | Introduced | yes |
| `appropriations-2025r1-hb2588` | Teacher Standards and Practices Commission | Introduced | yes |
| `appropriations-2025r1-hb2589` | Department of Education | Introduced | yes |
| `appropriations-2025r1-hb2673` | Department of Education | Introduced | yes |
| `appropriations-2025r1-hb2675` | Higher Education Coordinating Commission | Introduced | yes |
| `appropriations-2025r1-hb2681` | Department of Education | Introduced | yes |
| `appropriations-2025r1-hb2749` | Department of Transportation | Introduced | yes |
| `appropriations-2025r1-hb2767` | Department of Land Conservation and Development | Introduced | yes |
| `appropriations-2025r1-hb2772` | Oregon Military Department | Introduced | yes |
| `appropriations-2025r1-hb2839` | Oregon Military Department | Introduced | yes |
| `appropriations-2025r1-hb2842` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2025r1-hb2865` | Department of the State Fire Marshal | Introduced | yes |
| `appropriations-2025r1-hb2954` | Oregon Health Authority | Introduced | yes |
| `appropriations-2025r1-hb2976` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2025r1-hb2979` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2025r1-hb2984` | State Department of Fish and Wildlife | Introduced | yes |
| `appropriations-2025r1-hb2991` | Department of Human Services | Introduced | yes |
| `appropriations-2025r1-hb3001` | Department of Corrections | Introduced | yes |
| `appropriations-2025r1-hb3006` | Department of Education | Introduced | yes |
| `appropriations-2025r1-hb3008` | Higher Education Coordinating Commission | Introduced | yes |
| `appropriations-2025r1-hb3011` | Higher Education Coordinating Commission | Introduced | yes |
| `appropriations-2025r1-hb3066` | Department of Corrections | Introduced | yes |
| `appropriations-2025r1-hb3070` | Department of Justice | Introduced | yes |
| `appropriations-2025r1-hb3109` | Higher Education Coordinating Commission | Introduced | yes |
| `appropriations-2025r1-hb3116` | Water Resources Department | Introduced | yes |
| `appropriations-2025r1-hb3131` | Oregon Watershed Enhancement Board | Introduced | yes |
| `appropriations-2025r1-hb3135` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2025r1-hb3162` | Department of Education | Introduced | yes |
| `appropriations-2025r1-hb3180` | Judicial Department | Introduced | yes |
| `appropriations-2025r1-hb3183` | Higher Education Coordinating Commission | Introduced | yes |
| `appropriations-2025r1-hb3189` | Oregon Business Development Department | Introduced | yes |
| `appropriations-2025r1-hb3191` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2025r1-hb3192` | Oregon Health Authority | Introduced | yes |
| `appropriations-2025r1-hb3196` | Department of Justice | Introduced | yes |
| `appropriations-2025r1-hb3219` | Higher Education Coordinating Commission | Introduced | yes |
| `appropriations-2025r1-hb3239` | Department of Human Services | Introduced | yes |
| `appropriations-2025r1-hb3273` | Department of the State Fire Marshal | Introduced | yes |
| `appropriations-2025r1-hb3295` | Department of Transportation | Introduced | yes |
| `appropriations-2025r1-hb3314` | Higher Education Coordinating Commission | Introduced | yes |
| `appropriations-2025r1-hb3341` | Oregon Watershed Enhancement Board | Introduced | yes |
| `appropriations-2025r1-hb3350` | State Forestry Department | Introduced | yes |
| `appropriations-2025r1-hb3356` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2025r1-hb3361` | Department of Education | Introduced | yes |
| `appropriations-2025r1-hb3366` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2025r1-hb3476` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2025r1-hb3504` | Teacher Standards and Practices Commission | Introduced | yes |
| `appropriations-2025r1-hb3528` | Higher Education Coordinating Commission | Introduced | yes |
| `appropriations-2025r1-hb3543` | Department of Environmental Quality | Introduced | yes |
| `appropriations-2025r1-hb3567` | Housing and Community Services Department | Introduced | yes |
| `appropriations-2025r1-hb3568` | Department of Education | Introduced | yes |
| `appropriations-2025r1-hb3570` | Oregon Business Development Department | Introduced | yes |
| `appropriations-2025r1-hb3571` | Higher Education Coordinating Commission | Introduced | yes |
| `appropriations-2025r1-hb3573` | Water Resources Department | Introduced | yes |
| `appropriations-2025r1-hb3577` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2025r1-hb3616` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2025r1-hb3617` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2025r1-hb3618` | Higher Education Coordinating Commission | Introduced | yes |
| `appropriations-2025r1-hb3714` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2025r1-hb3717` | Department of Transportation | Introduced | yes |
| `appropriations-2025r1-hb3732` | Department of Transportation | Introduced | yes |
| `appropriations-2025r1-hb3733` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2025r1-hb3734` | Housing and Community Services Department | Introduced | yes |
| `appropriations-2025r1-hb3775` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2025r1-hb3786` | Oregon Ocean Science Trust | Introduced | no |
| `appropriations-2025r1-hb3837` | Oregon Business Development Department | Introduced | yes |
| `appropriations-2025r1-hb3842` | Department of Education | Introduced | yes |
| `appropriations-2025r1-hb3870` | Oregon Business Development Department | Introduced | yes |
| `appropriations-2025r1-hb3911` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2025r1-hb3933` | Department of Early Learning and Care | Introduced | yes |
| `appropriations-2025r1-hb3952` | State Board of Parole and Post-Prison Supervision | Introduced | yes |
| `appropriations-2025r1-hb5044` | — | Introduced | — |
| `appropriations-2025r1-hb5045` | — | Introduced | — |
| `appropriations-2025r1-hb5046` | — | Introduced | — |
| `appropriations-2025r1-hb5048` | — | Introduced | — |
| `appropriations-2025r1-sb1000` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2025r1-sb1001` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2025r1-sb1013` | Department of Justice | Introduced | yes |
| `appropriations-2025r1-sb1050` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2025r1-sb1079` | Housing and Community Services Department | Introduced | yes |
| `appropriations-2025r1-sb1165` | Oregon Public Defense Commission | Introduced | yes |
| `appropriations-2025r1-sb1167` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2025r1-sb1183` | State Fire Marshal | Introduced | yes |
| `appropriations-2025r1-sb1184` | Legislative Assembly | Introduced | yes |
| `appropriations-2025r1-sb1207` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2025r1-sb2` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2025r1-sb231` | Higher Education Coordinating Commission | Introduced | yes |
| `appropriations-2025r1-sb297` | Department of Transportation | Introduced | yes |
| `appropriations-2025r1-sb336` | State Department of Agriculture | Introduced | yes |
| `appropriations-2025r1-sb339` | State Forestry Department | Introduced | yes |
| `appropriations-2025r1-sb351` | State Department of Fish and Wildlife | Introduced | yes |
| `appropriations-2025r1-sb353` | State Department of Agriculture | Introduced | yes |
| `appropriations-2025r1-sb356` | Invasive Species Council | Introduced | no |
| `appropriations-2025r1-sb361` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2025r1-sb363` | State Department of Agriculture | Introduced | yes |
| `appropriations-2025r1-sb420` | Department of Early Learning and Care | Introduced | yes |
| `appropriations-2025r1-sb424` | Oregon Health Authority | Introduced | yes |
| `appropriations-2025r1-sb443` | Higher Education Coordinating Commission | Introduced | yes |
| `appropriations-2025r1-sb452` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2025r1-sb456` | Department of Education | Introduced | yes |
| `appropriations-2025r1-sb466` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2025r1-sb477` | Oregon Criminal Justice Commission | Introduced | yes |
| `appropriations-2025r1-sb499` | Housing and Community Services Department | Introduced | yes |
| `appropriations-2025r1-sb515` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2025r1-sb516` | State Department of Agriculture | Introduced | yes |
| `appropriations-2025r1-sb520` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2025r1-sb528` | Oregon Health Authority | Introduced | yes |
| `appropriations-2025r1-sb5548` | — | Introduced | — |
| `appropriations-2025r1-sb5549` | — | Introduced | — |
| `appropriations-2025r1-sb5551` | — | Introduced | — |
| `appropriations-2025r1-sb5552` | — | Introduced | — |
| `appropriations-2025r1-sb5553` | — | Introduced | — |
| `appropriations-2025r1-sb576` | State Department of Agriculture | Introduced | yes |
| `appropriations-2025r1-sb579` | State Fire Marshal | Introduced | yes |
| `appropriations-2025r1-sb642` | Department of State Police | Introduced | yes |
| `appropriations-2025r1-sb720` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2025r1-sb779` | Higher Education Coordinating Commission | Introduced | yes |
| `appropriations-2025r1-sb850` | Oregon Health Authority | Introduced | yes |
| `appropriations-2025r1-sb923` | Oregon Business Development Department | Introduced | yes |
| `appropriations-2025r1-sb929` | State Parks and Recreation Department | Introduced | yes |
| `appropriations-2025r1-sb956` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2025r1-sb985` | State Department of Agriculture | Introduced | yes |
| `appropriations-2025r1-sb986` | State Department of Agriculture | Introduced | yes |
| `appropriations-2026r1-hb4056` | State Forestry Department | Introduced | yes |
| `appropriations-2026r1-hb4117` | Oregon Department of Administrative Services | Introduced | yes |
| `appropriations-2026r1-hb5201` | — | Introduced | — |
| `appropriations-2026r1-hb5202` | — | Introduced | — |

## 0b. Enrollment not known — no join

**0 appropriations.** The bill's document records `enrolled: null` and a reason: either the sibling gave no list of documents on file for it (`no version list`), or its session is not listed in `_meta/closed-sessions.yml` (`session not confirmed closed`), where an absent Enrolled document shows nothing yet. That is **not** the same as no Enrolled document on file. No join is built (an honest none beats a wrong one), and it is counted apart.

_None._

## 1. The BILL leaves the recipient blank — nothing to fix

**0 appropriations.** The text reads `appropriated to ______`. These are HB 5000-series budget templates whose agency has not been filled in yet, so no agency could be extracted because **the bill names none**. Not a parser defect and not a registry gap — there is no fix, only accurate reporting.

| captured value | appropriations | example bill |
|---|---:|---|

## 1b. Extraction genuinely failed — the parser

**0 appropriations.** The bill names an agency and `APPROPRIATED_TO` failed to capture it. This is parser work in `src/extract_appropriations.py`.

_None._

## 1c. The bill only MODIFIES prior session laws — the null is accurate

**1 appropriations.** These bills increase, decrease or amend amounts appropriated by earlier session laws ("is increased by $X", "Section 3, chapter 598, Oregon Laws 2023, is amended to read"). The recipient of each amount lives in the amended chapter, not in this bill's own text — no agency name exists here to extract. Joining these means resolving the amended chapter first, which is future work, not parser work.

| appropriations | example bill |
|---:|---|
| 1 | `appropriations-2024r1-hb5203` |

## 1d. Multi-recipient itemization — no single recipient exists

**0 appropriations.** The bill appropriates to several bodies in one itemized list ("(1) To the Housing and Community Services Department: ..."). A single `appropriated_to` cannot carry that without attributing the whole bill to one recipient; the names are recorded per document under `recipients_in_itemization`. Recipients named in separate "there is appropriated to the X" sentences each get their own join (oregon-budget#85); the itemized shape here does not say which amount belongs to which recipient, so it is not split — an honest none beats a wrong one.

_None._

## 2. Probable name variant — needs a human to confirm

**16 appropriations.** A registry entry with a `das_agency_number` looks like the same body, usually differing only in word order ("State Forestry Department" vs "Department of Forestry"). **Suggestions are unverified** and were produced by exactly the fuzzy matching `resolve_agency` refuses to apply. Confirm one by recording it in the sibling's registry, not by loosening the matcher.

| bill says | appropriations | suggested registry entry | code | overlap |
|---|---:|---|---:|---:|
| Legislative Counsel Committee | 5 | `legislative-counsel-office` | 142 | 0.67 |
| Legislative Revenue Officer | 5 | `legislative-revenue-office` | 144 | 0.67 |
| Commission on Indian Services | 5 | `legislative-commission-on-indian-services` | 425 | 0.75 |
| Legislative Policy and Research Office | 1 | `legislative-policy-and-research-committee` | 143 | 0.75 |

## 3. In the registry, but no `das_agency_number` — cannot join

**2 appropriations.** The body has a registry entry (the bill's wording equals, or closely matches, a string the row records), so this is NOT a missing agency. The row carries no `das_agency_number`, so there is no number to join spending through; whether its spending is recorded under a parent body's number has not been established here. Nothing to join to; adding a number would mean inventing it.

| bill says | appropriations | registry entry (no `das_agency_number`) |
|---|---:|---|
| Oregon Board of Licensed Professional Counselors and Therapists | 1 | `mental-health-regulatory-agency-oregon-board-of-licensed-professional-counselors-and-therapists` |
| Oregon Board of Psychology | 1 | `mental-health-regulatory-agency-oregon-board-of-psychology` |

## 4. No registry counterpart

**30 appropriations.** The exact-only matcher resolved none of these names against the registry, and the content-word suggester below found nothing close enough to propose. THAT IS ALL THIS SECTION MEASURES. Whether a body is absent because it issues no administrative rules and so holds no OAR chapter — the registry is keyed on chapter assignment — or because nobody has looked, is a decision, and decisions live in `_meta/agency-crosswalk.yml`. The last column is that file's, rendered here rather than restated: `reviewed` means somebody established why there is no counterpart, `not-reviewed` means the mechanical check found none and nobody has established why.

| bill says | appropriations | closest registry entry (no code / low overlap) | recorded decision (`_meta/agency-crosswalk.yml`) |
|---|---:|---|---|
| Emergency Board | 29 | `oregon-military-department-office-of-emergency-management` (0.50) | `reviewed` — The Emergency Board is a contingency fund that disburses through other agencies, so it issues no administrative rules, holds no OAR chapter, and does not appear in a registry keyed on chapter assignment. Absence here is a fact about the registry's scope, not a gap to fill. |
| Elliott State Research Forest Authority | 1 | — | `reviewed` — A real, funded body -- its appropriation, HB 5048 (2023 regular session), was enacted as Oregon Laws 2023 chapter 463, effective 2024-01-01. It holds no OAR chapter of its own: the statutes ERF mirrors (ORS 273.830 to 273.840) govern the Elliott State Research Forest and assign management to the State Land Board, and the only rule naming it is in OAR chapter 141, the Department of State Lands. A body that issues no rules under its own chapter correctly has no entry in a registry keyed on chapter assignment. This is NOT the Oregon Climate Authority case: that body was never created; this one exists and is funded, and simply does not hold a chapter. |

## 5. Adjustments to earlier appropriations -- not read

**2763 sections in 37 Enrolled bills** say that an amount "is increased by $N" or "is decreased by $N" (for example "the General Fund appropriation made to the Oregon Health Authority by section 1 (7), chapter 591, Oregon Laws 2023, ... is increased by"). The extractor does NOT read this form: it names a body, but the figure changes an amount another Act appropriated, so it is neither a new appropriation nor attributed to a recipient. A body whose money in a bill comes only this way has **no join and no row in sections 1-4**; one the bill also names in a "there is appropriated to" sentence has a join that counts the appropriation sections only. `appropriation adjustments` is the part that adjusts an "appropriation made to" a body; the rest adjust a limitation on expenditures. Bills with a join are counted over the bills inside the FY2019–FY2026 mirror that have an Enrolled document on file.

| appropriation document | sections with an adjustment | appropriation adjustments | join documents built from the bill |
|---|---:|---:|---:|
| `appropriations-2017r1-hb5006` | 104 | 49 | 10 |
| `appropriations-2018r1-hb5201` | 156 | 66 | 5 |
| `appropriations-2019r1-hb5019` | 1 | 0 | 2 |
| `appropriations-2019r1-hb5039` | 2 | 0 | 1 |
| `appropriations-2019r1-hb5046` | 38 | 15 | 1 |
| `appropriations-2019r1-hb5047` | 1 | 0 | 2 |
| `appropriations-2019r1-hb5050` | 112 | 49 | 11 |
| `appropriations-2019r1-sb5511` | 2 | 1 | 1 |
| `appropriations-2019r1-sb5513` | 1 | 1 | 1 |
| `appropriations-2019r1-sb5517` | 1 | 1 | 4 |
| `appropriations-2020s1-sb5711` | 5 | 4 | 2 |
| `appropriations-2020s2-sb5723` | 314 | 134 | 4 |
| `appropriations-2021r1-hb5006` | 173 | 91 | 19 |
| `appropriations-2021r1-hb5012` | 2 | 2 | 1 |
| `appropriations-2021r1-hb5028` | 1 | 1 | 1 |
| `appropriations-2021r1-hb5030` | 1 | 1 | 1 |
| `appropriations-2021r1-hb5042` | 81 | 39 | 3 |
| `appropriations-2021r1-sb5535` | 2 | 1 | 1 |
| `appropriations-2021s2-sb5561` | 13 | 8 | 8 |
| `appropriations-2022r1-hb5202` | 331 | 148 | 21 |
| `appropriations-2023r1-hb5014` | 1 | 0 | 1 |
| `appropriations-2023r1-hb5019` | 2 | 2 | 5 |
| `appropriations-2023r1-hb5031` | 1 | 0 | 1 |
| `appropriations-2023r1-hb5045` | 105 | 47 | 4 |
| `appropriations-2023r1-hb5049` | 1 | 0 | 1 |
| `appropriations-2023r1-sb5506` | 196 | 81 | 13 |
| `appropriations-2023r1-sb5512` | 2 | 2 | 1 |
| `appropriations-2023r1-sb5532` | 2 | 2 | 1 |
| `appropriations-2024r1-hb5204` | 26 | 21 | 4 |
| `appropriations-2024r1-sb1530` | 3 | 0 | 8 |
| `appropriations-2024r1-sb5701` | 447 | 190 | 14 |
| `appropriations-2024s1-sb5801` | 6 | 4 | 1 |
| `appropriations-2025r1-hb5006` | 135 | 54 | 16 |
| `appropriations-2025r1-hb5012` | 3 | 1 | 2 |
| `appropriations-2025r1-sb5550` | 194 | 83 | 3 |
| `appropriations-2025s1-hb3992` | 8 | 1 | 2 |
| `appropriations-2026r1-hb5204` | 290 | 110 | 7 |

## 6. Sections that restate an earlier Act -- excluded

**15 sections in 7 Enrolled bills** open "Section N, chapter M, Oregon Laws YYYY, is amended to read" and restate that Act's appropriation. The recipient, amount and biennium are the earlier Act's, so this bill is not credited with them: the body is no recipient of the bill and no join rests on the section. The wording is the bill's own.

| appropriation document | section | the section opens | body it names |
|---|---|---|---|
| `appropriations-2018r1-hb5201` | 48 | Section 1, chapter 594, Oregon Laws 2017, is amended to read | Chief Education Office |
| `appropriations-2023r1-hb5045` | 122 | Section 423, chapter 110, Oregon Laws 2022, is amended to read | Oregon Department of Administrative Services |
| `appropriations-2023r1-hb5045` | 64 | Section 359, chapter 110, Oregon Laws 2022, is amended to read | Department of Education |
| `appropriations-2023r1-sb5506` | 319 | Section 423, chapter 110, Oregon Laws 2022, as amended by section 122, chapter 21, Oregon Laws 2023 (Enrolled House Bill 5045), is amended to read | Oregon Department of Administrative Services |
| `appropriations-2024r1-sb5701` | 121a | Section 2, chapter 475, Oregon Laws 2023, is amended to read | Oregon Business Development Department |
| `appropriations-2024r1-sb5701` | 168 | Section 232, chapter 605, Oregon Laws 2023, is amended to read | Water Resources Department |
| `appropriations-2024r1-sb5701` | 483 | Section 87, chapter 605, Oregon Laws 2023, is amended to read | Oregon Department of Administrative Services |
| `appropriations-2024r1-sb5701` | 501 | Section 40, chapter ___, Oregon Laws 2024 (Enrolled House Bill 5204), is amended to read | Emergency Board |
| `appropriations-2025r1-hb5006` | 165 | Section 275, chapter 669, Oregon Laws 2021, is amended to read | Housing and Community Services Department |
| `appropriations-2025r1-sb5550` | 136 | Section 311, chapter 114, Oregon Laws 2024, is amended to read | Higher Education Coordinating Commission |
| `appropriations-2025r1-sb5550` | 137 | Section 312, chapter 114, Oregon Laws 2024, is amended to read | Higher Education Coordinating Commission |
| `appropriations-2025r1-sb5550` | 207 | Section 9, chapter 109, Oregon Laws 2024, is amended to read | Oregon Business Development Department |
| `appropriations-2025r1-sb5550` | 208 | Section 36, chapter 71, Oregon Laws 2024, is amended to read | Oregon Department of Administrative Services |
| `appropriations-2025r1-sb5550` | 209 | Section 479, chapter 114, Oregon Laws 2024, is amended to read | Oregon Department of Administrative Services |
| `appropriations-2026r1-hb5204` | 319 | Section 4, chapter 628, Oregon Laws 2025, is amended to read | Emergency Board |

## 7. Recipient sections that state no biennium -- no join

**2 recipient entries in 2 Enrolled bills.** The sections name the body but state no "biennium beginning/ending" (a continuing appropriation, or a "period" such as "beginning on the effective date of this 2022 Act and ending January 1, 2023"). A join needs the fiscal years the appropriation is for, and this corpus takes them from the section's own biennium, never from the bill's first one, so no join is built from these sections and none of their amounts is printed. A body that the bill also names in a section with a biennium keeps its join, which says so.

| appropriation document | recipient the bill names | sections | amounts stated (not attributed) |
|---|---|---|---|
| `appropriations-2017r1-hb3249` | Oregon Watershed Enhancement Board | 2 | none |
| `appropriations-2022r1-hb5202` | Department of Education | 358, 359, 360 | $99,714,661, $285,339, $50,000,000 |

---

Appropriations whose biennium falls OUTSIDE FY2019–FY2026 are not listed here — they cannot be joined regardless of agency, because the expenditure mirror does not reach those years. See the README's coverage table.
