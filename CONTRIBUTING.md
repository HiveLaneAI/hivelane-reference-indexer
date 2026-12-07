# Contributing to the Reference Indexer

A ranking change should include a synthetic request, the ranking before and after the change, and a short explanation of the difference. Keep the v1 response readable by the [Platform contract](https://github.com/HiveLaneAI/hivelane-platform/blob/main/src/hivelane/contracts/indexer_v1.py). Include the exact commit when sharing evaluation results.

Run the local HTTP tests with `python3 -m unittest discover -s tests -v`. Keep project documentation and commit messages in English. Multilingual input fixtures are welcome. Submit only data that you can publish.
