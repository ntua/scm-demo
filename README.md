# simpleIO

A small library for reading and writing text files.

## Asynchronous reading

`await read_lines_async(path)` reads a file without blocking.

## Changes in 2.0

`read_all` was removed; use `open(path).read()`.
