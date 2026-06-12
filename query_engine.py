from memory_manager import (
    MemoryEngine
)


engine = MemoryEngine()

print(
    "\n====================="
)

print(
    "    MEMORY ENGINE"
)

print(
    "====================="
)

while True:

    query = input(
        "\nAsk / Teach:\n> "
    )

    if query.lower() == "exit":

        break

    if "->" in query:

        concept, value = (
            query.split(
                "->",
                1
            )
        )

        engine.teach(
            concept.strip(),
            value.strip()
        )

        print(
            "\n✓ Memory Added"
        )

    else:

        result = engine.get(
            query.strip()
        )

        if result:

            print(
                f"\n{query} = "
                f"{result}"
            )

        else:

            print(
                "\nI don't know that yet."
            )