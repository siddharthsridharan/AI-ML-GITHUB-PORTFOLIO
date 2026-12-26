# Known failure cases

| Text | Result | Why |
|---|---|---|
| "Will present Python project results" | Unclear | "Will" is treated as a plan |
| "Used Python but plan to learn Rust" | Python unclear | Rust is not a known skill, so the sentence is not split |
| "I plan to learn SQL, but Python first" | Python mentioned | The plan is stated only in the first part |
| "Python is on my list for next year" | Mentioned | No warning word is present |
| "Designed relational databases" | SQL not found | The skill is implied, not named |
| A two-column PDF | May be misread | Text can come out in the wrong order |
| A scanned PDF | Refused | It contains an image, not text |

The main limits are in the [README](../README.md#limitations-and-responsible-use).
