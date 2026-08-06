def main():
    count = {}


    while True:
        try:
            order = input("").strip().upper()

            if order not in count:
                count[order] = 1
            else:
                count[order] += 1

        except ValueError:
            pass

        except EOFError:
            break

        except RuntimeError:
            pass

        except KeyError:
            pass

    sorted_count = dict(sorted(count.items()))

    for item in sorted_count:
        print(f"{sorted_count[item]} {item}")

main()
