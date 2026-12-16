from time import *


class AnimationControls:

    def __init__(self):

        self.reset()


    def reset(self):

        self.time_value = 0.0

        self.speed = 1.0

        self.paused = False

        self._last_time = perf_counter()


    def update(self):

        now = perf_counter()

        elapsed = now - self._last_time

        self._last_time = now

        if not self.paused:

            self.time_value += elapsed * self.speed

        return self.time_value


    def handle_key(self, key):

        if isinstance(key, bytes):

            key = key.decode("ascii", errors="ignore")

        key = key.lower()

        if key not in (" ", "p", "[", "]", "0", "t"):

            return False

        self.update()

        if key in (" ", "p"):

            self.paused = not self.paused

        elif key == "[":

            self.speed = max(0.125, self.speed / 2)

        elif key == "]":

            self.speed = min(8.0, self.speed * 2)

        elif key == "0":

            self.speed = 1.0

        elif key == "t":

            self.reset()

        return True