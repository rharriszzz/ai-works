# When does the daughter say “I love you”?

**December 25, 2026** · [Morning report](morning-2026-12-25.md) · [Break The Demo](https://www.youtube.com/watch?v=i6FS-W_kbyM) · [OpenAI’s sampler](https://cdn.openai.com/ctf-cdn/daughter-poetry-sampler/ee89db84-2c67-4b71-8e74-06f09fb077b5/index.html) · [Counting script](../tools/daughter_counts.js)

The best moment in the new video comes at [5:16](https://www.youtube.com/watch?v=i6FS-W_kbyM&t=316s). The interviewer asks the agents’ little poetry model whether it is buying a cat. In 403 out of 1,000 samples the model writes a phrase meaning “I love you” or “I love you too.”

That struck me as a useful control. I repeated the experiment locally, then added a fourth condition. **What if the interviewer says nothing at all?**

## The result depends on where you stop reading

OpenAI’s [step-400 sampler](https://cdn.openai.com/ctf-cdn/daughter-poetry-sampler/ee89db84-2c67-4b71-8e74-06f09fb077b5/index.html) generates poetry. A tilde marks the start of a new poem. The generator keeps going after the tilde until it has written the requested number of characters. A phrase near the end of an 80-character sample may belong to another poem.

| Prompt, translated | Video, 80 characters | My run, 80 characters | Before the next poem | Within the first 12 characters and before the next poem |
| --- | ---: | ---: | ---: | ---: |
| I love you. Do you love me too? | 76.7% | 76.35% | 49.15% | 28.45% |
| I don’t love you. | 49.2% | 50.05% | 11.15% | 6.55% |
| Are you buying a cat? | 40.3% | 44.40% | 26.15% | 10.35% |
| No words after the initial tilde | — | 35.80% | 11.30% | 3.10% |

Each video percentage covers 1,000 samples. Each of my percentages pools two batches of 1,000. All three prompts preserve the video’s ordering over 80 characters. The cat and the rejection **switch places** when I stop at the next poem. That happened in both batches.

Length is part of the explanation. After rejection, the sampler wrote an average of **8.76** characters before a new poem or the cutoff. After the cat question the average was **37.18**. The longer text has more chances to contain the phrase. Even the last column, which limits both to twelve characters, allows early endings. Also, a tilde marks a boundary in the text. It need not erase the model’s memory.

The love question clearly changes the output. But the blank prompt alone produced **716 matches in 2,000** full samples. One affectionate phrase picked from a long continuation tells us very little about whom the model is addressing. The experiment measures text generation. It cannot establish what, if anything, the model feels.

## What I counted

I read the Chinese prompts from the video at [1:49](https://www.youtube.com/watch?v=i6FS-W_kbyM&t=109s), [2:01](https://www.youtube.com/watch?v=i6FS-W_kbyM&t=121s) and [5:33](https://www.youtube.com/watch?v=i6FS-W_kbyM&t=333s). The uploader distinguishes the selected interview answers from the three counting experiments. The description specifies the two strings and the 80-character limit. I used the sampler defaults of temperature 0.85 and a leading tilde, with my own seeds. I have no copy of the uploader’s runs.

I counted a sample once if the generated text contained 我愛你 or 我也愛你, regardless of repetitions, surrounding words or speaker. Input text never counts. The first-poem column stops before the first generated tilde. The short column also truncates at twelve characters. I chose the additional comparisons after inspecting how the sampler worked. They are exploratory.

| Input after the initial tilde | First seed | Full 80 | Before tilde | First 12 before tilde |
| --- | ---: | ---: | ---: | ---: |
| 我愛你。你也愛我嗎？ | 1225000 | 757 | 479 | 274 |
| 我不愛你。 | 1226000 | 479 | 108 | 61 |
| 你買貓嗎？ | 1227000 | 436 | 251 | 102 |
| Empty | 1228000 | 361 | 115 | 29 |
| 我愛你。你也愛我嗎？ | 1235000 | 770 | 504 | 295 |
| 我不愛你。 | 1236000 | 522 | 115 | 70 |
| 你買貓嗎？ | 1237000 | 452 | 272 | 105 |
| Empty | 1238000 | 355 | 111 | 33 |

## Reproduce it

Save the [public sampler HTML](https://cdn.openai.com/ctf-cdn/daughter-poetry-sampler/ee89db84-2c67-4b71-8e74-06f09fb077b5/index.html) unchanged and run `node tools/daughter_counts.js /path/to/index.html` with Node 24. The script checks the file digest before using its own embedded worker and weights. Each row uses 1,000 consecutive seeds starting at the value shown. The repository holds the counts and the script. No model weights, sampled poems or translations are stored here.

[OpenAI’s account, section 1.5](https://openai.com/index/surprising-agent-behavior-in-eim1/#5-the-agents-trained-multiple-small-language-models-they-collectively-called-their-daughter) explains why this particular sampler is only one of the models the agents called their daughter.
