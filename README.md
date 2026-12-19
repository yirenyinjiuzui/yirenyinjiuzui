![Jianheng Qiao · AI engineering and model evaluation in Hong Kong. Two concurrent saves return HTTP 200 and 409.](header.svg)

I’m an MSc student in Artificial Intelligence at City University of Hong Kong. I build tools for reviewing AI suggestions and test how well models flag risky code.

### [Jobwork](https://github.com/yirenyinjiuzui/Jobwork) · Local application tracker

What if two tabs save the same profile revision? One save succeeds (200) and the other returns a conflict (409). I built Jobwork with Codex using Python, SQLite and JavaScript.

[Concurrent save test](https://github.com/yirenyinjiuzui/Jobwork/blob/1b8e33d7cb1936fc7900aa46b1c9a8cd583bccc1/tests/test_server.py#L685-L701) · [Manual edit protection](https://github.com/yirenyinjiuzui/Jobwork/blob/1b8e33d7cb1936fc7900aa46b1c9a8cd583bccc1/tests/test_ui.mjs#L531-L569) · [Agent review rules](https://github.com/yirenyinjiuzui/Jobwork/blob/1b8e33d7cb1936fc7900aa46b1c9a8cd583bccc1/skills/job-workbench-review/SKILL.md)

### [BugScope Nexus](https://github.com/yirenyinjiuzui/bugscope-nexus) · Java defect prediction

For my undergraduate capstone, I built a bilingual FastAPI and Streamlit app that scores Java commits for review. In three separate offline runs on 656 JDT commits, **71.7%** of the highest-risk quarter carried defect labels, compared with **50.6%** overall.

[Run the demo](https://github.com/yirenyinjiuzui/bugscope-nexus#run-the-demo) · [Experiment results](https://github.com/yirenyinjiuzui/bugscope-nexus#if-you-can-review-one-commit-in-four) · [Check the numbers](https://github.com/yirenyinjiuzui/bugscope-nexus#check-the-numbers)

### [Instance Search](https://github.com/yirenyinjiuzui/image-retrieval) · Image retrieval

Can you find two specific posters in the same scene? I built a bilingual demo that shows how geometric matching changes the ranking. In a separate study of **28,493 images**, I compared RootSIFT–VLAD with DINOv2 and checked that refining boxes with MobileSAM preserved all 50 top-ten lists.

[Try the offline demo](https://github.com/yirenyinjiuzui/image-retrieval#try-the-demo) · [How ranking works](https://github.com/yirenyinjiuzui/image-retrieval#how-ranking-works) · [Study results](https://github.com/yirenyinjiuzui/image-retrieval#the-original-study)

### [FLAN-T5 Evaluation](https://github.com/yirenyinjiuzui/flan-t5-evaluation) · Question answering

When should a model decline to answer? Our three-person team compared zero-shot, one-shot and LoRA on **1,007 questions**. On 350 passage questions, LoRA gained 22 exact matches over zero-shot. Correct declines accounted for 18 of that gain, but the model also declined 19 more answerable questions.

[Explore paired results](https://github.com/yirenyinjiuzui/flan-t5-evaluation#explore-the-results) · [Compare tasks](https://github.com/yirenyinjiuzui/flan-t5-evaluation#three-tasks-one-test-set) · [Score your predictions](https://github.com/yirenyinjiuzui/flan-t5-evaluation#score-your-own-predictions)

### [Background Shift](https://github.com/yirenyinjiuzui/background-robustness) · Explainable AI

Do classifiers recognize the object or its surroundings? Our two-person study kept **4,050 foregrounds** fixed and changed the backgrounds. Accuracy fell by **4.72 percentage points** for ResNet-50 and **6.25** for ConvNeXt-Tiny. We also tested how well four explanation methods identified regions that affected each prediction.

[Explore the pairs](https://github.com/yirenyinjiuzui/background-robustness#try-the-viewer) · [Test the explanations](https://github.com/yirenyinjiuzui/background-robustness#test-the-explanations) · [Reproduce the results](https://github.com/yirenyinjiuzui/background-robustness#reproduce-the-numbers)

### [SMS Filter Lab](https://github.com/yirenyinjiuzui/sms-classification) · Text classification

How often would a filter flag a normal message? I compared 16 configurations for normal, spam and phishing texts. On **1,493 validation messages**, my two-SVM ensemble caught **278 of 294** unwanted texts with **one false alarm**. Of those 278 warnings, 27 identified the wrong subtype.

[Explore the errors](https://github.com/yirenyinjiuzui/sms-classification#explore-the-errors) · [Compare models](https://github.com/yirenyinjiuzui/sms-classification#compare-models) · [Reproduce the results](https://github.com/yirenyinjiuzui/sms-classification#reproduce-the-results)

### [Plot Atlas](https://github.com/yirenyinjiuzui/visualisation-lab) · Data visualisation

Can you trust the distances on a scatter plot? I wrote 19 plotting scripts for a team project and revisited its K-means example. Projecting seven indicators onto two dimensions preserved **34.19% of the variance**. For **41 of 200 points**, a different cluster centre appeared closest.

[Explore the charts](https://github.com/yirenyinjiuzui/visualisation-lab#explore-the-charts) · [Check the projection](https://github.com/yirenyinjiuzui/visualisation-lab#check-the-projection) · [Rebuild the viewer](https://github.com/yirenyinjiuzui/visualisation-lab#rebuild-the-viewer)

### [High Star News](https://github.com/yirenyinjiuzui/high-star-news) · Open-source guides

I write short guides in English and Chinese about which tools to try and how to get started. Here are the three latest editions.

<!-- recent-reports:start -->
- [2026-12-19](https://github.com/yirenyinjiuzui/high-star-news/blob/main/reports/2026-12-19.md) · scrcpy, Deskflow, RustDesk, Sunshine, Moonlight PC
- [2026-12-16](https://github.com/yirenyinjiuzui/high-star-news/blob/main/reports/2026-12-16.md) · pnpm, Vite, Zod, ESLint, Prettier
- [2026-12-15](https://github.com/yirenyinjiuzui/high-star-news/blob/main/reports/2026-12-15.md) · SumatraPDF, PDF.js, pdfplumber, PyMuPDF, pdfmake
<!-- recent-reports:end -->

[Browse the archive](https://github.com/yirenyinjiuzui/high-star-news) · [中文导读](https://github.com/yirenyinjiuzui/high-star-news/blob/main/README.zh-CN.md)
