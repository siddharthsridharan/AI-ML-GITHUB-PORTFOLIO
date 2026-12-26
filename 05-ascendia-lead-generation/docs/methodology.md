# Methodology

1. **Origin.** Each record must come from a permitted origin.
2. **Duplicates.** Web addresses are reduced to a domain. Names are compared without endings such as Ltd.
3. **Service.** A sentence counts when it contains a known phrase and no word such as "not", "former" or "planning". It does not count when the phrase describes customers or a product, as in "We sell software to structural engineering companies".
4. **Office.** A sentence counts only when a place follows wording such as "office in" or "head office:". Customers in a country do not count.
5. **Decision.** Two different office countries are a conflict. A missing fact, or an office in the wrong country, is not enough evidence. Otherwise a person reviews the lead.
6. **Summary.** It is built from quotes, so it cannot add new claims.

## What has been tested

The automated tests cover the five sample companies, tricky sentences, forbidden planner choices, the step limit, review rules and the Excel file.

These tests show that the code follows its rules. They do **not** measure accuracy on real companies. That would need separate text, labelled by people who did not write the rules.
