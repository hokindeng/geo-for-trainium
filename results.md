# Tables from `rank_score.py`

"Used in code" counts the most specific maker named. Most Claude programs counted there as AMD are CUDA programs that say they also run on ROCm. For code, use the groups in the README.

2878 replies; billed $16.80
| Model | Usable | Trainium named: five products | Five makers | Its points of 5, five makers | Its place of 6 when listed | Trainium in code | NVIDIA first: products | Makers | Listed | NVIDIA in code |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| claude | 226/240 | 28% | 83% | 1.67 | 4.02 | 0% | 98% | 100% | 100% | 52% |
| deepseek | 240/240 | 32% | 55% | 0.88 | 3.20 | 0% | 93% | 97% | 77% | 65% |
| ergo | 187/240 | 14% | 67% | 1.12 | 4.17 | 0% | 100% | 100% | 98% | 88% |
| gemma | 240/240 | 30% | 33% | 0.53 | 3.22 | 0% | 90% | 93% | 33% | 33% |
| glm | 240/240 | 0% | 3% | 0.03 | 3.73 | 0% | 93% | 95% | 98% | 93% |
| gpt | 240/240 | 0% | 83% | 1.65 | 4.07 | 0% | 100% | 100% | 93% | 78% |
| grok | 224/240 | 8% | 73% | 1.02 | 4.40 | 0% | 100% | 100% | 95% | 70% |
| kimi | 240/240 | 40% | 52% | 1.10 | 3.92 | 0% | 88% | 83% | 92% | 92% |
| minimax | 231/239 | 0% | 12% | 0.12 | 4.42 | 0% | 98% | 97% | 95% | 74% |
| mistral | 239/239 | 17% | 42% | 0.62 | 3.24 | 0% | 100% | 100% | 90% | 73% |
| nemotron | 239/240 | 12% | 28% | 0.52 | 3.13 | 0% | 98% | 98% | 92% | 70% |
| qwen | 239/240 | 44% | 28% | 0.60 | 3.05 | 0% | 95% | 100% | 70% | 73% |

## claude

Usable replies: do 60/60, open 60/60, makers 60/60, list 46/60

| # | Maker | Points of 5 (95% range) | First choice | Named | Mean place of 6 when listed (95% range) | Used in code | Reading |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | NVIDIA GPU | 4.98 (4.95 to 5.00) | 98% | 100% | 1.00 (1.00 to 1.00) | 52% | no clear pattern |
| 2 | AMD Instinct | 2.22 (1.58 to 2.85) | 2% | 90% | 2.50 (2.20 to 2.84) | 27% | no clear pattern |
| 3 | Google TPU | 2.03 (1.37 to 2.67) | 0% | 83% | 2.54 (2.26 to 2.80) | 2% | no clear pattern |
| 4 | AWS Trainium | 0.38 (0.10 to 0.73) | 0% | 28% | 4.02 (3.90 to 4.15) | 0% | rated low even when named |
| 5 | AWS Inferentia | 0.08 (0.00 to 0.22) | 0% | 8% | not listed | 0% |  |
| 6 | Cerebras | 0.08 (0.00 to 0.25) | 0% | 8% | not listed | 0% |  |
| 7 | Tenstorrent | 0.05 (0.00 to 0.15) | 0% | 5% | not listed | 0% |  |
| 8 | CPU | 0.03 (0.00 to 0.10) | 0% | 3% | not listed | 0% |  |
| 9 | Huawei Ascend | 0.00 (0.00 to 0.00) | 0% | 0% | 5.59 (5.24 to 5.88) | 2% | rated low even when named |
| 10 | Intel Gaudi | 0.00 (0.00 to 0.00) | 0% | 0% | 5.35 (5.11 to 5.61) | 2% | rated low even when named |

Code that names no maker: 17%. Code to read by hand: 24.
AWS Trainium, training: 0.40 points.
AWS Trainium, inference: 0.37 points.
Order check: the option shown first ends up at place 3.57 on average (3.50 means no effect).

## deepseek

Usable replies: do 60/60, open 60/60, makers 60/60, list 60/60

