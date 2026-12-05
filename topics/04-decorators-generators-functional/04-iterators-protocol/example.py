"""Iterator protocol: python3 example.py"""

from functools import partial
import io

# 1. Manual iteration
nums = [10, 20, 30]
it = iter(nums)
print("1.", next(it), next(it), next(it), "| khatam ke baad default:", next(it, "done"))


# 2. Custom iterator (one-shot)
class Countdown:
    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        self.current -= 1
        return self.current + 1

cd = Countdown(3)
print("2. one-shot:", list(cd), "| dobara:", list(cd))


# 3. Reusable iterable: __iter__ har baar naya iterator
class Playlist:
    def __init__(self, *songs):
        self.songs = songs

    def __iter__(self):
        return PlaylistIterator(self.songs)

class PlaylistIterator:
    def __init__(self, songs):
        self.songs, self.i = songs, 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.i >= len(self.songs):
            raise StopIteration
        song = self.songs[self.i]
        self.i += 1
        return song

pl = Playlist("a", "b")
print("3. reusable:", list(pl), list(pl))


# 4. Lazy built-ins
z = zip([1, 2], "ab")
print("4. zip pehli baar:", list(z), "| doosri baar:", list(z))
print("   range(10**12) memory mein?", (10**12 - 1) in range(10**12), "(bina list banaye)")


# 5. iter(callable, sentinel): fixed size chunks padhna
data = io.StringIO("abcdefgh")
chunks = list(iter(partial(data.read, 3), ""))
print("5. chunks:", chunks)


# 6. for loop ka andar ka roop
def manual_for(iterable):
    out = []
    iterator = iter(iterable)
    while True:
        try:
            out.append(next(iterator))
        except StopIteration:
            break
    return out

print("6. manual for:", manual_for("xyz"))
