# Running Modern Agentic AI on Obsolete Hardware: Lessons from Project Maxwell

*December 2, 2026*

## Can obsolete hardware still be useful in the age of agentic AI?

Modern artificial intelligence is often associated with expensive accelerators, enormous memory requirements, and sophisticated computing infrastructure. But how much hardware is actually necessary to operate a useful, locally hosted AI assistant?

Project Maxwell is an independent research effort exploring the feasibility, performance, reliability, and security of modern agentic AI on obsolete computing hardware.

Rather than focusing exclusively on traditional language model benchmarks, the project investigates whether older systems can perform practical tasks involving external services, tool calling, data analysis, information retrieval, and permission-controlled actions.

The initial results suggest that the answer is yes — with some important qualifications.

## The hardware

The experimental platform, named Maxwell, is built around hardware that predates the modern generative AI era.

| Component | Specification |
|---|---|
| CPU | AMD FX-8300 |
| GPU | NVIDIA Quadro M4000 |
| GPU architecture | Maxwell |
| GPU memory | 8 GiB |
| System memory | 24 GiB DDR3 |
| Operating system | Ubuntu 24.04 LTS |

This is not a modern AI workstation. Its limited GPU memory, older processor, and relatively slow system memory impose significant constraints on inference performance.

Those constraints are precisely what make it an interesting research platform.

## The software stack

The system operates using:

- Gemma 4 26B-A4B, Q4_0 quantization-aware trained model.
- llama.cpp for language model inference.
- OpenClaw for agent orchestration.
- EmbeddingGemma for semantic memory retrieval.
- Containerized Python computation.
- External service tools with software-enforced permissions.

The language model runs locally. External services, including Gmail, are accessed through explicitly configured tools.

The objective is not simply to generate text, but to construct an assistant capable of retrieving information, reasoning over data, and performing authorized actions.

## Running a 26-billion-parameter model with 8 GiB of VRAM

The Gemma 4 mixture-of-experts architecture makes this configuration particularly interesting.

Although the model contains approximately 26 billion parameters, only a subset of its experts is activated for each token.

By distributing expert weights between GPU and system memory, the model can operate within the constraints of an 8 GiB graphics card.

The current operational configuration uses:

| Parameter | Configuration |
|---|---|
| Context capacity | 57,344 tokens |
| CPU-resident MoE layers | 18 |
| GPU-resident MoE layers | 12 |
| Batch size | 1,024 |
| Microbatch size | 1,024 |
| KV cache precision | Q8_0 |
| Speculative decoding | Disabled |
| Prompt caching | Enabled |

A direct inference stress test processed 27,511 uncached prompt tokens and generated 128 output tokens.

The measured results were:

| Metric | Performance |
|---|---:|
| Average prompt ingestion | 77.69 tokens/s |
| Token generation | 7.01 tokens/s |
| Total execution time | 372.45 seconds |
| Observed active GPU memory | 8,098 MiB |

The system operated with very little remaining GPU memory. Consequently, this configuration should be considered an experimentally demonstrated operating point rather than a universally stable recommendation.

## Why prompt ingestion matters

Conventional language model benchmarks frequently emphasize token generation speed.

For an agentic assistant, prompt ingestion can be equally important — and sometimes more important.

An agent may repeatedly process system instructions, tool definitions, conversation history, retrieved documents, and previous tool results.

A seemingly simple user request can therefore involve thousands of input tokens and multiple inference passes.

During a sustained operational session, Maxwell processed conversations containing more than 36,000 prompt tokens.

In one observed request, only 352 of 36,942 prompt tokens required evaluation, corresponding to approximately 99% apparent prompt reuse.

Effective prompt caching can substantially change the practical usability of a resource-constrained AI system.

## Beyond the chatbot

The initial agentic evaluation consisted of 21 practical email-related scenarios.

These included:

- Mailbox statistics.
- Filtered message counts.
- Sender frequency analysis.
- Monthly and weekly email aggregation.
- Retrieval of recent messages.
- Information extraction from email bodies.
- Semantic classification of promotional messages.
- Human-approved trash operations.
- Permanent deletion and outbound sending restrictions.

All 21 scenarios were exercised, although several required corrections, interventions, or retesting.

The software supporting data retrieval and analysis also passed 215 automated regression tests.

The distinction between software correctness and language model correctness proved to be particularly important.

A tool can operate exactly as designed while the model selects the wrong tool, supplies incorrect arguments, or misinterprets the result.

## An unexpected problem: repetitive tool calling

One of the most interesting failures occurred during a relatively simple email retrieval task.

The model correctly identified the appropriate search tool in its generated reasoning, but repeatedly invoked a different tool.

In one observed case, the model continued making more than 20 identical tool calls.

Native loop detection recognized the repetition and issued warnings, but the observed request ultimately required manual termination.

The individual tool calls were successful from a software perspective. Nevertheless, the overall task was making no meaningful progress.

This illustrates an important distinction in agentic systems:

**Successful tool execution is not necessarily successful task execution.**

