---
title: "LLM Engineer’s Handbook"
description: "A digest of the LLM Engineer’s Handbook by Paul Iusztin and Maxime Labonne: the gist, 13 takeaways, all 11 chapters, the three-pipeline design, an action plan and a critical view."
date: 2026-12-31T06:01:00Z
summary: "A notebook demo is not a product, so build one complete system, from collecting data to monitoring live answers, and keep its parts separate."
---

## At a glance

| Item | Details |
| --- | --- |
| **Genre** | Technical project guide, intermediate to advanced level |
| **Core theme** | Taking one language model application from raw data to a monitored service in the cloud |
| **Who should read it** | Engineers who know Python and the basics of AI, and want to see a whole system |
| **Edition covered** | First edition, October 2024 |

**Why this book.** It was in all three of the 2026 reading lists checked for this digest. It is the one that shows how data, training, search, deployment and monitoring fit together.

**How to read this digest.** The gist, takeaways, chapters and models paraphrase the authors’ ideas. Every **practical example** and **action step** is this digest’s own unless marked *from the book*. “Use it at work” and the action plan are this digest’s suggestions, and the critical view is independent evaluation.

The digest was built from the published contents page, the book’s [public code](https://github.com/PacktPublishing/LLM-Engineers-Handbook), reviews and general knowledge of the book. The full text was not consulted. Details marked *from the code* were read from that repository.

## The gist

The book follows one project from beginning to end. You build an **LLM Twin**, a writing assistant that learns to sound like you from your own articles, posts and code.

The project is an excuse to answer a serious question: how do you turn an experiment into a system that other people can depend on?

The central answer is **separation**. One pipeline collects and prepares data. Another trains the model. A third answers requests. They meet only at two shared places: a store for prepared data and a registry for finished models. Each part can then be changed, scaled or repaired without breaking the others.

Along the way you build each layer. You collect documents, clean and cut them, and store them for search. You create training examples, fine-tune an open model, and adjust its style with preferences. You evaluate it, make it faster, deploy it on AWS and watch how it behaves.

The tools are specific and will age. The structure is the real lesson: **data in one place, models in another, everything versioned, and every answer traceable**.

## Key takeaways

The first four are about design, the next three about search and data, then three about training and evaluation, and three about running the system.

### Build one complete system

- **Key insight:** You learn more from **one full product** than from ten notebooks.
- **Explanation:** *From the book:* the LLM Twin is limited on purpose, to suit a small team with limited money. The authors define a first version before they choose any tools.
- **Why it matters:** The difficult parts of AI work are often between the steps, and notebooks hide those.
- **Practical example:** Your model is good, but new documents never reach it because nobody built the update job. You find that only when you build the whole path.
- **Action step:** Describe your project in five lines: who uses it, what goes in, what comes out, what the first version leaves out, and how you will know it works.

### Split the work into three pipelines

- **Key insight:** Separate **features, training and inference**. This is called the FTI design.
- **Explanation:** The feature pipeline prepares data. The training pipeline produces a model. The inference pipeline answers requests. The authors [credit Jim Dowling of Hopsworks](https://decodingml.substack.com/p/building-ml-systems-the-right-way) with the pattern.
- **Why it matters:** Each has different needs. Training wants powerful hardware for a few hours. Answering wants steady, fast service all day.
- **Practical example:** You change how documents are cleaned. Only the first pipeline runs again, and the live service does not notice.
- **Action step:** Draw your system and colour each box by pipeline. A box with two colours probably needs to be split.

### Agree on the meeting points

- **Key insight:** Pipelines should connect through **stores**, not through each other’s code.
- **Explanation:** A **feature store** holds prepared data. A **model registry** holds finished models. Both keep versions, so you always know which data made which model.
- **Why it matters:** When quality drops, you can return to the last good version in minutes.
- **Practical example:** Tuesday’s model is worse. The registry shows it used a dataset with 2,000 duplicates. You switch back and fix the data.
- **Action step:** For your current model or prompt, write down the exact data and version behind it. If you cannot, start recording that first.

### Keep raw data raw

- **Key insight:** **Save the original** before you clean it.
- **Explanation:** *From the book:* crawlers collect articles, posts and code into a document database. Cleaning, cutting and embedding happen later, in a separate pipeline. A small dispatcher sends each kind of source to the right crawler.
- **Why it matters:** Your ideas about cleaning will change. You do not want to collect everything again.
- **Practical example:** You removed all code samples from the articles, then discover that users ask about code. The originals are still there.
- **Action step:** Make a folder or table called “raw” that nothing is allowed to edit.

### Treat search as a data problem

- **Key insight:** Good answers from documents begin with **careful preparation**, long before a question arrives.
- **Explanation:** Documents are cleaned, cut into chunks, embedded and loaded. *From the code:* articles, posts and repositories are handled separately, because a good chunk of code is not a good chunk of prose.
- **Why it matters:** Teams tune prompts for weeks when the right passage was never stored properly.
- **Practical example:** Your price tables were cut in half, so the model quotes the wrong column. You keep each table whole and the error disappears.
- **Action step:** Open 20 random chunks from your system. Count how many make sense on their own.

### Improve the question, then the results

- **Key insight:** Advanced retrieval works **before, during and after** the search.
- **Explanation:** *From the code:* the question is first expanded into several versions, and the author’s name is taken from it to use as a filter. The searches run in parallel. A second model then reranks what came back and keeps the best.
- **Why it matters:** People ask short, vague questions. A little work around the search repairs much of that.
- **Practical example:** “Paul’s advice on testing” becomes a filter on Paul, plus three wordings of the question about testing.
- **Action step:** Take five failed searches. Rewrite each question three ways and see whether any version finds the answer.

### Create the examples you do not have

- **Key insight:** You can **generate** training examples from your own documents, as long as you check them.
- **Explanation:** A strong model reads a passage and writes an instruction that the passage would answer. You then remove duplicates, poor examples and anything that also appears in your tests.
- **Why it matters:** Most teams have plenty of text and hardly any instruction and answer pairs.
- **Practical example:** Fifty internal guides become 600 question and answer pairs. You read 100 of them and discard a third.
- **Action step:** Generate 20 pairs from one document. Score each for accuracy and usefulness before you make more.

### Fine-tune for a reason, and lightly

- **Key insight:** Try **prompting first**. If you must train, use a small add-on.
- **Explanation:** The book compares full fine-tuning, LoRA and QLoRA. *From the code:* its own project trains LoRA add-ons on a version of Llama 3.1 with 8 billion parameters.
- **Why it matters:** Lighter methods make it possible to try ideas on a single graphics card.
- **Practical example:** You want replies in your company’s exact style. A few hundred good examples and one evening of training may do it.
- **Action step:** Write three things a better prompt could not fix. Fine-tune only for those.

### Teach taste with preferences

- **Key insight:** Some qualities are easier to **compare** than to describe.
- **Explanation:** In preference alignment, the model sees a chosen answer and a rejected one for the same request. **DPO** learns from these pairs directly, without training a separate reward model.
- **Why it matters:** Tone is hard to capture in instructions. “This one, not that one” is often clearer.
- **Practical example:** Your assistant sounds like a brochure. You collect 300 pairs in which the plain version wins.
- **Action step:** Save the next ten answers you edit. The original is “rejected” and your edit is “chosen”.

### Evaluate at every level

- **Key insight:** Check the **model**, the **search** and the **whole answer** separately.
- **Explanation:** General benchmarks say little about your task. For search systems, the book covers Ragas and ARES, which look at whether the context is relevant and the answer stays faithful to it. *From the code:* a judge model scores the twin’s answers for accuracy and for style, from 1 to 3.
- **Why it matters:** One overall score cannot tell you what to repair.
- **Practical example:** Answers are wrong 20% of the time. In three quarters of those cases the right passage was never found. You now know where to work.
- **Action step:** Take ten bad answers. Mark each one “search failed” or “writing failed”.

### Make it fast in the right place

- **Key insight:** Know the few ideas that make models **quicker and cheaper** to run.
- **Explanation:** Reuse earlier calculations with a KV cache. Serve many users together with continuous batching. Let a small model draft and a large one check, which is speculative decoding. Store the numbers with less precision, which is quantization.
- **Why it matters:** Serving a model is a cost you pay every day. Training is a cost you pay occasionally.
- **Practical example:** A quantized model fits on a card at half the price. Your tests show almost no loss in quality.
- **Action step:** Find out what one answer costs you and how long it takes. Try one change and measure both again.

### Choose deployment from the need

- **Key insight:** Real-time, queued or overnight? Let **latency, volume and data** decide.
- **Explanation:** The book compares online, asynchronous and batch serving, and one large service with several small ones. *From the book:* the model runs as its own service on AWS SageMaker, and the business logic runs separately with FastAPI. The model part can scale on its own.
- **Why it matters:** Expensive hardware should not sit waiting while ordinary code runs.
- **Practical example:** Monthly reports do not need an instant reply. Running them overnight on cheaper hardware may cut the bill sharply.
- **Action step:** For each feature, write the longest wait a user would accept. Look for anything that could move to a queue.

### Watch it after launch

- **Key insight:** Launching is the **start** of operations.
- **Explanation:** LLMOps extends ordinary software practice. You automate tests and releases, retrain when something triggers it, and record each prompt with the steps behind the answer. Guardrails and human feedback are part of the design.
- **Why it matters:** Models rarely crash. They become quietly worse, and only monitoring will show you.
- **Practical example:** A trace shows that a strange answer used a document from 2019. Without the trace, you would have blamed the model.
- **Action step:** Log five things for every request: the question, what was retrieved, the prompt version, the answer and the time taken.

## Chapter by chapter

Titles follow the [publisher’s contents page](https://www.oreilly.com/library/view/llm-engineers-handbook/9781836200079). The parts are this digest’s grouping.

### Plan and collect

| Chapter | Main idea | Important concepts | Practical lesson |
| --- | --- | --- | --- |
| **1. Understanding the LLM Twin Concept and Architecture** | Define the product, then its structure | First version, FTI pipelines, system design | Decide what to leave out |
| **2. Tooling and Installation** | Prepare the workshop | Poetry, ZenML, Hugging Face, Comet, Opik, MongoDB, Qdrant, AWS | Know the job of each tool, not only its name |
| **3. Data Engineering** | Collect raw material reliably | Crawlers, dispatcher, document database | Keep the originals |
| **4. RAG Feature Pipeline** | Prepare text so that it can be found | Chunking, embeddings, vector databases, batch and streaming | Look at your chunks |

### Train and evaluate

| Chapter | Main idea | Important concepts | Practical lesson |
| --- | --- | --- | --- |
| **5. Supervised Fine-Tuning** | Teach a model with examples | Instruction data, LoRA, QLoRA, training settings | Data quality before clever settings |
| **6. Fine-Tuning with Preference Alignment** | Teach it which answer is better | Preference pairs, RLHF, DPO | Comparisons capture style |
| **7. Evaluating LLMs** | Measure what matters to your task | General, domain and task tests, Ragas, ARES | Score the parts separately |

### Serve and operate

| Chapter | Main idea | Important concepts | Practical lesson |
| --- | --- | --- | --- |
| **8. Inference Optimization** | Make answers cheaper and faster | KV cache, batching, speculative decoding, quantization | Measure before and after |
| **9. RAG Inference Pipeline** | Join search and writing | Query expansion, filters, reranking | Repair the question first |
| **10. Inference Pipeline Deployment** | Put it online | Real-time, asynchronous and batch, SageMaker, FastAPI, autoscaling | Let the need choose the design |
| **11. MLOps and LLMOps** | Keep it healthy | Automated releases, continuous training, prompt monitoring, alerts | Every answer should be traceable |

An appendix sets out the general principles of machine learning operations, including versioning, testing, monitoring and reproducibility.

## Models and frameworks

### The three pipelines

```text
raw data
   |
[1 Feature pipeline]  -> feature store (clean text, chunks, vectors)
                              |                    |
                     [2 Training pipeline]         |
                              |                    |
                        model registry             |
                              |                    |
                     [3 Inference pipeline] <------+
                              |
                    answers, logs, feedback
```

| Pipeline | Runs | Needs | Produces |
| --- | --- | --- | --- |
| **Feature** | When data changes | Ordinary computers | Prepared, versioned data |
| **Training** | Now and then | Graphics cards for hours | A versioned model |
| **Inference** | All day | Fast, steady service | Answers and records |

### Retrieval, step by step

Switch between what the system does and what to check. The steps follow the book’s code.

{{< steps "What it does" "What to check" >}}
Before | Improve the question | Write several versions and pull out filters | Do the new versions keep the meaning?
Search | Look in the vector database | Run the versions in parallel, with filters | Is the right passage in the results?
After | Rerank and keep the best | A second model scores each passage | Is the best passage near the top?
Answer | Write from the passages | Add them to the prompt | Is every claim in the passages?
{{< /steps >}}

### Which kind of tuning?

| Method | What is trained | Good when |
| --- | --- | --- |
| **None, only prompting** | Nothing | You have not yet tried a careful prompt with examples |
| **LoRA** | Small extra matrices | You have a clear task and a suitable graphics card |
| **QLoRA** | The same, with the model compressed | Memory is tight and slower training is acceptable |
| **Full fine-tuning** | Everything | You have much data, hardware and a strong reason |
| **DPO** | Usually a small add-on | Answers are correct but the style is not right |

### Which kind of serving?

| Type | How it feels | Use it for |
| --- | --- | --- |
| **Online** | An answer now | Chat, search, writing help |
| **Asynchronous** | “We will tell you when it is ready” | Long documents, video, large requests |
| **Batch** | Results waiting in the morning | Reports, tagging, scoring a whole archive |

### What each tool is for

Learn the role, because the product may change.

| Role | In the book | The question it answers |
| --- | --- | --- |
| **Orchestrator** | ZenML | What runs, in what order, with which versions? |
| **Experiment tracker** | Comet | Which settings gave the best result? |
| **Model registry** | Hugging Face | Where is the approved model? |
| **Prompt monitoring** | Opik | What happened inside this answer? |
| **Document database** | MongoDB | Where are the originals? |
| **Vector database** | Qdrant | Which passages are similar? |

## Use it at work

These are this digest’s applications, not examples from the book.

### A first portfolio project

- **Shrink it.** One data source, one search step, one page and a log. You can add training later.
- **Write about your decisions.** A readme that explains why you chose each part is worth more than extra features.

### Existing software teams

- **Begin with the logs.** If you already have an AI feature, record prompts and retrieved passages before you change anything.
- **Reuse what you have.** Your current database and release system may do most of these jobs already.

### Team organisation

- **Give each pipeline an owner.** One person answers for the freshness of the data, another for the live service.
- **Write the contracts down.** Agree on the format of the prepared data, and both sides can work alone.

### Cost control

- **Put a price on experiments.** The authors estimate about $25 for one run of their project with the default settings, mostly for AWS. Set your own limit and an alert.
- **Delete what you started.** A forgotten model endpoint charges you by the hour.

### Privacy

- **Ask before you copy a voice.** A system that writes like a real person needs that person’s consent.
- **Collect less.** Check the terms of every site you crawl, and leave out other people’s messages.

## Mistakes to avoid

| Mistake | Why it fails | Do this instead |
| --- | --- | --- |
| **Installing every tool first** | You spend weeks on setup | Add a tool when you feel the need for it |
| **One script that does everything** | A small change can break it all | Separate data, training and answering |
| **Preparing data differently in training and use** | The model sees text it was not trained on | Share the same preparation code |
| **Testing on training examples** | Scores look excellent and mean nothing | Remove overlaps before you train |
| **Cutting all documents the same way** | Code, tables and prose need different care | Choose a method for each type |
| **Fine-tuning to add facts** | It is slow, and facts go out of date | Search for the facts |
| **Judging only the final answer** | You repair the wrong part | Score search and writing separately |
| **Leaving cloud services running** | The bill grows while you sleep | Set budgets, alerts and a shutdown command |
| **Copying the whole design for a small app** | You maintain more than you use | Keep the idea and drop the machinery |

## Action plan

The plan is this digest’s sequence. It uses a smaller project than the book’s, so you can finish it.

| Timeline | Action |
| --- | --- |
| **Today** (30 minutes) | Choose a small project based on documents you own. Write its five-line description. Draw the three pipelines on one page. |
| **Next 7 days** | Collect 50 documents and keep the originals untouched. Clean, cut and store them for search. Read 20 chunks and improve the cutting. |
| **Next 30 days** | Build the answering part with a hosted model. Log every request and its passages. Write 30 test questions and score search and answers separately. Add reranking and measure again. |
| **Long term** | Automate the update when documents change. Fine-tune only when you can name the reason. Keep versions of data, prompts and models. Review cost and quality once a month. |

### Your starter card

- What I will build: ______
- Where the raw data lives: ______
- What the first version leaves out: ______
- My monthly spending limit: ______
- The five things I log for every answer: ______

## Critical view

It is rare to see the whole system in one book, and that is its value. It is also tied to a large set of tools, and it can feel heavier than your problem requires.

### Strongest ideas

- **It shows the joins.** [Help Net Security’s review](https://www.helpnetsecurity.com/2025/07/28/review-llm-engineers-handbook/) compares it to the internal documentation of an AI startup, and praises its attention to real trade-offs.
- **The three-pipeline idea travels.** It is useful with any tools, or with none of those in the book.
- **Quality over quantity in training data.** In [a well-known study](https://arxiv.org/abs/2305.11206), a large model tuned on only 1,000 carefully chosen examples gave surprisingly strong answers.

### Limitations

- **Opinions are mixed.** [Goodreads readers](https://www.goodreads.com/book/show/216193554) gave it about 3.9 out of 5 in November 2026. Critics mention rough code in print, missing explanations of why choices were made, and shallow treatment of some topics.
- **It can be too much.** [One reader](https://mutt0-ds.github.io/books/llm-engineers-handbook) called it overengineered and stopped after about a third.
- **It is not for beginners.** Reviewers agree that you need some background in AI and cloud services.
- **Ethics are brief.** The Help Net Security review notes that the privacy questions around copying a person’s style are raised but not explored.

### Claims that need more evidence

| Claim | What to know |
| --- | --- |
| **DPO is the simple alternative to older preference methods** | It is simpler, but not always better. [One study](https://export.arxiv.org/abs/2404.10719) found that a well-tuned older method, PPO, beat it on every test the authors ran. |
| **LoRA is enough** | Often it is. For learning hard new skills, [researchers found](https://arxiv.org/abs/2405.09673) that standard LoRA learned less than full training, while forgetting less. |
| **You need this many tools** | That depends on your size. The ideas of versions, tracking and monitoring matter for everyone. A small team can begin with a database, files and a simple log. |

### Where the advice may be less effective

These are this digest’s judgements.

- **Teams using only hosted models.** The training and serving chapters matter less. Chapters 1, 4, 7, 9 and 11 matter more.
- **Teams not on AWS.** The deployment steps will not transfer directly, though the reasons behind them will.
- **Readers in a hurry.** The setup alone can take a weekend. Read for the structure and build a smaller version.

## Cheat sheet

### Top 5 lessons

1. A **demo** is not a system.
2. Separate **data, training and answering**.
3. **Versions** let you go back when something breaks.
4. **Search quality** is made during preparation.
5. **Monitoring** is part of the product.

### Top 5 actions

1. Draw your **three pipelines**.
2. Keep an untouched **raw copy** of your data.
3. Read **20 chunks** with your own eyes.
4. Score **search and writing** separately.
5. **Log** each answer with its sources and versions.

### 3 ideas to remember forever

- Parts should meet at a **store**, not inside each other’s code.
- Learn the **role** of a tool before its name.
- Models do not crash. They **drift**.

### One final takeaway

> **Build the whole path once, even if every part is small.** A modest system that collects, answers, records and improves will teach you more than a brilliant model that never leaves your laptop.

## Sources

**The book and its authors**

- [Publisher’s contents page](https://www.oreilly.com/library/view/llm-engineers-handbook/9781836200079)
- [Official code repository](https://github.com/PacktPublishing/LLM-Engineers-Handbook)
- [Building ML systems with the FTI design](https://decodingml.substack.com/p/building-ml-systems-the-right-way)

**Reviews and recommendations**

- [Help Net Security](https://www.helpnetsecurity.com/2025/07/28/review-llm-engineers-handbook/), [Goodreads readers](https://www.goodreads.com/book/show/216193554) and [a critical reader](https://mutt0-ds.github.io/books/llm-engineers-handbook)
- 2026 reading lists: [ComputingForGeeks](https://computingforgeeks.com/best-llm-engineering-books/), [AI Agents Kit](https://aiagentskit.com/blog/best-books-to-learn-ai-and-llms/) and [Travis Media](https://travis.media/blog/ai-reading-list-2026-devs/)

**Independent evidence**

- [LIMA: Less Is More for Alignment](https://arxiv.org/abs/2305.11206)
- [Is DPO Superior to PPO for LLM Alignment?](https://export.arxiv.org/abs/2404.10719)
- [LoRA Learns Less and Forgets Less](https://arxiv.org/abs/2405.09673)
