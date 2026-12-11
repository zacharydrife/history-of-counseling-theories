<a id="top"></a>

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <img src="assets/header-light.svg" alt="History of Counseling Theories: roots, reach, and current evidence for 21 theories, with a timeline of founding years from 1895 to 2002" width="100%">
</picture>

<br/><br/>

[![Status](https://img.shields.io/badge/status-draft-a855f7?style=flat-square)](#)
[![Quarto](https://img.shields.io/badge/Quarto-paper.qmd-0891b2?style=flat-square&logo=quarto&logoColor=white)](paper.qmd)
[![R](https://img.shields.io/badge/R-analysis-0891b2?style=flat-square&logo=r&logoColor=white)](analysis/)
[![Data refresh](https://img.shields.io/badge/data-GitHub%20Actions-475569?style=flat-square&logo=githubactions&logoColor=white)](.github/workflows/build-data.yml)
[![License](https://img.shields.io/badge/license-MIT%20%2B%20CC%20BY%204.0-475569?style=flat-square)](LICENSE)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0002--1156--7064-A6CE39?style=flat-square&logo=orcid&logoColor=white)](https://orcid.org/0009-0002-1156-7064)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/kpis-dark.svg">
  <img src="assets/kpis-light.svg" alt="9,726 randomized trials of CBT, 5.5 times as many as any other theory. 6 or fewer trials each for Jungian, Adlerian, Gestalt, and Bowen therapy. CBT versus other psychotherapies for depression: g = 0.06, 95% CI 0.00 to 0.12." width="100%">
</picture>
<sub>Trial counts: PubMed (National Library of Medicine, n.d.-b) and ClinicalTrials.gov (National Library of Medicine, n.d.-a), pulled 2026-12-11. Effect size: Cuijpers et al. (2023). Full entries in <a href="#references">References</a>.</sub>

<br/><br/>

<a href="#summary"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav/summary-dark.svg"><img src="assets/nav/summary-light.svg" alt="Summary" height="40"></picture></a>
<a href="#lineage"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav/lineage-dark.svg"><img src="assets/nav/lineage-light.svg" alt="Lineage" height="40"></picture></a>
<a href="#reach"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav/reach-dark.svg"><img src="assets/nav/reach-light.svg" alt="Reach" height="40"></picture></a>
<a href="#evidence"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav/evidence-dark.svg"><img src="assets/nav/evidence-light.svg" alt="Evidence" height="40"></picture></a>
<a href="#why"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav/why-dark.svg"><img src="assets/nav/why-light.svg" alt="Why" height="40"></picture></a>
<a href="#limits"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav/limits-dark.svg"><img src="assets/nav/limits-light.svg" alt="Limits" height="40"></picture></a>
<a href="#reproduce"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav/reproduce-dark.svg"><img src="assets/nav/reproduce-light.svg" alt="Reproduce" height="40"></picture></a>
<a href="#references"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav/references-dark.svg"><img src="assets/nav/references-light.svg" alt="References" height="40"></picture></a>

</div>

<br/>

> [!NOTE]
> This page summarizes [`paper.qmd`](paper.qmd), the full working paper, which is also published as an [interactive study page](https://zacharyrife.com/research/history-of-counseling-theories/). Every number in the charts is read from [`results/`](results/) by [`assets/build.py`](assets/build.py). Every effect size is stored in [`data/literature/`](data/literature/) with the sentence from its source.

## Summary

**The question.** A counselor in training meets more than a century of theory at once, and it is often taught as if every theory stood on equal footing. In the research literature, they do not. This project asks three things: where today's theories came from, which have been studied most and least, and what separated the two groups.

**What the counts show.** In PubMed (National Library of Medicine, n.d.-b) and ClinicalTrials.gov (National Library of Medicine, n.d.-a), CBT has 53,212 indexed publications and 9,726 randomized trials, 5.5 times as many trials as any other theory. At the other end, Jungian, Adlerian, Gestalt, and Bowen family systems therapy have 6 or fewer randomized trials each.

**What separated them.** It was not age. Founding year barely predicts how much a theory was studied (ρ = 0.23). It does predict *how* a theory was studied: newer theories put a larger share of their work into randomized trials (ρ = 0.50). Brief, manualized, problem-focused treatments fit the randomized trial, and after the 1990s they fit the criteria for an empirically supported treatment (Chambless & Hollon, 1998).

**The takeaway.** More research is not the same as better outcomes. Where therapies have been compared head to head, the differences are small: CBT versus other psychotherapies for depression, g = 0.06 (Cuijpers et al., 2023). The quality of the client–counselor alliance predicts outcome across all approaches (r = .28; Flückiger et al., 2018). A theory with little research is untested, not disproven.

<details>
<summary><b>Research questions</b> &nbsp;<code>3 aims</code></summary>
<br/>

| # | Question | Answered by |
| :- | :------- | :---------- |
| 1 | Where did today's counseling theories come from, and which older ideas do they carry forward? | Founding works and lineage |
| 2 | Which theories are most and least studied, and how has that changed? | PubMed and ClinicalTrials.gov counts |
| 3 | What separated the heavily studied theories, and does more research mean better outcomes? | Meta-analyses, common-factors research, history of evidence-based practice |

This is a descriptive study. No hypotheses were registered in advance, and no causal test is attempted.

</details>

<p align="right"><a href="#top"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav/top-dark.svg"><img src="assets/nav/top-light.svg" alt="Back to top" height="32"></picture></a></p>

## Lineage

The family tree starts in Vienna. Breuer and Freud's *Studies on Hysteria* (1895) started the line. Jung and Adler broke away in 1912 (Adler, 1912; Jung, 1912). Rogers (1942) and the Gestalt therapists (Perls et al., 1951) reacted by putting the client's own experience at the center. Wolpe's behavior therapy (Wolpe, 1958) reacted by making treatment measurable. Ellis and Beck, both trained as psychoanalysts, joined the cognitive and behavioral currents into CBT (Beck, 1963; Ellis, 1958), and CBT in turn produced the third wave of the 1990s and 2000s: schema therapy (Young, 1990), DBT (Linehan, 1993), ACT (Hayes et al., 1999), and MBCT (Segal et al., 2002). Other lines started outside psychoanalysis: reality therapy (Glasser, 1965), and the postmodern solution-focused (de Shazer et al., 1986) and narrative (White & Epston, 1990) therapies.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/fig-lineage-dark.svg">
  <img src="assets/fig-lineage-light.svg" alt="Scatter of 21 counseling theories by founding year and PubMed publication count on a log scale, with lines to the theories each drew from. CBT (1963) leads with 53,212 publications. DBT (1993) and ACT (1999) sit above Jungian and Adlerian therapy (1912) and Gestalt therapy (1951). Rank correlation between founding year and publications is 0.23." width="100%">
</picture>

<details>
<summary><b>Founding works</b> &nbsp;<code>21 theories</code></summary>
<br/>

| Year | Theory | Founders | Founding work | Drew from | Source |
| --: | :-- | :-- | :-- | :-- | :-- |
| 1895 | Psychodynamic and psychoanalytic therapy | Sigmund Freud (with Josef Breuer for Studies on Hysteria) | Studien über Hysterie / Studies on Hysteria (Breuer & Freud) | — | Breuer & Freud, 1895 |
| 1912 | Adlerian therapy | Alfred Adler | Über den nervösen Charakter (The Neurotic Constitution); founding of the Society for Individual Psychology | Psychodynamic and psychoanalytic therapy | Adler, 1912 |
| 1912 | Jungian analytical psychology | Carl Gustav Jung | Wandlungen und Symbole der Libido (Psychology of the Unconscious; revised 1952 as Symbols of Transformation) | Psychodynamic and psychoanalytic therapy | Jung, 1912 |
| 1942 | Person-centered therapy | Carl R. Rogers | Counseling and Psychotherapy: Newer Concepts in Practice (nondirective); Client-Centered Therapy: Its Current Practice, Implications, and Theory (1951) | Psychodynamic and psychoanalytic therapy | Rogers, 1942 |
| 1946 | Existential therapy and logotherapy | Viktor E. Frankl (logotherapy); Ludwig Binswanger and Medard Boss (Daseinsanalyse); Rollo May; Irvin Yalom | Ärztliche Seelsorge (The Doctor and the Soul); Ein Psychologe erlebt das Konzentrationslager (Man's Search for Meaning), both 1946 | Psychodynamic and psychoanalytic therapy, Adlerian therapy | Frankl, 1946 |
| 1951 | Gestalt therapy | Fritz Perls, Laura Perls, Paul Goodman (with Ralph Hefferline) | Gestalt Therapy: Excitement and Growth in the Human Personality (Perls, Hefferline & Goodman) | Psychodynamic and psychoanalytic therapy | Perls et al., 1951 |
| 1955 | Rational emotive behavior therapy | Albert Ellis | Rational therapy (began 1955); 'Rational psychotherapy' (1958, J Gen Psychol); Reason and Emotion in Psychotherapy (1962) | Psychodynamic and psychoanalytic therapy | Ellis, 1958 |
| 1958 | Behavior therapy (exposure and behavioral activation) | Joseph Wolpe (systematic desensitization); also B. F. Skinner, Hans Eysenck, Arnold Lazarus; behavioral activation: Peter Lewinsohn, Neil Jacobson | Psychotherapy by Reciprocal Inhibition (Wolpe, 1958, Stanford University Press); precursor paper 1954 | — | Wolpe, 1954, 1958 |
| 1963 | Cognitive behavioral therapy (incl. cognitive therapy) | Aaron T. Beck | Thinking and depression: I. Idiosyncratic content and cognitive distortions (1963 paper); Cognitive Therapy of Depression (Beck, Rush, Shaw & Emery, 1979, Guilford) | Psychodynamic and psychoanalytic therapy, Behavior therapy, Rational emotive behavior therapy | Beck, 1963 |
| 1965 | Reality therapy and choice theory | William Glasser | Reality Therapy: A New Approach to Psychiatry (Harper & Row, 1965); later Choice Theory: A New Psychology of Personal Freedom (1998) | — | Glasser, 1965 |
| 1978 | Bowen family systems therapy | Murray Bowen | Family Therapy in Clinical Practice (Jason Aronson, 1978); key earlier paper: The use of family theory in clinical practice (Comprehensive Psychiatry, 1966) | Psychodynamic and psychoanalytic therapy | Bowen, 1966, 1978 |
| 1983 | Motivational interviewing | William R. Miller; Stephen Rollnick | Motivational interviewing with problem drinkers (Behavioural Psychotherapy, 1983); book: Motivational Interviewing: Preparing People to Change Addictive Behavior (Guilford, 1991) | Person-centered therapy | Miller, 1983 |
| 1984 | Interpersonal psychotherapy | Gerald L. Klerman; Myrna M. Weissman (with Bruce Rounsaville and Eve Chevron) | Interpersonal Psychotherapy of Depression (Basic Books, 1984) | Psychodynamic and psychoanalytic therapy | Klerman et al., 1984 |
| 1986 | Solution-focused brief therapy | Steve de Shazer; Insoo Kim Berg (with colleagues at the Brief Family Therapy Center, Milwaukee) | Brief therapy: Focused solution development (Family Process, 1986); see also de Shazer, Keys to Solution in Brief Therapy (1985) | — | de Shazer et al., 1986 |
| 1988 | Emotion-focused therapy | Leslie S. Greenberg and Susan M. Johnson (EFT for couples); Greenberg, Laura N. Rice and Robert Elliott (individual process-experiential/emotion-focused therapy) | Emotionally Focused Therapy for Couples (Guilford); Facilitating Emotional Change: The Moment-by-Moment Process (Guilford, 1993) | Person-centered therapy, Gestalt therapy | Greenberg & Johnson, 1988 |
| 1989 | EMDR | Francine Shapiro | Eye movement desensitization: A new treatment for post-traumatic stress disorder (J Behav Ther Exp Psychiatry, 1989); also Efficacy of the eye movement desensitization procedure (J Traumatic Stress, 1989) | Behavior therapy | Shapiro, 1989 |
| 1990 | Narrative therapy | Michael White; David Epston | Narrative Means to Therapeutic Ends (Norton, 1990); first published as Literate Means to Therapeutic Ends (Dulwich Centre, Adelaide, 1989) | — | White & Epston, 1990 |
| 1990 | Schema therapy | Jeffrey E. Young | Cognitive Therapy for Personality Disorders: A Schema-Focused Approach (1990, Professional Resource Exchange); Schema Therapy: A Practitioner's Guide (Young, Klosko & Weishaar, 2003) | Cognitive behavioral therapy, Psychodynamic and psychoanalytic therapy, Gestalt therapy | Young, 1990 |
| 1993 | Dialectical behavior therapy | Marsha M. Linehan | Cognitive-Behavioral Treatment of Borderline Personality Disorder (1993, Guilford); first RCT 1991 | Behavior therapy, Cognitive behavioral therapy | Linehan et al., 1991; Linehan, 1993 |
| 1999 | Acceptance and commitment therapy | Steven C. Hayes, Kirk D. Strosahl, Kelly G. Wilson | Acceptance and Commitment Therapy: An Experiential Approach to Behavior Change (1999, Guilford) | Behavior therapy, Cognitive behavioral therapy | Hayes et al., 1999 |
| 2002 | Mindfulness-based cognitive therapy | Zindel V. Segal, J. Mark G. Williams, John D. Teasdale | Mindfulness-Based Cognitive Therapy for Depression: A New Approach to Preventing Relapse (2002, Guilford); first RCT 2000 | Cognitive behavioral therapy | Teasdale et al., 2000; Segal et al., 2002 |

Full APA entries for every source are in [References](#references); the data are in [`results/lineage.csv`](results/lineage.csv).

</details>

<p align="right"><a href="#top"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav/top-dark.svg"><img src="assets/nav/top-light.svg" alt="Back to top" height="32"></picture></a></p>

## Reach

Publication counts measure attention, not effectiveness. They still show how lopsided the literature is (National Library of Medicine, n.d.-a, n.d.-b). CBT's share of everything PubMed indexes nearly tripled after 2000, and the registry shows the same pattern going forward: 6,855 registered studies name CBT, about three times as many as the next theory, motivational interviewing.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/fig-trend-dark.svg">
  <img src="assets/fig-trend-light.svg" alt="Line chart from 1975 to 2024 of publications per 100,000 PubMed records. CBT rises from 74 in 2000 to 210 in 2024. In 2024, behavior therapy, motivational interviewing, ACT, and psychodynamic therapy sit between 15 and 30." width="100%">
</picture>

<details>
<summary><b>Research volume by theory</b> &nbsp;<code>PubMed + ClinicalTrials.gov</code></summary>
<br/>

| Theory | Founded | Publications | RCTs | RCT share | Registered studies | Growth (2015–24 vs 2000–09) | Tier |
| :-- | --: | --: | --: | --: | --: | --: | :-- |
| Cognitive behavioral therapy (incl. cognitive therapy) | 1963 | 53,212 | 9,726 | 18.3% | 6,855 | 3.8× | Most researched |
| Psychodynamic and psychoanalytic therapy | 1895 | 12,147 | 237 | 2% | 92 | 1.5× | Most researched |
| Behavior therapy (exposure and behavioral activation) | 1958 | 8,748 | 1,317 | 15.1% | 1,427 | 3.8× | Most researched |
| Motivational interviewing | 1983 | 6,889 | 1,762 | 25.6% | 2,199 | 6.2× | Most researched |
| Acceptance and commitment therapy | 1999 | 2,901 | 600 | 20.7% | 798 | 33.7× | Most researched |
| Dialectical behavior therapy | 1993 | 1,777 | 245 | 13.8% | 275 | 7.1× | Most researched |
| EMDR | 1989 | 1,486 | 165 | 11.1% | 155 | 5.1× | Most researched |
| Interpersonal psychotherapy | 1984 | 1,194 | 362 | 30.3% | 170 | 1.9× | Middle |
| Mindfulness-based cognitive therapy | 2002 | 1,133 | 288 | 25.4% | 268 | 15.4× | Middle |
| Solution-focused brief therapy | 1986 | 724 | 112 | 15.5% | 80 | 4.3× | Middle |
| Jungian analytical psychology | 1912 | 564 | 3 | 0.5% | 4 | 1.7× | Middle |
| Schema therapy | 1990 | 561 | 68 | 12.1% | 37 | 10.5× | Middle |
| Rational emotive behavior therapy | 1955 | 378 | 81 | 21.4% | 29 | 6.1× | Middle |
| Narrative therapy | 1990 | 349 | 41 | 11.7% | 46 | 7× | Middle |
| Reality therapy and choice theory | 1965 | 336 | 13 | 3.9% | 4 | 3.1× | Least researched |
| Emotion-focused therapy | 1988 | 335 | 43 | 12.8% | 32 | 5.7× | Least researched |
| Person-centered therapy | 1942 | 296 | 38 | 12.8% | 27 | 4.1× | Least researched |
| Existential therapy and logotherapy | 1946 | 293 | 22 | 7.5% | 25 | 2.8× | Least researched |
| Adlerian therapy | 1912 | 128 | 2 | 1.6% | 2 | 1.5× | Least researched |
| Gestalt therapy | 1951 | 115 | 6 | 5.2% | 3 | 3.3× | Least researched |
| Bowen family systems therapy | 1978 | 103 | 1 | 1% | 0 | 3.3× | Least researched |

Sources: PubMed (National Library of Medicine, n.d.-b) and ClinicalTrials.gov (National Library of Medicine, n.d.-a), pulled 2026-12-11. RCT share is randomized trials as a percentage of all indexed publications. Theories are split into thirds by publication count. A record can match more than one theory, so counts overlap and are never summed.

</details>

<p align="right"><a href="#top"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav/top-dark.svg"><img src="assets/nav/top-light.svg" alt="Back to top" height="32"></picture></a></p>

## Evidence

Effect sizes from different meta-analyses answer different questions. A CBT trial against a waitlist and a DBT trial against usual care for self-harm are not on the same scale, and waitlist comparisons make every therapy look stronger. So each estimate is shown with its comparator, and the chart is ordered by founding year, not by size.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/fig-effects-dark.svg">
  <img src="assets/fig-effects-light.svg" alt="Two panels of meta-analytic effect sizes with 95% intervals. Against a control condition, estimates run from 0.28 (DBT, self-harm) to 0.93 (EMDR, PTSD). Against another active therapy, they cluster near zero: CBT 0.06, interpersonal 0.04, motivational interviewing 0.05, EMDR 0.15, REBT 0.26, psychodynamic −0.15. No controlled estimate exists for Jungian, Adlerian, Gestalt, reality, Bowen, or narrative therapy." width="100%">
</picture>

Against control conditions, most well-studied therapies show moderate effects. Against each other, the differences shrink to near zero. Psychodynamic therapy's −0.15 against established treatments fell within the preset margin its authors used to define equivalence (Steinert et al., 2017).

<details>
<summary><b>Headline effects</b> &nbsp;<code>one or two per theory</code></summary>
<br/>

| Theory | Comparison | Estimate | 95% CI | Comparator | Condition | Source |
| :-- | :-- | --: | :-- | :-- | :-- | :-- |
| Acceptance and commitment therapy | vs. control | SMD = 0.59 | 0.38 to 0.81 | control conditions | depression (depressive symptoms) | [Bai et al., 2020](https://doi.org/10.1016/j.jad.2019.09.040) |
| Behavior therapy | vs. control | SMD = 0.67 | 0.54 to 0.8 | control conditions (waitlist, usual care, other controls) | depression (behavioral activation) | [Cuijpers et al., 2026](https://doi.org/10.1016/j.cpr.2026.102783) |
| Cognitive behavioral therapy | vs. control | g = 0.79 | 0.7 to 0.89 | control conditions (care as usual, waitlist, other controls) | depression | [Cuijpers et al., 2023](https://doi.org/10.1002/wps.21069) |
| Cognitive behavioral therapy | vs. active therapy | g = 0.06 | 0 to 0.12 | other psychotherapies | depression | [Cuijpers et al., 2023](https://doi.org/10.1002/wps.21069) |
| Dialectical behavior therapy | vs. control | SMD = 0.28 | 0.07 to 0.48 | treatment as usual | borderline personality disorder | [Storebø et al., 2020](https://doi.org/10.1002/14651858.CD012955.pub2) |
| EMDR | vs. control | g = 0.93 | not reported | control conditions | PTSD (most of 76 trials; PTSD-specific pooled estimate) | [Cuijpers et al., 2020](https://doi.org/10.1080/16506073.2019.1703801) |
| EMDR | vs. active therapy | SMD = 0.15 | −0.17 to 0.54 | trauma-focused CBT | PTSD (treatment begun 3+ months after trauma) | [Simpson et al., 2025](https://doi.org/10.1111/bjop.70005) |
| Emotion-focused therapy | vs. control | g = 0.73 | not reported | control conditions (RCTs; comparator type not detailed in abstract) | couple relationship distress | [Rathgeber et al., 2019](https://doi.org/10.1111/jmft.12336) |
| Existential therapy and logotherapy | vs. control | d = 0.47 | not reported | control conditions | psychopathology (anxiety and depression) | [Vos et al., 2015](https://doi.org/10.1037/a0037167) |
| Interpersonal psychotherapy | vs. control | g = 0.6 | 0.45 to 0.75 | control groups (mixed: waitlist, usual care, etc.) | depression (acute phase) | [Cuijpers et al., 2016](https://doi.org/10.1176/appi.ajp.2015.15091141) |
| Interpersonal psychotherapy | vs. active therapy | d = 0.04 | −0.14 to 0.21 | other psychological treatments | depression | [Cuijpers et al., 2011](https://doi.org/10.1176/appi.ajp.2010.10101411) |
| Jungian analytical psychology | pre-post only | d (pre-post) = 1.31 | not reported | none (uncontrolled pre-post) | mixed outpatient disorders (57% depressive, 47% personality disorders) | [Roesler, 2013](https://doi.org/10.3390/bs3040562) |
| Mindfulness-based cognitive therapy | hazard ratio | HR = 0.69 | 0.58 to 0.82 | all non-MBCT treatments (usual care, antidepressants, cognitive psychological education) | recurrent major depression in full or partial remission | [Kuyken et al., 2016](https://doi.org/10.1001/jamapsychiatry.2016.0076) |
| Motivational interviewing | vs. control | SMD = 0.48 | 0.07 to 0.89 | no intervention | substance use (alcohol, drugs or both) | [Schwenker et al., 2023](https://doi.org/10.1002/14651858.CD008063.pub3) |
| Motivational interviewing | vs. active therapy | SMD = 0.05 | −0.03 to 0.13 | another active intervention | substance use (alcohol, drugs or both) | [Schwenker et al., 2023](https://doi.org/10.1002/14651858.CD008063.pub3) |
| Person-centered therapy | vs. control | g = 0.53 | 0.34 to 0.72 | control conditions (waitlist, care as usual, etc.) | depression | [Cuijpers et al., 2024](https://doi.org/10.1016/j.jad.2024.01.073) |
| Psychodynamic and psychoanalytic therapy | vs. control | d = 0.62 | 0.47 to 0.76 | control conditions | depression | [Wienicke et al., 2023](https://doi.org/10.1016/j.cpr.2023.102269) |
| Psychodynamic and psychoanalytic therapy | vs. active therapy | g = −0.153 | −0.227 to −0.079 | active treatments of established efficacy (mostly CBT; also pharmacotherapy) | mixed common mental disorders (depressive, anxiety, personality, eating, PTSD, substance use) | [Steinert et al., 2017](https://doi.org/10.1176/appi.ajp.2017.17010057) |
| Rational emotive behavior therapy | vs. control | d = 0.88 | 0.67 to 1.01 | waitlist / no treatment | mixed clinical and nonclinical problems | [David et al., 2018](https://doi.org/10.1002/jclp.22514) |
| Rational emotive behavior therapy | vs. active therapy | d = 0.26 | 0.13 to 0.39 | other psychological interventions | mixed clinical and nonclinical problems | [David et al., 2018](https://doi.org/10.1002/jclp.22514) |
| Schema therapy | vs. control | g = 0.359 | not reported | control conditions | personality disorders | [Zhang et al., 2023](https://doi.org/10.1080/08039488.2023.2228304) |
| Solution-focused brief therapy | vs. control | g = 0.58 | not reported | treatment as usual | mixed psychosocial problems | [Vermeulen-Oskam et al., 2024](https://doi.org/10.1016/j.cpr.2024.102512) |

Estimates are oriented so a positive value favors the therapy, and sign flips are recorded in [`data/literature/headline.csv`](data/literature/headline.csv). The one pooled estimate labeled "narrative" (Hu et al., 2024) mixes narrative nursing and narrative medicine with White and Epston's approach, so it is excluded.

</details>

<p align="right"><a href="#top"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav/top-dark.svg"><img src="assets/nav/top-light.svg" alt="Back to top" height="32"></picture></a></p>

## Why

**The trial standard fit some theories better than others.** In 1995 an APA task force listed treatments it judged empirically validated, and in 1998 Chambless and Hollon set the criteria that followed: randomized trials, a treatment manual, a defined population, and replication (Chambless & Hollon, 1998; Chambless & Ollendick, 2001). CBT, behavioral activation, interpersonal psychotherapy, and the third-wave therapies were built, or rebuilt, as time-limited manuals for specific diagnoses. Jungian and long-term psychodynamic therapy aim at personality change over years. Adlerian and Gestalt therapy grew in clinical and training communities, not research programs, and narrative and solution-focused therapy came from a tradition skeptical of diagnosis-based outcome measures.

**Shared factors predict outcome across theories.** Across 295 studies, the therapeutic alliance correlated with outcome at r = .28 (Flückiger et al., 2018), and therapist empathy did the same (r = .28; Elliott et al., 2018). About 5% of the variance in outcomes depends on which therapist a client sees (Johns et al., 2019). The debate over whether some therapies are better is not settled (Baardseth et al., 2013; Tolin, 2010; Wampold et al., 1997), but both sides agree the differences between well-delivered therapies are small next to the difference between therapy and no therapy.

**Practice does not track the literature.** Among clinical psychologists in 2010, a cognitive orientation led at 31%, followed by eclectic or integrative at 22% (Norcross & Karpiak, 2012). In a large multidisciplinary sample, only 2% of therapists reported using a single orientation (Cook et al., 2010).

<p align="right"><a href="#top"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav/top-dark.svg"><img src="assets/nav/top-light.svg" alt="Back to top" height="32"></picture></a></p>

## Limits

- This is a descriptive review by a single author, not a systematic review.
- Searches used titles and abstracts in two databases. They miss books and non-indexed journals, which matters most for the older psychodynamic and humanistic theories, so their counts are a floor.
- Search terms can over- or under-match. Two were fixed after checking: "reality therapy" excludes "virtual reality", and "narrative therapy" is searched as a phrase so narrative exposure therapy is not counted.
- Meta-analyses differ in populations, comparators, outcomes, and risk of bias. Several report no confidence interval in the available text.
- Practitioner surveys mostly sample psychologists. Surveys of licensed professional counselors are few and small.
- With 21 theories, the correlations describe the pattern; they are not tests.

<p align="right"><a href="#top"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav/top-dark.svg"><img src="assets/nav/top-light.svg" alt="Back to top" height="32"></picture></a></p>

## Reproduce

| Folder | Contents |
| :-- | :-- |
| [`data/`](data/README.md) | Search terms, raw counts from PubMed and ClinicalTrials.gov, and the verified literature tables |
| [`analysis/`](analysis/) | `pull_counts.R` (counts), `summarize.R` (results tables), `paper_setup.R` (paper helpers and citation keys), `build_references.py` (bibliography), `build_readme_references.py` (References section of this page) |
| [`results/`](results/) | Tables read by the paper, the graphics, and the [study page](https://zacharyrife.com/research/history-of-counseling-theories/) |
| [`assets/`](assets/) | `build.py` and the light and dark graphics it writes |
| [`paper.qmd`](paper.qmd) | The working paper (Quarto + R) |

```sh
Rscript analysis/pull_counts.R      # or run "Pull counts and build results" in GitHub Actions
Rscript analysis/summarize.R
python3 assets/build.py
quarto render paper.qmd
python3 analysis/build_readme_references.py   # References section below, from references.bib
```

Counts change as the databases grow. The numbers on this page were pulled on 2026-12-11.

<details>
<summary><b>Cite this work</b></summary>
<br/>

Rife, Z. D. (2026). *History of counseling theories: Roots, reach, and current evidence* [Working paper]. GitHub. https://github.com/zacharydrife/history-of-counseling-theories

Citation metadata is in [`CITATION.cff`](CITATION.cff). Code is MIT-licensed; text, figures, and data are CC BY 4.0.

</details>

<p align="right"><a href="#top"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav/top-dark.svg"><img src="assets/nav/top-light.svg" alt="Back to top" height="32"></picture></a></p>

## References

Every source behind a number, a founding work, or a claim on this page and in [`paper.qmd`](paper.qmd), in APA 7 style. The list is generated from [`references.bib`](references.bib) and matches the paper's reference list.

<!-- references:start -->
<!-- Generated by analysis/build_readme_references.py from references.bib. Do not edit by hand. -->

Addis, M. E. (1997). Evaluating the treatment manual as a means of disseminating empirically validated psychotherapies. *Clinical Psychology: Science and Practice*, *4*(1), 1–11. <https://doi.org/10.1111/j.1468-2850.1997.tb00094.x>

Adler, A. (1912). *Über den nervösen Charakter* \[The neurotic constitution\]. J. F. Bergmann.

Amianto, F., Ferrero, A., Pierò, A., Cairo, E., Rocca, G., Simonelli, B., Fassina, S., Abbate-Daga, G., & Fassino, S. (2011). Supervised team management, with or without structured psychotherapy, in heavy users of a mental health service with borderline personality disorder: A two-year follow-up preliminary randomized study. *BMC Psychiatry*, *11*, Article 181. <https://doi.org/10.1186/1471-244x-11-181>

APA Presidential Task Force on Evidence-Based Practice. (2006). Evidence-based practice in psychology. *American Psychologist*, *61*(4), 271–285. <https://doi.org/10.1037/0003-066x.61.4.271>

Baardseth, T. P., Goldberg, S. B., Pace, B. T., Wislocki, A. P., Frost, N. D., Siddiqui, J. R., Lindemann, A. M., Kivlighan, D. M., Laska, K. M., Del Re, A. C., Minami, T., & Wampold, B. E. (2013). Cognitive-behavioral therapy versus other therapies: Redux. *Clinical Psychology Review*, *33*(3), 395–405. <https://doi.org/10.1016/j.cpr.2013.01.004>

Bai, Z., Luo, S., Zhang, L., Wu, S., & Chi, I. (2020). Acceptance and commitment therapy (ACT) to reduce depression: A systematic review and meta-analysis. *Journal of Affective Disorders*, *260*, 728–737. <https://doi.org/10.1016/j.jad.2019.09.040>

Beck, A. T. (1963). Thinking and depression: I. Idiosyncratic content and cognitive distortions. *Archives of General Psychiatry*, *9*(4), 324–333. <https://doi.org/10.1001/archpsyc.1963.01720160014002>

Beutler, L. E. (2002). It isn’t the size, but the fit. *Clinical Psychology: Science and Practice*, *9*(4), 434–438. <https://doi.org/10.1093/clipsy.9.4.434>

Bowen, M. (1966). The use of family theory in clinical practice. *Comprehensive Psychiatry*, *7*(5), 345–374. <https://doi.org/10.1016/s0010-440x(66)80065-2>

Bowen, M. (1978). *Family therapy in clinical practice*. Jason Aronson.

Breuer, J., & Freud, S. (1895). *Studien über Hysterie* \[Studies on hysteria\]. Franz Deuticke.

Calatrava, M., Martins, M. V., Schweer-Collins, M., Duch-Ceballos, C., & Rodríguez-González, M. (2022). Differentiation of self: A scoping review of Bowen family systems theory’s core construct. *Clinical Psychology Review*, *91*, Article 102101. <https://doi.org/10.1016/j.cpr.2021.102101>

Chambless, D. L., & Hollon, S. D. (1998). Defining empirically supported therapies. *Journal of Consulting and Clinical Psychology*, *66*(1), 7–18. <https://doi.org/10.1037/0022-006x.66.1.7>

Chambless, D. L., & Ollendick, T. H. (2001). Empirically supported psychological interventions: Controversies and evidence. *Annual Review of Psychology*, *52*(1), 685–716. <https://doi.org/10.1146/annurev.psych.52.1.685>

Cook, J. M., Biyanova, T., Elhai, J., Schnurr, P. P., & Coyne, J. C. (2010). What do psychotherapists really do in practice? An internet study of over 2,000 practitioners. *Psychotherapy: Theory, Research, Practice, Training*, *47*(2), 260–267. <https://doi.org/10.1037/a0019788>

Cuijpers, P., Ciharova, M., Tong, L., Liu, Y., Sprenger, A. A., Miguel, C., Karyotaki, E., & Harrer, M. (2026). Behavioral activation for depression: A comprehensive systematic review and meta-analysis. *Clinical Psychology Review*, *128*, Article 102783. <https://doi.org/10.1016/j.cpr.2026.102783>

Cuijpers, P., Donker, T., Weissman, M. M., Ravitz, P., & Cristea, I. A. (2016). Interpersonal psychotherapy for mental health problems: A comprehensive meta-analysis. *American Journal of Psychiatry*, *173*(7), 680–687. <https://doi.org/10.1176/appi.ajp.2015.15091141>

Cuijpers, P., Geraedts, A. S., van Oppen, P., Andersson, G., Markowitz, J. C., & van Straten, A. (2011). Interpersonal psychotherapy for depression: A meta-analysis. *American Journal of Psychiatry*, *168*(6), 581–592. <https://doi.org/10.1176/appi.ajp.2010.10101411>

Cuijpers, P., Miguel, C., Ciharova, M., Harrer, M., & Karyotaki, E. (2024). Non-directive supportive therapy for depression: A meta-analytic review. *Journal of Affective Disorders*, *349*, 452–461. <https://doi.org/10.1016/j.jad.2024.01.073>

Cuijpers, P., Miguel, C., Harrer, M., Plessen, C. Y., Ciharova, M., Ebert, D., & Karyotaki, E. (2023). Cognitive behavior therapy vs. control conditions, other psychotherapies, pharmacotherapies and combined treatment for depression: A comprehensive meta-analysis including 409 trials with 52,702 patients. *World Psychiatry*, *22*(1), 105–115. <https://doi.org/10.1002/wps.21069>

Cuijpers, P., van Veen, S. C., Sijbrandij, M., Yoder, W., & Cristea, I. A. (2020). Eye movement desensitization and reprocessing for mental health problems: A systematic review and meta-analysis. *Cognitive Behaviour Therapy*, *49*(3), 165–180. <https://doi.org/10.1080/16506073.2019.1703801>

David, D., Cotet, C., Matu, S., Mogoase, C., & Stefan, S. (2018). 50 years of rational-emotive and cognitive-behavioral therapy: A systematic review and meta-analysis. *Journal of Clinical Psychology*, *74*(3), 304–318. <https://doi.org/10.1002/jclp.22514>

de Shazer, S., Berg, I. K., Lipchik, E., Nunnally, E., Molnar, A., Gingerich, W., & Weiner-Davis, M. (1986). Brief therapy: Focused solution development. *Family Process*, *25*(2), 207–221. <https://doi.org/10.1111/j.1545-5300.1986.00207.x>

Elliott, R., Bohart, A. C., Watson, J. C., & Murphy, D. (2018). Therapist empathy and client outcome: An updated meta-analysis. *Psychotherapy*, *55*(4), 399–410. <https://doi.org/10.1037/pst0000175>

Ellis, A. (1958). Rational psychotherapy. *The Journal of General Psychology*, *59*(1), 35–49. <https://doi.org/10.1080/00221309.1958.9710170>

Flückiger, C., Del Re, A. C., Wampold, B. E., & Horvath, A. O. (2018). The alliance in adult psychotherapy: A meta-analytic synthesis. *Psychotherapy*, *55*(4), 316–340. <https://doi.org/10.1037/pst0000172>

Frankl, V. E. (1946). *Ärztliche Seelsorge* \[The doctor and the soul\]. Franz Deuticke.

Freud, S. (1900). *Die Traumdeutung* \[The interpretation of dreams\]. Franz Deuticke.

Glasser, W. (1965). *Reality therapy: A new approach to psychiatry*. Harper & Row.

Greenberg, L. S., & Johnson, S. M. (1988). *Emotionally focused therapy for couples*. Guilford Press.

Hayes, S. C., Strosahl, K. D., & Wilson, K. G. (1999). *Acceptance and commitment therapy: An experiential approach to behavior change*. Guilford Press.

Hu, G., Han, B., Gains, H., & Jia, Y. (2024). Effectiveness of narrative therapy for depressive symptoms in adults with somatic disorders: A systematic review and meta-analysis. *International Journal of Clinical and Health Psychology*, *24*(4), Article 100520. <https://doi.org/10.1016/j.ijchp.2024.100520>

Johns, R. G., Barkham, M., Kellett, S., & Saxon, D. (2019). A systematic review of therapist effects: A critical narrative update and refinement to review. *Clinical Psychology Review*, *67*, 78–93. <https://doi.org/10.1016/j.cpr.2018.08.004>

Jung, C. G. (1912). *Wandlungen und Symbole der Libido* \[Psychology of the unconscious\]. Franz Deuticke.

Klerman, G. L., Weissman, M. M., Rounsaville, B. J., & Chevron, E. S. (1984). *Interpersonal psychotherapy of depression*. Basic Books.

Kuyken, W., Warren, F. C., Taylor, R. S., Whalley, B., Crane, C., Bondolfi, G., Hayes, R., Huijbers, M., Ma, H., Schweizer, S., Segal, Z., Speckens, A., Teasdale, J. D., Van Heeringen, K., Williams, M., Byford, S., Byng, R., & Dalgleish, T. (2016). Efficacy of mindfulness-based cognitive therapy in prevention of depressive relapse: An individual patient data meta-analysis from randomized trials. *JAMA Psychiatry*, *73*(6), 565–574. <https://doi.org/10.1001/jamapsychiatry.2016.0076>

Linehan, M. M. (1993). *Cognitive-behavioral treatment of borderline personality disorder*. Guilford Press.

Linehan, M. M., Armstrong, H. E., Suarez, A., Allmon, D., & Heard, H. L. (1991). Cognitive-behavioral treatment of chronically parasuicidal borderline patients. *Archives of General Psychiatry*, *48*(12), 1060–1064. <https://doi.org/10.1001/archpsyc.1991.01810360024003>

Miller, W. R. (1983). Motivational interviewing with problem drinkers. *Behavioural Psychotherapy*, *11*(2), 147–172. <https://doi.org/10.1017/S0141347300006583>

National Library of Medicine. (n.d.-a). *ClinicalTrials.gov*. Retrieved December 11, 2026, from <https://clinicaltrials.gov/>

National Library of Medicine. (n.d.-b). *PubMed*. Retrieved December 11, 2026, from <https://pubmed.ncbi.nlm.nih.gov/>

Newhart, S., Pohto, P., & Mullen, P. R. (2021). A survey of demographic, professional, and clinical characteristics of clinicians in university counseling centers. *Journal of College Counseling*, *24*(2), 98–114. <https://doi.org/10.1002/jocc.12179>

Norcross, J. C., & Karpiak, C. P. (2012). Clinical psychologists in the 2010s: 50 years of the APA Division of Clinical Psychology. *Clinical Psychology: Science and Practice*, *19*(1), 1–12. <https://doi.org/10.1111/j.1468-2850.2012.01269.x>

Norcross, J. C., & Rogan, J. D. (2013). Psychologists conducting psychotherapy in 2012: Current practices and historical trends among Division 29 members. *Psychotherapy*, *50*(4), 490–495. <https://doi.org/10.1037/a0033512>

Perls, F., Hefferline, R. F., & Goodman, P. (1951). *Gestalt therapy: Excitement and growth in the human personality*. Julian Press.

Raffagnino, R. (2019). Gestalt therapy effectiveness: A systematic review of empirical evidence. *Open Journal of Social Sciences*, *7*(6), 66–83. <https://doi.org/10.4236/jss.2019.76005>

Rathgeber, M., Bürkner, P.-C., Schiller, E.-M., & Holling, H. (2019). The efficacy of emotionally focused couples therapy and behavioral couples therapy: A meta-analysis. *Journal of Marital and Family Therapy*, *45*(3), 447–463. <https://doi.org/10.1111/jmft.12336>

Roesler, C. (2013). Evidence for the effectiveness of Jungian psychotherapy: A review of empirical studies. *Behavioral Sciences*, *3*(4), 562–575. <https://doi.org/10.3390/bs3040562>

Rogers, C. R. (1942). *Counseling and psychotherapy: Newer concepts in practice*. Houghton Mifflin.

Schwenker, R., Dietrich, C. E., Hirpa, S., Nothacker, M., Smedslund, G., Frese, T., & Unverzagt, S. (2023). Motivational interviewing for substance use reduction. *Cochrane Database of Systematic Reviews*, *2023*(12), Article CD008063. <https://doi.org/10.1002/14651858.cd008063.pub3>

Segal, Z. V., Williams, J. M. G., & Teasdale, J. D. (2002). *Mindfulness-based cognitive therapy for depression: A new approach to preventing relapse*. Guilford Press.

Shapiro, F. (1989). Eye movement desensitization: A new treatment for post-traumatic stress disorder. *Journal of Behavior Therapy and Experimental Psychiatry*, *20*(3), 211–217. <https://doi.org/10.1016/0005-7916(89)90025-6>

Simpson, E., Carroll, C., Sutton, A., Forsyth, J., Rayner, A., Ren, S., Franklin, M., & Wood, E. (2025). Clinical and cost-effectiveness of eye movement desensitization and reprocessing for treatment and prevention of post-traumatic stress disorder in adults: A systematic review and meta-analysis. *British Journal of Psychology*, *116*(4), 1128–1149. <https://doi.org/10.1111/bjop.70005>

Steinert, C., Munder, T., Rabung, S., Hoyer, J., & Leichsenring, F. (2017). Psychodynamic therapy: As efficacious as other empirically supported treatments? A meta-analysis testing equivalence of outcomes. *American Journal of Psychiatry*, *174*(10), 943–953. <https://doi.org/10.1176/appi.ajp.2017.17010057>

Storebø, O. J., Stoffers-Winterling, J. M., Völlm, B. A., Kongerslev, M. T., Mattivi, J. T., Jørgensen, M. S., Faltinsen, E., Todorovac, A., Sales, C. P., Callesen, H. E., Lieb, K., & Simonsen, E. (2020). Psychological therapies for people with borderline personality disorder. *Cochrane Database of Systematic Reviews*, *2020*(5), Article CD012955. <https://doi.org/10.1002/14651858.cd012955.pub2>

Teasdale, J. D., Segal, Z. V., Williams, J. M. G., Ridgeway, V. A., Soulsby, J. M., & Lau, M. A. (2000). Prevention of relapse/recurrence in major depression by mindfulness-based cognitive therapy. *Journal of Consulting and Clinical Psychology*, *68*(4), 615–623. <https://doi.org/10.1037/0022-006x.68.4.615>

Tolin, D. F. (2010). Is cognitive–behavioral therapy more effective than other therapies? *Clinical Psychology Review*, *30*(6), 710–720. <https://doi.org/10.1016/j.cpr.2010.05.003>

Vermeulen-Oskam, E., Franklin, C., van’t Hof, L. P. M., Stams, G. J. J. M., van Vugt, E. S., Assink, M., Veltman, E. J., Froerer, A. S., Staaks, J. P. C., & Zhang, A. (2024). The current evidence of solution-focused brief therapy: A meta-analysis of psychosocial outcomes and moderating factors. *Clinical Psychology Review*, *114*, Article 102512. <https://doi.org/10.1016/j.cpr.2024.102512>

Vos, J., Craig, M., & Cooper, M. (2015). Existential therapies: A meta-analysis of their effects on psychological outcomes. *Journal of Consulting and Clinical Psychology*, *83*(1), 115–128. <https://doi.org/10.1037/a0037167>

Wampold, B. E., Mondin, G. W., Moody, M., Stich, F., Benson, K., & Ahn, H. (1997). A meta-analysis of outcome studies comparing bona fide psychotherapies: Empirically, “all must have prizes.” *Psychological Bulletin*, *122*(3), 203–215. <https://doi.org/10.1037/0033-2909.122.3.203>

White, M., & Epston, D. (1990). *Narrative means to therapeutic ends*. W. W. Norton.

Wienicke, F. J., Beutel, M. E., Zwerenz, R., Brähler, E., Fonagy, P., Luyten, P., Constantinou, M., Barber, J. P., McCarthy, K. S., Solomonov, N., Cooper, P. J., De Pascalis, L., Johansson, R., Andersson, G., Lemma, A., Town, J. M., Abbass, A. A., Ajilchi, B., Connolly Gibbons, M. B., … Driessen, E. (2023). Efficacy and moderators of short-term psychodynamic psychotherapy for depression: A systematic review and meta-analysis of individual participant data. *Clinical Psychology Review*, *101*, Article 102269. <https://doi.org/10.1016/j.cpr.2023.102269>

Wilson, G. T. (1998). Manual-based treatment and clinical practice. *Clinical Psychology: Science and Practice*, *5*(3), 363–375. <https://doi.org/10.1111/j.1468-2850.1998.tb00156.x>

Wolpe, J. (1954). Reciprocal inhibition as the main basis of psychotherapeutic effects. *A.M.A. Archives of Neurology and Psychiatry*, *72*(2), 205–226. <https://doi.org/10.1001/archneurpsyc.1954.02330020073007>

Wolpe, J. (1958). *Psychotherapy by reciprocal inhibition*. Stanford University Press.

Young, J. E. (1990). *Cognitive therapy for personality disorders: A schema-focused approach*. Professional Resource Exchange.

Zhang, K., Hu, X., Ma, L., Xie, Q., Wang, Z., Fan, C., & Li, X. (2023). The efficacy of schema therapy for personality disorders: A systematic review and meta-analysis. *Nordic Journal of Psychiatry*, *77*(7), 641–650. <https://doi.org/10.1080/08039488.2023.2228304>

<!-- references:end -->

<p align="right"><a href="#top"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav/top-dark.svg"><img src="assets/nav/top-light.svg" alt="Back to top" height="32"></picture></a></p>

<div align="center">
<sub>Zachary D. Rife · <a href="https://orcid.org/0009-0002-1156-7064">ORCID 0009-0002-1156-7064</a> · <a href="https://zacharyrife.com">zacharyrife.com</a></sub>
</div>
