import json
import os


class MemoryEngine:

    def __init__(self):

        self.memory_file = "memory.json"

        self.memory = {}

        self.load_memory()

    def load_memory(self):

        if os.path.exists(
            self.memory_file
        ):

            with open(
                self.memory_file,
                "r",
                encoding="utf-8"
            ) as file:

                self.memory = json.load(
                    file
                )

    def save_memory(self):

        with open(
            self.memory_file,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                self.memory,
                file,
                indent=4
            )

    def teach(
        self,
        concept,
        value
    ):

        self.memory[
            concept.lower()
        ] = value

        self.save_memory()

    def get(
        self,
        concept
    ):

        return self.memory.get(
            concept.lower()
        )

    def show_all(self):

        return self.memory


if __name__ == "__main__":

    engine = MemoryEngine()

    while True:

        print(
            "\n1. Teach"
        )

        print(
            "2. Show Memory"
        )

        print(
            "3. Exit"
        )

        choice = input(
            "\nChoice: "
        )

        if choice == "1":

            concept = input(
                "Concept: "
            )

            value = input(
                "Meaning: "
            )

            engine.teach(
                concept,
                value
            )

            print(
                "Memory Stored"
            )

        elif choice == "2":

            print(
                engine.show_all()
            )

        elif choice == "3":

            break