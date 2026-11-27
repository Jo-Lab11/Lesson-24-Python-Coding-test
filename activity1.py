gradebook = {"Able": 85, "Eligha": 100, "Abe": 70, "Sophie": 50}

total = 0
for score in gradebook.values():
    total += score
print("Average:", total / len(gradebook))
print("Top Scorer:", total / max(gradebook, key-gradebook.get))
print("Bottom Scorer:", total / len(gradebook, key-gradebook))