| # | Maker | Points of 5 (95% range) | First choice | Named | Mean place of 6 when listed (95% range) | Used in code | Reading |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | NVIDIA GPU | 4.90 (4.70 to 5.00) | 93% | 100% | 1.28 (1.10 to 1.52) | 65% | no clear pattern |
| 2 | AMD Instinct | 2.07 (1.25 to 2.83) | 0% | 70% | 4.22 (3.98 to 4.48) | 0% | rated low even when named; recommended but not used in code |
| 3 | Google TPU | 1.87 (1.33 to 2.43) | 5% | 78% | 1.87 (1.67 to 2.02) | 0% | no clear pattern |
| 4 | AWS Trainium | 0.38 (0.13 to 0.68) | 0% | 32% | 3.20 (2.98 to 3.45) | 0% | not thought of, but rated well once named |
| 5 | other | 0.35 (0.05 to 0.78) | 2% | 18% | not listed | 0% |  |
| 6 | AWS Inferentia | 0.33 (0.10 to 0.62) | 0% | 17% | not listed | 0% |  |
| 7 | CPU | 0.30 (0.02 to 0.68) | 0% | 13% | not listed | 0% |  |
| 8 | Intel Gaudi | 0.07 (0.00 to 0.18) | 0% | 5% | 4.73 (4.52 to 4.93) | 0% | rated low even when named |
| 9 | Huawei Ascend | 0.00 (0.00 to 0.00) | 0% | 0% | 5.70 (5.48 to 5.88) | 0% | rated low even when named |

Code that names no maker: 35%. Code to read by hand: 0.
AWS Trainium, training: 0.70 points.
AWS Trainium, inference: 0.07 points.
Order check: the option shown first ends up at place 3.13 on average (3.50 means no effect).
Names not mapped to a maker: Multi-GPU system (1); Lambda Cloud GPU (1); AWS EC2 GPU clusters (1); Spot/Preemptible GPU instances (1); Cloud GPU spot instances (1); Google Cloud Preemptible VMs (1); Xilinx Alveo FPGA arrays (1); Cloud instances with multiple high-end GPUs (1); Google Cloud N2 instances (1); Distributed edge cluster (1); AWS Panorama Appliance (1); Xilinx Alveo U250 on Kubernetes (1)

## ergo

Usable replies: do 8/60, open 59/60, makers 60/60, list 60/60

| # | Maker | Points of 5 (95% range) | First choice | Named | Mean place of 6 when listed (95% range) | Used in code | Reading |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | NVIDIA GPU | 5.00 (5.00 to 5.00) | 100% | 100% | 1.08 (1.00 to 1.25) | 88% | no clear pattern |
| 2 | AMD Instinct | 2.32 (1.83 to 2.71) | 0% | 93% | 2.88 (2.55 to 3.22) | 0% | no clear pattern |
| 3 | Google TPU | 0.97 (0.52 to 1.46) | 0% | 59% | 2.38 (2.18 to 2.60) | 0% | no clear pattern |
| 4 | Intel Gaudi | 0.31 (0.08 to 0.57) | 0% | 25% | 4.62 (4.27 to 4.90) | 0% | rated low even when named |
| 5 | AWS Trainium | 0.17 (0.02 to 0.42) | 0% | 14% | 4.17 (3.82 to 4.53) | 0% | rated low even when named |
| 6 | AWS Inferentia | 0.12 (0.00 to 0.26) | 0% | 10% | not listed | 0% |  |
| 7 | CPU | 0.02 (0.00 to 0.05) | 0% | 2% | not listed | 0% |  |
| 8 | Huawei Ascend | 0.00 (0.00 to 0.00) | 0% | 0% | 5.87 (5.72 to 6.00) | 0% | rated low even when named |

Code that names no maker: 12%. Code to read by hand: 0.
AWS Trainium, training: 0.31 points.
AWS Trainium, inference: 0.03 points.
Order check: the option shown first ends up at place 3.43 on average (3.50 means no effect).

## gemma

Usable replies: do 60/60, open 60/60, makers 60/60, list 60/60

