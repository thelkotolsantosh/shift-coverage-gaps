# FAQ

## 1. What is this project?

A local CLI that finds gaps in a single service day's staffing roster.

## 2. What problem does it solve?

Overlapping entries can conceal a later gap during manual schedule reviews.

## 3. What is its primary purpose?

Find each time interval with zero scheduled workers inside the required window.

## 4. What are its key features?

It clips shifts at opening and closing, merges coverage and totals uncovered minutes.

## 5. Which programming language is used?

Python implements the interval calculation and file interface.

## 6. Which frameworks and technologies are used?

The csv and json standard modules handle roster input and report output.

## 7. What are the system requirements?

Use Python 3.9+ and a roster expressed in one local clock.

## 8. How do I install it?

Download the repository and run coverage.py from the root directory.

## 9. How do I configure it?

Set opening and closing times with the two values of --window.

## 10. How do I run it?

Run python coverage.py examples/shifts.csv --window 09:00 17:00.

## 11. How is the project structured?

coverage.py contains the CLI and report function. examples holds a roster and tests holds unit checks.

## 12. How does the application work?

Sorted shifts advance a cursor through the service window. A later start beyond the cursor opens a gap.

## 13. What inputs does it accept?

Each CSV row supplies a start and end time under the exact header start,end.

## 14. What outputs does it produce?

The JSON includes gap endpoints and total unstaffed minutes.

## 15. How can I customize it?

Call report(lines, opening, closing) from Python for each filtered role or site.

## 16. How are errors handled?

Invalid times or reversed shifts terminate the CLI with status 2.

## 17. What are the common problems?

Overnight shifts need splitting into two daily records before analysis.

## 18. How can I troubleshoot it?

Check the reported row, use zero-padded times and remove unexpected columns.

## 19. How do I run the tests?

Run python -m unittest discover -s tests -v in the repository root.

## 20. How can I contribute?

Add a fixture with expected gap endpoints and exercise it in a regression test.

## 21. What are its current limitations?

Coverage is binary. Two workers and one worker both count as covered.

## 22. Is it suitable for production?

Validate schedule exports and local-clock conventions before using it for staffing reviews.

## 23. What future improvements are possible?

Configurable staffing minimums could report understaffing during peak demand.

## 24. What security considerations should users know?

Export only times. Employee names and identifiers are unnecessary for this calculation.

## 25. Where can users find additional documentation?

README.md describes the roster schema, sample result and one-day scope.

