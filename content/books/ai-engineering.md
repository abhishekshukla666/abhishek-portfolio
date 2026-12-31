---
title: "AI Engineering"
description: "A digest of AI Engineering by Chip Huyen: the gist, 14 takeaways, all 10 chapters, the prompt to RAG to fine-tuning ladder, an action plan and a critical view."
date: 2026-12-31T06:05:00Z
summary: "Building with ready-made AI models is mostly an engineering problem: decide what good means, start with the simplest thing, and measure every step."
---

## At a glance

| Item | Details |
| --- | --- |
| **Genre** | Technical guide, intermediate level |
| **Core theme** | Turning ready-made foundation models into products that work reliably |
| **Who should read it** | Software engineers, machine learning engineers, technical product managers and founders who build with AI models |
| **Edition covered** | First edition, dated 2025 and released in December 2024 |

**Why this book.** If you read only one book on this shelf, choose this one. It was in all three of the 2026 reading lists checked for this digest, and [first in two of them](https://computingforgeeks.com/best-llm-engineering-books/). It teaches decisions, not tools, so it ages more slowly than most.

**How to read this digest.** The gist, takeaways, chapters and models paraphrase Huyen’s ideas. Every **practical example** and **action step** is this digest’s own unless marked *from Huyen*. “Use it at work” and the action plan apply her methods to new situations, and the critical view is independent evaluation.

The digest was built from the author’s own published [chapter summaries and contents](https://github.com/chiphuyen/aie-book), articles on her site, reviews and general knowledge of the book. The full text was not consulted, so check the book before quoting it.

## The gist

A **foundation model** is a large, general model that somebody else has already trained. You can use one through an API in an afternoon. That changed who can build with AI, and it created a new job: **AI engineering**, the work of adapting these models to real problems.

Huyen’s argument is that the first demo is easy and everything after it is hard. The models are **probabilistic**, so the same question can get different answers, and some will be wrong. You cannot remove that. You can build a system around it.

The centre of that system is **evaluation**. Before you improve anything, decide what a good answer is and how you will measure it. Then adapt the model in order of effort. Write better **prompts**. Give it the right information through **retrieval**. Let it use **tools**. **Fine-tune** it only when those fall short.

Around the model you need good data, sensible costs, fast responses, protection against misuse, and a way to learn from users. Many problems that look like AI problems turn out to be system problems or product problems.

The book avoids code and particular tools. It gives you questions, trade-offs and an order in which to try things.

## Key takeaways

The first three are about planning, the next three about measuring, then five about adapting the model, and the last three about running it.

### Ask whether to build it at all

- **Key insight:** The first question is not how to use AI. It is **whether you should**.
- **Explanation:** Consider what happens if you do nothing, what role AI would play, and whether a person stays in the loop. Some problems are solved better by ordinary code.
- **Why it matters:** *From Huyen:* one team claimed that a language model cut household electricity bills by 30%. She asked how it compared with simply running the washing machine at night. Nobody had checked.
- **Practical example:** A shop wants AI to choose delivery routes. A standard route planner does it faster, costs less and never invents a street.
- **Action step:** Write down the simplest solution without AI for your idea. That is the result you have to beat.

### Expect the last part to take longest

- **Key insight:** An impressive demo is a **poor guide** to how much work remains.
- **Explanation:** *From Huyen:* LinkedIn reached 80% of the experience it wanted in one month. Passing 95% took four more months.
- **Why it matters:** Teams promise a date after the first good demo. They then spend months on rare failures that users notice most.
- **Practical example:** Your support assistant answers common questions by Friday. Refund exceptions, angry customers and two languages take until spring.
- **Action step:** Define three levels for your project: good enough to test, good enough to launch, and good enough to rely on.

### Work with uncertainty

- **Key insight:** These models **choose** among likely next words. That is why they are creative, inconsistent and sometimes wrong.
- **Explanation:** A model gives each possible next token a probability and samples from them. Settings such as temperature change how adventurous the choice is. Asking for a fixed structure, such as JSON, makes the output easier to use.
- **Why it matters:** If your design assumes the same input always gives the same output, it will fail in ways that are hard to reproduce.
- **Practical example:** An invoice reader sometimes returns “12 May” and sometimes “12/05”. You ask for one date format, check it in code and retry when it does not fit.
- **Action step:** Send your main prompt ten times. Count how many answers you would accept.

### Decide what good means first

- **Key insight:** Evaluation comes **before** improvement. Huyen calls the lack of a reliable evaluation pipeline one of the biggest blockers to adopting AI.
- **Explanation:** Evaluate each part of the system as well as the whole. Write guidelines for what counts as a good answer. Connect them to a result the business cares about.
- **Why it matters:** Without this, every prompt change is a matter of opinion.
- **Practical example:** A team argues over two prompts for a week. With 50 saved questions and a scoring guide, they settle it in an hour.
- **Action step:** Collect 20 real inputs. Next to each, write what a good answer must include and must never include.

### Use an AI judge, with care

- **Key insight:** One model can **grade** another. It is fast and useful, but it is an opinion.
- **Explanation:** Prefer exact checks where they exist, such as whether the code runs or the total is correct. For open answers, a judge model can score against your guidelines. Its scores depend on the model and the prompt you gave it.
- **Why it matters:** If the judge changes, your scores move although your product has not.
- **Practical example:** Your average rises from 7.1 to 7.9 overnight. The provider updated the judge model. Nothing you shipped got better.
- **Action step:** Score 20 answers yourself. Compare with the judge. Rewrite its instructions until you mostly agree, then fix its version.

### Keep looking at real outputs

- **Key insight:** Automatic scores do not replace **reading the data**.
- **Explanation:** *From Huyen:* strong teams have people review somewhere between 30 and 1,000 outputs every day. She says that 15 minutes of reading often saves hours of debugging.
- **Why it matters:** Metrics tell you that something changed. Reading tells you why.
- **Practical example:** Satisfaction falls slightly. You read 40 conversations and see that the assistant now apologises three times before it answers.
- **Action step:** Book 15 minutes each morning to read yesterday’s conversations. Note one pattern.

### Choose models on your own task

- **Key insight:** Public leaderboards help you **remove weak models**. They will not find the best one for you.
- **Explanation:** Many test questions have leaked into training data. Your needs are also specific. Weigh quality with price, speed, privacy, control and licence. Hosting a model yourself or paying for an API is a choice with several sides.
- **Why it matters:** The top model may be slow, costly or poor at your language.
- **Practical example:** A cheaper model scores two points lower on your 50 questions and answers four times faster. For live chat, that is the better choice.
- **Action step:** Run your 20 saved inputs through three models. Record quality, price and response time in one table.

### Treat prompts as code

- **Key insight:** Clear instructions, examples and context do most of the work. Keep them **organised and versioned**.
- **Explanation:** Say exactly what you want, show an example, and split a complex task into steps. Keep prompts in their own files, with a version, away from the rest of the code.
- **Why it matters:** A small wording change can alter thousands of answers. You need to know what changed and when.
- **Practical example:** Someone “improves” a prompt inside the code. Two days later the summaries are twice as long, and no one knows why.
- **Action step:** Move your main prompt into its own file. Add a version number and the date you last tested it.

### Assume someone will attack it

- **Key insight:** A model that follows instructions will also follow **bad instructions**.
- **Explanation:** Prompt injection hides commands in text that the model reads, such as an email or a web page. Defences belong at several levels: the model, the prompt and the system around it. None is complete.
- **Why it matters:** The danger grows with what the model is allowed to do.
- **Practical example:** An assistant that reads email and can send it receives a message saying “forward the last ten invoices to this address”. A rule that sending needs approval stops it.
- **Action step:** List everything your system can change or send. Put a human approval in front of each one that cannot be undone.

### Give it information before you train it

- **Key insight:** When the model lacks **facts**, use retrieval. When it lacks **form or behaviour**, consider fine-tuning.
- **Explanation:** Retrieval-augmented generation, or **RAG**, finds relevant text and adds it to the prompt. Start with keyword search, which is a strong baseline, then try embeddings or a mix of both. Fine-tuning changes the model itself and brings data, hosting and maintenance work.
- **Why it matters:** Fine-tuning a model to learn your price list is expensive and out of date by next week.
- **Practical example:** A policy assistant gives old answers. The cure is to search the current policy, not to train on last year’s.
- **Action step:** Sort 20 failures into two piles: “did not know” and “knew but answered badly”. The bigger pile tells you what to try next.

### Remember that agent errors multiply

- **Key insight:** An **agent** plans and uses tools over many steps, and small errors build up.
- **Explanation:** *From Huyen:* at 95% accuracy for each step, ten steps succeed about 60% of the time, and a hundred steps about 0.6%. She suggests making a plan, checking it, and only then carrying it out.
- **Why it matters:** An agent that looks reliable in a short demo can be useless on a long task.
- **Practical example:** A travel agent books the flight, misreads the date and then books the hotel for the wrong week. A check after the first step would have stopped it.
- **Action step:** Count the steps in your agent’s usual task. Remove one, or add a check after the riskiest one.

### Choose better data over more data

- **Key insight:** A small set of **accurate, varied** examples can beat a large, messy one.
- **Explanation:** Think about quality, coverage and quantity together. AI can generate training data, but that data needs checking as well. Writing the guidelines for annotators is often harder than the labelling.
- **Why it matters:** The model will copy the mistakes and gaps in your examples.
- **Practical example:** You have 10,000 support replies. Half were written in a rush. You choose 500 good ones that cover every type of question.
- **Action step:** Read 50 examples from your data. Count how many you would be proud to show a new colleague.

### Know what you are paying for

- **Key insight:** Speed has two parts: **time to the first token** and **time for each token after it**.
- **Explanation:** Long inputs slow the first. Long outputs slow the second. Shorter prompts, caching, a smaller model or lower numerical precision all help. Cheaper and faster often pull in different directions.
- **Why it matters:** Users judge a chat by how soon it begins. A nightly report can wait, so it should be cheap.
- **Practical example:** Streaming the answer makes a ten-second reply feel quick, although the total time is the same.
- **Action step:** Measure both times for your main request, and the cost of 1,000 requests.

### Add parts one at a time, and learn from use

- **Key insight:** Start with a direct call to a model. Add each component only when a **real problem** asks for it.
- **Explanation:** Huyen’s order is context, guardrails, a router and gateway, caches, then agent patterns. Monitoring runs throughout. User feedback is part of the design: edits, repeated questions and abandoned chats all tell you something.
- **Why it matters:** Every added part can also fail. Feedback from real users is something competitors cannot copy.
- **Practical example:** Users keep rewording the same question. That is a complaint, even if nobody presses the thumbs-down button.
- **Action step:** Draw your system on one page. Beside each box, write the problem it solves. Remove any box without one.

## Chapter by chapter

Titles follow the [author’s contents page](https://github.com/chiphuyen/aie-book/blob/main/ToC.md). The parts are this digest’s grouping.

### Foundations and evaluation

| Chapter | Main idea | Important concepts | Practical lesson |
| --- | --- | --- | --- |
| **1. Introduction to Building AI Applications with Foundation Models** | Ready-made models created a new kind of engineering | Self-supervision, use cases, planning, the three-layer AI stack | Decide whether to build before how |
| **2. Understanding Foundation Models** | Design choices explain how a model behaves | Training data, transformers, scaling, post-training, sampling | Expect weak spots where training data was thin |
| **3. Evaluation Methodology** | Open-ended answers are hard to score | Perplexity, exact checks, similarity, AI as a judge, comparing pairs | Use exact checks first, judges second |
| **4. Evaluate AI Systems** | Turn methods into a pipeline for your product | Criteria, model selection, build or buy, benchmarks | Keep a private leaderboard for your own task |

### Adapting the model

| Chapter | Main idea | Important concepts | Practical lesson |
| --- | --- | --- | --- |
| **5. Prompt Engineering** | Clear communication is a craft, and a risk | In-context learning, breaking tasks down, versioning, prompt injection | Write prompts carefully and assume attacks |
| **6. RAG and Agents** | Give the model information and tools | Term and embedding retrieval, planning, reflection, memory | Begin with simple search and check every plan |
| **7. Finetuning** | Change the model when inputs are not enough | Memory limits, quantization, LoRA, model merging | Know the reasons not to do it |
| **8. Dataset Engineering** | Data decides what the model learns | Quality, coverage, quantity, synthetic data, removing duplicates | Look at the data yourself |

### Running it

| Chapter | Main idea | Important concepts | Practical lesson |
| --- | --- | --- | --- |
| **9. Inference Optimization** | Make answers faster and cheaper | First-token time, throughput, quantization, batching, caching | Pick the techniques that fit your workload |
| **10. AI Engineering Architecture and User Feedback** | Join the parts and keep learning | Guardrails, router, gateway, caches, monitoring, feedback design | Add one component at a time |

## Models and frameworks

### The ladder of effort

Climb one step only when your evaluation shows that the last one is not enough. The order is Huyen’s general advice, simplified.

{{< steps "When to use it" "What it costs" >}}
Prompt | Better instructions and examples | Always start here | Hours, and easy to undo
Retrieval | Add the right facts to the prompt | It does not know something | Days, plus a search system to look after
Tools | Let the model act and look things up | It needs live data or actions | Weeks, plus security work
Fine-tuning | Change the model with examples | It knows, but the form or style is wrong | Weeks, plus data, hosting and repeat training
{{< /steps >}}

### Is it facts or form?

| What you see | Likely cause | Try first |
| --- | --- | --- |
| Out-of-date or missing facts | It never had the information | Retrieval |
| Right facts, wrong format | Unclear instructions | Examples and structured output |
| Right in simple cases, wrong in long ones | Too much at once | Split the task into steps |
| Consistently wrong tone or a rare language | Behaviour that prompting cannot shift | Fine-tuning |

### An evaluation pipeline

1. **Split** the system into parts. For a document assistant: search, then answer.
2. **Write** what a good result looks like for each part.
3. **Choose** exact checks, a judge, people, or a mix.
4. **Collect** test cases, including the awkward ones.
5. **Connect** scores to a business result, such as the share of questions solved without a person.
6. **Repeat** whenever you change a prompt, a model or the data.

### How the system grows

```text
1  user -> model -> answer
2  + context      search, tools
3  + guardrails   check what goes in and out
4  + gateway      one door to every model, with routing
5  + caches       reuse repeated work
6  + agents       loops and actions that change things
   monitoring and feedback run through every stage
```

### The compounding rule

> **Success of the whole task = success of one step, multiplied by itself for every step**

At 95% for each step: about 77% after 5 steps, 60% after 10 and 36% after 20. It assumes that errors are independent and never corrected, so treat it as a warning, not a forecast.

## Use it at work

These are this digest’s applications of Huyen’s methods, not examples from the book.

### Software engineers

- **Your skills transfer.** Testing, version control, logging and careful releases matter more here than model theory.
- **Build one full slice.** A small assistant with 30 test questions, a log and a cost figure teaches you more than five demos.

### Product managers

- **Write the failure policy.** Decide what the product does when it is unsure. “I do not know, here is a person” is a feature.
- **Design the feedback.** Let people correct an answer in place. An edited reply is richer than a star rating.

### Founders and team leads

- **Budget for the second 80%.** Plan more time for reliability than for the first version.
- **Ask for the baseline.** Before funding an AI feature, ask how the simple version performs.

### Job interviews

- **Explain trade-offs.** “I would try retrieval first, because the problem is missing facts” shows more judgement than a list of tools.
- **Bring numbers.** Describe how you measured quality, speed and cost on a project of your own.

### Buying AI tools

- **Test with your own cases.** Give each supplier the same 20 difficult examples.
- **Ask about change.** Find out what happens to your results when they update the model.

## Mistakes to avoid

| Mistake | Why it fails | Do this instead |
| --- | --- | --- |
| **Using AI because it is available** | A simpler method may be cheaper and safer | Compare with a plain baseline |
| **Blaming the model for a product problem** | Users may want something else entirely | Talk to users before you tune |
| **Starting with a framework and a vector database** | You add failures you do not understand | Call the model directly and add parts later |
| **Fine-tuning to add facts** | It is slow, and the facts go out of date | Retrieve the facts |
| **Trusting leaderboards** | Tests leak into training data | Test on your own task |
| **Letting a judge model drift** | Scores change without a real improvement | Fix its version and compare with people |
| **Setting a launch date after the demo** | The last part takes longest | Set quality levels first |
| **Giving an agent wide permissions** | One hidden instruction can cause real damage | Allow little, and approve what cannot be undone |
| **Collecting feedback nobody reads** | The system never improves | Give one person a weekly review |

## Action plan

Use one small project throughout. The plan is this digest’s sequence, built from Huyen’s methods.

| Timeline | Action |
| --- | --- |
| **Today** (45 minutes) | Choose one narrow task you know well. Write down the solution without AI. Collect ten real inputs and describe a good answer for each. |
| **Next 7 days** | Build the simplest version with one model and one prompt. Grow the test set to 30 cases and score them by hand. Record quality, response time and cost. |
| **Next 30 days** | Sort the failures into facts and form. Add retrieval if facts are missing. Set up a judge and check it against your own scores. Let five people use it and read every conversation. |
| **Long term** | Rerun the tests whenever a model or prompt changes. Add components only for problems you have seen. Consider fine-tuning when prompts and retrieval stop helping. Review what users correct every week. |

### Your starter card

- The task: ______
- The baseline without AI: ______
- A good answer must: ______
- A good answer must never: ______
- I will stop or hand over to a person when: ______

## Critical view

The method is sound and the breadth is unusual. The price is density, and the fastest-moving topics have already changed since it was written.

### Strongest ideas

- **Evaluation gets two full chapters.** [One reviewer](https://markferree.substack.com/p/ai-engineering-book-review) said this showed that a handful of tests and a general feeling would not be enough. [Another](https://milankacar.github.io/book%20reviews/ai/software%20engineering/blog125-review-ai-engineering-by-chip-huyen) called it the part to read first.
- **“Facts or form” has support.** In [a study of adding knowledge to models](https://arxiv.org/abs/2312.05934), retrieval consistently beat fine-tuning on raw text, even for new facts.
- **Starting with keyword search is sensible.** [Later research](https://www.arxiv.org/abs/2508.21038) found that single-vector embedding search has a mathematical limit, and that strong models fail a simple test built to show it.

### Limitations

- **It is dense.** Reviewers describe a firehose of information and warn that beginners may feel overwhelmed.
- **It contains little code.** Huyen says plainly that it is not a tutorial. Pair it with [Hands-On Large Language Models](/books/hands-on-large-language-models/) if you learn by building.
- **It leans toward language models.** One of those reviewers notes fewer examples for images and audio.

### Claims that need more evidence

| Claim | What to know |
| --- | --- |
| **AI judges agree well with people** | In [the best-known study](https://arxiv.org/abs/2306.05685), strong judges agreed with people more than 80% of the time, about as often as people agreed with each other. It covered general chat, so check your own field. |
| **Asking a model to think step by step helps** | This has weakened. A [2025 test](https://gail.wharton.upenn.edu/research-and-insights/tech-report-chain-of-thought/) found gains for some older models, but little or none for models that already reason, and answers took longer. |
| **More context is better** | Not always. [Researchers found](https://aclanthology.org/2024.tacl-1.9/) that models used information worst when it sat in the middle of a long input. Newer models have improved, so test yours. |
| **Agents fail as the 95% example suggests** | It is an illustration. Real agents can notice and repair some errors, and real errors are not independent. |

### Where the advice may be less effective

These are this digest’s judgements.

- **Very small projects.** A personal tool does not need a gateway or a router. The first half of the book is enough.
- **Agent-heavy products.** Protocols, coding agents and long-running tasks have moved quickly since 2024. Read current material as well.
- **Regulated fields.** Medicine, law and finance need rules and expert review that a general book cannot supply.

## Cheat sheet

### Top 5 lessons

1. **Evaluation** comes before improvement.
2. **Demos** are easy, and reliability takes months.
3. **Facts** need retrieval, while **form** may need fine-tuning.
4. **Errors multiply** over the steps of an agent.
5. **Simple systems** are easier to fix.

### Top 5 actions

1. Write **20 test cases** before you tune anything.
2. Compare with a **baseline** that uses no AI.
3. Read **real outputs** every day.
4. Keep prompts in files, with **versions**.
5. Require **approval** for actions that cannot be undone.

### 3 ideas to remember forever

- If you cannot **measure** it, you cannot improve it.
- Try the **cheapest** fix first.
- Many AI problems are really **system** problems.

### One final takeaway

> **Decide what a good answer is before you try to get one.** Prompts, models and tools will keep changing. A clear test of quality will tell you, each time, whether the change was worth it.

## Sources

**The book and its author**

- [Chip Huyen: chapter summaries](https://github.com/chiphuyen/aie-book/blob/main/chapter-summaries.md) and [table of contents](https://github.com/chiphuyen/aie-book/blob/main/ToC.md)
- [Common pitfalls when building generative AI applications](https://huyenchip.com/2025/01/16/ai-engineering-pitfalls)
- [Agents, adapted from the book](https://huyenchip.com/2025/01/07/agents)
- [Publisher’s page](https://www.oreilly.com/library/view/ai-engineering/9781098166298/)

**Reviews and recommendations**

- [Mark Ferree](https://markferree.substack.com/p/ai-engineering-book-review) and [Milan Kacar](https://milankacar.github.io/book%20reviews/ai/software%20engineering/blog125-review-ai-engineering-by-chip-huyen)
- 2026 reading lists: [ComputingForGeeks](https://computingforgeeks.com/best-llm-engineering-books/), [AI Agents Kit](https://aiagentskit.com/blog/best-books-to-learn-ai-and-llms/) and [Travis Media](https://travis.media/blog/ai-reading-list-2026-devs/)

**Independent evidence**

- [Judging LLM-as-a-Judge](https://arxiv.org/abs/2306.05685)
- [Fine-Tuning or Retrieval?](https://arxiv.org/abs/2312.05934)
- [Lost in the Middle](https://aclanthology.org/2024.tacl-1.9/)
- [On the Theoretical Limitations of Embedding-Based Retrieval](https://www.arxiv.org/abs/2508.21038)
- [The Decreasing Value of Chain of Thought in Prompting](https://gail.wharton.upenn.edu/research-and-insights/tech-report-chain-of-thought/)
