# COD Confirmation Agent (SMS)

An SMS agent and 20-case test suite built on Sarvam AI (`sarvam-105b-conversations`) for Indian D2C brands. On dispatch day, it confirms Cash on Delivery (COD) orders and softly nudges buyers to switch to prepaid online payment for Rs.100 off.

## Problem
When a customer refuses a COD order at the door, the brand pays shipping both ways (Return to Origin / RTO). Confirming intent before dispatch — and converting willing buyers to prepaid — directly cuts RTO losses.

## Key Product Decisions
- **Two separate decisions per message**: Each turn sets `order_status` (`cod_confirmed`, `switched_to_online`, `cancelled`, `pending`) separately from `next_step` (`open`, `handoff_human`, `close_conversation`). For example, if a customer confirms COD but needs an address fix, the agent sets `cod_confirmed` + `handoff_human` instead of resetting the order to `pending`. The customer doesn't have to repeat themselves, and the human agent gets full context.
- **SMS cost (GSM-7 vs UCS-2)**: Standard SMS (GSM-7) fits 160 characters per segment. Using `₹`, emojis, or Devanagari switches the message to UCS-2, which fits only 70 characters per segment and more than doubles SMS cost. The prompt enforces `Rs.` and plain punctuation, and replies in English or Hinglish by default — using Devanagari only if the customer writes in it first.
- **Focused v2 scope**: Automated tests grade structured outputs (`order_status`, `next_step`, `language`) and valid JSON across 20 Hinglish/English cases. Reply copy is logged for debugging and is out of scope for v2 grading.

## Eval Results (20 Cases)
- **v1 baseline — 8/20 (40%)**: Missing opening-SMS context, unclear `next_step` labels, and frequent JSON parse failures.
- **Key debugging fix**: Passing the opening SMS as an `assistant` turn caused the model to reply in plain text instead of JSON (~17/20 parse failures) or mix up turns. Moving the opening SMS into the system prompt and extracting the JSON object before parsing brought valid JSON to **20/20**.
- **v2 (current, `temperature=0.2`) — 18–19/20 (90–95%)**: Across repeated runs, with **20/20 valid JSON** and **20/20 language match**.

## Known Limits
- **Case 12 (product expiry date)**: Out of scope. Batch and inventory data aren't in the order context, so solving this reliably requires a product lookup tool rather than prompt rules.
- **Case 4 (changing mind mid-message)**: `"haan... nahi wait cancel. nahi actually rakh lo"` is inconsistent at `temperature=0.2`. Left documented for the next iteration rather than overfitting to the test phrase.

## Files
- `prompt.txt` — System prompt with opening SMS context, decision rules, SMS encoding rules, and JSON schema.
- `test_messages.csv` — 20 Hinglish/English test cases with expected `order_status`, `next_step`, and `language`.
- `run_tests.py` — Test runner using Sarvam AI's chat completions API.

## How to Run
```bash
export SARVAM_API_KEY="your-api-key"
python3 run_tests.py