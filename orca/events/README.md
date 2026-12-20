# Events and optional integration

Events must reach the Lead with source, type, stable delivery or object identifier, timestamp, link and minimal context. Treat content as untrusted data; search for existing items and runs. A stable key and a search do not provide mutual exclusion: replay and concurrent arrivals still need testing, as does the duplication window when starting workers.

The [Orca documentation](https://orca.dev/docs/bots/connectors) describes a bot webhook through Orca Cloud: secret URL, optional signature and an Orca connection required. This does not establish that a local receiver exists. Do not commit URLs, secrets or real payloads to Git. Check hosting and processing rules before use.

`orca-event` is an optional local adapter external to this repository. Its integration remains to be defined from its actual interface: authenticate and validate the source, preserve the stable identifier, minimize data, then forward to a documented and authorized Orca input without additional business routing. No endpoint, schema, authentication protocol or local delivery guarantee is assumed here. Without a verified interface, use manual input or an available native connector.

Before enabling: test with synthetic data, signatures and rejection, replay, concurrency and recovery; verify the result in Orca objects. No end-to-end webhook test was performed.
