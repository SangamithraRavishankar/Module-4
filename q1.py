import math


class cse:
    def mech(self, radius):
        return math.pi * (radius ** 2)


if __name__ == "__main__":
    radius = float(input("Enter the radius of the circle: "))
    obj = cse()
    area = obj.mech(radius)
    print(f"Area of the circle: {area:.2f}")
