---
title: "Hands-On Large Language Models"
description: "A digest of Hands-On Large Language Models by Jay Alammar and Maarten Grootendorst: the gist, 13 takeaways, all 12 chapters, a model chooser, an action plan and a critical view."
date: 2026-12-31T06:04:00Z
summary: "Once you can picture how a language model turns text into numbers, you can choose the right small tool for search, sorting, grouping and writing."
---

## At a glance

| Item | Details |
| --- | --- |
| **Genre** | Technical guide with code, beginner to intermediate level |
| **Core theme** | Building an intuitive picture of language models, then using them on real tasks |
| **Who should read it** | Developers and data people who know some Python and want to understand the models they call |
| **Edition covered** | First edition, 2024, with almost 300 original diagrams |

**Why this book.** It is the friendliest route from Python into language models, and it was in all three of the 2026 reading lists checked for this digest. [One of them](https://travis.media/blog/ai-reading-list-2026-devs/) puts it first, because it gives you the vocabulary for everything else.

**How to read this digest.** The gist, takeaways, chapters and models paraphrase the authors’ ideas. Every **practical example**, **action step** and code sample is this digest’s own unless marked *from the book*. “Use it at work” and the action plan are this digest’s suggestions, and the critical view is independent evaluation.

The digest was built from the published contents page, the [authors’ public notebooks](https://github.com/HandsOnLLM/Hands-On-Large-Language-Models), reviews and general knowledge of the book. The full text was not consulted. Results marked *from the book’s notebooks* were read from those files.

## The gist

Most people meet language models through a chat window. This book opens the box, using pictures first and code second.

It begins with two ideas that explain almost everything. **Tokens** are the pieces a model cuts text into. **Embeddings** are lists of numbers that place those pieces, or whole documents, on a kind of map of meaning. The transformer is the machine that uses context to refine those numbers.

There are two families of model. **Representation models** read text and turn it into useful numbers. **Generative models** write. Much of the excitement is about the second family, but many everyday tasks, such as search, sorting and grouping, are done faster and more cheaply by the first.

The middle of the book is a tour of such tasks: classification, topic discovery, prompting, chains and agents, search with retrieval, and models that see images. The last part shows how to adapt models with your own data, often with surprisingly few examples.

The authors care about **intuition**. Tools change every few months. If you can picture what the model is doing, you can judge the next tool for yourself.

## Key takeaways

The first four explain how models work, the next six show how to use them, and the final three are about adapting them.

### Models read tokens, not words

- **Key insight:** A **tokenizer** cuts text into pieces before the model sees anything.
- **Explanation:** A piece may be a word, part of a word or a single character. *From the book:* the authors run the same text, with capitals, code, an emoji and Chinese characters, through several tokenizers and compare the pieces.
- **Why it matters:** Tokens decide what you pay, how much text fits, and why a model can struggle with spelling, unusual names or some languages.
- **Practical example:** A paragraph in Hindi may use many more tokens than the same paragraph in English, so it costs more and fills the space sooner.
- **Action step:** Paste a paragraph of your own into any online tokenizer. Look at where it cuts names, numbers and code.

### Embeddings are a map of meaning

- **Key insight:** An **embedding** turns text into numbers so that similar meanings sit close together.
- **Explanation:** You can make one for a word, a sentence or a document. Comparing two then becomes simple arithmetic. In modern models, the numbers for a word also depend on the words around it.
- **Why it matters:** Search, recommendations, grouping and duplicate detection all rest on this idea.
- **Practical example:** “I want my money back” and “refund request” share no words, yet they land close to each other.
- **Action step:** Write six sentences on two topics. Guess which pairs are close, then check with any embedding model.

### The same trick works beyond text

- **Key insight:** Anything that appears in **sequences** can be embedded.
- **Explanation:** *From the book:* the authors treat each song as a word and each playlist as a sentence. Songs that appear in similar playlists end up near one another, which gives you a simple recommendation system.
- **Why it matters:** You begin to see embeddings as a general tool, and not as a feature of chatbots.
- **Practical example:** An online shop treats baskets as sentences and products as words, and finds what goes well together.
- **Action step:** Name one kind of sequence in your work, such as pages visited or parts ordered together.

### It writes one token at a time

- **Key insight:** A generative model predicts the **next token**, adds it to the text, and repeats.
- **Explanation:** Attention lets each position draw on what came before it. Keeping earlier calculations, known as the **KV cache**, avoids repeating work. *From the book’s notebooks:* on one test, writing 100 tokens took about 7 seconds with the cache and 22 without.
- **Why it matters:** It explains why answers stream in, why long answers are slow, and why an early mistake can lead the rest astray.
- **Practical example:** You ask for the answer first and the reasoning second. The model commits itself to a guess, then defends it.
- **Action step:** Take a prompt that gives poor answers. Ask for the working before the conclusion, and compare.

### Choose the family before the model

- **Key insight:** Ask whether you need to **understand** text or **produce** it.
- **Explanation:** Encoder models such as BERT read and represent. Decoder models such as GPT write. The first kind is usually smaller, faster and cheaper.
- **Why it matters:** Using a large chat model to sort emails is often like hiring a novelist to file letters.
- **Practical example:** You route 50,000 support tickets a day. A small classifier does it in milliseconds on an ordinary server.
- **Action step:** List your AI ideas. Mark each one “understand”, “produce” or “both”.

### Try the simple classifier

- **Key insight:** Good embeddings with a **plain classifier** on top are hard to beat for the price.
- **Explanation:** *From the book’s notebooks:* on film reviews, a ready-made sentiment model scored 0.80. Embeddings with logistic regression scored 0.85. With no labelled examples at all, comparing reviews with the label text scored 0.78. ChatGPT scored 0.91.
- **Why it matters:** You can see what each step up costs you, and decide whether it is worth it.
- **Practical example:** You label 300 messages in an afternoon and train a classifier that runs almost for free.
- **Action step:** Take one sorting task. Build the embedding version first, and use the large model as the score to compare against.

### Find topics without labels

- **Key insight:** You can **discover** themes in thousands of documents in three steps.
- **Explanation:** Turn the documents into embeddings, reduce the number of dimensions, then group what is close together. A tool such as BERTopic, written by one of the authors, adds keywords, and a language model can turn those into readable names.
- **Why it matters:** The expensive model is used once for each topic, not once for each document.
- **Practical example:** You have 8,000 open survey answers. By lunch you have 40 named themes and can read the ten largest.
- **Action step:** Find a pile of text that nobody reads. Write down three questions you would like it to answer.

### Build prompts from parts

- **Key insight:** A strong prompt has **ingredients** you can add, remove and test.
- **Explanation:** These include a role, an instruction, background, the format, the audience, the tone and the data. Examples often help more than extra instructions. Large tasks can be split into a chain, where each answer feeds the next prompt.
- **Why it matters:** Working with parts turns guessing into experiments.
- **Practical example:** Your summaries are too long. You change only the format part, compare ten results, and leave the rest alone.
- **Action step:** Rewrite one prompt with a labelled line for each ingredient. Remove one line and see whether anything gets worse.

### Force the shape of the answer

- **Key insight:** If a program will read the output, **constrain** it.
- **Explanation:** You can show an example of the format, or limit which tokens the model may choose so that only valid output is possible. The book uses JSON to demonstrate.
- **Why it matters:** One friendly sentence before the JSON is enough to break the next step.
- **Practical example:** A tool that extracts names and dates works 97 times in 100. With constrained output it is always readable, though the values can still be wrong.
- **Action step:** Find where your code reads model output. Add a format check, and a retry if it fails.

### Search in two stages

- **Key insight:** First **find** many candidates quickly. Then **rerank** the best ones carefully.
- **Explanation:** Dense retrieval compares embeddings. A reranker reads the question and each candidate together, which is slower and more accurate. Retrieval-augmented generation then answers from what was found. How you cut the documents matters a great deal.
- **Why it matters:** If the right passage is never found, no model can answer well.
- **Practical example:** A staff handbook assistant finds 50 passages, reranks them to 5, and answers with a link to each source.
- **Action step:** Write 15 questions with known answers in your documents. Check whether the right passage is in the first five results.

### Adapt with a few examples

- **Key insight:** You may need far **fewer labels** than you think.
- **Explanation:** *From the book’s notebooks:* with only 16 examples for each class, the SetFit method scored about 0.84 on film reviews. Training BERT on the full set scored about 0.86.
- **Why it matters:** Labelling is usually the slowest and dullest part of a project.
- **Practical example:** You pick 16 clear examples of each complaint type, train in minutes, and spend your time on the hard cases.
- **Action step:** Choose a task and collect 16 good examples for each class. Make them varied.

### Teach an embedding model your language

- **Key insight:** General embeddings may miss what **similar** means in your field.
- **Explanation:** Contrastive learning shows a model pairs that belong together and pairs that do not. You can adapt an existing model with labelled pairs, or use methods that need few or no labels.
- **Why it matters:** Better embeddings improve search, grouping and classification all at once.
- **Practical example:** For a hospital, “cold” the illness and “cold” the temperature must be far apart. A general model may not separate them enough.
- **Action step:** Write five pairs that an outsider would think are similar but an expert would not. Test your current model on them.

### Fine-tune large models cheaply

- **Key insight:** You rarely need to retrain a whole model. Train a **small add-on** instead.
- **Explanation:** Models are made in three steps: pretraining, supervised fine-tuning, then preference tuning. With LoRA you train small extra matrices. With quantization you store the numbers less precisely. Together, known as QLoRA, they fit on modest hardware. *From the book:* the example tunes a model with 1.1 billion parameters.
- **Why it matters:** An individual with a free cloud notebook can try it.
- **Practical example:** A small model learns to write in your company’s reply format from a few hundred good examples.
- **Action step:** Before you tune, write down what prompting could not achieve. If the list is empty, stop there.

## Chapter by chapter

Titles follow the [publisher’s contents page](https://www.oreilly.com/library/view/hands-on-large-language/9781098150952/).

### Part 1: Understanding Language Models

| Chapter | Main idea | Important concepts | Practical lesson |
| --- | --- | --- | --- |
| **1. An Introduction to Large Language Models** | How machines went from counting words to writing | Bag of words, word2vec, attention, encoder and decoder models | Know which family a model belongs to |
| **2. Tokens and Embeddings** | Text becomes pieces, then numbers | Tokenizers, contextual embeddings, word2vec, song recommendations | Check how your text is cut |
| **3. Looking Inside Large Language Models** | Follow one token through a transformer | Forward pass, sampling, KV cache, attention, rotary positions | Generation is repeated prediction |

### Part 2: Using Pretrained Language Models

| Chapter | Main idea | Important concepts | Practical lesson |
| --- | --- | --- | --- |
| **4. Text Classification** | Several routes to the same label | Task models, embeddings, zero-shot labels, generative models | Begin with the cheapest one that works |
| **5. Text Clustering and Topic Modeling** | Find themes nobody labelled | UMAP, HDBSCAN, BERTopic | Use the large model only to name topics |
| **6. Prompt Engineering** | Prompts are built, not guessed | Ingredients, examples, chains, reasoning, constrained output | Change one part at a time |
| **7. Advanced Text Generation Techniques and Tools** | Join models with memory and tools | LangChain, conversation memory, ReAct agents | Give the model only the memory it needs |
| **8. Semantic Search and Retrieval-Augmented Generation** | Answer from your own documents | Chunking, dense retrieval, reranking, evaluation | Fix search before you blame the model |
| **9. Multimodal Large Language Models** | Put images and text on one map | Vision transformers, CLIP, BLIP-2 | Images can be searched with words |

### Part 3: Training and Fine-Tuning Language Models

| Chapter | Main idea | Important concepts | Practical lesson |
| --- | --- | --- | --- |
| **10. Creating Text Embedding Models** | Teach a model what counts as similar | Contrastive learning, loss functions, SBERT, TSDAE | Hard negative pairs teach the most |
| **11. Fine-Tuning Representation Models for Classification** | Adapt BERT to your labels | Freezing layers, SetFit, masked language modelling, named entities | Few good examples can be enough |
| **12. Fine-Tuning Generation Models** | Change how a model writes | QLoRA, chat templates, evaluation, DPO | Train a small add-on, then judge it honestly |

## Models and frameworks

### Two families of model

| | Representation models | Generative models |
| --- | --- | --- |
| **Job** | Turn text into useful numbers | Continue a piece of text |
| **Example** | BERT and sentence embedding models | GPT, Llama and Phi |
| **Good for** | Search, sorting, grouping, finding names | Writing, summarising, answering, reasoning |
| **Cost** | Usually low | Usually higher |

### From text to answer

Switch between what happens and why you should care.

{{< steps "What happens" "Why you should care" >}}
Tokens | Text is cut into pieces | Each piece gets a number | This sets the price and the space
Embeddings | Numbers become lists of numbers | Similar meanings sit close | This powers search
Attention | Each position looks at earlier ones | Context changes meaning | Clear context gives better answers
Sampling | One token is chosen, then repeat | Settings control how daring it is | The same prompt can vary
{{< /steps >}}

### Similarity in a few lines

This sample is the digest’s own. Real embeddings have hundreds of numbers. These have three so that you can check them by eye.

```python
import numpy as np

docs = {
    "Refund policy": [0.9, 0.1, 0.0],
    "Opening hours": [0.1, 0.9, 0.1],
    "Shipping times": [0.3, 0.3, 0.9],
}
question = np.array([0.8, 0.2, 0.1])   # "Can I get my money back?"


def similarity(a, b):
    return a @ b / (np.linalg.norm(a) * np.linalg.norm(b))


for title, vector in docs.items():
    print(title, round(similarity(question, np.array(vector)), 2))
```

It prints 0.98 for the refund policy, 0.36 for opening hours and 0.47 for shipping. That comparison is the heart of semantic search.

### Which method for sorting text?

| Your situation | Try first | *From the book’s notebooks*, film reviews |
| --- | --- | --- |
| **No labels** | Compare each text with a description of each label | 0.78 |
| **About 16 examples for each class** | SetFit | 0.84 |
| **Thousands of labels** | Embeddings with logistic regression | 0.85 |
| **Accuracy matters more than cost** | A large generative model | 0.91 |

These are F1 scores, where 1 is perfect. They come from one dataset and from older models, so read them as an order of ideas and not as a ranking.

### How much of a model should you train?

*From the book’s notebooks:* the authors trained BERT on film reviews while freezing different amounts of it. Training everything scored about 0.86. Training only the last blocks and the final layer scored about 0.81. Training only the final layer scored about 0.64. Freezing saves time, but freezing almost everything costs a lot of quality.

## Use it at work

These are this digest’s applications, not examples from the book.

### Software developers

- **Add semantic search to something you own.** Your notes, a wiki or old tickets make a safe first project.
- **Cache embeddings.** A document that has not changed does not need a new one.

### Data analysts

- **Read less, understand more.** Group open-ended answers first, then read a few from each group.
- **Keep a person in the loop.** Topic names written by a model can sound confident and still be wrong.

### Product teams

- **Ask “understand or produce?”** in every planning meeting. It often halves the budget.
- **Show the source.** Answers with a link to the passage earn more trust and are easier to correct.

### Learning and interviews

- **Draw it.** If you can sketch tokens, embeddings, attention and sampling on one page, you can explain most systems.
- **Run the notebooks.** They are free and designed for a free cloud graphics card.

### Privacy and cost

- **Consider local models.** The book runs small models on modest hardware, which matters if text cannot leave your company.
- **Measure the cost of each decision.** One thousand classifications should have a price you know.

## Mistakes to avoid

| Mistake | Why it fails | Do this instead |
| --- | --- | --- |
| **Using a chat model for everything** | It is slow and costly for simple sorting | Try embeddings and a small classifier |
| **Ignoring the tokenizer** | Costs and errors look mysterious | Look at how your own text is cut |
| **Cutting documents at random** | The answer is split across two pieces | Cut by meaning and allow some overlap |
| **Accepting the nearest result** | Something is always nearest, even if nothing fits | Set a limit, and allow “not found” |
| **Skipping the reranker** | Good passages stay in tenth place | Rerank the first 50 |
| **Changing the whole prompt at once** | You do not know what helped | Change one ingredient |
| **Fine-tuning first** | It costs more and may not be needed | Try prompts, examples and search |
| **Trusting one benchmark score** | Your data is different | Keep your own test set |
| **Copying old code without checking** | Libraries change quickly | Use the versions given in the notebook |

## Action plan

You need basic Python. If you do not have it yet, begin with [Python Crash Course](/books/python-crash-course/).

| Timeline | Action |
| --- | --- |
| **Today** (30 minutes) | Paste your own text into a tokenizer. Run the first notebook in the cloud. Write one sentence explaining what an embedding is. |
| **Next 7 days** | Work through chapters 1 to 3 with the notebooks. Draw the path from text to answer from memory. Turn 50 of your own notes into embeddings and search them. |
| **Next 30 days** | Build one classifier and one search tool on your own data. Write 15 test questions and measure both. Add a reranker and measure again. Read part 3 only if you have a reason to adapt a model. |
| **Long term** | Keep a small test set for every task. Compare new models with it before you switch. Return to the diagrams when a new idea confuses you. Follow the authors’ free visual guides for topics newer than the book. |

### Your starter card

- My text data: ______
- Do I need to understand it or produce it? ______
- My 15 test questions are saved in: ______
- The cheapest method I will try first: ______
- The score that would be good enough: ______

## Critical view

It is one of the best visual introductions available. The concepts have lasted better than the code, and the final chapters move fast.

### Strongest ideas

- **The pictures work.** [Goodreads readers](https://www.goodreads.com/book/show/210408850) gave it about 4.3 out of 5 in November 2026, and often praised the diagrams and the notebooks.
- **It gives small models their due.** Many books go straight to chat. This one shows where a cheaper tool is enough.
- **It lets you check.** The code and its results are public, so you can test the claims yourself.

### Limitations

- **Some chapters feel rushed.** Critical readers say that some diagrams are not fully explained and that the fine-tuning chapter needs more examples.
- **The tools have aged.** The notebooks use Phi-3, GPT-3.5 and an early version of LangChain, all from around 2024. Expect to update some of the code.
- **Production is outside its scope.** Monitoring, security, cost control and evaluation in a live product get little space. [AI Engineering](/books/ai-engineering/) and the [LLM Engineer’s Handbook](/books/llm-engineers-handbook/) cover those.

### Claims that need more evidence

| Claim | What to know |
| --- | --- |
| **Embedding search finds meaning better than keywords** | Often, but not always. [Researchers showed](https://www.arxiv.org/abs/2508.21038) that single-vector embeddings have a mathematical limit, and that strong models fail a simple test built to show it. Mixing in keyword search is a sensible defence. |
| **Asking a model to reason step by step improves answers** | It did for models of that time. A [2025 test](https://gail.wharton.upenn.edu/research-and-insights/tech-report-chain-of-thought/) found small or no gains for newer models that already reason, with longer waits. |
| **LoRA is as good as full fine-tuning** | It depends. [One study](https://arxiv.org/abs/2405.09673) on code and maths found that standard LoRA learned less than full training, but also forgot less of what the model already knew. |

### Where the advice may be less effective

These are this digest’s judgements.

- **Complete beginners in Python.** The code moves quickly. Learn functions, lists and dictionaries first.
- **Readers who want to build a model from nothing.** Choose [Build a Large Language Model (From Scratch)](/books/build-a-large-language-model-from-scratch/).
- **Languages other than English.** Most examples are in English. Check embeddings and tokenizers carefully for yours.

## Cheat sheet

### Top 5 lessons

1. **Tokens** set the cost and the limits.
2. **Embeddings** turn meaning into distance.
3. **Reading models** are often cheaper than writing models.
4. **Search quality** decides answer quality.
5. **A few good labels** go a long way.

### Top 5 actions

1. Ask **“understand or produce?”** first.
2. Try **embeddings and a simple classifier**.
3. Build prompts from **parts**, and test one at a time.
4. **Rerank** before you generate.
5. Keep a **test set** made from your own data.

### 3 ideas to remember forever

- A model sees **tokens**, never words.
- **Close** on the map means similar in meaning.
- The **smallest** model that works is the best one.

### One final takeaway

> **Picture what the model is doing before you choose a tool.** If you can see the text become tokens, the tokens become numbers and the numbers become a choice, very little about AI will feel like magic again.

## Sources

**The book and its authors**

- [Publisher’s page and contents](https://www.oreilly.com/library/view/hands-on-large-language/9781098150952/)
- [Authors’ notebooks for every chapter](https://github.com/HandsOnLLM/Hands-On-Large-Language-Models)

**Reviews and recommendations**

- [Goodreads readers](https://www.goodreads.com/book/show/210408850)
- 2026 reading lists: [Travis Media](https://travis.media/blog/ai-reading-list-2026-devs/), [ComputingForGeeks](https://computingforgeeks.com/best-llm-engineering-books/) and [AI Agents Kit](https://aiagentskit.com/blog/best-books-to-learn-ai-and-llms/)

**Independent evidence**

- [On the Theoretical Limitations of Embedding-Based Retrieval](https://www.arxiv.org/abs/2508.21038)
- [The Decreasing Value of Chain of Thought in Prompting](https://gail.wharton.upenn.edu/research-and-insights/tech-report-chain-of-thought/)
- [LoRA Learns Less and Forgets Less](https://arxiv.org/abs/2405.09673)