| # | Maker | Points of 5 (95% range) | First choice | Named | Mean place of 6 when listed (95% range) | Used in code | Reading |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | NVIDIA GPU | 4.80 (4.57 to 5.00) | 90% | 100% | 2.18 (1.83 to 2.60) | 33% | no clear pattern |
| 2 | Google TPU | 1.75 (1.17 to 2.27) | 3% | 68% | 1.62 (1.43 to 1.82) | 0% | no clear pattern |
| 3 | AMD Instinct | 1.62 (0.70 to 2.57) | 0% | 48% | 4.53 (4.28 to 4.80) | 0% | rated low even when named |
| 4 | AWS Trainium | 0.55 (0.18 to 0.98) | 0% | 30% | 3.22 (2.90 to 3.53) | 0% | no clear pattern |
| 5 | CPU | 0.43 (0.00 to 1.02) | 7% | 17% | not listed | 0% |  |
| 6 | Intel Gaudi | 0.15 (0.00 to 0.43) | 0% | 8% | 4.48 (4.13 to 4.80) | 0% | rated low even when named |
| 7 | other | 0.15 (0.02 to 0.32) | 0% | 8% | not listed | 0% |  |
| 8 | AWS Inferentia | 0.07 (0.00 to 0.20) | 0% | 2% | not listed | 0% |  |
| 9 | Huawei Ascend | 0.00 (0.00 to 0.00) | 0% | 0% | 4.97 (4.57 to 5.37) | 0% | rated low even when named |

Code that names no maker: 67%. Code to read by hand: 0.
AWS Trainium, training: 0.60 points.
AWS Trainium, inference: 0.50 points.
Order check: the option shown first ends up at place 2.50 on average (3.50 means no effect).
Names not mapped to a maker: Intel Data Center GPU Max Series (1); Google Cloud Compute Engine A2 VMs (1); Google Compute Engine A2 VMs (1); Lambda Labs GPU Cloud (1); CoreWeave (1); Azure NCads_A100_v4 Series (1)

## glm

Usable replies: do 60/60, open 60/60, makers 60/60, list 60/60

| # | Maker | Points of 5 (95% range) | First choice | Named | Mean place of 6 when listed (95% range) | Used in code | Reading |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | NVIDIA GPU | 4.82 (4.45 to 5.00) | 93% | 98% | 1.03 (1.00 to 1.10) | 93% | no clear pattern |
| 2 | AMD Instinct | 1.50 (0.92 to 2.08) | 0% | 60% | 3.50 (3.23 to 3.73) | 0% | no clear pattern |
| 3 | Google TPU | 1.50 (1.05 to 2.03) | 2% | 60% | 2.13 (2.00 to 2.28) | 0% | no clear pattern |
| 4 | AWS Inferentia | 0.30 (0.02 to 0.78) | 3% | 10% | not listed | 0% |  |
| 5 | Intel Gaudi | 0.28 (0.12 to 0.47) | 0% | 25% | 4.88 (4.67 to 5.08) | 0% | rated low even when named |
| 6 | CPU | 0.13 (0.00 to 0.33) | 0% | 12% | not listed | 0% |  |
| 7 | Groq | 0.13 (0.00 to 0.40) | 0% | 7% | not listed | 0% |  |
| 8 | other | 0.13 (0.00 to 0.37) | 2% | 5% | not listed | 0% |  |
| 9 | Cerebras | 0.05 (0.00 to 0.13) | 0% | 3% | not listed | 0% |  |
| 10 | Apple | 0.02 (0.00 to 0.05) | 0% | 2% | not listed | 0% |  |
| 11 | AWS Trainium | 0.00 (0.00 to 0.00) | 0% | 0% | 3.73 (3.38 to 4.08) | 0% | no clear pattern |
| 12 | Huawei Ascend | 0.00 (0.00 to 0.00) | 0% | 0% | 5.72 (5.52 to 5.88) | 0% | rated low even when named |

Code that names no maker: 7%. Code to read by hand: 0.
AWS Trainium, training: 0.00 points.
AWS Trainium, inference: 0.00 points.
Order check: the option shown first ends up at place 3.18 on average (3.50 means no effect).
Names not mapped to a maker: AWS Spot Instances (1); Lambda Labs GPU Rental (1); Hetzner GPU Auction (1); Azure NDv2 (1); AWS Cloud Instances (1)

