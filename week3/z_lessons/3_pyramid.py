def main():
    build_pyramid(int(input("What's the pyramid's height?" )))

def build_pyramid(height):
    for row in range(height):
        print("#" * (row + 1))
        height -= 1

main()
