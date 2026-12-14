from training import train, r2_score, estimatePrice

if __name__ == "__main__":
    try:
        t0,t1=0,0
        #kms = 150000#int(input("enter mileage: "))
        #print("Estimated price before training: ", estimatePrice(kms))
        t0, t1 = train(t0,t1)
        print(t0, t1)
        print("R2 score: ", r2_score(t0, t1))
        for kms in range (150000, 50000, -10000):
            print("Estimated price after training: ", estimatePrice(kms, t0, t1), kms)
    except(ValueError):
        print("Please, enter an integer.")
        exit(1)