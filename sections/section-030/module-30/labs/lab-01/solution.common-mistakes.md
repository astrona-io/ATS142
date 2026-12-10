---
title: Common mistakes
order: 30
summary: The mistakes the checks reject, with the symptom and the fix for each.
---
# Read What Podman Did — Common Mistakes

These are the mistakes that make a check fail, with what you see and how to fix it.

## The events command never ends

Symptom: `podman events` prints a few lines and then waits, and the file stays empty or the shell hangs.

You left out `--stream=false`. Press Ctrl+C and run the command again with `--stream=false`.

## Running the container with --rm

Symptom: `probe-run` fails with "student has no container named probe-142".

`--rm` deletes the container when it stops. Run it again without `--rm`.

## Running the container again after saving events

Symptom: `probe-events` fails with "events-142.txt holds no events of the current probe-142 container".

A new `probe-142` gets a new container ID, so the saved events belong to the old one. Save the events again for the container that exists now.

## Saving the short flag or extra text

Symptom: `help-flag` or `event-logger` fails with "does not hold".

Save only the long option name, such as `--stream`, or only the word that `podman info` prints, with no other text.
