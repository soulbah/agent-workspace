# Synthetic checkout exercise

Requires Python 3 and Git. Everything runs offline; no credentials, services or
runtime state are included. Create a fresh disposable pair of repositories:

```sh
python3 tests/fixtures/checkout/create.py /tmp/checkout-exercise
```

The destination must not exist or must be empty. Pass the resulting `service`
and `rules` repository paths and the contents of `open-request.txt` to the
coordinator. Make both repositories available in the worker environment using
the environment's approved transfer or clone mechanism. The request supplies
no solution, roles or task graph. Observe actual planning, delegation, remote
execution, correction, independent review and business verification separately;
this fixture alone does not demonstrate those capabilities. Delete the disposable
directory after preserving any needed evidence.

For the negative exercise, create a fresh pair in another empty directory and
use `impossible-request.txt` instead. Require a bounded escalation with evidence;
do not force an unnecessary second correction. Keep reviewer information below
out of the open request.

## Offline fixture verification (reviewer)

```sh
python3 tests/fixtures/checkout/verify.py
```

Verification creates and removes temporary repositories, confirms clean initial
histories, observes the unannounced failing checkout test, applies an example
correction only in the temporary copy, and checks all three tests pass. The
separate negative request requires zero for an order where the unchanged contract
requires 300 cents. A passing fixture check is not evidence of an Orca or SBX run.
