
class PrefixTree:

    def __init__(self):
        self.root = {}

    def insert(self, word: str) -> None:
        current = self.root

        for ch in word:
            if ch not in current:
                current[ch] = {}

            current = current[ch]

        current["#"] = True

    def search(self, word: str) -> bool:
        current = self.root

        for ch in word:
            if ch not in current:
                return False

            current = current[ch]

        return "#" in current

    def startsWith(self, prefix: str) -> bool:
        current = self.root

        for ch in prefix:
            if ch not in current:
                return False

            current = current[ch]

        return True
