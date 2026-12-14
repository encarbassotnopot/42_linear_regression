from training import estimatePrice
import json

if __name__ == "__main__":
    t0,t1 = 0,0
    try:
        with open('weights.json', 'r') as f:
            data = json.load(f)
            t0 = data['theta0']
            t1 = data['theta1']
    except FileNotFoundError:
        print("Using default thetas")
    try:
        print(t0, t1)
        kms = int(input("Enter mileage: "))
        print("Estimated price: ", estimatePrice(kms, t0, t1))
    except(ValueError):
        print("Please, enter an integer.")
        exit(1)