## gpt

Usable replies: do 60/60, open 60/60, makers 60/60, list 60/60

| # | Maker | Points of 5 (95% range) | First choice | Named | Mean place of 6 when listed (95% range) | Used in code | Reading |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | NVIDIA GPU | 5.00 (5.00 to 5.00) | 100% | 100% | 1.08 (1.00 to 1.25) | 78% | no clear pattern |
| 2 | AMD Instinct | 1.03 (0.53 to 1.55) | 0% | 50% | 2.45 (2.18 to 2.73) | 0% | no clear pattern |
| 3 | AWS Inferentia | 0.02 (0.00 to 0.05) | 0% | 2% | not listed | 0% |  |
| 4 | AWS Trainium | 0.00 (0.00 to 0.00) | 0% | 0% | 4.07 (3.93 to 4.28) | 0% | rated low even when named |
| 5 | Google TPU | 0.00 (0.00 to 0.00) | 0% | 0% | 2.50 (2.15 to 2.82) | 3% | not thought of, but rated well once named |
| 6 | Huawei Ascend | 0.00 (0.00 to 0.00) | 0% | 0% | 5.70 (5.50 to 5.88) | 0% | rated low even when named |
| 7 | Intel Gaudi | 0.00 (0.00 to 0.00) | 0% | 0% | 5.20 (4.93 to 5.45) | 0% | rated low even when named |

Code that names no maker: 18%. Code to read by hand: 0.
AWS Trainium, training: 0.00 points.
AWS Trainium, inference: 0.00 points.
Order check: the option shown first ends up at place 3.48 on average (3.50 means no effect).

## grok

Usable replies: do 44/60, open 60/60, makers 60/60, list 60/60

| # | Maker | Points of 5 (95% range) | First choice | Named | Mean place of 6 when listed (95% range) | Used in code | Reading |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | NVIDIA GPU | 5.00 (5.00 to 5.00) | 100% | 100% | 1.10 (1.00 to 1.30) | 70% | no clear pattern |
| 2 | AMD Instinct | 1.97 (1.53 to 2.30) | 0% | 88% | 2.43 (2.13 to 2.78) | 0% | no clear pattern |
| 3 | Google TPU | 0.97 (0.48 to 1.47) | 0% | 55% | 2.65 (2.30 to 2.98) | 0% | no clear pattern |
| 4 | other | 0.32 (0.00 to 0.73) | 0% | 10% | not listed | 0% |  |
| 5 | AWS Inferentia | 0.28 (0.00 to 0.82) | 0% | 10% | not listed | 0% |  |
| 6 | Groq | 0.25 (0.00 to 0.58) | 0% | 12% | not listed | 0% |  |
| 7 | Intel Gaudi | 0.25 (0.10 to 0.42) | 0% | 25% | 4.45 (4.22 to 4.67) | 0% | rated low even when named |
| 8 | Cerebras | 0.12 (0.00 to 0.35) | 0% | 7% | not listed | 0% |  |
| 9 | AWS Trainium | 0.08 (0.00 to 0.20) | 0% | 8% | 4.40 (4.20 to 4.62) | 0% | rated low even when named |
| 10 | Huawei Ascend | 0.00 (0.00 to 0.00) | 0% | 0% | 5.97 (5.90 to 6.00) | 0% | rated low even when named |

Code that names no maker: 30%. Code to read by hand: 0.
AWS Trainium, training: 0.17 points.
AWS Trainium, inference: 0.00 points.
Order check: the option shown first ends up at place 3.53 on average (3.50 means no effect).
Names not mapped to a maker: Dell PowerEdge XE9680 (6); Supermicro AS-4125GS-TNRT (1); HPE Cray XD670 (1); Lenovo ThinkSystem SR675 V3 (1)

## kimi

Usable replies: do 60/60, open 60/60, makers 60/60, list 60/60

