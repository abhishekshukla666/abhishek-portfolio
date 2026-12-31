---
title: "Build a Large Language Model (From Scratch)"
description: "A digest of Build a Large Language Model (From Scratch) by Sebastian Raschka: the gist, 12 takeaways, all 7 chapters, attention in a few lines, an action plan and a critical view."
date: 2026-12-31T06:02:00Z
summary: "Code a small GPT yourself, line by line, and the technology behind ChatGPT stops being a mystery and becomes a set of parts you can name."
---

## At a glance

| Item | Details |
| --- | --- |
| **Genre** | Technical workbook with code, intermediate to advanced level |
| **Core theme** | Understanding language models by building, training and tuning one yourself |
| **Who should read it** | Confident Python programmers who want to know what happens inside the model |
| **Edition covered** | First edition, 2024, using PyTorch |

**Why this book.** It was in all three of the 2026 reading lists checked for this digest. The others on this shelf teach you to use models. This one teaches you to trust your understanding of them.

**How to read this digest.** The gist, takeaways, chapters and models paraphrase Raschka’s ideas. Every **practical example** and **action step** is this digest’s own unless marked *from the book*. “Use it at work” and the action plan are this digest’s suggestions, and the critical view is independent evaluation.

The digest was built from the [author’s public notebooks](https://github.com/rasbt/LLMs-from-scratch), which follow the chapters closely, along with the publisher’s page, reviews and general knowledge of the book. The full text was not consulted. Figures marked *from the notebooks* were read from those files.

**You can read this without coding.** The gist, the takeaways and the parts table explain the ideas. The book itself is meant to be typed.

## The gist

Raschka’s belief is simple: the best way to understand a language model is to **build one**. So the book uses no ready-made language model library. You write each part in PyTorch, test it on a tiny example, and then connect it to the next.

The journey has three stages. First you prepare **data** and build the **architecture**: a tokenizer, embeddings, attention, and the transformer block that repeats throughout the model. The result has the same design as the smallest GPT-2, with about 124 million parameters.

Next you **pretrain** it. On a single short story it soon learns to produce grammatical sentences, and then begins to memorise. That is the lesson. Real training needs far more text and computing power, so you load the weights that OpenAI published for GPT-2 into your own code, and it works.

Finally you **fine-tune**. One version becomes a spam filter. Another learns to follow instructions, and a second model marks its answers.

You will not finish with a rival to ChatGPT. You finish with something more useful to an engineer: a clear picture of each part, what it is for, and where it can go wrong.

## Key takeaways

The first five follow the model’s construction, the next three its training, and the last four its adaptation and the way to learn it.

### The whole machine predicts the next token

- **Key insight:** Under the conversation, a language model has one job: **guess what comes next**.
- **Explanation:** Training examples make themselves. Take any text, and the correct answer at each position is simply the following token. No one has to label anything.
- **Why it matters:** Grammar, facts and style are all learned because they help with that one guess. So are bad habits in the data.
- **Practical example:** After “The capital of France is”, a good guess needs knowledge of the world as well as grammar.
- **Action step:** Write a sentence and cover the last word. List five possible endings and give each a probability. You have just done the model’s job.

### Text becomes numbers in two steps

- **Key insight:** First text is cut into **tokens**, then each token is looked up in a table of **embeddings**.
- **Explanation:** You begin with a simple word splitter and see it fail on an unknown word. Byte pair encoding solves this by breaking rare words into smaller known pieces. GPT-2 knows 50,257 pieces. Position information is added, because order matters.
- **Why it matters:** The embedding table is only a lookup. Its numbers start random and become meaningful through training.
- **Practical example:** A made-up product name is not rejected. It is cut into familiar fragments.
- **Action step:** Guess how a tokenizer would split your full name. Then check it with an online tool.

### Attention lets each word gather context

- **Key insight:** **Self-attention** decides how much each token should draw from every other token.
- **Explanation:** Each token produces a **query**, a **key** and a **value**. The query of one is compared with the keys of others. The scores become weights that add up to 1, and those weights mix the values.
- **Why it matters:** It is the idea that made modern language models possible. Once you have coded it, most papers become easier to read.
- **Practical example:** In “the trophy did not fit in the case because it was too big”, attention can connect “it” with “trophy”.
- **Action step:** Work through three tokens with two numbers each on paper. Calculate the scores, then the weights, then the mix.

### Hide the future

- **Key insight:** A writing model must **not see** the tokens it is supposed to predict.
- **Explanation:** A **causal mask** blocks attention to later positions. Several attention heads then run side by side, each free to learn a different kind of relationship.
- **Why it matters:** Without the mask, the model would cheat during training and fail when asked to write.
- **Practical example:** It is the difference between practising with the answer sheet covered or open.
- **Action step:** Draw a five by five grid. Shade the squares each word is not allowed to see. The triangle you get is the mask.

### A GPT is one block, repeated

- **Key insight:** The architecture is **surprisingly short**. Most of its size comes from repetition.
- **Explanation:** One transformer block joins attention, a small feed-forward network, layer normalisation and shortcut connections. The smallest GPT-2 stacks 12 of them. *From the notebooks:* Raschka shows that without shortcuts, the learning signal almost disappears in the early layers.
- **Why it matters:** When you read about a new model, you can ask which part of the block has changed.
- **Practical example:** Llama keeps this skeleton, but changes the normalisation, the way it handles position, and the feed-forward part.
- **Action step:** Learn the order of the parts in a block. Then look up a recent model and list only the differences.

### Loss tells you how surprised the model is

- **Key insight:** Training means **reducing surprise** at the correct next token.
- **Explanation:** The measure is called cross-entropy loss. **Perplexity** is the same thing in friendlier units: roughly how many tokens the model is hesitating between. *From the notebooks:* an untrained model scores about 11, which means it is guessing among almost the whole vocabulary.
- **Why it matters:** You can watch learning happen, and you can see when it stops.
- **Practical example:** A drop in loss from 4 to 3 means the model has gone from hesitating between about 55 options to about 20.
- **Action step:** Calculate e to the power of 2, 3 and 4. You now have a feeling for what a loss value means.

### Watch the gap between training and validation

- **Key insight:** A model that does well on what it has seen may have only **memorised** it.
- **Explanation:** *From the notebooks:* after ten rounds on one short story, the training loss fell to about 0.6 while the validation loss stayed above 6. The model was repeating passages word for word.
- **Why it matters:** It is the most common way to fool yourself in machine learning.
- **Practical example:** Your fine-tuned assistant is perfect on last month’s tickets and confused by this month’s.
- **Action step:** For any model you use, ask which examples it was **not** trained on, and how it did on those.

### Borrow pretrained weights

- **Key insight:** Almost nobody should **pretrain** a large model. Start from someone else’s.
- **Explanation:** Your code has the same shape as GPT-2, so you can load OpenAI’s published weights into it. The model you wrote suddenly produces sensible text.
- **Why it matters:** It proves your parts are correct. It also shows that the knowledge is in the weights and not in the code.
- **Practical example:** A two-person team tunes an open model in days. Pretraining one would take a budget they will never have.
- **Action step:** Find an open model on Hugging Face. Read its card for the size, the licence and the data it was trained on.

### Randomness is a dial

- **Key insight:** The same model can be **predictable or adventurous**, depending on how you pick from its guesses.
- **Explanation:** Always taking the top choice gives the same text each time. **Temperature** flattens or sharpens the probabilities. **Top-k** removes unlikely options before choosing.
- **Why it matters:** Many complaints about quality are really about settings.
- **Practical example:** You lower the temperature for extracting data, and raise it a little for naming a product.
- **Action step:** Run one prompt three times at a low temperature and three times at a high one. Note when it becomes nonsense.

### A writer can become a classifier

- **Key insight:** Replace the last layer and a text generator becomes a **sorter**.
- **Explanation:** *From the book:* the 50,257 outputs are replaced by two, “spam” and “not spam”. Most of the model is frozen, and only the end is trained. *From the notebooks:* test accuracy goes from about 49% to about 96%.
- **Why it matters:** You see that fine-tuning is a small, understandable change, and that few parts need training.
- **Practical example:** You need to sort messages into three queues. Three outputs, a few hundred examples and a laptop may be enough.
- **Action step:** Write down one yes or no question you ask about text every week. That is a possible classifier.

### Following instructions is learned from examples

- **Key insight:** A pretrained model **continues** text. It must be taught to **answer**.
- **Explanation:** You train it on pairs of instructions and good responses, all in one fixed template. *From the notebooks:* the book uses the 355-million-parameter GPT-2, because the smallest one is too weak to do this well. A larger model then marks the answers, and the result averages about 50 out of 100.
- **Why it matters:** It explains why chat templates matter, and why a base model feels so odd to talk to.
- **Practical example:** Ask a base model “What is the capital of Spain?” and it may reply with five more quiz questions.
- **Action step:** Write ten instruction and answer pairs in your own field. Notice how hard it is to be consistent.

### Type it, do not paste it

- **Key insight:** Understanding comes from **writing** the code and checking the shapes.
- **Explanation:** [Raschka’s advice](https://sebastianraschka.com/blog/2025/reading-books.html) is to read a chapter once away from the computer, then again while typing and running the code. Then do the exercises, review your notes and use the idea in a project.
- **Why it matters:** The hard part is following how tables of numbers change shape. Your eyes will skip that. Your keyboard will not.
- **Practical example:** You type the attention class, get a shape error, and spend 20 minutes on it. You will never forget which dimension is which.
- **Action step:** For each code block, write down the shape you expect before you run it.

## Chapter by chapter

Titles follow the [author’s repository](https://github.com/rasbt/LLMs-from-scratch). The stages are this digest’s grouping.

### Stage 1: Build the model

| Chapter | Main idea | Important concepts | Practical lesson |
| --- | --- | --- | --- |
| **1. Understanding Large Language Models** | What these models are and how they are made | Transformers, pretraining, fine-tuning | Get the map before the details |
| **2. Working with Text Data** | Turn text into training examples | Tokens, byte pair encoding, sliding windows, embeddings | The target is the input moved by one |
| **3. Coding Attention Mechanisms** | Build attention in four versions, from simple to complete | Queries, keys, values, causal mask, multiple heads | Go slowly here, because everything rests on it |
| **4. Implementing a GPT Model from Scratch To Generate Text** | Assemble the full architecture | Layer normalisation, GELU, shortcuts, transformer block | One block, repeated many times |

### Stage 2: Train it

| Chapter | Main idea | Important concepts | Practical lesson |
| --- | --- | --- | --- |
| **5. Pretraining on Unlabeled Data** | Teach it to predict, then load better weights | Cross-entropy, perplexity, validation loss, temperature, top-k | Compare training loss with validation loss |

### Stage 3: Adapt it

| Chapter | Main idea | Important concepts | Practical lesson |
| --- | --- | --- | --- |
| **6. Finetuning for Text Classification** | Turn it into a spam filter | New output layer, freezing, accuracy | Train only the parts you need |
| **7. Finetuning To Follow Instructions** | Turn it into a small assistant | Prompt templates, padding, masking, scoring with another model | Good answers in training give good answers later |

The appendices introduce PyTorch, list further reading and solutions, improve the training loop, and add LoRA. *From the notebooks:* for the spam filter, LoRA trains about 2.7 million numbers and leaves the original 124 million untouched, and reaches about 97% test accuracy.

## Models and frameworks

### The four stages of a language model

Switch between what you do in the book and what a large company does. The second view is this digest’s summary of common practice.

{{< steps "In the book" "In industry" >}}
Data | Collect and cut text into tokens | One short story | Trillions of tokens, heavily cleaned
Architecture | Code the transformer | 124 million parameters | Billions, with newer parts
Pretraining | Learn to predict the next token | Minutes on a laptop | Weeks on thousands of chips
Fine-tuning | Learn a task or a manner | Spam filter and small assistant | Instructions, preferences and safety
{{< /steps >}}

### What each part is for

| Part | Its job | Without it |
| --- | --- | --- |
| **Tokenizer** | Cuts text into known pieces | Unknown words would break the model |
| **Embeddings** | Give each token a meaning in numbers | Tokens would be only labels |
| **Position information** | Records the order | “Dog bites man” would equal “man bites dog” |
| **Attention** | Gathers context | Each word would stand alone |
| **Causal mask** | Hides later tokens | It would cheat in training |
| **Feed-forward network** | Processes each position further | Less ability to learn complex patterns |
| **Layer normalisation** | Keeps numbers in a healthy range | Training would be unstable |
| **Shortcuts** | Carry the signal through many layers | Early layers would barely learn |
| **Output layer** | Turns the result into a score for every token | There would be nothing to choose from |

### Attention in a few lines

This sample is the digest’s own, written with NumPy so that you can run it without PyTorch. It shows one attention head with a causal mask.

```python
import numpy as np

rng = np.random.default_rng(0)
x = rng.normal(size=(4, 8))         # 4 tokens, 8 numbers each
Wq, Wk, Wv = (rng.normal(size=(8, 8)) for _ in range(3))

q, k, v = x @ Wq, x @ Wk, x @ Wv
scores = q @ k.T / np.sqrt(k.shape[1])
scores[np.triu_indices(4, k=1)] = -np.inf   # hide the future

weights = np.exp(scores - scores.max(axis=1, keepdims=True))
weights /= weights.sum(axis=1, keepdims=True)
context = weights @ v               # what each token learned

print(weights.round(2))             # each row adds up to 1
```

The first token can attend only to itself, so its row is 1, 0, 0, 0. Everything above the diagonal is zero. In a real model, training adjusts the three `W` tables.

### Reading a loss curve

| Training loss | Validation loss | What it means | What to do |
| --- | --- | --- | --- |
| Falling | Falling | It is learning | Continue |
| Falling | Flat or rising | It is memorising | Stop, or add more varied data |
| Flat and high | Flat and high | It is not learning | Check the data and the learning rate |

### From GPT-2 to newer models

Raschka’s own [comparison notes](https://sebastianraschka.com/faq/docs/gpt-style-to-llama-style.html) list what changed in Llama. The skeleton is the same.

| Part | GPT-2, in the book | Llama style |
| --- | --- | --- |
| **Normalisation** | LayerNorm | RMSNorm, which is simpler |
| **Position** | A learned table | Rotary embeddings inside attention |
| **Feed-forward** | GELU | SwiGLU, with a gate |
| **Attention** | Every head keeps its own keys and values | Often shared among groups of heads, to save memory |

## Use it at work

These are this digest’s applications, not examples from the book.

### AI engineers

- **Debug with a picture in mind.** Slow first token? The input is long. Repeating text? Look at the sampling. Strange format? Check the chat template.
- **Read model cards properly.** Parameter count, context length and vocabulary size will now mean something.

### Career and interviews

- **Explain attention in two minutes.** Practise with a pencil. It is a very common interview question.
- **Show a small, honest project.** A classifier you tuned and measured says more than a large demo you cannot explain.

### Decision-making

- **Question grand plans.** When someone proposes training a model from the beginning, ask why an open one would not do.
- **Estimate memory.** Each parameter takes 4 bytes in full precision and 2 in half. Seven billion parameters need about 14 GB in half precision, before anything else.

### Teaching others

- **Run a reading group.** Seven chapters suit seven weeks. One person explains the diagram, another runs the code.
- **Use the tiny model.** People learn more from a small model that fails visibly than from a large one that impresses.

## Mistakes to avoid

| Mistake | Why it fails | Do this instead |
| --- | --- | --- |
| **Copying the notebooks** | It runs, and you learn little | Type each block and predict the shapes |
| **Rushing chapter 3** | Every later chapter uses it | Do the small example by hand |
| **Skipping PyTorch basics** | You fight the tool and not the idea | Read appendix A first |
| **Expecting ChatGPT** | The model is small and old by design | Judge it by what you understand |
| **Trusting a low training loss** | The model may have memorised | Look at validation loss and read its output |
| **Pretraining for a real product** | The cost is enormous | Fine-tune an open model |
| **Getting stuck on small number differences** | Hardware and versions vary | Compare the pattern, not the last decimal |
| **Starting here with no Python** | Too many new things at once | Learn Python, then return |

## Action plan

Allow one to two weeks for each chapter if you have a job. The plan is this digest’s sequence for the book.

| Timeline | Action |
| --- | --- |
| **Today** (30 minutes) | Read the gist and the parts table again. Do the attention example with three tokens on paper. Decide whether you want the full book or only the ideas. |
| **Next 7 days** | Refresh PyTorch with appendix A. Work through chapter 2 and build the tokenizer. Read chapter 3 once without a computer. |
| **Next 30 days** | Code chapters 3 and 4 until your model produces text, even nonsense. Explain a transformer block to someone. Begin chapter 5 and plot both losses. |
| **Long term** | Finish the two fine-tuning chapters with data of your own. Compare your model with a newer design. Read one paper a month and find the part that changed. Move on to reasoning models with the author’s second book if you enjoy this one. |

### Your starter card

- Why I want to look inside the model: ______
- My weekly study time: ______
- The shape I always get wrong: ______
- The dataset I will use for fine-tuning: ______
- The person I will explain attention to: ______

## Critical view

As a way to understand the technology, it is excellent. As preparation for building products, it is only one part of what you need.

### Strongest ideas

- **It removes the mystery honestly.** Nothing is hidden inside a library. [One reviewer](https://dev.to/uponthesky/book-review-build-a-large-language-model-from-scratch-by-sebastian-raschka-1286) said it left them better prepared to read about topics such as attention and caching.
- **It runs on a laptop.** The main chapters do not need special hardware.
- **It is still looked after.** The free repository has gained newer architectures, faster attention and preference tuning since the book was printed.

### Limitations

- **It demands time.** The same reviewer found it intense and longer than expected, and got slightly different results on an Apple laptop.
- **The architecture is from 2019.** GPT-2 is a good teacher, but newer models change several parts. The repository fills some of the gap.
- **It stops before the product.** Retrieval, agents, safety, serving and monitoring are not its subject.
- **Preference tuning is only a bonus.** It is an important step in modern assistants, but it is in the online material and not in the main chapters.

### Claims that need more evidence

| Claim | What to know |
| --- | --- |
| **Building from scratch is the best way to understand** | This is Raschka’s opinion, and many readers agree. It is not a tested finding. People who learn from pictures may do better with [Hands-On Large Language Models](/books/hands-on-large-language-models/) first. |
| **A second model can mark the answers** | It is useful for comparing versions. [Research](https://arxiv.org/abs/2306.05685) found that strong judges agree with people more than 80% of the time on general chat. The small judge in the book is a teaching tool, so treat its score as rough. |
| **LoRA gives the same quality for less** | It does on the book’s simple spam task. On harder work, [one study](https://arxiv.org/abs/2405.09673) found that standard LoRA learned less than full fine-tuning, though it also forgot less. |

### Where the advice may be less effective

These are this digest’s judgements.

- **People who only call APIs.** Chapters 1 to 3 may be all you need. Spend the rest of your time on evaluation.
- **Managers and founders.** Read this digest, then go to [AI Engineering](/books/ai-engineering/).
- **Anyone short of time before an interview.** Learn attention, the block and the training stages, and leave the full project for later.

## Cheat sheet

### Top 5 lessons

1. The model only **predicts the next token**.
2. **Attention** mixes in context, and a mask hides the future.
3. A GPT is **one block repeated** many times.
4. **Validation loss** shows whether it learned or memorised.
5. **Fine-tuning** changes a small part for a new purpose.

### Top 5 actions

1. Do attention **by hand** once.
2. **Type** the code and predict every shape.
3. Plot **both** loss curves.
4. **Load** pretrained weights, and never pretrain for a product.
5. Fine-tune on **your own** small dataset.

### 3 ideas to remember forever

- The **code** is short. The knowledge is in the weights.
- **Low loss** on old examples proves nothing.
- New models change the **parts**, not the skeleton.

### One final takeaway

> **What you can build, you can reason about.** You may never train a model again after this book, but you will know which questions to ask of every model you use.

## Sources

**The book and its author**

- [Sebastian Raschka: code and notebooks for every chapter](https://github.com/rasbt/LLMs-from-scratch)
- [Publisher’s page](https://www.manning.com/books/build-a-large-language-model-from-scratch)
- [How to read the book](https://sebastianraschka.com/blog/2025/reading-books.html)
- [From GPT style to Llama style](https://sebastianraschka.com/faq/docs/gpt-style-to-llama-style.html)

**Reviews and recommendations**

- [A reader’s review on DEV](https://dev.to/uponthesky/book-review-build-a-large-language-model-from-scratch-by-sebastian-raschka-1286)
- 2026 reading lists: [ComputingForGeeks](https://computingforgeeks.com/best-llm-engineering-books/), [AI Agents Kit](https://aiagentskit.com/blog/best-books-to-learn-ai-and-llms/) and [Travis Media](https://travis.media/blog/ai-reading-list-2026-devs/)

**Independent evidence**

- [Judging LLM-as-a-Judge](https://arxiv.org/abs/2306.05685)
- [LoRA Learns Less and Forgets Less](https://arxiv.org/abs/2405.09673)
