![Jianheng Qiao · AI engineering and model evaluation in Hong Kong. Two concurrent saves return HTTP 200 and 409.](header.svg)

I’m Jianheng Qiao, an MSc student in Artificial Intelligence at City University of Hong Kong. I build tools that let people review AI suggestions and measure where models make mistakes.

## Selected work

**[Jobwork](https://github.com/yirenyinjiuzui/Jobwork) · Python, SQLite, JavaScript**  
I built a local application tracker with Codex. It matches job requirements to résumé evidence and previews edits before filling forms. [See how it protects manual edits](https://github.com/yirenyinjiuzui/Jobwork/blob/1b8e33d7cb1936fc7900aa46b1c9a8cd583bccc1/tests/test_ui.mjs#L531-L569) and [handles concurrent saves](https://github.com/yirenyinjiuzui/Jobwork/blob/1b8e33d7cb1936fc7900aa46b1c9a8cd583bccc1/tests/test_server.py#L685-L701).

**[BugScope Nexus](https://github.com/yirenyinjiuzui/bugscope-nexus) · CodeBERT, FastAPI, Streamlit**  
For my capstone I ranked Java commits for review. Across three runs on 656 JDT commits, **71.7%** of the highest-risk quarter had defect labels, versus **50.6%** overall. [Study results](https://github.com/yirenyinjiuzui/bugscope-nexus#if-you-can-review-one-commit-in-four) · [Live replay](https://yirenyinjiuzui.github.io/bugscope-nexus/) · [Run locally](https://github.com/yirenyinjiuzui/bugscope-nexus#run-the-demo)

**[FLAN-T5 Evaluation](https://github.com/yirenyinjiuzui/flan-t5-evaluation) · LoRA, question answering**  
Our team compared three methods on 1,007 questions. My paired analysis shows why LoRA gained 22 exact matches on 350 passage questions. **18 of the 22** came from correctly declining unsupported questions. [See the trade-off](https://github.com/yirenyinjiuzui/flan-t5-evaluation#explore-the-results) · [Live demo](https://yirenyinjiuzui.github.io/flan-t5-evaluation/) · [Download ZIP](https://codeload.github.com/yirenyinjiuzui/flan-t5-evaluation/zip/refs/heads/main)

## More experiments

| Project | What to explore | Demo |
| --- | --- | --- |
| [Instance Search](https://github.com/yirenyinjiuzui/image-retrieval) | See geometric reranking in 12 scenes. [Compare the 28,493-image study](https://github.com/yirenyinjiuzui/image-retrieval#the-original-study). | [Live](https://yirenyinjiuzui.github.io/image-retrieval/) · [ZIP](https://codeload.github.com/yirenyinjiuzui/image-retrieval/zip/refs/heads/main) |
| [Plot Atlas](https://github.com/yirenyinjiuzui/visualisation-lab) | [Why 41 of 200 points](https://github.com/yirenyinjiuzui/visualisation-lab#check-the-projection) look closer to a different centre after projection. | [Live](https://yirenyinjiuzui.github.io/visualisation-lab/) · [ZIP](https://codeload.github.com/yirenyinjiuzui/visualisation-lab/zip/refs/heads/main) |
| [Background Shift](https://github.com/yirenyinjiuzui/background-robustness) | Our team changed backgrounds for 4,050 foregrounds. [Compare four explanation methods](https://github.com/yirenyinjiuzui/background-robustness#test-the-explanations). | [Live](https://yirenyinjiuzui.github.io/background-robustness/) · [ZIP](https://codeload.github.com/yirenyinjiuzui/background-robustness/zip/refs/heads/main) |
| [SMS Filter Lab](https://github.com/yirenyinjiuzui/sms-classification) | [Inspect validation errors](https://github.com/yirenyinjiuzui/sms-classification#explore-the-errors) behind 278 warnings on 294 unwanted texts and one false alarm. | [Live](https://yirenyinjiuzui.github.io/sms-classification/) · [ZIP](https://codeload.github.com/yirenyinjiuzui/sms-classification/zip/refs/heads/main) |

For offline use, extract a ZIP and open `explore.html` (or `demo.html` for Instance Search). All six viewers support English and Chinese.

## [High Star News](https://github.com/yirenyinjiuzui/high-star-news)

I write short guides in English and Chinese to help people choose open-source tools.

<!-- recent-reports:start -->
- [2026-12-20](https://github.com/yirenyinjiuzui/high-star-news/blob/main/reports/2026-12-20.md) · AnythingLLM, RAGFlow, Dify, LlamaIndex, Ragas
- [2026-12-19](https://github.com/yirenyinjiuzui/high-star-news/blob/main/reports/2026-12-19.md) · scrcpy, Deskflow, RustDesk, Sunshine, Moonlight PC
- [2026-12-16](https://github.com/yirenyinjiuzui/high-star-news/blob/main/reports/2026-12-16.md) · pnpm, Vite, Zod, ESLint, Prettier
<!-- recent-reports:end -->

[Browse the archive](https://github.com/yirenyinjiuzui/high-star-news) · [中文导读](https://github.com/yirenyinjiuzui/high-star-news/blob/main/README.zh-CN.md)
