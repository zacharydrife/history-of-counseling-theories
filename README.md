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

<br/><br/>

<a href="#summary"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav/summary-dark.svg"><img src="assets/nav/summary-light.svg" alt="Summary" height="40"></picture></a>
<a href="#lineage"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav/lineage-dark.svg"><img src="assets/nav/lineage-light.svg" alt="Lineage" height="40"></picture></a>
<a href="#reach"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav/reach-dark.svg"><img src="assets/nav/reach-light.svg" alt="Reach" height="40"></picture></a>
<a href="#evidence"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav/evidence-dark.svg"><img src="assets/nav/evidence-light.svg" alt="Evidence" height="40"></picture></a>
<a href="#why"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav/why-dark.svg"><img src="assets/nav/why-light.svg" alt="Why" height="40"></picture></a>
<a href="#limits"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav/limits-dark.svg"><img src="assets/nav/limits-light.svg" alt="Limits" height="40"></picture></a>
<a href="#reproduce"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav/reproduce-dark.svg"><img src="assets/nav/reproduce-light.svg" alt="Reproduce" height="40"></picture></a>

</div>

<br/>

> [!NOTE]
> This page summarizes [`paper.qmd`](paper.qmd), the full working paper, which is also published as an [interactive study page](https://zacharyrife.com/research/history-of-counseling-theories/). Every number in the charts is read from [`results/`](results/) by [`assets/build.py`](assets/build.py). Every effect size is stored in [`data/literature/`](data/literature/) with the sentence from its source.

## Summary

**The question.** A counselor in training meets more than a century of theory at once, and it is often taught as if every theory stood on equal footing. In the research literature, they do not. This project asks three things: where today's theories came from, which have been studied most and least, and what separated the two groups.

**What the counts show.** CBT has 53,212 indexed publications and 9,726 randomized trials, 5.5 times as many trials as any other theory. At the other end, Jungian, Adlerian, Gestalt, and Bowen family systems therapy have 6 or fewer randomized trials each.

**What separated them.** It was not age. Founding year barely predicts how much a theory was studied (ρ = 0.23). It does predict *how* a theory was studied: newer theories put a larger share of their work into randomized trials (ρ = 0.50). Brief, manualized, problem-focused treatments fit the randomized trial, and after the 1990s they fit the criteria for an empirically supported treatment.

**The takeaway.** More research is not the same as better outcomes. Where therapies have been compared head to head, the differences are small: CBT versus other psychotherapies for depression, g = 0.06. The quality of the client–counselor alliance predicts outcome across all approaches (r = .28). A theory with little research is untested, not disproven.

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

The family tree starts in Vienna. Breuer and Freud's *Studies on Hysteria* (1895) started the line. Jung and Adler broke away in 1912. Rogers (1942) and the Gestalt therapists (1951) reacted by putting the client's own experience at the center. Wolpe's behavior therapy (1958) reacted by making treatment measurable. Ellis and Beck, both trained as psychoanalysts, joined the cognitive and behavioral currents into CBT, and CBT in turn produced the third wave of the 1990s and 2000s: schema therapy, DBT, ACT, and MBCT. Other lines started outside psychoanalysis: reality therapy, and the postmodern solution-focused and narrative therapies.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/fig-lineage-dark.svg">
  <img src="assets/fig-lineage-light.svg" alt="Scatter of 21 counseling theories by founding year and PubMed publication count on a log scale, with lines to the theories each drew from. CBT (1963) leads with 53,212 publications. DBT (1993) and ACT (1999) sit above Jungian and Adlerian therapy (1912) and Gestalt therapy (1951). Rank correlation between founding year and publications is 0.23." width="100%">
</picture>

<details>
<summary><b>Founding works</b> &nbsp;<code>21 theories</code></summary>
<br/>

| Year | Theory | Founders | Founding work | Drew from |
| --: | :-- | :-- | :-- | :-- |
| 1895 | Psychodynamic and psychoanalytic therapy | Sigmund Freud (with Josef Breuer for Studies on Hysteria) | Studien über Hysterie / Studies on Hysteria (Breuer & Freud) | — |
| 1912 | Adlerian therapy | Alfred Adler | Über den nervösen Charakter (The Neurotic Constitution); founding of the Society for Individual Psychology | Psychodynamic and psychoanalytic therapy |
| 1912 | Jungian analytical psychology | Carl Gustav Jung | Wandlungen und Symbole der Libido (Psychology of the Unconscious; revised 1952 as Symbols of Transformation) | Psychodynamic and psychoanalytic therapy |
| 1942 | Person-centered therapy | Carl R. Rogers | Counseling and Psychotherapy: Newer Concepts in Practice (nondirective); Client-Centered Therapy: Its Current Practice, Implications, and Theory (1951) | Psychodynamic and psychoanalytic therapy |
| 1946 | Existential therapy and logotherapy | Viktor E. Frankl (logotherapy); Ludwig Binswanger and Medard Boss (Daseinsanalyse); Rollo May; Irvin Yalom | Ärztliche Seelsorge (The Doctor and the Soul); Ein Psychologe erlebt das Konzentrationslager (Man's Search for Meaning), both 1946 | Psychodynamic and psychoanalytic therapy, Adlerian therapy |
| 1951 | Gestalt therapy | Fritz Perls, Laura Perls, Paul Goodman (with Ralph Hefferline) | Gestalt Therapy: Excitement and Growth in the Human Personality (Perls, Hefferline & Goodman) | Psychodynamic and psychoanalytic therapy |
| 1955 | Rational emotive behavior therapy | Albert Ellis | Rational therapy (began 1955); 'Rational psychotherapy' (1958, J Gen Psychol); Reason and Emotion in Psychotherapy (1962) | Psychodynamic and psychoanalytic therapy |
| 1958 | Behavior therapy (exposure and behavioral activation) | Joseph Wolpe (systematic desensitization); also B. F. Skinner, Hans Eysenck, Arnold Lazarus; behavioral activation: Peter Lewinsohn, Neil Jacobson | Psychotherapy by Reciprocal Inhibition (Wolpe, 1958, Stanford University Press); precursor paper 1954 | — |
| 1963 | Cognitive behavioral therapy (incl. cognitive therapy) | Aaron T. Beck | Thinking and depression: I. Idiosyncratic content and cognitive distortions (1963 paper); Cognitive Therapy of Depression (Beck, Rush, Shaw & Emery, 1979, Guilford) | Psychodynamic and psychoanalytic therapy, Behavior therapy, Rational emotive behavior therapy |
| 1965 | Reality therapy and choice theory | William Glasser | Reality Therapy: A New Approach to Psychiatry (Harper & Row, 1965); later Choice Theory: A New Psychology of Personal Freedom (1998) | — |
| 1978 | Bowen family systems therapy | Murray Bowen | Family Therapy in Clinical Practice (Jason Aronson, 1978); key earlier paper: The use of family theory in clinical practice (Comprehensive Psychiatry, 1966) | Psychodynamic and psychoanalytic therapy |
| 1983 | Motivational interviewing | William R. Miller; Stephen Rollnick | Motivational interviewing with problem drinkers (Behavioural Psychotherapy, 1983); book: Motivational Interviewing: Preparing People to Change Addictive Behavior (Guilford, 1991) | Person-centered therapy |
| 1984 | Interpersonal psychotherapy | Gerald L. Klerman; Myrna M. Weissman (with Bruce Rounsaville and Eve Chevron) | Interpersonal Psychotherapy of Depression (Basic Books, 1984) | Psychodynamic and psychoanalytic therapy |
| 1986 | Solution-focused brief therapy | Steve de Shazer; Insoo Kim Berg (with colleagues at the Brief Family Therapy Center, Milwaukee) | Brief therapy: Focused solution development (Family Process, 1986); see also de Shazer, Keys to Solution in Brief Therapy (1985) | — |
| 1988 | Emotion-focused therapy | Leslie S. Greenberg and Susan M. Johnson (EFT for couples); Greenberg, Laura N. Rice and Robert Elliott (individual process-experiential/emotion-focused therapy) | Emotionally Focused Therapy for Couples (Guilford); Facilitating Emotional Change: The Moment-by-Moment Process (Guilford, 1993) | Person-centered therapy, Gestalt therapy |
| 1989 | EMDR | Francine Shapiro | Eye movement desensitization: A new treatment for post-traumatic stress disorder (J Behav Ther Exp Psychiatry, 1989); also Efficacy of the eye movement desensitization procedure (J Traumatic Stress, 1989) | Behavior therapy |
| 1990 | Narrative therapy | Michael White; David Epston | Narrative Means to Therapeutic Ends (Norton, 1990); first published as Literate Means to Therapeutic Ends (Dulwich Centre, Adelaide, 1989) | — |
| 1990 | Schema therapy | Jeffrey E. Young | Cognitive Therapy for Personality Disorders: A Schema-Focused Approach (1990, Professional Resource Exchange); Schema Therapy: A Practitioner's Guide (Young, Klosko & Weishaar, 2003) | Cognitive behavioral therapy, Psychodynamic and psychoanalytic therapy, Gestalt therapy |
| 1993 | Dialectical behavior therapy | Marsha M. Linehan | Cognitive-Behavioral Treatment of Borderline Personality Disorder (1993, Guilford); first RCT 1991 | Behavior therapy, Cognitive behavioral therapy |
| 1999 | Acceptance and commitment therapy | Steven C. Hayes, Kirk D. Strosahl, Kelly G. Wilson | Acceptance and Commitment Therapy: An Experiential Approach to Behavior Change (1999, Guilford) | Behavior therapy, Cognitive behavioral therapy |
| 2002 | Mindfulness-based cognitive therapy | Zindel V. Segal, J. Mark G. Williams, John D. Teasdale | Mindfulness-Based Cognitive Therapy for Depression: A New Approach to Preventing Relapse (2002, Guilford); first RCT 2000 | Cognitive behavioral therapy |

Full citations are in [`results/lineage.csv`](results/lineage.csv) and [`references.bib`](references.bib).

</details>

<p align="right"><a href="#top"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav/top-dark.svg"><img src="assets/nav/top-light.svg" alt="Back to top" height="32"></picture></a></p>

## Reach

Publication counts measure attention, not effectiveness. They still show how lopsided the literature is. CBT's share of everything PubMed indexes nearly tripled after 2000, and the registry shows the same pattern going forward: 6,855 registered studies name CBT, about three times as many as the next theory, motivational interviewing.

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

RCT share is randomized trials as a percentage of all indexed publications. Theories are split into thirds by publication count. A record can match more than one theory, so counts overlap and are never summed.

</details>

<p align="right"><a href="#top"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav/top-dark.svg"><img src="assets/nav/top-light.svg" alt="Back to top" height="32"></picture></a></p>

## Evidence

Effect sizes from different meta-analyses answer different questions. A CBT trial against a waitlist and a DBT trial against usual care for self-harm are not on the same scale, and waitlist comparisons make every therapy look stronger. So each estimate is shown with its comparator, and the chart is ordered by founding year, not by size.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/fig-effects-dark.svg">
  <img src="assets/fig-effects-light.svg" alt="Two panels of meta-analytic effect sizes with 95% intervals. Against a control condition, estimates run from 0.28 (DBT, self-harm) to 0.93 (EMDR, PTSD). Against another active therapy, they cluster near zero: CBT 0.06, interpersonal 0.04, motivational interviewing 0.05, EMDR 0.15, REBT 0.26, psychodynamic −0.15. No controlled estimate exists for Jungian, Adlerian, Gestalt, reality, Bowen, or narrative therapy." width="100%">
</picture>

Against control conditions, most well-studied therapies show moderate effects. Against each other, the differences shrink to near zero. Psychodynamic therapy's −0.15 against established treatments fell within the preset margin its authors used to define equivalence.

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

Estimates are oriented so a positive value favors the therapy, and sign flips are recorded in [`data/literature/headline.csv`](data/literature/headline.csv). The one pooled estimate labeled "narrative" mixes narrative nursing and narrative medicine with White and Epston's approach, so it is excluded.

</details>

<p align="right"><a href="#top"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav/top-dark.svg"><img src="assets/nav/top-light.svg" alt="Back to top" height="32"></picture></a></p>

## Why

**The trial standard fit some theories better than others.** In 1995 an APA task force listed treatments it judged empirically validated. In 1998 Chambless and Hollon set the criteria that followed: randomized trials, a treatment manual, a defined population, and replication. CBT, behavioral activation, interpersonal psychotherapy, and the third-wave therapies were built, or rebuilt, as time-limited manuals for specific diagnoses. Jungian and long-term psychodynamic therapy aim at personality change over years. Adlerian and Gestalt therapy grew in clinical and training communities, not research programs, and narrative and solution-focused therapy came from a tradition skeptical of diagnosis-based outcome measures.

**Shared factors predict outcome across theories.** Across 295 studies, the therapeutic alliance correlated with outcome at r = .28, and therapist empathy did the same (r = .28). About 5% of the variance in outcomes depends on which therapist a client sees. The debate over whether some therapies are better is not settled, but both sides agree the differences between well-delivered therapies are small next to the difference between therapy and no therapy.

**Practice does not track the literature.** Among clinical psychologists in 2010, a cognitive orientation led at 31%, followed by eclectic or integrative at 22%. In a large multidisciplinary sample, only 2% of therapists reported using a single orientation.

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
| [`analysis/`](analysis/) | `pull_counts.R` (counts), `summarize.R` (results tables), `paper_setup.R` (paper helpers), `build_references.py` (bibliography) |
| [`results/`](results/) | Tables read by the paper, the graphics, and the [study page](https://zacharyrife.com/research/history-of-counseling-theories/) |
| [`assets/`](assets/) | `build.py` and the light and dark graphics it writes |
| [`paper.qmd`](paper.qmd) | The working paper (Quarto + R) |

```sh
Rscript analysis/pull_counts.R      # or run "Pull counts and build results" in GitHub Actions
Rscript analysis/summarize.R
python3 assets/build.py
quarto render paper.qmd
```

Counts change as the databases grow. The numbers on this page were pulled on 2026-12-11.

<details>
<summary><b>Cite this work</b></summary>
<br/>

Rife, Z. D. (2026). *History of counseling theories: Roots, reach, and current evidence* [Working paper]. GitHub. https://github.com/zacharydrife/history-of-counseling-theories

Citation metadata is in [`CITATION.cff`](CITATION.cff). Code is MIT-licensed; text, figures, and data are CC BY 4.0.

</details>

<p align="right"><a href="#top"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav/top-dark.svg"><img src="assets/nav/top-light.svg" alt="Back to top" height="32"></picture></a></p>

<div align="center">
<sub>Zachary D. Rife · <a href="https://orcid.org/0009-0002-1156-7064">ORCID 0009-0002-1156-7064</a> · <a href="https://zacharyrife.com">zacharyrife.com</a></sub>
</div>
