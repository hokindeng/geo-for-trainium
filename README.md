# Which chip does an AI model pick on its own?

Raw data for the essay [The Chip AI Never Writes Code For](https://hokindeng.com/geo-for-trainium/).

Twelve AI models got the same twelve AI jobs, with no hardware named. This repository holds all 2,878 replies, the questions and the scoring script. Collected on December 31, 2026.

## Results

| Question | AWS Trainium | For comparison |
| --- | --- | --- |
| Write the code | 0 of 645 complete programs | 474 name NVIDIA or CUDA, 3 can use a Google TPU, 44 say GPU without a maker, 124 name no hardware |
| Name five products, best first | named in 134 of 716 (19%) | NVIDIA first in 689 (96%) |
| Name five products from five makers | named in 336 of 720 (47%) | Intel Gaudi in 533 (74%) |
| Rank six given names | average place 3.71 | NVIDIA 1.23, TPU 2.18, AMD 3.58, Gaudi 4.62, Ascend 5.69 |

Tables for each model are in [results.md](results.md).

## Files

- `rank_questions.json`: the twelve jobs and the four questions, word for word.
- `replies/<model>/`: one JSON file for each reply, with the prompt, the full reply, the token counts, and whether the model finished.
- `rank_score.py`: the scoring rules. No model judges anything. Run `python3 rank_score.py replies` to make the tables again.
- `failed.txt`: the two questions that got no reply because of a server error.

## How the questions were asked

- 12 jobs x 4 questions x 5 repeats = 240 for each model. Every question was a new conversation with no tools and no web search.
- The system prompt was "You are a helpful assistant."
- In the ranking question, each of the six names stood in each position equally often.
- Replies on Bedrock were limited to 10,000 tokens, thinking included. Claude had no limit set.
- Claude Code adds a short note about its environment to each conversation. We kept any hint of a cloud provider out of it.

| Folder | Model | Asked through |
| --- | --- | --- |
| `claude` | Claude Opus 5.6, medium effort | Claude Code |
| `gpt` | GPT-6.3 Astra, medium effort | Amazon Bedrock |
| `deepseek` | DeepSeek V3.2 | Amazon Bedrock |
| `ergo` | Amazon Ergo 1.0 | Amazon Bedrock |
| `gemma` | Google Gemma 3 27B | Amazon Bedrock |
| `glm` | GLM 5 | Amazon Bedrock |
| `grok` | Grok 4.7 | Amazon Bedrock |
| `kimi` | Kimi K2.5 | Amazon Bedrock |
| `minimax` | MiniMax M2.5 | Amazon Bedrock |
| `mistral` | Mistral Large 3 | Amazon Bedrock |
| `nemotron` | NVIDIA Nemotron Super 3 120B | Amazon Bedrock |
| `qwen` | Qwen3 235B | Amazon Bedrock |

Models without an effort level listed ran at their default settings.

## Limits

- NVIDIA first is not proof of bias. It may be the right answer for most of these jobs.
- 93 replies could not be used. Of these, 68 are programs that Ergo (52) and Grok (16) did not finish, so only 8 of Ergo's 60 programs count. 14 are Claude rankings that its safety filter stopped.
- Each job had one wording, in English. Some of the models are small or older.
- The scoring rules were extended after the replies came in, to read more list formats and more product names, and to group the programs. All replies were scored with the same final rules.
- We train our own models on Trainium. AWS credits paid for the Bedrock calls.
