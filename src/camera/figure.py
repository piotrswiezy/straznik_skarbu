class Rectangle:
    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height

    def top_left(self):
        return self.x, self.y

    def bottom_right(self):
        return self.x + self.width, self.y + self.height