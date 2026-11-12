"""simpleIO: asynchronous reading."""
import asyncio

from simpleio.reader import read_lines


async def read_lines_async(path):
    return await asyncio.to_thread(read_lines, path)
