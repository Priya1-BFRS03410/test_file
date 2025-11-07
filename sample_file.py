import math

class Point:
    """Represents a point in 2D space."""
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def distance_from_origin(self):
        """Calculates the distance of the point from the origin (0,0)."""
        return math.sqrt(self.x**2 + self.y**2)

    def distance_to_another_point(self, other_point):
        """Calculates the distance between this point and another Point object."""
        dx = self.x - other_point.x
        dy = self.y - other_point.y
        return math.sqrt(dx**2 + dy**2)

    def __str__(self):
        """Returns a string representation of the Point object."""
        return f"Point({self.x}, {self.y})"

class Circle:
    """Represents a circle defined by a center point and a radius."""
    def __init__(self, center_point, radius):
        if not isinstance(center_point, Point):
            raise TypeError("center_point must be an instance of Point.")
        if radius <= 0:
            raise ValueError("Radius must be positive.")
        self.center = center_point
        self.radius = radius

    def calculate_area(self):
        """Calculates the area of the circle."""
        return math.pi * (self.radius ** 2)

    def calculate_circumference(self):
        """Calculates the circumference of the circle."""
        return 2 * math.pi * self.radius

    def contains_point(self, point):
        """Checks if a given Point object is inside the circle."""
        return self.center.distance_to_another_point(point) <= self.radius

    def __str__(self):
        """Returns a string representation of the Circle object."""
        return f"Circle(Center: {self.center}, Radius: {self.radius})"

class Rectangle:
    """Represents a rectangle defined by its bottom-left corner and dimensions."""
    def __init__(self, bottom_left_point, width, height):
        if not isinstance(bottom_left_point, Point):
            raise TypeError("bottom_left_point must be an instance of Point.")
        if width <= 0 or height <= 0:
            raise ValueError("Width and height must be positive.")
        self.bottom_left = bottom_left_point
        self.width = width
        self.height = height

    def calculate_area(self):
        """Calculates the area of the rectangle."""
        return self.width * self.height

    def calculate_perimeter(self):
        """Calculates the perimeter of the rectangle."""
        return 2 * (self.width + self.height)

    def get_top_right_point(self):
        """Returns the top-right corner of the rectangle as a Point object."""
        return Point(self.bottom_left.x + self.width, self.bottom_left.y + self.height)

    def __str__(self):
        """Returns a string representation of the Rectangle object."""
        return f"Rectangle(Bottom-Left: {self.bottom_left}, Width: {self.width}, Height: {self.height})"

# Example usage
if __name__ == "__main__":
    p1 = Point(3, 4)
    p2 = Point(0, 0)
    p3 = Point(6, 8)

    print(f"Distance of {p1} from origin: {p1.distance_from_origin()}")
    print(f"Distance between {p1} and {p3}: {p1.distance_to_another_point(p3)}")

    c1 = Circle(p2, 5)
    print(f"\n{c1}")
    print(f"Area of {c1}: {c1.calculate_area()}")
    print(f"Circumference of {c1}: {c1.calculate_circumference()}")
    print(f"Does {c1} contain {p1}? {c1.contains_point(p1)}")
    print(f"Does {c1} contain {p3}? {c1.contains_point(p3)}")

    r1 = Rectangle(Point(1, 1), 4, 3)
    print(f"\n{r1}")
    print(f"Area of {r1}: {r1.calculate_area()}")
    print(f"Perimeter of {r1}: {r1.calculate_perimeter()}")
    print(f"Top-right point of {r1}: {r1.get_top_right_point()}")