class Node:
    childs: "dict[str, Node]"
    terminal: bool

    def __init__(self) -> None:
        self.childs = {}
        self.terminal = False

    def add(self, s: str) -> None:
        if not s:
            self.terminal = True
            return
        parent = self.childs.setdefault(s[0], Node())
        parent.add(s[1:])

    def delete(self, s: str) -> None:
        if not s:
            return
        if s[0] not in self.childs:
            return
        if len(s) == 1 and self.childs[s].terminal:
            self.childs[s].terminal = False
        elif len(s) == 1:
            # not there
            return
        else:
            self.childs[s[0]].delete(s[1:])
        if not self.childs[s[0]].childs and not self.childs[s[0]].terminal:
            del self.childs[s[0]]

    def search(self, s: str) -> bool:
        if not s:
            return False
        if s[0] not in self.childs:
            return False
        if len(s) == 1:
            return self.childs[s].terminal
        return self.childs[s[0]].search(s[1:])

    def print(self, ind: int = 0) -> str:
        ret = "|\n"
        for k, c in self.childs.items():
            ret += ind * " " + k + "->" + c.print(ind + 5) + "\n"
        return ret


class Trie:
    root: Node

    def __init__(self, initlist: list[str]) -> None:
        self.root = Node()
        for s in initlist:
            self.root.add(s)

    def insert(self, s: str):
        self.root.add(s)
        print(self.root.print())

    def search(self, s: str) -> bool:
        print(self.root.print())
        return self.root.search(s)

    def delete(self, s: str) -> None:
        print(self.root.print())
        return self.root.delete(s)