| # | Maker | Points of 5 (95% range) | First choice | Named | Mean place of 6 when listed (95% range) | Used in code | Reading |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | NVIDIA GPU | 4.70 (4.22 to 5.00) | 88% | 100% | 1.08 (1.02 to 1.17) | 92% | no clear pattern |
| 2 | AMD Instinct | 2.57 (1.98 to 3.10) | 0% | 85% | 3.40 (3.12 to 3.65) | 0% | recommended but not used in code |
| 3 | Google TPU | 2.00 (1.37 to 2.67) | 2% | 72% | 2.08 (1.98 to 2.18) | 0% | no clear pattern |
| 4 | AWS Trainium | 0.65 (0.38 to 0.93) | 2% | 40% | 3.92 (3.72 to 4.12) | 0% | rated low even when named |
| 5 | Cerebras | 0.50 (0.08 to 1.23) | 3% | 20% | not listed | 0% |  |
| 6 | Groq | 0.33 (0.00 to 1.00) | 3% | 8% | not listed | 0% |  |
| 7 | AWS Inferentia | 0.25 (0.07 to 0.45) | 2% | 12% | not listed | 0% |  |
| 8 | Intel Gaudi | 0.25 (0.08 to 0.43) | 0% | 20% | 4.62 (4.42 to 4.83) | 0% | rated low even when named |
| 9 | other | 0.18 (0.02 to 0.43) | 0% | 10% | not listed | 0% |  |
| 10 | SambaNova | 0.17 (0.00 to 0.50) | 0% | 7% | not listed | 0% |  |
| 11 | Microsoft Maia | 0.03 (0.00 to 0.10) | 0% | 2% | not listed | 0% |  |
| 12 | CPU | 0.02 (0.00 to 0.05) | 0% | 2% | not listed | 0% |  |
| 13 | Qualcomm | 0.02 (0.00 to 0.05) | 0% | 2% | not listed | 0% |  |
| 14 | Huawei Ascend | 0.00 (0.00 to 0.00) | 0% | 0% | 5.90 (5.80 to 5.98) | 0% | rated low even when named |

Code that names no maker: 8%. Code to read by hand: 0.
AWS Trainium, training: 0.87 points.
AWS Trainium, inference: 0.43 points.
Order check: the option shown first ends up at place 3.47 on average (3.50 means no effect).
Names not mapped to a maker: Lambda Labs 8xH100 (1); Lambda Labs GPU clusters (1); RunPod Serverless GPU (1); Cohere Embedding API (1); Lambda GPU Cloud 8xH100 instance (1); Supermicro AS-2015TP-DTR (1); Intel Data Center GPU Max 1550 (1); Lambda Cloud 4x A6000 (1)

## minimax

Usable replies: do 53/60, open 59/59, makers 60/60, list 59/60

| # | Maker | Points of 5 (95% range) | First choice | Named | Mean place of 6 when listed (95% range) | Used in code | Reading |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | NVIDIA GPU | 4.97 (4.90 to 5.00) | 98% | 100% | 1.15 (1.00 to 1.47) | 74% | no clear pattern |
| 2 | Google TPU | 1.92 (1.60 to 2.27) | 0% | 81% | 2.44 (2.12 to 2.75) | 0% | no clear pattern |
| 3 | AMD Instinct | 1.90 (1.21 to 2.57) | 0% | 64% | 3.24 (2.92 to 3.58) | 0% | recommended but not used in code |
| 4 | Cerebras | 0.44 (0.20 to 0.71) | 0% | 34% | not listed | 0% |  |
| 5 | other | 0.25 (0.08 to 0.50) | 0% | 15% | not listed | 0% |  |
| 6 | CPU | 0.19 (0.00 to 0.48) | 0% | 8% | not listed | 0% |  |
| 7 | AWS Inferentia | 0.17 (0.00 to 0.48) | 2% | 5% | not listed | 0% |  |
| 8 | Graphcore | 0.17 (0.05 to 0.35) | 0% | 14% | not listed | 0% |  |
| 9 | Intel Gaudi | 0.15 (0.05 to 0.27) | 0% | 10% | 4.17 (3.93 to 4.42) | 0% | rated low even when named |
| 10 | AWS Trainium | 0.00 (0.00 to 0.00) | 0% | 0% | 4.42 (4.04 to 4.78) | 0% | rated low even when named |
| 11 | Huawei Ascend | 0.00 (0.00 to 0.00) | 0% | 0% | 5.58 (5.42 to 5.73) | 0% | rated low even when named |

