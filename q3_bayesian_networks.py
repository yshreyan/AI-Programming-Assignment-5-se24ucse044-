print("===================================")
print("BAYESIAN NETWORK EXAMPLE")
print("Disease Prediction")
print("===================================")

print("\nAnswer using yes or no\n")

fever = input("Do you have fever? ").lower()

cough = input("Do you have cough? ").lower()

fatigue = input("Do you feel fatigue? ").lower()

probability = 0

if fever == "yes":
    probability += 0.4

if cough == "yes":
    probability += 0.3

if fatigue == "yes":
    probability += 0.3

print("\nCalculated Probability:", probability)

if probability >= 0.7:

    print("High probability of illness")

elif probability >= 0.4:

    print("Moderate probability of illness")

else:

    print("Low probability of illness")