# COD Confirmation Agent
SMS AI agent that confirms cash-on-delivery orders, offers a small discount to switch to UPI, cancels orders on request, and escalates to a human when needed. Built for the many ways Indian customers write, from Hindi and English to Hinglish.

## What it achieves
Many COD orders in India get refused at the door, and each one costs the seller shipping both ways. This agent texts the customer before dispatch, understands their reply, and takes the right action:
- Confirm the order
- Update the delivery address
- Offer a small discount to switch to UPI
- Cancel the order
- Ask a clarifying question
- Hand off to a human

## How to use it
1. Clone this repo and install the requirements.
2. Add your AI model API key to a `.env` file.
3. Run the agent and type a customer reply, like `haan bhej do but address change hai`.
4. The agent returns the action it chose, plus the SMS it would send back.

## Example
Customer: haan bhej do but address change hai
Agent action: `update_address`
Agent reply: Sure! Please share your new delivery address and we'll update your order.

## Status
In progress. 