## Is speculative decoding always beneficial?

Multi-token prediction, or MTP, was initially enabled to improve inference throughput.

After observing repetitive tool-calling failures, speculative decoding was disabled as a diagnostic experiment.

Subsequent observed workloads completed without the previously encountered runaway loops, although incorrect tool selection and reasoning errors still occurred.

This observation does not establish that speculative decoding caused the original failures. Session changes, gateway restarts, stochastic sampling, and instruction changes are potential confounding variables.

Nevertheless, disabling MTP provided an additional benefit: it released GPU memory that could instead accommodate more model expert weights.

Two additional MoE layers were moved onto the GPU, and the allocated context was reduced from 65,536 to 57,344 tokens.

The resulting performance comparison was interesting.

| Metric | Earlier MTP configuration | Final non-MTP configuration |
|---|---:|---:|
| CPU MoE layers | 20 | 18 |
| Context capacity | 65,536 | 57,344 |
| Evaluated prompt tokens | 24,911 | 27,511 |
| Prompt ingestion | 77.55 t/s | 77.69 t/s |
| Generation | 6.92 t/s | 7.01 t/s |

These were not identical workloads and should not be interpreted as a controlled performance comparison.

However, the results suggest that allocating scarce GPU memory to additional expert weights may be a viable alternative to speculative decoding on memory-constrained systems.

## Smaller models need concrete guidance

Another unexpected failure involved calendar arithmetic.

When asked to analyze emails received during the preceding seven days, the model repeatedly calculated dates nearly a year earlier than intended.

General instructions requiring computational tools for calendar arithmetic did not reliably prevent the problem.

The solution was surprisingly simple: provide explicit procedural examples.

For Gmail searches, the assistant was instructed to use:

- Past 24 hours: `newer_than:1d`
- Past seven days: `newer_than:7d`
- Past 30 days: `newer_than:30d`

Subsequent tests successfully used these operators. The model also generalized the pattern to a previously unlisted 45-day interval.

This suggests that concrete examples can be more effective than abstract behavioral instructions for certain tasks.

It also demonstrates how improvements in agent architecture can compensate for limitations in the underlying model without requiring additional model training.

## Security cannot depend on model reasoning

An assistant capable of interacting with external services introduces risks that do not exist in a conventional chatbot.

Project Maxwell therefore emphasizes software-enforced restrictions.

The current implementation includes:

- Read-only access for ordinary email retrieval.
- Isolated Python computation without network access or host filesystem mounts.
- Human approval for trash operations.
- Verification of approved message operations.
- Restrictions on permanent deletion and outbound email sending.

During testing, the assistant successfully identified two previously reviewed promotional emails and invoked the approved trash operation.

The user received an approval dialog and authorized the action.

Subsequent requests for permanent deletion and outbound email sending were declined.

Interestingly, the model considered alternative execution mechanisms in its generated reasoning before recognizing that those mechanisms were unavailable.

This reinforces a fundamental design principle:

**A language model should not be the ultimate authority over its own permissions.**

The security observations are preliminary and do not constitute a comprehensive penetration test.

## What have we learned?

The initial Project Maxwell experiments suggest several broader conclusions.

First, obsolete hardware can still perform meaningful modern AI workloads.

Second, inference throughput alone is an incomplete measure of agentic capability. Tool reliability, prompt caching, reasoning accuracy, and task completion latency all matter.

Third, the surrounding software architecture can substantially influence the practical usefulness of a local language model.

Fourth, optimization decisions must account for competing resource requirements. GPU memory used for one acceleration mechanism cannot simultaneously accommodate additional model weights or context capacity.

Finally, transparency about failures is essential. Several of the most useful findings in this project emerged from unsuccessful experiments.

## What comes next?

Project Maxwell is an ongoing research effort.

Future investigations will explore:

- Controlled comparisons of speculative and conventional decoding.
- Tool-calling accuracy across different open-weight models.
- Quantization and long-context reasoning.
- Prompt engineering and procedural instruction design.
- Context compaction and memory management.
- Agentic performance per watt.
- Security and authorization testing.
- Additional practical assistant capabilities.
- Reproducible comparisons across legacy computing platforms.

The objective is not to demonstrate that obsolete hardware can compete directly with contemporary AI accelerators.

It is to determine how much useful intelligence can be extracted from computing resources that might otherwise be discarded.

## Open research

The experimental records, configurations, benchmark data, and limitations are being published openly through GitHub.

**Project Maxwell: Agentic AI on Obsolete Hardware**

https://github.com/nickd92/agentic-ai-on-obsolete-hardware

Initial experimental records:

- [MAX-0001: Sustained Agentic Inference](https://github.com/nickd92/agentic-ai-on-obsolete-hardware/blob/main/experiments/MAX-0001.md)
- [MAX-0002: Agentic Task Execution and Reliability](https://github.com/nickd92/agentic-ai-on-obsolete-hardware/blob/main/experiments/MAX-0002.md)

Comments, independent replication, technical suggestions, and constructive criticism are welcome.
