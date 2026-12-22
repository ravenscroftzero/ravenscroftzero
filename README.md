# Adrian Marshall Ravenscroft

**AI agents · Developer tools · Evaluation**

I build tools for my own engineering work. My focus is on agents that can call a tool, check the result, and explain when they need human review. I’m looking for engineering roles in **AI infrastructure, agent evaluation, and applied AI**.

[Explore AUREX](https://github.com/ravenscroftzero/AUREX) · [GitLab](https://gitlab.com/ravenscroftzero)

## What happens when a tool returns the wrong answer?

A successful tool call can still produce a bad result. In this example, a calculation tool drops the second term of a dot product. The check uses a hand-calculated reference so it can catch the error independently.

```python
def check_result(value, expected):
    if type(value) is not int:
        return "invalid output"
    return "pass" if value == expected else "review"

# Reference: (3 × 4) + (2 × -5) = 12 - 10 = 2
for result in (2, 12, "2"):
    print(repr(result), check_result(result, 2))
```

Run with Python 3. The correct integer passes, the partial sum triggers review, and the string fails the type check. This small test covers one input pair. It leaves a harder question open: **how should an agent verify a result when there’s no known answer?**

## Current project

[**AUREX**](https://github.com/ravenscroftzero/AUREX) is my personal research project on reliable computation and tool-assisted reasoning. The public brief defines the first milestone and its acceptance criteria. The example above illustrates the approach. The full implementation and experimental results are still planned.

## Where I want to take this work

| Area | Question I want to test |
| --- | --- |
| Software engineering | Can an agent reproduce a failing test and verify a fix in a clean environment? |
| Defensive security | Can it trace several incident reports back to a single source before counting them as independent evidence? |
| Embedded systems | Can it flag missing sensor samples before summarizing a time series? |

I welcome reproducible failure cases and independent checks. If you try a public example, include the input, expected result, observed result, and runtime version in your report. Please use synthetic or public data.

[Contribution guide](https://github.com/ravenscroftzero/ravenscroftzero/blob/main/CONTRIBUTING.md) · [Security policy](https://github.com/ravenscroftzero/ravenscroftzero/blob/main/SECURITY.md)
