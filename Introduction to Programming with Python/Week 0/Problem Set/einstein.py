def main():
    mass = int(input("Enter mass in kg: "))
    print(energy(mass))


def energy(mass):
    SPEED_OF_LIGHT = 300000000
    return mass * SPEED_OF_LIGHT**2


main()
