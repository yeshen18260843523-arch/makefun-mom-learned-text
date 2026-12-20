"""Mom's first text arrives like official correspondence."""

MOMS_FORMAL_DISPATCH = (
    "Dear Son, dinner is at seven. Please confirm receipt. "
    "With love, your mother, who is sitting beside you."
)


class TextingMom:
    def dispatch(self) -> str:
        message = MOMS_FORMAL_DISPATCH
        if len(message) > 120:
            raise ValueError(f"mom overran: {len(message)}")
        if "your mother" not in message:
            raise ValueError("mom must sign her dispatch")
        with open("/output/entry.txt", "w", encoding="utf-8") as outbox:
            outbox.write(message + "\n")
        print(message)
        return message


if __name__ == "__main__":
    TextingMom().dispatch()
