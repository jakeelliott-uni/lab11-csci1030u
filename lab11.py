# Intermediate programming practice: async and sockets.
#
# For EACH problem, work out your problem-solving OUTLINE first, then implement it (you
# may use an AI assistant to help - see the README). The async parts must actually run
# their work CONCURRENTLY (that's the whole point), not one after another.
#
# Do not rename the functions - the tests use these names.

import asyncio
import socket

NAP_TIME = 2

async def gather_doubled(numbers):
    # Outline (write your plan here first):
    """
    For each number run it with an async task and double the value, returning them
    in a list in the order they appear in numbers.

    Create a helper to wrap the n * 2 since it isn't async. Gather those calls
    with asyncio.gather.
    """
    #   ...
    # TODO (Part 1, async): run one async task per number that returns n * 2, all
    #   CONCURRENTLY with asyncio.gather, and return the results as a list in the same
    #   order as `numbers`.
    async def double_num(number):
        await asyncio.sleep(NAP_TIME)
        return number * 2

    tasks = [double_num(num) for num in numbers]


    result = await asyncio.gather(*tasks)
    return result



async def fastest(jobs):
    # Outline:
    """
    Start the jobs concurrently with the delay given with each job, where a job
    is a tuple(label, delay).

    Wrap jobs and use .as_completed to return just the first job to finish.
    """
    # TODO (Part 2, async): `jobs` is a list of (label, delay) pairs. Start them all
    #   concurrently - each one just does `await asyncio.sleep(delay)` - and return the
    #   label of the FIRST job to finish. (Hint: asyncio.as_completed.)
    async def apply_delay(job: tuple[str, int]):
        await asyncio.sleep(job[1])
        return job[0]

    tasks = [apply_delay(job) for job in jobs]

    for completed in asyncio.as_completed(tasks):
        result = await completed

        return result


def echo_once(host, port, message):
    # Outline:
    """
    Use a TCP socket to catch the echo from a server. Encode a message and 
    return the response from the server.
    """
    # TODO (Part 3, sockets): open a TCP socket and connect to (host, port). Send
    #   `message` (encode it to bytes first), receive the server's reply, and return it
    #   as a string. (Hint: socket.socket, .connect, .sendall, .recv, .decode.)
    with socket.socket() as client:
        client.connect((host, port))
        client.sendall(message.encode())
        reply = client.recv(1024)
        return reply.decode()


def main():
    # Optional scratch space - try the async parts here, e.g.:
    # print(asyncio.run(gather_doubled([1, 2, 3, 4])))   # [2, 4, 6, 8]
    pass


if __name__ == "__main__":
    main()
