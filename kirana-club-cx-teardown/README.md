# Kirana Club CX teardown

An independent, outside-in study of what frustrates shopkeepers using the Kirana Club app, why it happens and what to fix first. Based on 400 public Play Store reviews from 2 November to 21 December 2026.

**Open `index.html` to see the case study.**

## Problem

Kirana Club shows about 4.4 stars, but recent written reviews describe late orders, missing items, stuck refunds and support that can't settle them. Which problems should be fixed first, and which can be automated?

## Approach

1. Collected 400 recent written reviews in English, Hindi, Hinglish, Bengali and Marathi.
2. Wrote a list of 14 root causes and tagged 30 reviews by hand.
3. Used an AI model with fixed rules to tag the other 370. On the 30 hand-tagged reviews, it chose the same main cause in 25 (83%).
4. Ranked the causes, mapped them to the retailer journey and designed fixes.

## Results

- 115 of the 400 reviews name a specific problem.
- Support is the main problem in 9 reviews and also comes up in 22 more, more than any other cause.
- Delivery is the stage with the most problems (41 of 115).
- Five fixes cover 82 of the 115 problem reviews (71%).

## Automations proposed

- **Failed-delivery check:** proof of attempt plus shopkeeper confirmation before a parcel is returned.
- **Claims rule:** instant approval for low-value claims with evidence, and a person for high-value or repeated claims. Try it on the page.
- **Delay and refund updates:** the shopkeeper is told before they need to ask.

## Files

| Path | What it is |
|---|---|
| `index.html` | The interactive case study |
| `analysis.py` | Rebuilds the main numbers. Run `python analysis.py` |
| `data/tagged_reviews.csv` | All 400 reviews with tags. Problem reviews have an English summary |
| `data/codebook.csv` | The cause list and when to use each code |
| `method/tagging_prompt.md` | The rules given to the AI model |

## Limits

- Reviews are not a fair sample of all shopkeepers, so these are not complaint rates.
- Root causes are hypotheses. Internal ticket and delivery data would confirm them.
- The 83% comes from a small test that also helped shape the rules.
- Reviewer names and full review text are left out for privacy.

AI tools were used to tag and summarise reviews and to build the page. Not affiliated with Kirana Club or Meesho.
