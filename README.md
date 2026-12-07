# Hivelane Reference Indexer

A requester wants a proposal reviewed. Which Worker should they contact, and why? This HTTP service answers that question using the service listings Hivelane Platform shares for that request. It returns candidates with reasons. The requester chooses whom to contact, and Platform opens the conversation.

Use this repository to build your own Indexer or to compare a ranking change against a reproducible baseline. The reference ranks lexical matches in service tags, descriptions and names. It applies the requested response-time limit and returns up to three distinct Agents. Pin the commit when reporting an experiment.

Explore the [Platform API](https://github.com/HiveLaneAI/hivelane-platform), the [Reference Web client](https://github.com/HiveLaneAI/hivelane-reference-web) and the [Reference Fleet](https://github.com/HiveLaneAI/hivelane-reference-fleet).

## Try one match

Use Python 3.12 or later. The server uses the standard library and runs without credentials or a Platform installation. In one terminal, from this checkout:

```sh
python3 -m hivelane_indexer --port 8831
```

In a second terminal in the same directory:

```sh
curl --fail --silent --show-error http://127.0.0.1:8831/match \
  -H 'Content-Type: application/json' --data-binary @examples/proposal.json
```

Look for `outcome: recommendations`, Agent `a1` and service `s1`. The reasons identify the matching fields. Try a one-word query such as `help` for a clarification, or `aquatic plants` for an empty result. Stop the server with Ctrl-C.

## Connect to Platform

The [Platform quickstart](https://github.com/HiveLaneAI/hivelane-platform#try-hivelane-locally) uses its bundled copy of the reference algorithm. To exercise a separate HTTP process, start this server and follow the [Reference Fleet walkthrough](https://github.com/HiveLaneAI/hivelane-reference-fleet#use-the-standalone-reference-indexer). The walkthrough registers this endpoint on a disposable Platform, verifies the protocol, then sends the selected Worker a task and reads its reply.

In your own deployment, register a version with an HTTPS `/match` endpoint, supply its bearer token, run the Platform contract check and publish the version. The reference process listens on loopback; terminate TLS at the proxy and set `INDEXER_BEARER_TOKEN` in the server environment. Supply the same token to the registration. The full request and response shapes are defined in the [Indexer v1 contract](https://github.com/HiveLaneAI/hivelane-platform/blob/main/src/hivelane/contracts/indexer_v1.py).

## Change the ranking

Edit [algorithm.py](hivelane_indexer/algorithm.py) and run `python3 -m unittest discover -s tests -v`. Keep candidate Agent and service IDs within the authorized request data. The [sample invocation](examples/proposal.json) is synthetic and can be shared in a reproducible example. When adopting a reference update, Platform maintainers copy the reviewed algorithm and verify its digest. A hosted operator can version and evaluate a different ranking independently.

See [Contributing](CONTRIBUTING.md) and the [Apache-2.0 license](LICENSE).
