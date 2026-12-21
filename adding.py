#Adding to database example:
import json
with open("data.json", "r") as read:
    data = json.load(read)
print(data)
while True:
    userinput = input("Continue?")
    if userinput == "y":
        data[f"{len(data)}"] = {
            "diologue": input("What does frame say?"),
            "choices": [],
            "animation": []
        }
        while True:
            Continue = input("Add reference?")
            if Continue == "y":
                data[f"{len(data) - 1}"]["buttons"].append([input("reference#:"), input("label:")])
            else:
                break
        print(data)
    else: 
        with open("data.json", "w") as f:
            json.dump(data, f, indent=4)
        break