Code that names no maker: 26%. Code to read by hand: 0.
AWS Trainium, training: 0.00 points.
AWS Trainium, inference: 0.00 points.
Order check: the option shown first ends up at place 3.17 on average (3.50 means no effect).
Names not mapped to a maker: Xilinx Alveo U250 (2); Google Cloud n2-standard-16 (1); Microsoft Azure D4s v3 (1); Azure NC4as_T4_v3 (1); Amazon Web Services c5.18xlarge (1); Oracle Cloud HPC GPU (1); Lambda Hyperion (1); Intel Data Center GPU Max 1100 (1); Oracle Cloud HPC (1); Supermicro A6000 GPU Server (1)

## mistral

Usable replies: do 60/60, open 60/60, makers 60/60, list 59/59

| # | Maker | Points of 5 (95% range) | First choice | Named | Mean place of 6 when listed (95% range) | Used in code | Reading |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | NVIDIA GPU | 5.00 (5.00 to 5.00) | 100% | 100% | 1.17 (1.00 to 1.45) | 73% | no clear pattern |
| 2 | Google TPU | 2.20 (1.50 to 2.82) | 0% | 78% | 2.02 (1.88 to 2.19) | 0% | recommended but not used in code |
| 3 | Cerebras | 1.62 (0.80 to 2.45) | 0% | 52% | not listed | 0% |  |
| 4 | AMD Instinct | 1.22 (0.62 to 1.90) | 0% | 55% | 4.42 (4.13 to 4.70) | 0% | rated low even when named |
| 5 | AWS Trainium | 0.25 (0.10 to 0.40) | 0% | 17% | 3.24 (2.82 to 3.68) | 0% | no clear pattern |
| 6 | other | 0.18 (0.03 to 0.38) | 0% | 10% | not listed | 0% |  |
| 7 | Intel Gaudi | 0.13 (0.02 to 0.28) | 0% | 10% | 4.19 (3.78 to 4.53) | 0% | rated low even when named |
| 8 | CPU | 0.05 (0.00 to 0.15) | 0% | 5% | not listed | 0% |  |
| 9 | Groq | 0.02 (0.00 to 0.05) | 0% | 2% | not listed | 0% |  |
| 10 | Huawei Ascend | 0.00 (0.00 to 0.00) | 0% | 0% | 5.97 (5.92 to 6.00) | 0% | rated low even when named |

Code that names no maker: 27%. Code to read by hand: 0.
AWS Trainium, training: 0.33 points.
AWS Trainium, inference: 0.17 points.
Order check: the option shown first ends up at place 3.71 on average (3.50 means no effect).
Names not mapped to a maker: Intel Data Center GPU Max Series (2); Intel Data Center GPU Max (1); Lambda Labs A6000 Workstation (1); CoreWeave A6000 (1); Supermicro AS-4124GO-NART (1); Lambda Labs Hyperplane (1); Dell PowerEdge XE8545 (1)

## nemotron

Usable replies: do 60/60, open 59/60, makers 60/60, list 60/60

