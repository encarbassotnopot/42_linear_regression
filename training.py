import numpy as np
import json
RATE = 0.1
ogdata = np.loadtxt("data.csv", delimiter=",", skiprows=1)
maxKm = ogdata[:,0].max(axis=0)
minKm = ogdata[:,0].min(axis=0)
maxPrice = ogdata[:,1].max(axis=0)
minPrice = ogdata[:,1].min(axis=0)
kmRange = maxKm - minKm
priceRange = maxPrice - minPrice
normKm = (ogdata[:,0] - minKm) / kmRange
normPrices = (ogdata[:,1] - minPrice) / priceRange

def estimatePrice(mileage: float, theta0: float = 0, theta1: float = 0) -> float:
    return theta0 + (theta1 * mileage)

def r2_score(t0: float, t1: float) -> float:
    y_pred = np.array([estimatePrice(km, t0, t1) for km in normKm])
    y_true = np.array(normPrices)
    ss_res = np.sum((y_true - y_pred) ** 2)
    ss_tot = np.sum((y_true - np.mean(y_true)) ** 2)
    return 1 - (ss_res / ss_tot)

def updateTheta0(t0: float, t1: float) -> float:
    arr = np.array([
        estimatePrice(km, t0, t1) - price
        for km, price in zip (normKm, normPrices)
    ])
    return arr.mean()

def updateTheta1(t0: float, t1: float) -> float:
    arr = np.array([
        (estimatePrice(km, t0, t1) - price) * km
        for km, price in zip(normKm, normPrices)
    ])
    return arr.mean()

def train(theta0: float = 0, theta1: float = 0) -> tuple[float, float]:
    for _ in range (1000):
        t0 = theta0 - RATE * updateTheta0(theta0, theta1)
        t1 = theta1 - RATE * updateTheta1(theta0, theta1)
        theta0, theta1 = t0, t1
    theta1 = theta1 * priceRange / kmRange
    theta0 = theta0 * priceRange + minPrice - (theta1 * minKm)
    print("Theta0: ", theta0, "Theta1: ", theta1)
    print("R2 score: ", r2_score(t0, t1))
    weights = {'theta0': theta0, 'theta1': theta1}
    with open('weights.json', 'w') as f:
        json.dump(weights, f)


if __name__ == "__main__":
    train()