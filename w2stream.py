
import asyncio


async def mock_stream(interrupt=False):
    """Simulate a stream that yields three text chunks."""

    chunks = ["Hello", " from", " a mock stream"]

    for index, chunk in enumerate(chunks):
        await asyncio.sleep(0.05)

        # Simulate a failure after the first chunk
        if interrupt and index == 1:
            raise RuntimeError("Simulated stream interruption")

        yield chunk


async def collect_stream(interrupt=False):
    """Collect streamed chunks and return partial text on failure."""

    parts = []

    try:
        async for chunk in mock_stream(interrupt=interrupt):
            print(chunk, end="", flush=True)
            parts.append(chunk)

        return {
            "ok": True,
            "text": "".join(parts)
        }

    except Exception as error:
        return {
            "ok": False,
            "text": "".join(parts),
            "error": str(error)
        }


async def main():
    print("=== Normal stream ===")
    result = await collect_stream()
    print("\nComplete:", result["text"])
    print("Status:", "success" if result["ok"] else "failed")

    print("\n=== Interrupted stream ===")
    result = await collect_stream(interrupt=True)
    print("\nPartial text:", result["text"])
    print("Status:", "success" if result["ok"] else "failed")

    if not result["ok"]:
        print("Error:", result["error"])


if __name__ == "__main__":
    asyncio.run(main())
