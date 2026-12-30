# Login detection lab

Run `python3 lab.py` and `python3 -m unittest -v` from this folder with Python 3. No dependencies or credentials required.

A successful login after at least five failures for the same account over the preceding 300 seconds (inclusive) triggers review. Success resets that account's history. Input must be sorted by time. All events are fictional. Expect one alert for Sam and none for Lee.

Push the folder contents including .github to a GitHub repository with Actions enabled. Open Actions → Login detection lab → latest run → Summary. Tests run before the report.

## Experiment
Change Sam's success time from 150 to 301. Predict the result, run again and explain which event expired. Then add a test for a legitimate user who forgot a password. What additional evidence would help you decide whether to escalate? An alert alone cannot establish account compromise.
