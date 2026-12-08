class Node:
    """A single playlist entry."""

    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class Playlist:
    """Singly linked playlist with head, tail, and size metadata."""

    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def add_first(self, code):
        node = Node(code, self.head)
        self.head = node
        if self.tail is None:
            self.tail = node
        self.size += 1

    def add_last(self, code):
        node = Node(code)
        if self.tail is None:
            self.head = node
            self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self.size += 1

    def find(self, code):
        current = self.head
        while current is not None:
            if current.value == code:
                return current
            current = current.next
        return None

    def to_text(self):
        parts = []
        current = self.head
        while current is not None:
            parts.append(str(current.value))
            current = current.next
        return " -> ".join(parts + ["None"])


def play_now(playlist, code):
    """Move an existing track to the front, preserving all other order."""
    if playlist.head is None:
        return False

    # The head is not reached by searching through prev.next, so handle it first.
    if playlist.head.value == code:
        return True

    prev = playlist.head
    current = playlist.head.next
    while current is not None and current.value != code:
        prev = current
        current = current.next

    if current is None:
        return False

    # Unlink the found node and keep tail correct when it was the last node.
    prev.next = current.next
    if current is playlist.tail:
        playlist.tail = prev
    playlist.size -= 1

    # add_first updates head and size, restoring the original playlist size.
    playlist.add_first(code)
    return True


playlist = Playlist()
for code in ["ZM001", "ZM002", "ZM003", "ZM004"]:
    playlist.add_last(code)
print("Phát ngay ZM003:", play_now(playlist, "ZM003"))
print("Danh sách phát:", playlist.to_text(), "| số bài:", playlist.size)
print("Phát ngay ZM004:", play_now(playlist, "ZM004"))
print("Danh sách phát:", playlist.to_text(), "| bài cuối:", playlist.tail.value)
print("Phát ngay ZM004 lần nữa:", play_now(playlist, "ZM004"))
print("Phát ngay ZM999:", play_now(playlist, "ZM999"))
playlist.add_last("ZM005")
print("Danh sách phát:", playlist.to_text(), "| số bài:", playlist.size)

# Danh sách mới tạo, chưa có bài nào
empty = Playlist()
print("Phát ngay trên danh sách mới:", play_now(empty, "ZM001"))
