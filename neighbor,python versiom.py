class Neighbor:
    def __init__(self, name="", age=0, height=0.0, nationality="", skin_colour="", personality="", hobby="", education_level=""):
        self.name = name
        self.age = age
        self.height = height
        self.nationality = nationality
        self.skin_colour = skin_colour
        self.personality = personality
        self.hobby = hobby
        self.education_level = education_level


def main():
    my_neighbor = Neighbor()
    my_neighbor.name = "Julius Kyalo"
    my_neighbor.age = 21
    my_neighbor.height = 5.8  # Height in feet
    my_neighbor.nationality = "Kenyan"
    my_neighbor.skin_colour = "dark"
    my_neighbor.personality = "Friendly"
    my_neighbor.hobby = "Gaming"
    my_neighbor.education_level = "Degree"
    print("Neighbor's Details:")
    print("-------------------")
    print(f"Name: {my_neighbor.name}")
    print(f"Age: {my_neighbor.age} years old")
    print(f"Height: {my_neighbor.height} feet")
    print(f"Nationality: {my_neighbor.nationality}")
    print(f"Skin Colour: {my_neighbor.skin_colour}")
    print(f"Personality: {my_neighbor.personality}")
    print(f"Hobby: {my_neighbor.hobby}")
    print(f"Education Level: {my_neighbor.education_level}")


if __name__ == "__main__":
    main()
