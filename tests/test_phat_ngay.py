from phat_ngay import Playlist, play_now


def build_playlist(*codes):
    playlist = Playlist()
    for code in codes:
        playlist.add_last(code)
    return playlist


def values(playlist):
    result = []
    current = playlist.head
    while current is not None:
        result.append(current.value)
        current = current.next
    return result


def test_moves_middle_track_to_front_without_changing_size():
    playlist = build_playlist("ZM001", "ZM002", "ZM003", "ZM004")
    assert play_now(playlist, "ZM003") is True
    assert values(playlist) == ["ZM003", "ZM001", "ZM002", "ZM004"]
    assert playlist.size == 4
    assert playlist.tail.value == "ZM004"


def test_moves_tail_and_updates_tail_pointer():
    playlist = build_playlist("ZM001", "ZM002", "ZM003")
    assert play_now(playlist, "ZM003") is True
    assert values(playlist) == ["ZM003", "ZM001", "ZM002"]
    assert playlist.tail.value == "ZM002"
    assert playlist.tail.next is None


def test_head_is_already_first_and_is_not_duplicated():
    playlist = build_playlist("ZM001", "ZM002")
    assert play_now(playlist, "ZM001") is True
    assert values(playlist) == ["ZM001", "ZM002"]
    assert playlist.size == 2


def test_missing_track_leaves_playlist_unchanged():
    playlist = build_playlist("ZM001", "ZM002")
    before = values(playlist)
    assert play_now(playlist, "ZM999") is False
    assert values(playlist) == before
    assert playlist.size == 2
    assert playlist.tail.value == "ZM002"


def test_empty_playlist_returns_false():
    playlist = Playlist()
    assert play_now(playlist, "ZM001") is False
    assert playlist.head is None
    assert playlist.tail is None
    assert playlist.size == 0
