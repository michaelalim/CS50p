# to be used to get data usage of data
import sys

def main():

    # a tuple, not a list, can't append
    coordinates = (42.376, -71.115)
    latitude, longitude = coordinates
    print(f"Latitude: {latitude}")
    print(f"Longitude: {longitude}")

    # wouldnt work coodinates[0] = new value
    # better if you want it to be more constant
    # also, less memory

    coordinate_tuple = (42.376, -71.115)
    coordinate_list = [42.376, -71.115]

    print(f"{sys.getsizeof(coordinate_tuple)} bytes") #56 bytes
    print(f"{sys.getsizeof(coordinate_list)} bytes") #72 bytes


main()
