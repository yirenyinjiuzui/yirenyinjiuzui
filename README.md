![Jianheng Qiao · AI engineering and model evaluation in Hong Kong. A red-sailed junk crosses Victoria Harbour at dusk.](header.svg)

I’m Jianheng, an MSc student in AI at **City University of Hong Kong**. I build tools for reviewing code and testing models. All six demos work in English and Chinese.

## Selected projects

**[Jobwork](https://github.com/yirenyinjiuzui/Jobwork)** · [Run locally](https://github.com/yirenyinjiuzui/Jobwork#try-the-demo)  
I built this Python and SQLite job tracker with Codex. It previews form entries and protects manual edits.

**[Instance Search](https://github.com/yirenyinjiuzui/image-retrieval)** · [Try image retrieval](https://yirenyinjiuzui.github.io/image-retrieval/)  
See how OpenCV reranks 12 scenes for a poster query. The [full study](https://github.com/yirenyinjiuzui/image-retrieval#the-original-study) covered **28,493 images**.

**[BugScope Nexus](https://github.com/yirenyinjiuzui/bugscope-nexus)** · [Replay a code review](https://yirenyinjiuzui.github.io/bugscope-nexus/)  
I used CodeBERT to rank 656 JDT commits for review. Across three runs, **71.7%** of the highest-risk quarter had defect labels on average, versus [50.6% overall](https://github.com/yirenyinjiuzui/bugscope-nexus#if-you-can-review-one-commit-in-four).

**[Plot Atlas](https://github.com/yirenyinjiuzui/visualisation-lab)** · [Explore the charts](https://yirenyinjiuzui.github.io/visualisation-lab/)  
In my K-means study, a 2D projection made [41 of 200 points](https://github.com/yirenyinjiuzui/visualisation-lab#check-the-projection) look closer to a different cluster centre.

## Model evaluation

- **[FLAN-T5](https://github.com/yirenyinjiuzui/flan-t5-evaluation)** · [Compare answers](https://yirenyinjiuzui.github.io/flan-t5-evaluation/) — LoRA gained 22 exact matches, 18 from correctly declining to answer.
- **[Background Shift](https://github.com/yirenyinjiuzui/background-robustness)** · [Compare backgrounds](https://yirenyinjiuzui.github.io/background-robustness/) — Our XAI study paired 4,050 foregrounds with different backgrounds.
- **[SMS Filter Lab](https://github.com/yirenyinjiuzui/sms-classification)** · [Inspect errors](https://yirenyinjiuzui.github.io/sms-classification/) — My filter flagged 1 of 1,199 normal messages in validation.

<details>
<summary>Tests, research notes and offline demos</summary>

- Jobwork matches roles to résumé evidence. See tests for [manual edits](https://github.com/yirenyinjiuzui/Jobwork/blob/1b8e33d7cb1936fc7900aa46b1c9a8cd583bccc1/tests/test_ui.mjs#L531-L569) and [concurrent saves](https://github.com/yirenyinjiuzui/Jobwork/blob/1b8e33d7cb1936fc7900aa46b1c9a8cd583bccc1/tests/test_server.py#L685-L701).
- [Run BugScope locally](https://github.com/yirenyinjiuzui/bugscope-nexus#run-the-demo) to try the FastAPI and Streamlit app.
- [My paired analysis](https://github.com/yirenyinjiuzui/flan-t5-evaluation#explore-the-results) of our team’s FLAN-T5 results on 350 passage questions.
- [Four explanation methods](https://github.com/yirenyinjiuzui/background-robustness#test-the-explanations) from our background study.
- [Compare SMS classifiers](https://github.com/yirenyinjiuzui/sms-classification#explore-the-errors) on the validation set.

Download a ZIP, extract it and open `explore.html` (`demo.html` for Instance Search).

[Instance Search](https://codeload.github.com/yirenyinjiuzui/image-retrieval/zip/refs/heads/main) · [BugScope Nexus](https://codeload.github.com/yirenyinjiuzui/bugscope-nexus/zip/refs/heads/main) · [Plot Atlas](https://codeload.github.com/yirenyinjiuzui/visualisation-lab/zip/refs/heads/main) · [FLAN-T5](https://codeload.github.com/yirenyinjiuzui/flan-t5-evaluation/zip/refs/heads/main) · [Background Shift](https://codeload.github.com/yirenyinjiuzui/background-robustness/zip/refs/heads/main) · [SMS Filter Lab](https://codeload.github.com/yirenyinjiuzui/sms-classification/zip/refs/heads/main)

</details>

## Latest writing

I publish bilingual guides to open-source tools in [High Star News](https://github.com/yirenyinjiuzui/high-star-news).

<!-- recent-reports:start -->
- [2026-12-30](https://github.com/yirenyinjiuzui/high-star-news/blob/main/reports/2026-12-30.md) · Dark Reader, Vimium, SingleFile, Refined GitHub, Bitwarden
- [2026-12-29](https://github.com/yirenyinjiuzui/high-star-news/blob/main/reports/2026-12-29.md) · Hello Algo, Python, The Modern JavaScript Tutorial, Rustlings, Learn Git Branching
- [2026-12-28](https://github.com/yirenyinjiuzui/high-star-news/blob/main/reports/2026-12-28.md) · Lucide, Tabler Icons, Heroicons, Font Awesome Free, Simple Icons
<!-- recent-reports:end -->

[Browse the archive](https://github.com/yirenyinjiuzui/high-star-news) · [中文导读](https://github.com/yirenyinjiuzui/high-star-news/blob/main/README.zh-CN.md)
