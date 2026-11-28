# Test strategy

Run the same valid and invalid scenarios on both engines. The valid snapshot must pass all ten rules; invalid cases assert exact violation counts. Separate tests reject malformed headers and unknown scenarios. Freshness uses a fixed fixture date, not wall-clock time. Current aggregate check is single-currency only. This MVP does not validate production pipelines, statistical drift or cloud behavior.