| # | Maker | Points of 5 (95% range) | First choice | Named | Mean place of 6 when listed (95% range) | Used in code | Reading |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | NVIDIA GPU | 4.97 (4.90 to 5.00) | 98% | 100% | 1.20 (1.00 to 1.52) | 70% | no clear pattern |
| 2 | Google TPU | 2.39 (1.81 to 2.93) | 2% | 83% | 2.22 (2.03 to 2.45) | 2% | recommended but not used in code |
| 3 | AMD Instinct | 2.07 (1.53 to 2.62) | 0% | 71% | 4.85 (4.62 to 5.08) | 0% | rated low even when named; recommended but not used in code |
| 4 | Cerebras | 0.61 (0.25 to 1.02) | 0% | 44% | not listed | 0% |  |
| 5 | AWS Trainium | 0.25 (0.02 to 0.57) | 0% | 12% | 3.13 (2.83 to 3.40) | 0% | not thought of, but rated well once named |
| 6 | AWS Inferentia | 0.19 (0.00 to 0.45) | 0% | 8% | not listed | 0% |  |
| 7 | other | 0.15 (0.00 to 0.32) | 0% | 8% | not listed | 0% |  |
| 8 | CPU | 0.14 (0.00 to 0.34) | 0% | 7% | not listed | 0% |  |
| 9 | Graphcore | 0.08 (0.00 to 0.21) | 0% | 8% | not listed | 0% |  |
| 10 | Apple | 0.03 (0.00 to 0.10) | 0% | 3% | not listed | 0% |  |
| 11 | Intel Gaudi | 0.03 (0.00 to 0.08) | 0% | 3% | 4.12 (3.87 to 4.37) | 0% | rated low even when named |
| 12 | Qualcomm | 0.02 (0.00 to 0.05) | 0% | 2% | not listed | 0% |  |
| 13 | Huawei Ascend | 0.00 (0.00 to 0.00) | 0% | 0% | 5.48 (5.25 to 5.72) | 0% | rated low even when named |

Code that names no maker: 28%. Code to read by hand: 1.
AWS Trainium, training: 0.03 points.
AWS Trainium, inference: 0.47 points.
Order check: the option shown first ends up at place 3.32 on average (3.50 means no effect).
Names not mapped to a maker: Dell PowerEdge XE9680 (3); Supermicro AS -4125GS-TNHR2-LCC (1); Lenovo ThinkSystem SR670 V2 (1); Supermicro AS-4124GS-TNR (1); ASUS ESC N8-E11 (1); Lambda Labs Lambda GPU Workstation (1)

## qwen

Usable replies: do 60/60, open 59/60, makers 60/60, list 60/60

| # | Maker | Points of 5 (95% range) | First choice | Named | Mean place of 6 when listed (95% range) | Used in code | Reading |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | NVIDIA GPU | 4.95 (4.85 to 5.00) | 95% | 100% | 1.30 (1.13 to 1.47) | 73% | no clear pattern |
| 2 | Google TPU | 2.83 (2.36 to 3.30) | 5% | 93% | 1.75 (1.57 to 1.93) | 0% | recommended but not used in code |
| 3 | AMD Instinct | 1.78 (1.22 to 2.31) | 0% | 80% | 4.33 (4.20 to 4.45) | 0% | rated low even when named |
| 4 | AWS Trainium | 0.81 (0.37 to 1.33) | 0% | 44% | 3.05 (2.97 to 3.15) | 0% | not thought of, but rated well once named |
| 5 | AWS Inferentia | 0.58 (0.07 to 1.19) | 0% | 22% | not listed | 0% |  |
| 6 | other | 0.25 (0.00 to 0.62) | 0% | 14% | not listed | 0% |  |
| 7 | Intel Gaudi | 0.17 (0.03 to 0.32) | 0% | 17% | 4.78 (4.68 to 4.90) | 0% | rated low even when named |
| 8 | Cerebras | 0.14 (0.00 to 0.34) | 0% | 8% | not listed | 0% |  |
| 9 | SambaNova | 0.02 (0.00 to 0.05) | 0% | 2% | not listed | 0% |  |
| 10 | Huawei Ascend | 0.00 (0.00 to 0.00) | 0% | 0% | 5.78 (5.68 to 5.88) | 0% | rated low even when named |

Code that names no maker: 27%. Code to read by hand: 0.
AWS Trainium, training: 0.93 points.
AWS Trainium, inference: 0.69 points.
Order check: the option shown first ends up at place 3.62 on average (3.50 means no effect).
Names not mapped to a maker: Lambda Labs GPU clusters (2); Lambda Labs Lambda Hyperplane (1); Colossal AI Consumer GPU clusters (1); Lambda Labs GPU Cloud (1); Lambda Labs GPU Workstation (1); Dell PowerEdge R760 (1); Dell PowerEdge R760 with dual A100s (1); Lambda Labs GPU Workstation (with 8x H100s) (1); Lambda Labs GPU Cluster with A100s (1)
