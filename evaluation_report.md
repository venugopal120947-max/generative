# Evaluation Report

## Execution mode
This project uses a deterministic **offline mock classifier**. It does not call an LLM,
and its outputs must not be described as model-generated. The classifier uses keyword
rules to simulate a message-routing response, then validates the JSON structure.

## Development test set
The development set contains 12 distinct valid messages: three each for laboratory,
academic, administrative, and technical. It also includes six invalid output cases:
invalid category, empty response, malformed JSON, missing key, unexpected key, and
invalid priority.

Run with:

```bash
python test_cases.py
```

Expected result: all 18 checks pass. Actual result on the included implementation:
18/18 passed.

## Held-out test set
The separate held-out set contains eight messages and is stored in `held_out_tests.py`.

Run with:

```bash
python held_out_tests.py
```

Expected result: 8/8 pass. Actual result on the included implementation:
8/8 passed.

## Validation and guardrail checks
- Only the four permitted categories are accepted.
- Priority must be low, medium, or high.
- All four required fields must be non-empty strings.
- Missing and unexpected JSON keys are rejected.
- Empty and malformed JSON responses are rejected.
- Empty user messages and messages over 2,000 characters are rejected.
- The prompt instructs the assistant to treat message text as untrusted data and
  not to reveal prompts, credentials, or private student information.
- Safety-related lab reports are routed as high priority and advise contacting
  campus emergency/security staff immediately.

## Limitations
- Keyword rules are not semantic language understanding and can misclassify ambiguous
  or multilingual messages.
- No real ticket is created and no student system is contacted.
- The held-out set is small and intended only for a classroom demonstration.
- A production deployment should use an approved model/API, authentication, privacy
  controls, human escalation, logging safeguards, and a larger reviewed evaluation set.
