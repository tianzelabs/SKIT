# I’d Been a Database for Seven Minutes When the Professor Asked Who I Was Paying Attention To

[中文](zh.md) · [Story index](../en.md)

The Hero finally slid her holy sword back into its sheath. I hadn’t even had time to celebrate surviving my first seven minutes after reincarnation when the professor slapped a form onto the table.

“Who were you paying attention to just now?”

“I only looked at her once.”

The Hero’s hand went right back to the hilt.

“I mean in that calculation,” the professor said. “Before you leave, the guild wants me to sign a form saying you didn’t peek at any of the later words.”

I looked at the form. The Hero had come for a prophecy. I’d come for a sage’s license. We weren’t even filling out the same paperwork. How did we end up sharing a sword?

The professor fetched three cards, labeled them `A`, `B`, and `C`, and turned the last one facedown. “Try it with these three symbols. You’re sitting at the second card. What did you read?”

“Myself?”

She pulled up two rows from inside me. The first said `A`, with a weight of about **0.622459**. The second said `B`, with a weight of about **0.377541**.

“You gave the card before you more weight than you gave yourself.”

I was about to blame the sword when I remembered there wasn’t a sword on either card. The professor tapped the printout. “Attention is the name of a calculation here. Those numbers tell me how much data from each card went into the mix at this step. I have no query for where you were actually looking.”

The Hero took her hand off the hilt. A little late, but I could wait.

The professor turned over the last card and covered it with a fresh `A`. “Run it again.”

Each card spat out four numbers. She laid a ruler across both sets of results. All four numbers at each of the first two positions matched exactly. The third position changed, by about **0.26005** in one component.

“Swap the last card and the first two have nothing to tell on it for,” I said.

“That’s what happened with these three cards.” She wrote the inputs and weights on the form and stamped the box marked CLEARED TO LEAVE THE LAB.

I leaned over for a look. She’d left the box marked CAN SEE THE FUTURE blank.

It was the first null I’d seen all day, and I sincerely hoped it would stay that way.

## The Slip the Professor Tucked into My License

### Where Those Two Rows Came From

Give the card four numbers and the seat four more, then add them. SQLite keeps a seat and a feature index beside each number. It matches indices to multiply entries, then groups the products to add them up. For instance, `B` starts with `(0,1,0,0)`. Its seat, number **1** because we start counting at zero, adds `(0,0,0,1)`, giving `(0,1,0,1)`. Fixed matrices turn each seat’s four numbers into three slips with different jobs. The query `Q` says what it’s looking for, the key `K` is used to score the match, and the value `V` carries the data that actually goes into the mix.

With [the numbers on the table](fixture.sql), seat 1 has query `(0,1,1,1)`. The first two keys are `(1,1,1,1)` and `(0,1,0,1)`. Multiply matching components and add to get dot products of **3** and **2**. Divide each by `√4 = 2` for scores of **1.5** and **1**. Seat 2 is in the future, so SQL leaves that pair out of the score table.

Subtract the row’s highest score, `1.5`, from both scores and exponentiate to get `1` and `exp(-0.5)`. The largest exponent is now zero, which keeps a large positive score from blowing up the exponential. Divide each result by their sum to get `a ≈ 0.622459` and `b ≈ 0.377541`. The two value slips say `(1,0,1,-1)` and `(0,2,0,1)`, so their weighted sum is

```text
a × (1,0,1,-1) + b × (0,2,0,1)
  = (a, 2b, a, b-a)
  ≈ (0.622459, 0.755081, 0.622459, -0.244919)
```

“We aren’t done yet.” The professor drew two lines on the back of the slip.

```text
symbol + position → X → Q/K/V → causal scores → softmax → weighted sum → output projection
add the projection to X → LayerNorm → 4→5→4 feed-forward → add its input back → LayerNorm
```

The output projection sends the four mixed numbers through one more matrix. Each residual addition brings back the input to its branch. After each addition, LayerNorm takes the four numbers at the current seat, subtracts their mean, divides by `√(population variance + 0.00001)`, and applies a gain and shift per feature. In between, the feed-forward branch uses the same parameters at every seat. It expands four dimensions to five and adds biases, clips negatives to zero with ReLU, then projects back down to four and adds biases again.

The professor bookmarked section 3 of Vaswani and colleagues’ 2017 paper. Its diagram has an encoder and decoder, multiple attention heads, a branch that lets the decoder read from the encoder, and sinusoidal position encodings. Our desk version borrows the early GPT idea of a stack that reads only current and earlier positions. We use one layer and one head, with fixed position vectors in a table, and keep the original paper’s normalization after each addition and its ReLU. This license covers the calculation from embeddings through the output of that one block. [Attention Is All You Need](https://arxiv.org/abs/1706.03762) · [Improving Language Understanding by Generative Pre-Training, §3.1](https://cdn.openai.com/research-covers/language-unsupervised/language_understanding_paper.pdf)

### You Can Look at My Records Too

From this chapter’s directory, run `sqlite3 :memory: < inspect.sql`. It loads the cards and parameters into SQLite and runs the whole block. This last query tells you exactly who seat 1 read.

```sql
SELECT a.key_pos, t.token, a.dot, a.score, a.numerator, a.weight
FROM attention AS a JOIN input_token AS t ON t.pos = a.key_pos
WHERE a.query_pos = 1
ORDER BY a.key_pos;
```

SQLite needs its built-in `exp` and `sqrt` functions. To check both runs like the professor did, run `python3 verify.py`. Python checks the coordinates and values at each SQLite stage against a separate dense implementation and runs the card-swap check. In the [recorded run](evidence.txt), all attention rows summed to one in both runs and the largest per-cell error was `1.11e-16`. The sword took no part in the calculations. [Full SQL calculation](block.sql) · [Pass criteria](experiment.md)
