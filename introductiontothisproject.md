# Introduction to this project

## Why

Motion-sensing hardware (accelerometers and gyroscopes) is a common input to
robotics, biomechanics, and vibration-monitoring projects, but before any of
that analysis can happen, the raw sensor stream needs to actually get off the
device and onto a computer in a usable form. This project is that first,
unglamorous step: a small tool that listens to a microcontroller's serial
output and turns it into a clean CSV file.

## What

A single Python script connects to a serial port at high baud rate, parses
each incoming line into a timestamp plus 6 motion channels (3-axis
acceleration, 3-axis angular velocity), and streams the parsed values to the
console in real time so a fault or malformed reading is visible immediately
rather than discovered after the fact. Stopping the script with `Ctrl+C`
converts everything collected into a pandas DataFrame and writes it to
`imu_data.csv`, ready to load into any analysis or plotting tool.

## How

The design is intentionally minimal: no GUI, no configuration file, just a
tight read-parse-store loop that's easy to verify is doing the right thing at
a glance. Malformed lines (a dropped byte, a partial read) are skipped rather
than crashing the whole session, so a long data-collection run can survive
occasional serial noise instead of losing everything collected up to that
point.

## Outcome

The result is a lightweight, dependency-light bridge between real hardware
and a data-analysis workflow — the kind of utility script that's small enough
to fully understand in one read, but that unblocks everything downstream of
it.
